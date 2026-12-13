"""Narration (ElevenLabs eleven_v4, one take per chapter, speed 1.0 by default): script text -> public/audio/<name>.mp3 + <name>.words.json (word-level timing).

  python3 tools/voice.py script/v1_cold_open.txt v1_cold_open            # ElevenLabs (needs ELEVENLABS_API_KEY, VOICE_ID)
  python3 tools/voice.py script/v1_cold_open.txt v1_cold_open --piper    # offline stand-in voice

Paragraphs are voiced one at a time (ElevenLabs gets the neighbouring paragraphs as context so the
delivery stays continuous) and joined with a short pause. The scenes are timed off the words.json,
so swapping the voice re-times the whole video without touching the animation code.
"""
import base64, hashlib, json, os, re, subprocess, sys, tempfile, urllib.request, wave

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "public", "audio")
try:
    import imageio_ffmpeg                      # pip install imageio-ffmpeg (full static build)
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
RATE = 44100
PARA_GAP = float(os.environ.get("VOICE_PARA_GAP", "0.9"))    # seconds of silence between paragraphs
SENT_GAP = float(os.environ.get("VOICE_SENT_GAP", "0"))   # extra breath added after each sentence inside a paragraph
LEAD_IN = 0.4     # silence before the first word
SPEED = float(os.environ.get("VOICE_SPEED", "1.0"))  # ElevenLabs speed, 0.7-1.2
STRETCH = float(os.environ.get("VOICE_STRETCH", "1.0"))  # local pitch-preserving tempo; <1 is slower (v2 ignores SPEED; try 0.93)
# Delivery: higher stability and zero style give a flatter, steadier read (deadpan). v3 accepts only 0.0, 0.5 or 1.0.
STABILITY = float(os.environ["VOICE_STABILITY"]) if os.environ.get("VOICE_STABILITY") else None
STYLE = float(os.environ["VOICE_STYLE"]) if os.environ.get("VOICE_STYLE") else None
MAX_PAUSE = float(os.environ.get("VOICE_MAX_PAUSE", "0"))  # >0: shorten the voice's own pauses to at most this (s)
CACHE = os.path.join(OUT, "cache")
# Default since the West series (user's pick): the whole chapter in ONE ElevenLabs request on eleven_v4, so the model
# paces the paragraphs itself and nothing is spliced. VOICE_ONE_TAKE=0 goes back to paragraph-by-paragraph.
ONE_TAKE = os.environ.get("VOICE_ONE_TAKE", "1") not in ("0", "", "false")

# Spoken forms for words the voice misreads. Keys are matched as whole words; fill this in per video
# after the pronunciation test (references/voice-and-audio.md). Numbers and years are spelled out by number_words().
PRONOUNCE = {"Worcester": "Wooster", "Tocqueville": "Toke-vill", "Mobilier": "Mo-beel-yay", "Schuyler": "Sky-ler", "Kearney": "Kar-nee",
             # Ep 3, from the pronunciation test (Dec 1, 2026; script/NARRATION_LOG.md): Kawit was "COW-it", Cixi "Soo-shee"
             "Kawit": "Ka-weet", "Cixi": "See-shee",   # Cixi: Dec 2 v2 re-voice (Ellis: SEE-shee; revoice_line.py)
             # Ep 4, from the pronunciation test (Dec 4, 2026; script/PRONUNCIATION.md). The .txt and words.json keep the real spelling.
             "Péralte": "Pay-ralt", "Mobile": "Mo-beel", "Ancon": "An-cone"}
DOLLARS = {"1,000": "one thousand", "5,000": "five thousand", "10,000": "ten thousand"}

ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen " \
       "seventeen eighteen nineteen".split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()


def two(n):
    if n < 20:
        return ONES[n]
    return TENS[n // 10] + ("-" + ONES[n % 10] if n % 10 else "")


def cardinal(n):
    """0 - 999,999 in words ("one hundred thirty-one", "fifteen thousand")."""
    if n >= 1000:
        th, r = divmod(n, 1000)
        return cardinal(th) + " thousand" + (" " + cardinal(r) if r else "")
    if n >= 100:
        h, r = divmod(n, 100)
        return ONES[h] + " hundred" + (" " + two(r) if r else "")
    return two(n)


def year(n):
    """1767 -> seventeen sixty-seven, 1806 -> eighteen oh-six, 1800 -> eighteen hundred, 1919 -> nineteen nineteen,
    2005 -> two thousand five, 2026 -> twenty twenty-six."""
    if 2000 <= n < 2010:
        return cardinal(n)
    hi, lo = divmod(n, 100)
    return two(hi) + (" hundred" if lo == 0 else " oh-" + ONES[lo] if lo < 10 else " " + two(lo))


def average(m):
    """A batting average: .375 -> three seventy-five, .305 -> three oh-five, .400 -> four hundred."""
    d, lo = int(m.group(1)), int(m.group(2))
    return ONES[d] + (" hundred" if lo == 0 else " oh-" + ONES[lo] if lo < 10 else " " + two(lo))


def number_words(text):
    text = re.sub(r"(?<![\w.])\.(\d)(\d\d)\b", average, text)
    text = re.sub(r"\b1([789])00s\b", lambda m: two(int("1" + m.group(1))) + " hundreds", text)
    text = re.sub(r"\b(1[789]\d)0s\b", lambda m: re.sub(r"y$", "ie", year(int(m.group(1) + "0"))) + "s", text)
    text = re.sub(r"(?<![\d,])\b(1[789]\d\d|20\d\d)\b(?!,\d)", lambda m: year(int(m.group(1))), text)
    text = re.sub(r"(?<![\d.])\b\d{1,3}(?:,\d{3})+\b|(?<![\d.,])\b\d+\b(?![.,]\d)", lambda m: cardinal(int(m.group().replace(",", ""))), text)
    return text


ORD = {1: "first", 2: "second", 3: "third", 4: "fourth", 5: "fifth", 6: "sixth", 7: "seventh", 8: "eighth", 9: "ninth",
       10: "tenth", 11: "eleventh", 12: "twelfth", 13: "thirteenth", 14: "fourteenth", 15: "fifteenth", 16: "sixteenth",
       17: "seventeenth", 18: "eighteenth", 19: "nineteenth", 20: "twentieth", 30: "thirtieth"}


def ordinal(n):
    """1 -> first, 3 -> third, 22 -> twenty-second, 31 -> thirty-first (days of the month)."""
    if n in ORD:
        return ORD[n]
    t, o = divmod(n, 10)
    return TENS[t] + "-" + ORD[o]


MONTHS = "January|February|March|April|May|June|July|August|September|October|November|December"


# Tags that make the voice whisper or drop way down: never sent (the user's note, Nov 2026: "I shouldn't be whispering to the
# audience or getting super quiet"). Use [serious] for weight instead.
HUSH = re.compile(r"\[(?:quiet(?:ly)?|soft(?:ly)?|whisper(?:s|ing)?|hushed|under (?:his|her|my) breath|barely audible)\]\s*", re.I)


# [beat] and [pause] are timing marks, not voice tags: stripped here, and tools/beats.py puts a measured silence at each after
# voicing (VOICE_MAX_PAUSE would shorten the voice's own pause anyway).
BEAT = re.compile(r"\[(?:beat|pause)\]\s*", re.I)


def spoken(text):
    text = BEAT.sub("", HUSH.sub("", text))
    # "$7.2 million" -> "seven point two million dollars"; "$5,000," -> "five thousand dollars," (the comma stays outside)
    text = re.sub(r"\$(\d+)\.(\d+) (million|billion)", lambda m: f"{m.group(1)} point {' '.join(ONES[int(d)] for d in m.group(2))} {m.group(3)} dollars", text)
    text = re.sub(r"\$(\d+) (million|billion)", r"\1 \2 dollars", text)
    # the same amount seen one word at a time (word timings): "$7.2" alone -> "seven point two dollars", so word counts match
    text = re.sub(r"\$(\d+)\.(\d+)\b", lambda m: f"{m.group(1)} point {' '.join(ONES[int(d)] for d in m.group(2))} dollars", text)
    text = re.sub(r"\$(\d[\d,]*\d|\d)", lambda m: DOLLARS.get(m.group(1), m.group(1)) + " dollars", text)
    # dates are said as ordinals: "November 3, 1944" -> "November third, nineteen forty-four" (the user's note, Nov 2026)
    text = re.sub(rf"\b({MONTHS}) (\d{{1,2}})(?:st|nd|rd|th)?\b(?![,.]?\d)", lambda m: m.group(1) + " " + ordinal(int(m.group(2))), text)
    for k, v in PRONOUNCE.items():
        text = re.sub(rf"\b{re.escape(k)}\b", v, text)
    return number_words(text)


def env():
    for p in (os.path.join(HERE, "..", ".env"), os.environ.get("VOICE_ENV", "")):
        if p and os.path.exists(p):
            for line in open(p):
                if "=" in line and not line.startswith("#"):
                    k, v = line.strip().split("=", 1)
                    os.environ.setdefault(k, v)


def eleven(text, prev, nxt):
    """Returns (pcm16 mono bytes at RATE, [(char, start, end)])."""
    voice = os.environ["VOICE_ID"]
    model = os.environ.get("ELEVEN_MODEL", "eleven_v4")
    if model.startswith("eleven_v3"):
        # v3: most expressive model; stability is one of 0.0 creative / 0.5 natural / 1.0 robust,
        # and it does not accept neighbouring-paragraph context yet.
        body = {"text": text, "model_id": model,
                "voice_settings": {"stability": STABILITY if STABILITY is not None else 0.5, "similarity_boost": 0.85, "speed": SPEED}}
    else:
        body = {"text": text, "model_id": model, "previous_text": prev, "next_text": nxt,
                "voice_settings": {"stability": STABILITY if STABILITY is not None else 0.45, "similarity_boost": 0.85,
                                   "style": STYLE if STYLE is not None else 0.15,
                                   "use_speaker_boost": True, "speed": SPEED}}
    if os.environ.get("VOICE_TAKE"):
        # a retake: a different seed gives a different read of the same text (and a different cache entry)
        body["seed"] = int(os.environ["VOICE_TAKE"])
    # Responses are cached by request body so re-running (e.g. to change pauses) spends no credits.
    key = hashlib.sha1(json.dumps([voice, body], sort_keys=True).encode()).hexdigest()[:16]
    cached = os.path.join(CACHE, key + ".json")
    if os.path.exists(cached):
        return decode(json.load(open(cached)))
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{voice}/with-timestamps?output_format=mp3_44100_128",
        data=json.dumps(body).encode(), method="POST",
        headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": "application/json"})
    try:
        r = json.loads(urllib.request.urlopen(req, timeout=300).read())
    except urllib.error.HTTPError as e:
        sys.exit(f"ElevenLabs {e.code}: {e.read().decode()[:400]}")
    os.makedirs(CACHE, exist_ok=True)
    json.dump(r, open(cached, "w"))
    return decode(r)


def decode(r):
    a = r["alignment"]
    chars = list(zip(a["characters"], a["character_start_times_seconds"], a["character_end_times_seconds"]))
    # MP3 works on every plan (raw PCM needs Pro); decode it to PCM here
    # Ep 4: VOICE_STRETCH_ENGINE=rubberband gives a cleaner pitch-preserving stretch for speech than atempo (formants kept)
    af = (f"rubberband=tempo={STRETCH}:pitchq=quality:formant=preserved:transients=smooth:detector=soft:window=standard"
          if os.environ.get("VOICE_STRETCH_ENGINE") == "rubberband" and STRETCH != 1.0 else f"atempo={STRETCH}")
    pcm = subprocess.run([FFMPEG, "-v", "error", "-f", "mp3", "-i", "-", "-af", af,
                          "-f", "s16le", "-ac", "1", "-ar", str(RATE), "-"],
                         input=base64.b64decode(r["audio_base64"]), capture_output=True, check=True).stdout
    return pcm, [(c, s / STRETCH, e / STRETCH) for c, s, e in chars]


def piper(text):
    """Stand-in voice. Piper gives no timestamps, so each sentence is voiced separately and its
    duration is spread over its characters."""
    model = os.environ.get("PIPER_MODEL")
    pcm, chars, t = b"", [], 0.0
    for sent in re.findall(r"[^.?!]+[.?!]*\s*", text):
        with tempfile.NamedTemporaryFile(suffix=".wav") as f:
            subprocess.run(["python3", "-m", "piper", "-m", model, "-f", f.name, "--length-scale", "1.08",
                            "--sentence-silence", "0"], input=sent.strip().encode(), check=True,
                           capture_output=True)
            raw = subprocess.run([FFMPEG, "-v", "error", "-i", f.name, "-f", "s16le", "-ac", "1", "-ar",
                                  str(RATE), "-"], capture_output=True, check=True).stdout
        dur = len(raw) / 2 / RATE
        n = len(sent)
        for i, c in enumerate(sent):
            chars.append((c, t + 0.05 + (dur - 0.1) * i / n, t + 0.05 + (dur - 0.1) * (i + 1) / n))
        pcm += raw + b"\0\0" * int(RATE * 0.22)
        t += dur + 0.22
    return pcm, chars


def tighten(pcm, chars, max_pause):
    """Shorten every silence in the voice's own delivery that is longer than `max_pause` seconds
    (cutting the middle out of it) and shift the character timings to match."""
    import numpy as np
    a = np.frombuffer(pcm, np.int16)
    win = int(RATE * 0.02)
    n = len(a) // win
    quiet = np.sqrt((a[:n * win].astype(float).reshape(n, win) ** 2).mean(1)) < 250
    cuts, i = [], 0                      # (start_sample, n_samples_removed)
    while i < n:
        if quiet[i]:
            j = i
            while j < n and quiet[j]: j += 1
            run = (j - i) * win
            keep = int(max_pause * RATE)
            if run > keep and i > 0 and j < n:
                cuts.append((i * win + keep // 2, run - keep))
            i = j
        else:
            i += 1
    out, prev = [], 0
    for st, k in cuts:
        out.append(a[prev:st]); prev = st + k
    out.append(a[prev:])

    def shift(t):
        smp = t * RATE
        return (smp - sum(min(k, max(0, smp - st)) for st, k in cuts)) / RATE
    return np.concatenate(out).tobytes(), [(c, shift(s), shift(e)) for c, s, e in chars]


FADE = 0.012     # seconds of fade at every splice, so cuts never click


def _quietest(a, lo, hi):
    """Sample index of the quietest 10 ms window between samples lo and hi (falls back to the middle)."""
    win = int(RATE * 0.01)
    if hi - lo < 2 * win:
        return (lo + hi) // 2
    seg = a[lo:hi].astype(float)
    n = len(seg) // win
    e = (seg[:n * win].reshape(n, win) ** 2).mean(1)
    return lo + int(e.argmin()) * win + win // 2


def room_tone(pcm, seconds):
    """`seconds` of the clip's own quietest background, looped and faded, instead of digital zero."""
    import numpy as np
    a = np.frombuffer(pcm, np.int16)
    n = int(RATE * seconds)
    if n <= 0:
        return b""
    win = int(RATE * 0.2)
    if len(a) < win * 2:
        return b"\0\0" * n
    k = len(a) // win
    e = (a[:k * win].astype(float).reshape(k, win) ** 2).mean(1)
    bed = a[int(e.argmin()) * win:(int(e.argmin()) + 1) * win].astype(float) * 0.7
    out = np.resize(bed, n)
    f = min(int(RATE * 0.03), n // 2)
    if f:
        out[:f] *= np.linspace(0, 1, f); out[-f:] *= np.linspace(1, 0, f)
    return out.astype(np.int16).tobytes()


def fade_edges(pcm, head=True, tail=True):
    import numpy as np
    a = np.frombuffer(pcm, np.int16).astype(float)
    f = min(int(RATE * FADE), len(a) // 2)
    if f:
        if head: a[:f] *= np.linspace(0, 1, f)
        if tail: a[-f:] *= np.linspace(1, 0, f)
    return a.astype(np.int16).tobytes()


def add_pauses(pcm, chars, gap):
    """Insert `gap` seconds of room tone after every sentence that is followed by more speech. The cut goes at the
    quietest point between the sentence's last sound and the next word, with short fades either side (no clicks)."""
    import numpy as np
    a = np.frombuffer(pcm, np.int16)
    cuts = []
    for i, (c, s, e) in enumerate(chars):
        if c in ".?!" and i + 1 < len(chars) and chars[i + 1][0].isspace():
            nxt = next((cs for cc, cs, ce in chars[i + 1:] if not cc.isspace()), None)
            if nxt is not None:
                cuts.append((i, _quietest(a, int(e * RATE), int(nxt * RATE)) / RATE))
    if gap <= 0 or not cuts:
        return pcm, chars
    out, shifted, prev_cut, shift, ci = b"", [], 0, 0.0, 0
    for i, (c, s, e) in enumerate(chars):
        shifted.append((c, s + shift, e + shift))
        if ci < len(cuts) and cuts[ci][0] == i:
            cut = int(cuts[ci][1] * RATE) * 2
            out += fade_edges(pcm[prev_cut:cut], head=prev_cut > 0) + room_tone(pcm, gap)
            prev_cut, shift, ci = cut, shift + int(RATE * gap) / RATE, ci + 1
    return out + fade_edges(pcm[prev_cut:], tail=False), shifted


def words_from_chars(display, chars, offset):
    """Map timings of the spoken text back onto the words of the display text.
    Words are compared by index, so PRONOUNCE substitutions must keep a 1:1 word count or be
    listed as multi-word; we align by walking both word lists."""
    spoken_words, cur, start = [], "", None
    for c, s, e in chars:
        if c.isspace():
            if cur:
                spoken_words.append((cur, start, last))
            cur, start = "", None
        else:
            if start is None:
                start = s
            cur += c
            last = e
    if cur:
        spoken_words.append((cur, start, last))
    disp = display.split()
    out, j = [], 0
    for w in disp:
        n = len(spoken(w).split())   # a year like 1806 becomes 3 spoken words
        grp = spoken_words[j:j + n]
        j += n
        out.append({"w": w, "s": round(grp[0][1] + offset, 3), "e": round(grp[-1][2] + offset, 3)})
    return out


TAG = re.compile(r"\[[^\]]+\]")     # ElevenLabs v3/v4 audio tags: [dry], [curious], [quietly] … spoken? no: directions


def tts_text(para):
    """The text sent to ElevenLabs: emphasis/vocab markup removed, audio tags KEPT (they steer the delivery)."""
    return re.sub(r"[ \t]+", " ", para.replace("*", "").replace("{", "").replace("}", "")).strip()


def parse_marks(para):
    """Strip emphasis markup and audio tags. *key idea* and {vocab term} may span several words.
    Returns (plain text, [None|'key'|'vocab'] per word). Tags never reach the word timings or the screen."""
    para = TAG.sub(" ", para)
    words, kinds, state = [], [], None
    for tok in para.split():
        kind = state
        if tok.startswith("*"): kind = state = "key"
        elif tok.startswith("{"): kind = state = "vocab"
        if re.search(r"[*}][^\w]*$", tok): state = None
        words.append(tok.replace("*", "").replace("{", "").replace("}", ""))
        kinds.append(kind)
    return " ".join(words), kinds


def forced_align(wav_path, spoken_text):
    """Exact word timings from ElevenLabs forced alignment on the finished audio. v3's own
    timestamps drift by up to ~0.7 s around its natural pauses; this does not. Cached by audio hash."""
    data = open(wav_path, "rb").read()
    key = hashlib.sha1(data + spoken_text.encode()).hexdigest()[:16]
    cached = os.path.join(CACHE, "align_" + key + ".json")
    if not os.path.exists(cached):
        boundary = "----jacksonvideo" + key
        body = (f"--{boundary}\r\nContent-Disposition: form-data; name=\"text\"\r\n\r\n{spoken_text}\r\n"
                f"--{boundary}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"n.wav\"\r\n"
                f"Content-Type: audio/wav\r\n\r\n").encode() + data + f"\r\n--{boundary}--\r\n".encode()
        req = urllib.request.Request("https://api.elevenlabs.io/v1/forced-alignment", data=body, method="POST",
                                     headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"],
                                              "Content-Type": f"multipart/form-data; boundary={boundary}"})
        try:
            r = json.loads(urllib.request.urlopen(req, timeout=600).read())
        except urllib.error.HTTPError as e:
            sys.exit(f"ElevenLabs alignment {e.code}: {e.read().decode()[:400]}")
        os.makedirs(CACHE, exist_ok=True)
        json.dump(r, open(cached, "w"))
    r = json.load(open(cached))
    return [(w["text"].strip(), w["start"], w["end"]) for w in r["words"] if w["text"].strip()]


def main():
    env()
    src, name = sys.argv[1], sys.argv[2]
    use_piper = "--piper" in sys.argv
    raw = [p.strip() for p in open(src).read().split("\n\n") if p.strip()]
    marked = [parse_marks(p) for p in raw]
    paras = [m[0] for m in marked]
    tts = [tts_text(p) for p in raw]          # same paragraphs, with the audio tags left in
    if ONE_TAKE and not use_piper:
        # the whole chapter in one request: the model paces paragraphs itself, so there are no splices at all
        para_lens = [len(m[1]) for m in marked]
        marked = [("\n\n".join(m[0] for m in marked), [k for m in marked for k in m[1]])]
        paras = [marked[0][0]]
        tts = ["\n\n".join(tts)]
    pcm = b"\0\0" * int(RATE * LEAD_IN)
    words = []
    for i, p in enumerate(paras):
        offset = len(pcm) / 2 / RATE
        if use_piper:
            audio, chars = piper(spoken(p))
        else:
            audio, chars = eleven(spoken(tts[i]), spoken(tts[i - 1]) if i else "",
                                  spoken(tts[i + 1]) if i + 1 < len(tts) else "")
            if TAG.search(tts[i]):
                # drop the tags' own characters from the TTS timestamps so words map 1:1 (forced alignment fixes timing anyway)
                txt = "".join(c for c, _, _ in chars)
                keep = [True] * len(chars)
                for m in TAG.finditer(txt):
                    for k in range(m.start(), m.end()):
                        keep[k] = False
                chars = [c for c, k in zip(chars, keep) if k]
            if MAX_PAUSE > 0:
                audio, chars = tighten(audio, chars, MAX_PAUSE)
            audio, chars = add_pauses(audio, chars, SENT_GAP)
        ws = words_from_chars(p, chars, offset)
        for w, k in zip(ws, marked[i][1]):
            if k: w["k"] = k
        words += ws
        words[-1]["para_end"] = True
        if ONE_TAKE and not use_piper:
            n = 0
            for L in para_lens:
                n += L
                words[n - 1]["para_end"] = True
        pcm += fade_edges(audio) + (room_tone(audio, PARA_GAP) if not use_piper else b"\0\0" * int(RATE * PARA_GAP))
        print(f"  paragraph {i + 1}/{len(paras)}: {len(audio) / 2 / RATE:.1f}s", flush=True)
    os.makedirs(OUT, exist_ok=True)
    wav = os.path.join(OUT, name + ".wav")
    with wave.open(wav, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(RATE); w.writeframes(pcm)
    if not use_piper:
        # the channel's voice level (-18 LUFS, as in Black Sox): v4 comes out ~6 dB quieter; see tools/level_voice.py
        subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "level_voice.py"), wav], check=True)
    if not use_piper and not os.environ.get("VOICE_NO_ALIGN"):
        # replace the TTS timestamps with forced-alignment timings, word for word
        aligned = forced_align(wav, " ".join(spoken(p) for p in paras))
        j = 0
        for w in words:
            n = len(spoken(w["w"]).split())
            grp = aligned[j:j + n]
            j += n
            w["s"], w["e"] = round(grp[0][1], 3), round(grp[-1][2], 3)
        assert j == len(aligned), f"alignment word count mismatch: {j} vs {len(aligned)}"
    json.dump({"voice": "piper-placeholder" if use_piper else os.environ.get("VOICE_ID"),
               "duration": round(len(pcm) / 2 / RATE, 3), "words": words},
              open(os.path.join(OUT, name + ".words.json"), "w"), indent=0)
    print(f"wrote {wav} ({len(pcm) / 2 / RATE:.1f}s, {len(words)} words)")


if __name__ == "__main__":
    main()
