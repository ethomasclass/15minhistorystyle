"""Watch the tails (PRODUCTION_PLAYBOOK.md section 6): voice.py ends every take with 0.9 s of looped room tone, and the loop
clicks every 0.2 s. Cut it: the take ends 0.14 s after the last word, faded out over those 0.14 s.

  python tools/trim_tail.py ch03_the_ally [more stems ...]

"After the last word" is the later of the forced-alignment end of the last word and the end of its audible decay (the
last 10 ms window above -42 dBFS within 0.5 s of that end, never into the room tone), so a soft final consonant is not
faded. Run it last, after voice.py and beats.py (pause.py only inserts silence before words, so the tail is untouched).
Updates the WAV and the words.json duration, and records the trim in words.json ("tail_trim").
"""
import json, os, sys, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
AUD = os.path.join(HERE, "..", "public", "audio")
FADE = 0.14
ROOM = 0.9          # voice.py's PARA_GAP of room tone after the last paragraph
THRESH = 10 ** (-42 / 20) * 32768


def trim(stem):
    jp, wp = os.path.join(AUD, stem + ".words.json"), os.path.join(AUD, stem + ".wav")
    d = json.load(open(jp))
    if d.get("tail_trim"):
        print(f"{stem}: already trimmed"); return
    with wave.open(wp) as w:
        params, rate = w.getparams(), w.getframerate()
        a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)
    dur = len(a) / rate
    e = d["words"][-1]["e"]
    win = int(rate * 0.01)
    lo, hi = int(e * rate), int(min(e + 0.5, dur - ROOM) * rate)
    end = e
    for i in range(lo, max(lo, hi - win), win):
        if np.sqrt((a[i:i + win] ** 2).mean()) > THRESH:
            end = (i + win) / rate
    start = max(e, end)
    cut = int((start + FADE) * rate)
    f0 = int(start * rate)
    out = a[:cut].copy()
    out[f0:cut] *= np.linspace(1, 0, cut - f0)
    with wave.open(wp, "wb") as w:
        w.setparams(params)
        w.writeframes(out.astype(np.int16).tobytes())
    d["duration"] = round(cut / rate, 3)
    d["tail_trim"] = {"last_word_end": e, "fade_start": round(start, 3), "fade": FADE, "was": round(dur, 3)}
    json.dump(d, open(jp, "w"))
    print(f"{stem}: last word ends {e:.2f}s, decay to {end:.2f}s; fade {start:.2f}-{start + FADE:.2f}s; {dur:.2f}s -> {cut / rate:.2f}s")


if __name__ == "__main__":
    for s in sys.argv[1:]:
        trim(s)
