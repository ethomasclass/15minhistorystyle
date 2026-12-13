# Ep 4 narration log (Dec 4, 2026)

Narrator only, from `SCRIPT.md` (draft 2). The testimony (11 VOICE lines, 9 slots) is not recorded: see `VOICE_SLOTS.md`.
Pronunciation decisions: `PRONUNCIATION.md`.

**Status at the 22:00 UTC stop: all 13 chapters and the plug are recorded and checked. Nothing is half-done.**
Resume point:
1. Ellis's ear on the four EAR items below.
2. `qv4.py --refresh` (run 21:36-21:43 UTC, log `build/quote/refresh_dec4_narration.txt`) re-timed 3 of 11 cards on the real
   narration (wilson_democracy, tr_stick, tr_took), then stopped at `dottin` with `KeyError: "In 1963, the canal's historical"`.
   The `lead=` phrases and some quote texts in `tools/qv4.py` CARDS are still draft-1 wording (dottin, tr_police, peralte and
   probably others; tr_took's "In 1911, Roosevelt told" is now "Years later, Roosevelt told"). The card owner has to update
   CARDS to SCRIPT.md draft 2, then run `--refresh` again: it picks up the 8 cards left. qv4.py was not edited here.
3. The testimony voices (`VOICE_SLOTS.md`).

**Pipeline:** `sh tools/record_all.sh [chNN ...]`: eleven_v4_turbo, stability 0.75, style 0, VOICE_MAX_PAUSE 0.25, one request
per chapter, speech sped up with ffmpeg atempo 1.10 (VOICE_STRETCH), levelled to -18 LUFS, forced alignment to `words.json`,
0.6 s at each `[beat]`/`[pause]` (beats.py), tail trimmed (trim_tail.py).

**New in `ep4/tools/`:** `extract_chapters.py` (SCRIPT.md -> chNN txt, sub_mid.txt, VOICE_SLOTS.md; re-running it drops the
slot-time column), `check_takes.py` (Scribe transcript vs script -> `public/audio/takes_check.md`), `pron_check.py` (a word cut
out and transcribed alone). `voice.py` PRONOUNCE gained Péralte, Mobile, Ancon.

**Files:** takes `public/audio/chNN_*.wav` + `.words.json`, `sub_mid.wav`; replaced takes `public/audio/old/`; tests
`public/audio/pron_test/`; run log `public/audio/record_log.txt`.

## Chapters

| Ch | File | Duration | Words | Take | Notes |
|---|---|---|---|---|---|
| 1 | ch01_the_order | 0:23.1 | 74 | 1 | Clean. Wilson slot after the end |
| 2 | ch02_the_question | 0:43.5 | 131 | 1 | Clean |
| 3 | ch03_the_promise_rewritten | 0:59.0 | 182 | 1 | Clean |
| 4 | ch04_big_stick | 1:47.0 | 326 | 1 | Clean. EAR: third "Bunau-Varilla" at 100.4 s (heard alone as "Bruno Valeria") |
| 5 | ch05_the_ditch | 1:13.4 | 222 | 1 | Clean. EAR: "Ancon" is said an-KOHN (39.9 s, 61.5 s) |
| 6 | ch06_the_police | 1:19.2 | 230 | 1 | Clean |
| 7 | ch07_dollars | 0:57.1 | 170 | 1 | Clean |
| 8 | ch08_morals | 1:33.2 | 269 | 1 | Clean. EAR: "Mobile" (15.1 s) should be moh-BEEL |
| 9 | ch09_haiti | 0:37.0 | 108 | 1 | Clean |
| 10 | ch10_he_has_we_have | 0:49.0 | 147 | 1 | Clean |
| 11 | ch11_peralte | 0:41.9 | 133 | 2 | Take 1 was clean, retaken only so Péralte is said the same way as in ch 12. EAR: Péralte x4 |
| 12 | ch12_back_to_the_question | 1:27.5 | 251 | 2 | Take 1 spelled the name out both times ("Pay R-A-L-T", 1.3 s) from the respelling "Pay-RALT". Take 2 uses "Pay-ralt": both 0.5 s. EAR: 63.2 s, 73.6 s |
| 13 | ch13_end_screen | 0:06.7 | 25 | 1 | Clean |
| plug | sub_mid | 0:05.8 | 14 | 1 | Clean. After the ch 6 logo click |

**Narration total: 12:43.3** (763.3 s, 2,282 words, about 179 wpm with the beats, after the 1.10 speed-up). With the 201
testimony words (about 1:15 to 1:20) the voice is about 14:00. `count_words.py` says 2,291 because its pattern splits "Péralte",
"Guantánamo" and "U.S." in two; the text is the same.

**Take check (Scribe vs script, `public/audio/takes_check.md`):** no dropped, doubled or garbled words in the final takes. The
differences left are the transcriber's formatting: "U.S." as "US", "fifty-six hundred" as "5,600", "World War One" as "I",
"the Third" as "III", "a hundred and fifty" as "150", "colonies'" as "colony's", and the Péralte respelling.

**Checks:** all 14 `words.json` exist; the stretch is applied (raw speech span / take span is 1.16 to 1.21: 1.10 from the
stretch, the rest from the pause cap); every take is -18.0 to -18.2 LUFS.

**The assistant can't listen.** Tone, stress and the four EAR items are Ellis's to check.
