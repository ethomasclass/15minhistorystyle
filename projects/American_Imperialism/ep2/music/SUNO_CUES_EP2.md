# Suno cues: American Imperialism, Episode 2 "Outside the Gate"

Written Nov 27, 2026, from `../script/SCRIPT.md` (draft 4) and the recorded narration in `../public/audio/ch*.wav`
(levelled to -18 LUFS). Times like **n 49.8** are seconds in that chapter's `*.words.json`. Edit holds (humor cuts, the
Declaration line, transitions) add a few seconds per chapter, and the targets below include them. Nothing here is generated
yet. Ellis picks every cue.

---

## 1. The plan in one page

### What carries over from Ep 1, and what doesn't

- **No single tune running through the whole score.** Ep 1 started with one motif in three voices (Claim, Deed, Answer: score
  v3, `../../research/SCORING_RESEARCH.md` §b) and Ellis dropped it in v5 because it "got to be too much"
  (`../../SUNO_PROMPTS.md`). The final Ep 1 score was one cue per chunk, each built around what the viewer should feel. Ep 2
  works the same way.
- **Two fixed series slots stay the same every episode.** Both worked in Ep 1:
  1. **"He has / We have" (ch 9)** reuses Ep 1's **Charge** file. Ep 1 wrote it as "the same file every episode."
  2. **Back to the Question (ch 11 into the end screen)** is a **Cover of Ep 1's Reckoning**: the same piano ostinato, so
     every episode's verdict and Ledger sound like home.
- **Ep 2's own voice: "the Gate".** In the research, the Answer (who answered back) gets a new voice each episode. For Ep 2
  it's a plain four-note phrase on **tres guitar** in E minor with a slow guajira lilt, and it's heard **only at the gate and
  in García's and Martí's words**: ch 1-2, ch 8 and ch 10. That's three of the nine files. The other two are Covers of the
  first, which is v3's "Cover of one seed" idea used narrowly. Everything else stands alone.
- **Neighbours always differ** in key and tempo (Ep 1 rule R10.3). The map is in the table at the end. The energy across
  the episode: near-silent open → grave countryside → the busiest cue (Newspaper Row) → pressure → the biggest arc (the
  *Maine*) → the most driving (the war) → heavy (the gate again) → the quietest (the letters) → reflective, then dark into
  the end screen.
- **Period colour is seasoning.** Ellis on Ep 1 (R10.3): the cues "don't have to be period specific." Each Style asks for
  a clean modern documentary recording with a few period instruments in it: tres, laúd and nylon guitar for Cuba; tuba,
  cornet, field drum and early-ragtime piano for the 1890s American papers and the jingo crowd.

### Mix rules carried from Ep 1 (LESSONS_EP1 §7, R10, R17)

- **One track per chunk, click to click, with no silence** (Ellis, R10.5). There are 9 chunks, so 9 files: ch 1+2 share
  one, ch 9+10 share one (the Charge counts as a signature, see T8), and ch 11 carries into the end screen. *Note:* the
  script's "8 cues" is one short. Reusing T1's file for ch 8 instead of making the T7 Cover would bring it back to 8.
- **Mixing:** every bed is level-matched to **-32 LUFS**, which is 14 LU under the -18 LUFS voice, using its measured
  loudness (add each new cue to `cue_lufs.json`). Each bed is **ducked about 6 dB** under the narration by the sidechain
  compressor, which recovers in the pauses (pad the key with `apad`). There are no tail lifts, and SFX (the *Maine* blast,
  cicadas, the bugle) skip both.
- **Silence in the script vs Ellis's rule.** The script marks "Silence, 2 s" on the ch 8 Declaration cuts and the ch 7
  fever ward. In Ep 1, Ellis had every drop-out removed. These cues are written with **regular phrases and clean phrase
  ends**, so either way works: keep the music running (the Ep 1 default), or mute it for the hold and bring it back on a new
  phrase. **Ellis decides.** The same goes for the Declaration line in ch 2 and ch 11.
- **Joins:** after any mix change, scan every join with `astats` (RMS every 0.1 s) and `silencedetect`. A `-inf` run is a
  dropout. A cue carried into the end screen must keep its level: re-run `brand_beats.py endaudio`. A chapter whose cue
  carries across (ch 9 → 10, ch 11 → end screen) skips the audio dip, so only the picture dips.
- **Audition under the real voice** at -14 LU before choosing. Reject any take that hides consonants or whose melody shouts
  in the first 20 s.

### How to make them in Suno

- **Custom** mode, newest model (v5 or later). Paste **Style** into the Style box (1,000-character limit on v4.5 and later;
  every Style below is under 900, with the core sound in the first ~150 characters, because the first descriptors weigh
  most). Paste **Lyrics/structure** into the Lyrics box: only `[Instrumental]` and bracketed section tags, no sung words.
- **Instrumental:** use whichever setting kept Ep 1's cues free of voices. If turning Instrumental on hides the Lyrics box,
  turn it off and rely on the `[Instrumental]` tag plus the Exclude list.
- **Exclude styles** (Advanced Options): paste each cue's Exclude line as given. Every one starts with the core
  `vocals, choir, humming, wordless vocals` and then adds only 4 to 8 likely drifts, because over-excluding confuses the model.
- **Three ways to make a cue:**
  - **Create:** a new song from the Style and Lyrics.
  - **Extend** (the "B" and "C" parts): open the chosen take, Extend from the timestamp given (at the end of a phrase),
    paste that part's Style and Lyrics, then **Get Whole Song** so the chunk stays **one file**.
  - **Cover** (T7, T8b, T9a, optional T8a): open the source track in Suno (for Ep 1 sources, upload Ellis's own Ep 1 file
    from `ep1/public/audio/New Cues/`) → **Cover** → paste the new Style and Lyrics. A Cover keeps the melody and roughly
    the source's length and form, so Extend afterwards if it's short. If an audio-influence slider shows, start around 60
    to 70%, so the tune survives but the arrangement changes.
- **Make 2 to 4 takes** and keep the one whose first 30 s already feel right. If the tune arrives loud in the first 20 s,
  make a new take rather than trimming. Download **MP3** named with the cue's file name. The editor does the trims, fades and
  stops.
- **Order:** T1 first, because T7 and T8b are Covers of it. Then the long chunks (T5, T6, T2), then the rest.
- **Standing bans** (channel and Ep 1): felt piano, pizzicato strings, ticking clocks, solo cello over a pad, clarinet and
  bassoon, ukulele, steel or slack-key guitar, hula drums, music box. No artist, film or song names (Suno refuses them).
- **Ep 2 tone bans.** Never type "Cuban", "Latin", "Caribbean", "Havana" or "tropical" in a Style. Name instruments and
  forms instead (tres, laúd, guajira, bongó played softly). Nothing that reads as a party or a tourist bar: no salsa, mambo,
  cha-cha, conga, horn-section montuno, trumpet solo, steel drums or shaken maracas. No flamenco or castanets for Spain.
  Nothing triumphant, heroic or patriotic over the war. Nothing comic under the camps, the dead of the *Maine*, the fever
  ward or the Buffalo Soldiers beat.
- **Güiro, clave and bongó** are colours for gaps and quiet passages only. Their high scrape and click sit right on the
  voice's consonants, so every Style keeps them soft, sparse or out.

---


## Exact times (measured from the recorded narration, Nov 27)

Each cue runs from a set lead-in before its first spoken word to a set tail after its last, plus any held picture the script puts inside it. Measured by `tools/cue_times.py` from `public/audio/chNN_*.words.json`; numbers also in `cue_times.json`. **Ask Suno for a little more than the file length** and trim; Extend parts start exactly where the part before ends.

| Cue | File | Exact length | Position in file |
|---|---|---|---|
| E2_T1a_gate_open | E2_T1_gate | **0:32.3** (32.3 s) | 0:00.0–0:32.3 |
| E2_T1b_question | E2_T1_gate | **0:44.7** (44.7 s) | 0:32.3–1:17.0 |
| E2_T2a_cubas_war | E2_T2_cubas_war | **0:50.0** (50.0 s) | 0:00.0–0:50.0 |
| E2_T2b_camps | E2_T2_cubas_war | **1:00.3** (60.3 s) | 0:50.0–1:50.3 |
| E2_T3a_newspaper_row | E2_T3_newspaper_row | **1:07.6** (67.6 s) | 0:00.0–1:07.6 |
| E2_T3b_camps_were_real | E2_T3_newspaper_row | **0:09.6** (9.6 s) | 1:07.6–1:17.2 |
| E2_T4_pushed | E2_T4_pushed | **1:27.2** (87.2 s) | 0:00.0–1:27.2 |
| E2_T5a_maine_aftermath | E2_T5_maine | **0:30.8** (30.8 s) | 0:00.0–0:30.8 |
| E2_T5b_jingo | E2_T5_maine | **0:21.5** (21.5 s) | 0:30.8–0:52.3 |
| E2_T5c_proctor_promise | E2_T5_maine | **1:22.7** (82.7 s) | 0:52.3–2:15.0 |
| E2_T6a_splendid | E2_T6_splendid | **1:27.4** (87.4 s) | 0:00.0–1:27.4 |
| E2_T6b_the_cost | E2_T6_splendid | **0:21.6** (21.6 s) | 1:27.4–1:49.0 |
| E2_T7_gate_again | E2_T7_gate_again | **1:19.6** (79.6 s) | 0:00.0–1:19.6 |
| E2_T8a_he_has | ai_charge (reuse) | **0:29.3** (29.3 s) | 0:00.0–0:29.3 |
| E2_T8b_two_letters | E2_T8_two_letters | **0:50.0** (50.0 s) | 0:00.0–0:50.0 |
| E2_T9a_back_to_question | E2_T9_back_to_question | **0:47.7** (47.7 s) | 0:00.0–0:47.7 |
| E2_T9b_philippines_end | E2_T9_back_to_question | **0:39.4** (39.4 s) | 0:47.7–1:27.1 |

| File | Exact total |
|---|---|
| E2_T1_gate | **1:17.0** (77.0 s) |
| E2_T2_cubas_war | **1:50.3** (110.3 s) |
| E2_T3_newspaper_row | **1:17.2** (77.2 s) |
| E2_T4_pushed | **1:27.2** (87.2 s) |
| E2_T5_maine | **2:15.0** (135.0 s) |
| E2_T6_splendid | **1:49.0** (109.0 s) |
| E2_T7_gate_again | **1:19.6** (79.6 s) |
| ai_charge (reuse) | **0:29.3** (29.3 s) |
| E2_T8_two_letters | **0:50.0** (50.0 s) |
| E2_T9_back_to_question | **1:27.1** (87.1 s) |

## 2. The cues

### T1 · ch 1 + ch 2 · The Gate (cold open) and The Question · file `E2_T1_gate.mp3` · **seed for T7 and T8b**

**Whole file:** from the first frame of the 20 s gate move to the gate swinging across the lens at the end of ch 2.
Narration 31.9 s (ch 1) + 41.3 s (ch 2), plus the dip and click between them and about 4 s of holds and transition, comes to
about 1:25. **Request 1:45 or more.**

#### E2_T1a_gate_open · ch 1 (Create)
- **EXACT LENGTH: 0:32.3 (32.3 s).** Narration 0.48–30.76 s of ch 1 (30.3 s) + 2.0 s before the first word + 0.0 s tail + 0.0 s held picture. In the file `E2_T1_gate` it runs 0:00.0–0:32.3. (starts 2 s before the first word (the flag), runs into ch 2)
- **Starts:** under the first frame (the flag over the rooftops), about 2 s before "The general who spent thirty years
  fighting for this city…" (n 0.5). **Ends:** "…orders to keep García's men outside." (n 30.8), then the dip on the gate.
  **About 36 s.**
- **Job:** hushed and dignified. We're on García's side before we know why. The 20 s pull-back is one continuous move, so
  the cue has no change in it until the camera settles on García's face. The cicadas and a distant bugle are sound effects,
  so the music leaves the high register and the brass alone.

**Style**
```
slow documentary underscore, solo tres guitar (three doubled steel strings, dry and bright) playing one plain four-note phrase, repeated and varied with long space between, soft nylon-string guitar holding chords, low sustained strings and bowed double bass drone, 66 BPM, slow 6/8 with a gentle guajira lilt (6/8 against 3/4), E minor, hushed, dignified, proud, patient, heat and still air, very sparse, no percussion, no brass, nothing in the high register, melody stays low-mid and rests between phrases so narration sits on top, no swell in the first minute, clean modern recording, instrumental
```
**Lyrics/structure**
```
[Instrumental]
[Intro: low strings and bowed bass drone alone, 4 bars, still]
[Verse: tres enters with the four-note phrase, slow, much space]
[Verse: nylon guitar chords under the tres, still quiet]
[Break: drone only, the phrase rests]
```
**Exclude:** `vocals, choir, humming, wordless vocals, trumpet, salsa, flamenco, drum kit, congas, epic`
**Alternative:** the same phrase on solo nylon guitar over a bowed-vibraphone drone, colder and more cinematic, with no tres.

#### E2_T1b_question · ch 2 (Extend T1a from about 0:36, at a phrase end)
- **EXACT LENGTH: 0:44.7 (44.7 s).** Narration 0.50–40.22 s of ch 2 (39.7 s) + 0.0 s before the first word + 3.0 s tail + 2.0 s held picture. In the file `E2_T1_gate` it runs 0:32.3–1:17.0. (+2 s dip and logo click between ch 1 and 2; 3 s tail for the gate wipe and title)
- **Starts:** "The war that ended at Santiago is called the Spanish-American War…" (n 0.5). **Ends:** "First, the war Cubans
  were already fighting." (n 40.2), then the gate swings across the lens. **About 45 s.**
- **Job:** curiosity and the weight of a big question. It's thoughtful and open, not dark. It keeps running under the
  Declaration parchment ("the consent of the governed", n 16.1-24.9), so a phrase should start there if possible. It ends on
  an open chord for the gate wipe.

**Style**
```
the same slow documentary piece continuing, tres guitar four-note phrase now answered by warm low strings, a soft muted bass note on each bar as a gentle pulse, nylon guitar chords, fingertip bongó very soft and far back only on phrase ends, 66 BPM, 6/8 guajira lilt, E minor moving to G major and back, thoughtful, questioning, earnest, contemplative, regular 4-bar phrases with a clear phrase end about every 15 seconds, slowly a little fuller but always quiet under narration, ends on an open unresolved chord that rings, clean modern recording, instrumental
```
**Lyrics/structure**
```
[Instrumental]
[Verse: tres phrase answered by low strings]
[Verse: soft bass pulse, a little fuller, steady]
[Break: strings hold one chord, tres rests]
[Verse: the phrase once more, questioning]
[Outro: open unresolved chord, ringing]
[End]
```
**Exclude:** `vocals, choir, humming, wordless vocals, trumpet, salsa, drum kit, triumphant, epic`
**Alternative:** let ch 2 switch to a clear piano ostinato with the tres answering it, which comes nearer Ep 1's "Question"
colour.

---

### T2 · ch 3 · Cuba's War · file `E2_T2_cubas_war.mp3`

**Whole file:** narration 108.2 s, plus the dip after the death toll and the wire ride into the water, about 1:53.
**Request 2:15 or more.**

#### E2_T2a_cubas_war · ch 3, first half (Create)
- **EXACT LENGTH: 0:50.0 (50.0 s).** Narration 0.48–49.48 s of ch 3 (49.0 s) + 1.0 s before the first word + 0.0 s tail + 0.0 s held picture. In the file `E2_T2_cubas_war` it runs 0:00.0–0:50.0.
- **Starts:** the map, "Cuba is an island about ninety miles south of Florida…" (n 0.5). **Ends:** "You'll hear what that
  letter said before this episode is over." (n 49.5). **About 50 s.**
- **Job:** storytelling. It's earnest and weathered: the two wars, García's scar, Martí. The candle-lit tent (n 26.6-49.5)
  thins to one guitar. Nothing graphic, so the music gives the García wound no drama.

**Style**
```
historical documentary underscore at a storytelling pace, fingerpicked nylon-string guitar arpeggios, a small bright laúd lute playing a slow rural folk melody only in the gaps, warm low strings sustained, soft bowed double bass, a very soft bongó heartbeat played with the fingers on beat one only, 80 BPM, 3/4 with a 6/8 lilt like a rural guajira, D minor, earnest, determined, weathered, humble, countryside at dusk, spacious and quiet under narration, the middle section thins to solo guitar for a candlelit moment, steady regular phrases, clean modern recording, instrumental
```
**Lyrics/structure**
```
[Instrumental]
[Intro: nylon guitar arpeggio alone]
[Verse: low strings enter, steady, the lute melody in the gaps]
[Verse: soft hand drum on beat one, still quiet]
[Break: solo guitar only, candlelight, very soft]
[Verse: strings return on a darker chord]
```
**Exclude:** `vocals, choir, humming, wordless vocals, flamenco, salsa, trumpet, drum kit, epic, castanets`
**Alternative:** play this half on low strings and piano only, with no folk instruments, so the folk colour is kept for the
gate cues.

#### E2_T2b_camps · ch 3, second half (Extend T2a from about 0:49)
- **EXACT LENGTH: 1:00.3 (60.3 s).** Narration 49.78–107.04 s of ch 3 (57.3 s) + 0.0 s before the first word + 3.0 s tail + 0.0 s held picture. In the file `E2_T2_cubas_war` it runs 0:50.0–1:50.3. (3 s tail for the wire ride)
- **Starts:** "Cuba's fighters had one big advantage over the Spanish army…" (n 49.8). **Ends:** "They called him the
  Butcher." (n 107.0), then the wire ride under the water. **About 63 s.**
- **Job:** {reconcentration}, the burned farms and the huts, then "at least a hundred and fifty thousand Cubans died"
  (n 95.0). Weight and grief, with no drama and no climax. The script dips to black after the death toll. "Butcher" gets a
  single low accent, not a hit, and the tail sinks into the dark water of the wire ride.

**Style**
```
the same piece turning grave, guitar thins to single notes then falls silent, slow low strings in long bowed chords, one sustained high violin note held quietly above, a very soft low drum pulse far apart like distant footsteps, 80 BPM played in half time so it feels slow, D minor, sorrowful, heavy, restrained, dignified, still, no swell, no climax, no hits, spacious, near stillness under the death toll, then one low string accent and a deep soft tone sinking away as if under water, clean modern recording, instrumental
```
**Lyrics/structure**
```
[Instrumental]
[Verse: guitar thins to single notes, low strings take over]
[Verse: slow distant footsteps pulse, very quiet]
[Verse: strings only, long chords, one high violin note held]
[Break: near stillness]
[Outro: one low string accent, then a deep tone fading into water]
[End]
```
**Exclude:** `vocals, choir, humming, wordless vocals, epic, trailer, braam, war drums, solo cello, piano`
**Alternative:** a low string drone with a slow-bowed double bass and no pulse at all, if the footsteps read as
"marching."

---

### T3 · ch 4 · The Newspaper War · file `E2_T3_newspaper_row.mp3`

**Whole file:** narration 76.1 s, plus the paper wipes and the click, about 1:23. **Request 1:45 or more.**

#### E2_T3a_newspaper_row · ch 4 (Create)
- **EXACT LENGTH: 1:07.6 (67.6 s).** Narration 0.52–67.10 s of ch 4 (66.6 s) + 1.0 s before the first word + 0.0 s tail + 0.0 s held picture. In the file `E2_T3_newspaper_row` it runs 0:00.0–1:07.6.
- **Starts:** Newspaper Row at dawn, "So that was the war in Cuba." (n 0.5). **Ends:** "…nobody has found the telegram."
  (n 67.1). **About 70 s.**
- **Job:** the busiest cue in the episode: penny papers, newsboys, Pulitzer against Hearst, {yellow journalism}, the
  Remington telegram. It's brisk and competitive and **played straight**. The music isn't in on the joke (the Yellow Kid,
  "I'll furnish the war"), and it doesn't sound optimistic (Ellis's Ep 1 note on the pitches). Its regular 8-bar phrases
  give the paper wipes and the NO COPY FOUND stamp clean phrase starts to cut on.

**Style**
```
1890s American street band and early ragtime idiom as a modern documentary underscore, brisk 2/4 two-step pulse on tuba and soft bass drum, brushed snare, upright piano with light early-ragtime syncopation kept in the low-mid register, a muted cornet answering in short phrases only between lines, 100 BPM, 2/4, G minor, busy, hustling, competitive, sly but played straight, not comic, not cheerful, dawn city bustle, regular 8-bar phrases with clean cadences for cuts, dry and mid-low so narration stays clear, no solos, clean modern recording, instrumental
```
**Lyrics/structure**
```
[Instrumental]
[Intro: tuba and brushed snare, two bars]
[Verse: upright piano ragtime figure, low and light]
[Verse: muted cornet answers between phrases]
[Verse: the band a little fuller, still restrained]
[Break: tuba and snare only]
[Verse: piano and cornet again, a minor turn]
```
**Exclude:** `vocals, choir, humming, wordless vocals, cartoon, comedy, kazoo, banjo, honky-tonk, swing, big band`
**Alternative:** a modern "newsroom" pulse (low string ostinato, typewriter-free, soft timpani) with only the muted cornet
kept for period colour.

#### E2_T3b_camps_were_real · ch 4 last beat (Extend T3a from about 1:05, at a cadence)
- **EXACT LENGTH: 0:09.6 (9.6 s).** Narration 67.38–75.00 s of ch 4 (7.6 s) + 0.0 s before the first word + 2.0 s tail + 0.0 s held picture. In the file `E2_T3_newspaper_row` it runs 1:07.6–1:17.2. (2 s tail to the click)
- **Starts:** "So the yellow papers stretched the truth about Cuba." (n 67.4), as the picture cuts to the road outside the
  guarded town. **Ends:** "Weyler's camps were real." (n 75.0), then the click. **About 13 s.**
- **Job:** the band stops and the grave colour of T2b comes back, small. This is reading B ("the camps were real") said
  plainly.

**Style**
```
the street band stops, a single low held piano chord, quiet low strings in long sustained notes underneath, no pulse, 100 BPM in free time, G minor, sober, sudden quiet, serious, restrained, one long chord fading out, clean modern recording, instrumental
```
**Lyrics/structure**
```
[Instrumental]
[Break: band drops out, one low piano chord]
[Outro: quiet low strings hold, fading]
[End]
```
**Exclude:** `vocals, choir, humming, wordless vocals, drums, tuba, swell, epic`
**Alternative:** the band doesn't stop: the tuba alone carries on at half speed under the last line.

---

### E2_T4_pushed · ch 5 · Pushed · file `E2_T4_pushed.mp3` (Create, one part)
- **EXACT LENGTH: 1:27.2 (87.2 s).** Narration 0.50–82.18 s of ch 5 (81.7 s) + 1.0 s before the first word + 3.0 s tail + 1.5 s held picture. In the file `E2_T4_pushed` it runs 0:00.0–1:27.2. (+1.5 s RESIGNED AT ONCE hold; 3 s dip on the still ship)
- **Starts:** "Reading about Cuba was one thing." (n 0.5). **Ends:** "Six days after that front page, the *Maine* blew up."
  (n 82.2), then the dip on the still ship and the click before the blast. Narration 83.2 s, plus the 1.5 s RESIGNED AT ONCE
  hold and the dip, about 88 s. **Request 1:45 or more.**
- **Job:** pressure builds and is held back: two presidents saying no, the sugar and the bases, Roosevelt, ordinary
  Americans' honest horror (play that line with warmth, not irony), McKinley's pressure partly working.
  - **Ship section:** "In January of 1898, riots broke out in Havana…" (n 49.4) to "The battleship was the USS *Maine*."
    (n 60.7). The *Maine* steams in by day under a stately held chord.
  - **Intrigue section:** the stolen de Lôme letter (n 61.0-78.5), thinner.
  - **The gag** (RESIGNED AT ONCE): played straight. A phrase ends on the cut, with no sting.
  - **Last line:** everything drops to one high note over one low note, suspended, before the blast.

**Style**
```
tense political documentary underscore, steady low string ostinato in short bowed eighth notes, soft low piano octaves, soft timpani rolls only at phrase ends, distant French horns and euphonium holding a stately naval chord in the middle section, 88 BPM, 4/4, B minor, restrained pressure, deliberate, uneasy, slowly rising, quiet intrigue, never frantic, never heroic, regular 8-bar phrases with clean phrase ends, sparse in the voice range, at the very end everything drops to one held high string note over one low bass note, suspended and unresolved, clean modern recording, instrumental
```
**Lyrics/structure**
```
[Instrumental]
[Intro: low string ostinato alone]
[Verse: piano octaves join, steady pressure]
[Verse: a little fuller, timpani on phrase ends]
[Bridge: horns and euphonium hold a stately chord, a ship arriving]
[Verse: thinner, quiet intrigue, ostinato and piano only]
[Outro: one high string note over a low bass note, held, unresolved]
[End]
```
**Exclude:** `vocals, choir, humming, wordless vocals, trailer, braam, ticking clock, synth, drum kit, heroic`
**Alternative:** no ostinato: a slow chord progression on low strings and piano that tightens by register instead of
rhythm, which is calmer under the dense first minute.

---

### T5 · ch 6 · The *Maine* · file `E2_T5_maine.mp3`

**Whole file:** narration 134.6 s, plus the flash before the first word, the TERM card, the quotes and the three stamps,
about 2:22. **Request 2:45 or more.** The **blast itself is the Ep 1 distant-explosion SFX**, an SFX cue on its own track
that skips ducking. The music only answers it. The voiced subscribe plug after the click sits in the brand beat with no bed.

#### E2_T5a_maine_aftermath · ch 6 opening (Create)
- **EXACT LENGTH: 0:30.8 (30.8 s).** Narration 0.50–30.84 s of ch 6 (30.3 s) + 0.5 s before the first word + 0.0 s tail + 0.0 s held picture. In the file `E2_T5_maine` it runs 0:00.0–0:30.8. (enters 0.5 s after the flash)
- **Starts:** right after the flash, under "The USS *Maine* exploded at nine-forty at night…" (n 0.5). **Ends:** "To hell
  with Spain!" (n 30.8). **About 33 s.**
- **Job:** shock, then grief for the "about two hundred and sixty men" (n 8.2-14.4), plainly and with dignity. On "Nobody
  knew what had caused the explosion." (n 14.7), a slow mechanical pulse starts: the press, the *Journal*'s drawing of a
  mine nobody saw. There are no hits on the slogan.

**Style**
```
solemn documentary score, opens from near silence with a deep low string cluster and soft sub-bass swelling slowly as if after an explosion, then a very soft grieving low brass chorale of French horns, trombones and euphonium in long chords, then a slow heavy repeated low piano note like a printing press starting, 60 BPM, free time becoming a steady 4/4, C minor, shock, grief, numb, dignified, solemn, nothing loud, no hits, no braam, no trailer drama, sparse in the voice range, clean modern recording, instrumental
```
**Lyrics/structure**
```
[Instrumental]
[Intro: deep low strings and sub-bass swell up from silence, ringing]
[Verse: soft low brass chorale, slow, grieving]
[Verse: a low repeated piano note begins, steady, mechanical]
[Verse: the press pulse firms, strings hold dark chords]
```
**Exclude:** `vocals, choir, humming, wordless vocals, trailer, braam, epic, explosion, war drums, triumphant`
**Alternative:** skip the brass chorale and hold only the string cluster and the press pulse, which is colder and less
mournful.

#### E2_T5b_jingo · ch 6, jingoism (Extend T5a from about 0:30)
- **EXACT LENGTH: 0:21.5 (21.5 s).** Narration 31.04–52.50 s of ch 6 (21.5 s) + 0.0 s before the first word + 0.0 s tail + 0.0 s held picture. In the file `E2_T5_maine` it runs 0:30.8–0:52.3.
- **Starts:** "There's a word for patriotism that gets so loud it starts demanding a fight." (n 31.0). **Ends:** "…the people
  who sang that song got called jingoes." (n 52.5). **About 23 s.**
- **Job:** the jingo crowd, REMEMBER THE MAINE, and the 1878 music-hall song sheet. A **heavy 1890s brass-band march,
  darkened**: a parade heard as a warning. It's swaggering and insistent but held at half volume, and **never jolly, comic
  or triumphant** (it follows the dead of the *Maine* by 15 seconds). "By jingo was a polite way to swear, like by golly" is
  a dry line, so the march plays it straight and doesn't wink.

**Style**
```
the pulse becomes a slow heavy 1890s brass band march, tuba and bass drum on the beat, cymbal only at phrase ends, cornets and trombones in unison playing a blunt rousing tune, a faint music-hall upright piano vamp underneath, 120 BPM with a half-time feel, 2/4, C minor, crowd energy held back to half volume, insistent, swaggering, ominous, a parade heard as a warning, not comic, not jolly, not triumphant, regular 8-bar phrases, ends by stopping on one held brass chord, clean modern recording, instrumental
```
**Lyrics/structure**
```
[Instrumental]
[Verse: tuba and bass drum march, heavy]
[Verse: cornets and trombones in unison, blunt, insistent]
[Break: the march stops on one held chord]
```
**Exclude:** `vocals, choir, humming, wordless vocals, comedy, circus, kazoo, fanfare, triumphant, patriotic anthem`
**Alternative:** the march heard "through a wall" (filtered, distant), so the crowd is around the story rather than in it.

#### E2_T5c_proctor_promise · ch 6, Proctor to the end (Extend T5b from the held chord, about 0:52)
- **EXACT LENGTH: 1:22.7 (82.7 s).** Narration 52.80–133.50 s of ch 6 (80.7 s) + 0.0 s before the first word + 2.0 s tail + 0.0 s held picture. In the file `E2_T5_maine` it runs 0:52.3–2:15.0. (2 s tail to the click)
- **Starts:** "The person who moved Congress wasn't a newspaper owner." (n 52.8). **Ends:** "They went to war anyway."
  (n 133.5), then the click. **About 85 s.**
- **Job:** the turn to sincerity. Proctor's words about the camps (n 64.7-88.3) get grave, compassionate strings, and the
  quotes must stay clear. "Translation: don't do this for the ship. Do it for the people." (n 88.5) is played straight, and
  a phrase can start there. The **Teller promise** (n 102.9-112.2) gets **one warm held major chord**, which "That promise
  comes back." sits on. Then the mystery (the three stamps, n 112.6-133.5) brings back a quiet questioning pulse, ending
  unresolved on "They went to war anyway."

**Style**
```
the march stops, sincere grave documentary strings, a slow string section in long chords with violas and a full cello section (not solo), soft single piano notes above, 60 BPM, 4/4, C minor moving to E-flat major for one warm held chord like a promise, then back to C minor with a quiet low pulse of soft timpani and low strings for an unanswered question, earnest, sober, compassionate, measured, steady 4-bar phrases, very sparse in the voice range under spoken quotes, never a climax, ends on one unresolved held chord, clean modern recording, instrumental
```
**Lyrics/structure**
```
[Instrumental]
[Verse: slow strings, grave and sincere]
[Verse: soft piano notes above, compassion]
[Verse: a warm major chord held, a promise]
[Bridge: a quiet low pulse returns, questioning]
[Outro: one unresolved chord, held, fading]
[End]
```
**Exclude:** `vocals, choir, humming, wordless vocals, solo cello, epic, trailer, swell, felt piano, triumphant`
**Alternative:** make T5c a separate Create, and cross-fade it on the held chord if the Extend drifts back into the march.

---

### T6 · ch 7 · A Splendid Little War · file `E2_T6_splendid.mp3`

**Whole file:** narration 105.9 s, plus three cut holds (rowboat 1.5 s, cavalry 1.5 s, fever ward 2 s) and the click,
about 1:55. **Request 2:15 or more.**

#### E2_T6a_splendid · ch 7, Manila to the train car (Create)
- **EXACT LENGTH: 1:27.4 (87.4 s).** Narration 0.50–86.90 s of ch 7 (86.4 s) + 1.0 s before the first word + 0.0 s tail + 0.0 s held picture. In the file `E2_T6_splendid` it runs 0:00.0–1:27.4.
- **Starts:** the map dive, "The war between the United States and Spain lasted about four months…" (n 0.5). **Ends:** "…the
  men they'd fought beside." (n 86.9). **About 90 s.**
- **Job:** the episode's most driving cue: Manila Bay, Guam, García's beaches, the Rough Riders, Kettle Hill. It's brisk,
  propulsive and **matter-of-fact, never heroic**, with no fanfare.
  - **Gags** (Guam's rowboat, "no room on the ships for the horses"): played straight. Phrase ends land on the holds (about
    n 28 and n 56).
  - **The charge** (n 58.9-70.6): one restrained build, then it settles.
  - **Roosevelt and the Buffalo Soldiers** (n 74.3-86.9): the script says "no music change" here, so the settled groove
    simply carries on, thinner. The music makes no comment.

**Style**
```
brisk documentary war underscore, soft rudimental field snare and low tom, driving low string ostinato, short bugle-call figures on a solo cornet between phrases, distant and unheroic, tuba bass line, 112 BPM, 4/4, A minor, propulsive, matter-of-fact, wary, momentum across a map, one restrained build for an uphill charge in the heat then settling back thinner and steady, never heroic, never triumphant, no fanfare, regular 8-bar phrases with clean phrase ends, mid-low and dry so narration stays clear, clean modern recording, instrumental
```
**Lyrics/structure**
```
[Instrumental]
[Intro: field snare and low string ostinato]
[Verse: tuba joins, moving across the map]
[Verse: cornet bugle figure between phrases, distant]
[Break: snare and strings only, a short pause in the march]
[Build: low strings climb, an uphill charge, restrained]
[Verse: settles back to the ostinato, thinner, steady]
[Verse: steady, thinner still]
```
**Exclude:** `vocals, choir, humming, wordless vocals, trailer, epic, fanfare, heroic, triumphant, drum kit`
**Alternative:** no cornet at all: a low strings and frame-drum pulse, which is more modern and leaves the bugle to sound
design.

#### E2_T6b_the_cost · ch 7, disease to the surrender (Extend T6a from about 1:27)
- **EXACT LENGTH: 0:21.6 (21.6 s).** Narration 87.20–104.82 s of ch 7 (17.6 s) + 0.0 s before the first word + 2.0 s tail + 2.0 s held picture. In the file `E2_T6_splendid` it runs 1:27.4–1:49.0. (+2 s silence-hold on the fever ward (script); 2 s tail)
- **Starts:** "Fewer than four hundred Americans died in battle in this war." (n 87.2). **Ends:** "The city of Santiago
  surrendered sixteen days after that charge." (n 104.8), then the click. **About 25 s.**
- **Job:** the cost. The disease bar, Hay's "It has been a splendid little war." (played straight: the music doesn't
  underline the irony, the fever ward cut does), then the fever ward. The cue is already near still there, so either keep it
  running or mute it for the script's 2 s silence (Ellis decides). The surrender line gets one low chord.

**Style**
```
the march falls away, slow grave strings in long bowed chords, the solo cornet plays the short bugle figure once more, slowly and softly, far off, a very soft low bass drum heartbeat far apart, 112 BPM played in half time so it feels slow, A minor, sorrow, cost, sober, quiet, still, no swell, no irony, ends on one low unresolved chord fading, clean modern recording, instrumental
```
**Lyrics/structure**
```
[Instrumental]
[Break: the march stops, strings hold a low chord]
[Verse: slow strings, the bugle figure once, softly]
[Verse: near stillness, a far-apart heartbeat]
[Outro: one low unresolved chord, fading]
[End]
```
**Exclude:** `vocals, choir, humming, wordless vocals, taps, trailer, swell, snare roll, triumphant`
**Alternative:** without the cornet: strings alone, so nothing sounds like a military funeral.

---

### E2_T7_gate_again · ch 8 · The Gate, Again · file `E2_T7_gate_again.mp3` (Cover of the chosen T1 take)
- **EXACT LENGTH: 1:19.6 (79.6 s).** Narration 0.46–72.08 s of ch 8 (71.6 s) + 2.0 s before the first word + 2.0 s tail + 4.0 s held picture. In the file `E2_T7_gate_again` it runs 0:00.0–1:19.6. (2 s in through the bars; +4 s for the two 2 s Declaration holds; 2 s tail)
- **Starts:** coming back through the bars, "Now go back to the gate at Santiago." (n 0.5). **Ends:** "There were no Puerto
  Ricans or Filipinos there either." (n 72.1), then the click. Narration 73.2 s, plus the gate move and two 2 s Declaration
  holds, about 82 s. **Request 1:40 or more** (Extend the Cover if it comes back short).
- **Job:** the payoff. The gate tune returns in afternoon light, heavier.
  - **Two accounts** (Shafter, García; n 22.7-45.5): two voices answering each other, tres phrase then low brass reply, even
    handed. The music takes no side.
  - **"The Cuban army stayed outside."** (n 47.9) and the first Declaration underline: a phrase ends there.
  - **The Paris treaty** (n 50.0-66.8): slow, cold, low brass chords.
  - **"There were no Cubans at the table in Paris."** (n 67.0): it thins to the tres alone and the second underline.
- **If keeping the count at 8 files:** reuse `E2_T1_gate.mp3` itself here instead of a Cover.

**Style**
```
cover of the gate theme, same four-note tres guitar phrase, afternoon heat, fuller and heavier, tres guitar and nylon-string guitar, low strings, French horns and euphonium holding long low chords, a soft fingertip bongó pulse on beat one only, 66 BPM, slow 6/8 guajira lilt, E minor, weighty, even-handed, patient, dignified, solemn, two voices answering each other in turn, tres phrase then low brass reply, slow cold low brass chords in the later section, ends on the tres alone, unresolved, sparse in the voice range, clean modern recording, instrumental
```
**Lyrics/structure**
```
[Instrumental]
[Intro: tres phrase alone, as before]
[Verse: low strings, the gate again]
[Verse: tres phrase, then low brass answers, alternating]
[Break: strings hold one chord]
[Verse: slow cold low brass chords under the phrase]
[Outro: tres alone, unresolved]
[End]
```
**Exclude:** `vocals, choir, humming, wordless vocals, trumpet, salsa, fanfare, triumphant, drum kit, epic`
**Alternative:** the Cover with no brass: guitars and strings only, slower (60 BPM), so the treaty section is colder by
absence.

---

### T8 · ch 9 + ch 10 · He Has, We Have and Two Letters (the quiet chapter)

There's no click between ch 9 and ch 10 (the script: "the music carries into ch 10"). This chunk uses the series signature
and then the quietest cue in the episode.

#### E2_T8a_he_has · ch 9 · **reuse Ep 1's `Charge.mp3` (`music/cues/ai_charge.mp3`); no new prompt**
- **EXACT LENGTH: 0:29.3 (29.3 s).** Narration 0.50–25.76 s of ch 9 (25.3 s) + 1.0 s before the first word + 3.0 s tail + 0.0 s held picture. In the file `ai_charge (reuse)` it runs 0:00.0–0:29.3. (3 s for the silent He has / We have strike-through)
- **Starts:** the parchment, "When American colonists listed their complaints against King George the Third…" (n 0.5).
  **Ends:** "…an American general became Cuba's governor." (n 25.8) and the silent "He has" / "We have" strike-through.
  **About 30 s.** The Charge runs 50 s, so it's long enough.
- **Job:** grave irony, a weight landing: the series' "same sound as Ep 1." It rings out under the strike-through, and
  T8b comes in on ch 10's first word.
- **Only if the Charge won't stretch over the flag change:** make a **Cover of `Charge.mp3`** at 0:45 with the Style
  below.

**Style (optional Cover)**
```
cover of the charge sting, grave documentary sting, a slow deep string swell into one heavy low piano chord and a soft timpani hit, then a second slower swell and the chord again, ringing out into silence, 70 BPM, D minor, weighty, ironic, solemn, restrained, clean modern recording, instrumental
```
**Lyrics/structure (optional Cover)**
```
[Instrumental]
[Intro: deep strings swell]
[Verse: one heavy chord, timpani]
[Verse: a second slower swell, the chord again]
[Outro: the chord rings into silence]
[End]
```
**Exclude:** `vocals, choir, humming, wordless vocals, trailer, braam, epic choir`

#### E2_T8b_two_letters · ch 10 · file `E2_T8_two_letters.mp3` (Cover of the chosen T1 take)
- **EXACT LENGTH: 0:50.0 (50.0 s).** Narration 0.46–45.42 s of ch 10 (45.0 s) + 1.0 s before the first word + 4.0 s tail + 0.0 s held picture. In the file `E2_T8_two_letters` it runs 0:00.0–0:50.0. (4 s hold on the two letters, dip and click)
- **Starts:** "On the day he was kept out of Santiago, Calixto García wrote a letter to General Shafter." (n 0.5). **Ends:** "'I
  lived in the monster,' he wrote, 'and I know its insides.'" (n 45.4), then the hold on the two letters, the dip and the
  click. Narration 46.6 s with both pauses, plus the hold, about 52 s. **Request 1:00 or more** (trim the Cover).
- **Job:** the quiet chapter: García's letter, then Martí's. This is the Gate tune at its barest, played by one guitar with
  long rests, so the quoted words own the space. It's dignified and proud, never pitying. The `[pause]`s (n 25.4-26.3, after
  n 45.4) are where the phrase can breathe. There's no humor here, so the music has nothing to play against: it simply
  holds.

**Style**
```
cover of the gate theme in its barest form, solo tres guitar played slowly and freely, the four-note phrase alone with long rests between, a very soft low string chord underneath that barely moves, 54 BPM, rubato, E minor ending on a quiet G major chord, intimate, dignified, grave, tender, proud, letter-reading stillness, no percussion, no swell, the quietest piece of the episode, close warm recording, clean modern production, instrumental
```
**Lyrics/structure**
```
[Instrumental]
[Intro: solo guitar, the phrase once, slowly]
[Verse: a soft low string chord underneath, barely moving]
[Break: near silence, one held note]
[Verse: the phrase again, a little lower]
[Outro: one quiet chord, held]
[End]
```
**Exclude:** `vocals, choir, humming, wordless vocals, drums, percussion, swell, epic, solo cello, felt piano`
**Alternative:** a small reed pump organ (audible bellows) holding the chords under the solo guitar. That's the Ep 1
"Answer" instrument, so it links García and Martí to the Queen.

---

### T9 · ch 11 + end screen · Back to the Question · file `E2_T9_back_to_question.mp3`

**Whole file:** narration 64.0 s, plus the Declaration circle hold (about 2 s), the Ledger hold (about 3 s), the map hold
(about 2 s) and the **20 s end screen** carried at the same level, about 1:32. **Request 2:00 or more.**

#### E2_T9a_back_to_question · ch 11 (Cover of Ep 1's `Reckoning.mp3` / `music/cues/ai_reckoning.mp3`)
- **EXACT LENGTH: 0:47.7 (47.7 s).** Narration 0.50–46.22 s of ch 11 (45.7 s) + 2.0 s before the first word + 0.0 s tail + 0.0 s held picture. In the file `E2_T9_back_to_question` it runs 0:00.0–0:47.7. (2 s on the empty road first)
- **Starts:** the empty road at evening, "So let's go back to the question." (n 0.5). **Ends:** "Calixto García and José
  Martí answered back." (n 46.2). **About 52 s.**
- **Job:** weighing it up, in the same voice as Ep 1's ending (series identity).
  - **The verdict**, "For Cuba, it was an expression, right up to the gate." (n 33.6): the Declaration circle. One
    restrained swell there at most, and no triumph.
  - **The Ledger** (n 36.9-46.2): three even phrases, so "America said", "It took" and "García and Martí answered back" can
    each land on a phrase start.
  - **A faint tres** doubles the top line once or twice: Ep 2's guest in the series' ending theme.

**Style**
```
cover of the series ending theme, same piano ostinato and melody, reflective documentary score, clear piano ostinato (not felt piano), warm sustained strings, soft low pulse, a faint tres guitar doubling the top line once or twice as a quiet guest, 80 BPM, 4/4, A minor, thoughtful, measured, weighing it up, honest, bittersweet, even 4-bar phrases so three short statements land on phrase starts, one restrained swell at most, not triumphant, clean modern recording, instrumental
```
**Lyrics/structure**
```
[Instrumental]
[Intro: piano ostinato]
[Verse: strings enter, measured]
[Swell: warm strings, restrained]
[Verse: three even phrases, the tres doubles the melody softly]
[Verse: thinner, piano and strings]
```
**Exclude:** `vocals, choir, humming, wordless vocals, epic, trailer, triumphant, drum kit, felt piano`
**Alternative:** a Cover with no tres, identical in colour to Ep 1's Reckoning, if the guest guitar muddies the Ledger.

#### E2_T9b_philippines_end · ch 11 last beat + ch 12 end screen (Extend T9a from about 0:46)
- **EXACT LENGTH: 0:39.4 (39.4 s).** Narration 46.50–62.86 s of ch 11 (16.4 s) + 0.0 s before the first word + 3.0 s tail + 20.0 s held picture. In the file `E2_T9_back_to_question` it runs 0:47.7–1:27.1. (3 s hold, then the 20 s end screen (its VO is ch 12))
- **Starts:** "And the Philippines, the islands America bought for twenty million dollars?" (n 46.5). **Ends:** "This time, the
  soldiers at the gate were American." (n 62.9), the hold, then straight through the end screen ("Thanks for watching…"
  ends at n 8.2 of ch 12) to the last frame. **About 40 s.**
- **Job:** the hand-off to Ep 3. The camps come back under a different flag. The cue darkens: low pulsing strings and a
  marching drum very far away. It keeps **one steady level for the last 25 s with no new entries**, so it can carry under
  the end card (Ep 1 R10.9), and ends suspended. Its tail fades over the last 3 s.

**Style**
```
the reflective piece darkens, low pulsing strings under the same piano ostinato, a distant field drum marching very far away, slow and steady, a low drone rising beneath, 80 BPM, 4/4, A minor turning darker toward D minor, foreboding, quiet, grave, restrained, the last 30 seconds keep one steady level with no new instruments entering, ends suspended on an unresolved chord fading slowly, clean modern recording, instrumental
```
**Lyrics/structure**
```
[Instrumental]
[Verse: low pulsing strings under the piano ostinato, darker]
[Verse: a distant field drum, far away, steady]
[Outro: steady and quiet, no new entries, drum and strings hold]
[Outro: an unresolved chord, fading slowly]
[End]
```
**Exclude:** `vocals, choir, humming, wordless vocals, trailer, braam, epic, war drums, swell`
**Alternative:** no drum. A deep distant boom once, under "the soldiers at the gate were American," then the drone alone,
which echoes Ep 1's *Maine* tease.

---

## 3. Cue table

Priority: **1** = make first (others depend on it, or it's a long chunk), **2** = needed for the cut, **3** = optional.

| Cue id | Chapter | Starts under | Ends under | Target | Key / BPM | Motif voice | How | Priority |
|---|---|---|---|---|---|---|---|---|
| E2_T1a_gate_open | 1 The Gate | first frame, "The general who spent thirty years…" | "…keep García's men outside." | 36 s | E min / 66 | **Gate** (seed) | Create | 1 |
| E2_T1b_question | 2 The Question | "The war that ended at Santiago…" | "First, the war Cubans were already fighting." | 45 s (file 1:45) | E min→G / 66 | Gate | Extend T1a | 1 |
| E2_T2a_cubas_war | 3 Cuba's War | "Cuba is an island about ninety miles…" | "…before this episode is over." | 50 s | D min / 80 | Underscore (folk colour) | Create | 1 |
| E2_T2b_camps | 3 Cuba's War | "Cuba's fighters had one big advantage…" | "They called him the Butcher." | 63 s (file 2:15) | D min / 80 half time | Underscore | Extend T2a | 1 |
| E2_T3a_newspaper_row | 4 The Newspaper War | "So that was the war in Cuba." | "…nobody has found the telegram." | 70 s | G min / 100 | Press band | Create | 2 |
| E2_T3b_camps_were_real | 4 The Newspaper War | "So the yellow papers stretched the truth…" | "Weyler's camps were real." | 13 s (file 1:45) | G min / free | Underscore | Extend T3a | 2 |
| E2_T4_pushed | 5 Pushed | "Reading about Cuba was one thing." | "…the *Maine* blew up." | 88 s (file 1:45) | B min / 88 | Underscore | Create | 2 |
| E2_T5a_maine_aftermath | 6 The *Maine* | after the flash, "The USS *Maine* exploded…" | "To hell with Spain!" | 33 s | C min / 60 | Underscore (+ Ep 1 blast SFX) | Create | 1 |
| E2_T5b_jingo | 6 The *Maine* | "There's a word for patriotism…" | "…got called jingoes." | 23 s | C min / 120 | Press band, darkened | Extend T5a | 1 |
| E2_T5c_proctor_promise | 6 The *Maine* | "The person who moved Congress…" | "They went to war anyway." | 85 s (file 2:45) | C min→E♭ / 60 | Underscore | Extend T5b | 1 |
| E2_T6a_splendid | 7 A Splendid Little War | "The war between the United States and Spain…" | "…the men they'd fought beside." | 90 s | A min / 112 | Underscore (field drum, cornet) | Create | 1 |
| E2_T6b_the_cost | 7 A Splendid Little War | "Fewer than four hundred Americans died…" | "…sixteen days after that charge." | 25 s (file 2:15) | A min / 112 half time | Underscore | Extend T6a | 1 |
| E2_T7_gate_again | 8 The Gate, Again | "Now go back to the gate at Santiago." | "…no Puerto Ricans or Filipinos there either." | 82 s (file 1:40) | E min / 66 | **Gate** | Cover of T1 (or reuse T1) | 2 |
| E2_T8a_he_has | 9 He Has, We Have | "When American colonists listed their complaints…" | "…became Cuba's governor." + strike-through | 30 s | D min / 70 | **Series signature: Charge** | Reuse `Charge.mp3` (Cover only if needed) | 2 (Cover: 3) |
| E2_T8b_two_letters | 10 Two Letters | "On the day he was kept out of Santiago…" | "…and I know its insides." + hold | 52 s (file 1:00) | E min→G / 54 rubato | **Gate**, barest | Cover of T1 | 2 |
| E2_T9a_back_to_question | 11 Back to the Question | "So let's go back to the question." | "Calixto García and José Martí answered back." | 52 s | A min / 80 | **Series signature: Reckoning** (+ tres guest) | Cover of Ep 1 `Reckoning.mp3` | 1 |
| E2_T9b_philippines_end | 11 + 12 End screen | "And the Philippines, the islands America bought…" | the last frame of the end screen | 40 s (file 2:00) | A min→D min / 80 | Series signature, darkened | Extend T9a | 1 |

**Files to download (9):** `E2_T1_gate`, `E2_T2_cubas_war`, `E2_T3_newspaper_row`, `E2_T4_pushed`, `E2_T5_maine`,
`E2_T6_splendid`, `E2_T7_gate_again`, `E2_T8_two_letters`, `E2_T9_back_to_question` (.mp3). Plus the reused
`ai_charge.mp3` and the Ep 1 blast SFX. Once Ellis picks a take, write it into this file and measure it into `cue_lufs.json`
(the Ep 1 lesson: record decisions in the repo the moment they're made).
