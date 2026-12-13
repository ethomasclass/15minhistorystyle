"""Transcribe each chapter take with ElevenLabs Scribe and diff it against the script's spoken text, to catch skipped,
repeated or misread words (the assistant can't listen; Ellis's ear is still the check for tone and pronunciation).
  python -X utf8 tools/check_takes.py [chNN ...]   -> public/audio/takes_check.md"""
import difflib, glob, json, os, re, sys, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import voice
os.environ.setdefault("VOICE_ENV", os.path.join(HERE, "..", "..", "ep1", ".env")); voice.env()
AUD = os.path.join(HERE, "..", "public", "audio")

def norm(s):
    s = re.sub(r"\[[^\]]+\]", " ", s).replace("’", "'")
    return re.findall(r"[a-z0-9']+", re.sub(r"[-–—]", " ", s.lower()))

def heard_words(t):
    """Scribe writes numbers as digits: say them the way the script's spoken text does."""
    t = voice.spoken(t)
    t = re.sub(r"(\d+)(?:st|nd|rd|th)", lambda m: voice.ordinal(int(m.group(1))), t)
    t = re.sub(r"\d{1,3}(?:,\d{3})*", lambda m: voice.cardinal(int(m.group(0).replace(",", ""))), t)
    return norm(t)

def scribe(path):
    cache = os.path.join(AUD, "cache", "stt_" + os.path.basename(path) + f"_{int(os.path.getmtime(path))}.json")
    if not os.path.exists(cache):
        data, b = open(path, "rb").read(), "----stt" + str(os.getpid())
        body = (f"--{b}\r\nContent-Disposition: form-data; name=\"model_id\"\r\n\r\nscribe_v1\r\n"
                f"--{b}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"a.wav\"\r\nContent-Type: audio/wav\r\n\r\n"
                ).encode() + data + f"\r\n--{b}--\r\n".encode()
        req = urllib.request.Request("https://api.elevenlabs.io/v1/speech-to-text", data=body, method="POST",
              headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": f"multipart/form-data; boundary={b}"})
        json.dump(json.loads(urllib.request.urlopen(req, timeout=600).read()), open(cache, "w", encoding="utf-8"))
    return json.load(open(cache, encoding="utf-8"))["text"]

out = ["# Ep 4 narration: take check (Scribe transcript vs script)\n"]
for txt in sorted(glob.glob(os.path.join(HERE, "..", "script", os.environ.get("CHECK_GLOB", "ch[0-9][0-9]_*.txt")))):
    stem = os.path.basename(txt)[:-4]
    if len(sys.argv) > 1 and stem[:4] not in sys.argv[1:]: continue
    wav = os.path.join(AUD, stem + ".wav")
    if not os.path.exists(wav): out.append(f"## {stem}\nno take\n"); continue
    want, got = norm(voice.spoken(open(txt, encoding="utf-8").read())), heard_words(scribe(wav))
    sm = difflib.SequenceMatcher(None, want, got, autojunk=False)
    diffs = [f"- script: `{' '.join(want[i1:i2]) or '(nothing)'}`  heard: `{' '.join(got[j1:j2]) or '(nothing)'}`"
             for op, i1, i2, j1, j2 in sm.get_opcodes() if op != "equal"]
    out.append(f"## {stem}\nmatch {sm.ratio():.3f}, {len(diffs)} differences\n" + "\n".join(diffs) + "\n")
    print(stem, f"{sm.ratio():.3f}", len(diffs))
open(os.path.join(AUD, os.environ.get("CHECK_OUT", "takes_check.md")), "w", encoding="utf-8").write("\n".join(out))
