"""Pronunciation check: cut named words out of a take (by its words.json) and transcribe each clip ALONE with ElevenLabs
Scribe, so the transcriber can't guess the name from context (HANDOFF_EP4 item 14). Also prints the whole-take transcript.
  python -X utf8 tools/pron_check.py <stem under public/audio> Word [Word ...]     (a word matches as a prefix, accents kept)
Clips go to public/audio/pron_test/clips/. The assistant can't listen: Ellis's ear is the final check."""
import io, json, os, re, sys, urllib.request, wave
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import voice
os.environ.setdefault("VOICE_ENV", os.path.join(HERE, "..", "..", "ep1", ".env")); voice.env()
AUD = os.path.join(HERE, "..", "public", "audio")
CLIPS = os.path.join(AUD, "pron_test", "clips"); os.makedirs(CLIPS, exist_ok=True)


def scribe_bytes(data):
    b = "----stt" + str(os.getpid())
    body = (f"--{b}\r\nContent-Disposition: form-data; name=\"model_id\"\r\n\r\nscribe_v1\r\n"
            f"--{b}\r\nContent-Disposition: form-data; name=\"language_code\"\r\n\r\nen\r\n"
            f"--{b}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"a.wav\"\r\nContent-Type: audio/wav\r\n\r\n"
            ).encode() + data + f"\r\n--{b}--\r\n".encode()
    req = urllib.request.Request("https://api.elevenlabs.io/v1/speech-to-text", data=body, method="POST",
          headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": f"multipart/form-data; boundary={b}"})
    try:
        return json.loads(urllib.request.urlopen(req, timeout=600).read())["text"].strip()
    except urllib.error.HTTPError as e:
        return f"<error {e.code}>"


if __name__ == "__main__":
    stem, targets = sys.argv[1], sys.argv[2:]
    full = "--full" in targets; targets = [t for t in targets if t != "--full"]
    wav = os.path.join(AUD, stem + ".wav")
    words = json.load(open(os.path.join(AUD, stem + ".words.json"), encoding="utf-8"))["words"]
    w = wave.open(wav); rate = w.getframerate(); pcm = w.readframes(w.getnframes()); w.close()
    if full:
        print("FULL:", scribe_bytes(open(wav, "rb").read()))
    for i, x in enumerate(words):
        t = next((t for t in targets if re.sub(r"^\W+", "", x["w"]).lower().startswith(t.lower())), None)
        if not t: continue
        j = i
        while " " in t and j + 1 < len(words) and len(t.split()) > j - i + 1: j += 1
        a, b = max(0, x["s"] - 0.06), words[j]["e"] + 0.08
        buf = io.BytesIO()
        o = wave.open(buf, "wb"); o.setnchannels(1); o.setsampwidth(2); o.setframerate(rate)
        o.writeframes(b"\0\0" * int(rate * 0.3) + pcm[int(a * rate) * 2:int(b * rate) * 2] + b"\0\0" * int(rate * 0.3)); o.close()
        name = f"{os.path.basename(stem)}_{i:03d}_{re.sub(r'[^A-Za-z]', '', voice.spoken(x['w']))[:16]}.wav"
        open(os.path.join(CLIPS, name), "wb").write(buf.getvalue())
        print(f"{x['w']:18} {a:6.2f}-{b:6.2f}  heard alone: {scribe_bytes(buf.getvalue())!r}   [{name}]")
