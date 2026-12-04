# Ep 3 narration log (Dec 1, 2026)

Narrator only. The testimony (VOICE lines) is not recorded: Ellis provides those voices. The slots are listed in
`VOICE_SLOTS.md`.

**Pipeline (same as Ep 2):** `tools/record_all.sh` runs ElevenLabs `eleven_v4_turbo` with stability 0.75, style 0 and
VOICE_MAX_PAUSE 0.25, one take per chapter (the whole chapter in one request). Then:
- `level_voice.py` brings each take to -18 LUFS, peak -1 dBTP. The finals measure -18.0 to -18.2 LUFS; Ep 2's ch06 measures
  -18.1.
- forced alignment writes `words.json`;
- `beats.py` adds 0.6 s at each `[beat]`/`[pause]`;
- `trim_tail.py` (new) cuts the room-tone tail and fades over 0.14 s after the last word.

**Files:**
- the takes are `ep3/public/audio/chNN_*.wav` + `.words.json`, plus `sub_mid.wav`;
- the replaced takes are in `public/audio/old/`;
- the pronunciation tests are in `public/audio/pron_test/`;
- the run log is `public/audio/record_log.txt`;
- the transcript check is `public/audio/takes_check.md`.

**Tools in `ep3/tools/`:** voice.py, beats.py, pause.py, level_voice.py, check_takes.py and record_all.sh are copied from
Ep 2. extract_chapters.py and trim_tail.py are new or changed.
- extract_chapters.py skips whole `**CUT:**` blocks, including their wrapped second lines. It turns VOICE lines into
  `[pause]` slots and writes sub_mid.txt and VOICE_SLOTS.md. If you re-run it, the "Slot in the take" column of
  VOICE_SLOTS.md has to be added again.
- voice.py gets the Ep 3 PRONOUNCE entries and a `VOICE_TAKE=n` retake seed.
- record_all.sh also does sub_mid and trim_tail.

## Chapters

| Ch | File | Duration | Words | Take | Notes |
|---|---|---|---|---|---|
| 1 | ch01_the_bell | 0:36.4 | 109 | 1 | Clean. Beat before "The bell is" |
| 2 | ch02_the_question | 0:39.8 | 115 | 1 | Clean |
| 3 | ch03_the_ally | 1:41.9 | 290 | 2 | Take 1 said Kawit as "COW-it" the second time (respelling "Kah-weet"). Retaken with "Ka-weet": both now transcribe as "Kuwait", i.e. ka-WEET |
| 4 | ch04_stepping_stones | 0:58.8 | 164 | 1 | Clean |
| 5 | ch05_keep_them | 0:40.7 | 110 | 1 | Clean |
| 6 | ch06_the_anti_imperialists | 1:35.1 | 248 | 1 | Clean |
| 7 | ch07_the_first_shot | 0:31.8 | 89 | 1 | Clean |
| 8 | ch08_the_war_nobody_named | 1:22.5 | 216 | 1 | Clean. 3 testimony slots inside the take, 1 after its end |
| 9 | ch09_the_siege | 1:28.7 | 235 | 1 | Clean. Cixi heard in context as "Cixi" |
| 10 | ch10_back_to_balangiga | 1:11.2 | 193 | 1 | Clean |
| 11 | ch11_the_howling_wilderness | 1:15.3 | 202 | 1 | Clean. 2 testimony slots |
| 12 | ch12_he_has_we_have | 0:38.0 | 105 | 3 | Takes 1-2: "with a British army" was transcribed "with the British army". Take 3: the narrow clip transcribes "with a British", so it was the transcriber's guess from context. Kept take 3 |
| 13 | ch13_over | 0:15.2 | 35 | 1 | Clean |
| 14 | ch14_the_bells | 0:48.2 | 128 | 1 | Clean. Narrator reads the "By a Filipino" quotes, with pauses between them |
| 15 | ch15_back_to_the_question | 1:28.6 | 249 | 2 | Take 1 swallowed "who'd" ("who fought"). In take 2 the full-chapter transcript has "who'd", but a 1-second clip still reads "who fought": the 'd before "fought" is light. Check by ear. 1 testimony slot |
| 16 | ch16_end_screen | 0:08.6 | 26 | 1 | Clean |
| plug | sub_mid | 0:05.4 | 14 | 1 | Clean. Laid in after the ch 6 logo click |

**Narration total: 15:26.0** (926.0 s, 2,528 words, about 164 wpm including the beats). That covers 16 chapters plus
the plug.

**Take check (Scribe transcript vs script, `takes_check.md`):** no doubled words, no skipped words and no misreads. The
remaining differences are transcription formatting only:
- "a hundred" written as "one hundred";
- "Eleventh" as "11th", "George the Third" as "III";
- "Hawaiʻi" as "Hawaii", "cross-bones" as "crossbones";
- possessive apostrophes;
- "U.S." as "us".

**No clipped endings.** Every chapter's last word decays to between -27 and -57 dBFS before the fade starts, and the
fade is under -45 dBFS in its first 30 ms. No room-tone clicks remain.

## Estimated finished length

| Part | Seconds |
|---|---|
| Narration (all takes, with beats and testimony gaps of 0.6 s) | 926 |
| Testimony: 7 slots, 131 words at 150 wpm | 52 |
| Testimony handling: page settles and lead/tail room around each slot (~1.5 s x 7), gaps inside the Hughes exchange | 12 |
| Holds, logo clicks, silent CUT beats, end screen, at Ep 2's ratio (Ep 2: 830 s of narration became 931 s finished, +12%) | 113 |
| Ep 3-only holds: the content note (4 s), the cold-open bell before the first line (~3 s), the silent Samar push in ch 12 (~4 s) | 11 |
| **Estimate** | **about 1,114 s = 18:30 (range 18:00-18:45)** |

SCRIPT.md estimated 16:15 because it counted narration at 178 wpm. The voice actually runs at 164 wpm with the beats, so
the narration alone is 15:26. To reach "15 min or so", the cut menu's "next cuts" would save about 1:30. The Riley arc is
about 0:40 with its voiced lines, Kipling about 0:20, plus the small-cost list. Even after those it lands nearer 17:00
than 15:00.

## Pronunciation

**Method:**
1. Recorded a test take of every name and place the narrator says (`pron_test/_pron_test.wav`).
2. Cut each name out by its forced-alignment timing and transcribed the clip on its own with Scribe. Without sentence
   context, a misread comes back as a different word.
3. Tested respellings the same way, and re-checked the fixed names inside the finished chapter takes.

Names in the brief that the narrator doesn't say: Cavite, McDonald, Faneuil and Tagalog. They're in picture notes or
VOICE lines only.

**Fixes (in `tools/voice.py` PRONOUNCE):**

| Word | Default read | Spoken as | Result |
|---|---|---|---|
| Kawit | "COW-it" (clip heard "Cowit") | `Ka-weet` | ka-WEET. Clips heard "Kuwait", the nearest English word. "Kah-weet" was inconsistent (one "Cowit" in ch 3 take 1), and "Kah-wit" gave KAH-wood |
| Cixi | "Soo-shee" (clip heard "Sushi") | `Tsz-shee` | ts-SHEE. Clips heard "It's she" and "Zixi"; in context, "Cixi". "Tsuh-shee" came out "sissy", with no sh |

**Checked and left alone** (isolated clips transcribe as the name, or as a homophone of the right sound):
- Philippine names and places: Aguinaldo, Balangiga, Katipunan, Luzon, Manila, Samar, Batangas, Panay, Borrinaga;
- Americans: Connell, Grayson, Otis (Elwell), Conley, Hughes, Riley, Waller, Gompers, Tillman, Carnegie, Kipling,
  McKinley, Taft;
- Addams (heard "atoms", i.e. AD-umz) and Hay (heard "hey");
- Wu Tingfang: "Wu" alone is a 0.12 s syllable, and the pair is heard as "Wu Tingfang";
- Moros, taels (heard "tales", which is correct), pesos, Hawaiʻi, Guam, Beijing, Allentown, Wyoming.

**For Ellis's ear:**
- Kawit (ka-WEET; a Tagalog speaker may prefer it);
- Cixi;
- Carnegie (the voice says CAR-nuh-gee, the common American reading; Carnegie himself said car-NAY-gee);
- "who'd fought" in ch 15.

## Lines that read less well aloud (script unchanged; suggestions for Ellis)

| Ch | Line | Issue | Suggested rewording |
|---|---|---|---|
| 3 | "The Spanish and American commanders secretly agreed on a fake one." | "one" points back across a paragraph break to "a fight", which is easy to lose by ear | "...secretly agreed to stage a fake battle." |
| 15 (and 1) | "...the people who'd fought beside it" | The 'd disappears before "fought" (heard "who fought" in ch 15 take 1) | "...the people who had fought beside it" |
| 6 | Tillman: "ten millions more of different or of differing races" | A tongue-twister, though the voice reads it cleanly | Keep it: it's verbatim |
| 9 | The 450-million-tael paragraph | Not a reading problem: SCRIPT.md's "Not in this draft" table still lists the indemnity as left out | Update the table |
