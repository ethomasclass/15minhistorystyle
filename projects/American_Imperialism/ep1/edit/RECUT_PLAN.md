# Ep 1 re-cut plan: from test assembly to a cut that flows (Nov 24)

The proposed edit list is `edit/EDL.recut.json`. It uses the same schema as `EDL.json`, so it's ready to swap in.
It parses in today's `assemble.py --list`, and the new fields are ignored until section (c) is built. Times marked
**[cut]** are positions in the current `renders/ep1_assembly_720p.mp4` (12:26). Times marked **(n …)** are narration
seconds in that chapter's `words.json`.

**Scope.** The Blender shots are being redone in the new look (flat poster cut-out people), and every test render is
being replaced at 1080p. This plan is about structure: shot order and length, how each join is made, frozen holds,
how chapters open and close, and the music. Where a fix belongs in a render, it's written as a **render note**, not
patched in the edit. "Re-render at 1080p" covers every 720p/540p piece (`palace_print`, `ch03_long_desk`, `07_federation`,
`12_13_tariff_ends`, `15_kalakaua_head`, `constitution_1887`, `ch06_holds`, `19_dole_payoff`, `21_abdication`,
`ch08_she_wrote`, `20_petition_table`, `23_ledger_off`, `apology`, `question_level`, `maine_tease`, `11_dive`). It's
listed once here and not counted again below.

---

## (a) Diagnosis: why the first assembly feels sloppy

Seven causes, roughly in order of how much they hurt.

### 1. Frozen holds: the slot is longer than the clip (19 of them)

A shot runs until the next one starts, and if its clip ends first, its last frame is held dead. `freezedetect`
finds 25 still stretches of 1.8 s or more in the cut. These are the ones the edit causes:

| [cut] | Shot | Clip vs slot | Frozen | What's on screen while it's frozen |
|---|---|---|---|---|
| 2:42.1–2:52.8 | ch04 `03_palace_print` in 7.0 (reused question card) | 2.6 s in a 10.7 s slot | **8.1 s** | the ch 2 card, labelled REUSED |
| 4:32.3–4:40.3 | ch04 `quote_cards` Spencer, out 29.03 | 8.2 s in 16.1 s | **7.9 s** | an **empty desk** (the card has already left) |
| 4:15.4–4:21.6 | ch04 `quote_cards_3` Strong, in 14.51 | 6.4 s in 11.7 s | **5.3 s** | Strong card, dead still |
| 0:51.1–0:55.8 | ch02 `badges`, out 6.03 | 6.0 s in 10.3 s | **4.3 s** | four lit badges, then a hard cut to the intro |
| 10:40.1–10:46.3 | ch09 `03_palace_print` in 7.0 (reused) | 2.6 s in 6.1 s | **3.5 s** | the ch 2 card, labelled REUSED |
| 3:20.6–3:24.0 | ch04 `quote_cards_3` Admiral, out 8.47 | 6.7 s in 10.1 s | **3.4 s** | an **empty desk** |
| 9:59.0–10:03.1 | ch08 `senate_reveal` | 2.8 s in 4.1 s | 1.4 s | the stack |
| 6:47.3–6:57.8 | ch06 `quote_cards_2`, out 28.83 | 8.8 s in 10.5 s | 1.7 s | card / empty |
| 8:20.5–8:22.1 | ch06 `quote_cards` Cleveland, out 70.3 | 14.4 s in 16.1 s | 1.6 s | finished card |
| 10:37.4–10:38.6 | ch08 `explainers`, Pacific map end | 6.1 s in 7.3 s | 1.3 s | map |
| 0:44.5–0:45.5 | ch02 `03_palace_print` | 9.6 s in 10.7 s | 1.0 s | question card |
| 6:46.3–6:47.3 | ch06 `explainers` McKinley, out 60.4 | 32.5 s in 33.4 s | 1.0 s | sack with flag |
| 8:31.8–8:32.6 | ch06 `govbuilding` in 6.43 | 5.5 s in 6.4 s | 0.8 s | bunting wide |
| 5:26.5–5:27.2 | ch06 `map_dive` in 4.7 | 0.7 s in 1.5 s | 0.8 s | the relief, mid-dive |
| 5:00.0–5:00.7 | ch04 `quote_cards` Strong (end) | | 0.8 s | |
| 10:58.3–10:59.0 | ch09 `badges` | | 0.7 s | |
| 2:05.3–2:05.9 | ch03 `ch03_long_desk` | | 0.7 s | sea |
| 8:53.9–8:54.3 | ch06 `senate`, out 6.5 | | 0.3 s | |
| 7:52.7–8:06.0 | the two slates | | 13.4 s | PLACEHOLDER cards |

Some of the stillness is inside the renders themselves, where the 2D pieces rest between beats: 6:14–6:51 in the
McKinley tariff piece (stills of 3 s, 3.5 s, 4.5 s and 5 s), and the empty pitch room at 2:22–2:29 (`pr_j04`, where
the camera stops for about 6 s). Those are render notes.

### 2. The wrong cards play under the narration (a stale reel)

`quote_cards_2.mp4` was assembled while it held an older card order (Seward, Kalākaua, Liliʻuokalani, Dole, throne
room). The EDL's in-points are keyed to the new order (Seward 0–6, throne room 6–14, Kalākaua 14–20, Liliʻuokalani
22–28.8, Dole 29–36.5). The result on screen:

- **6:50–6:58:** the **Dole** card plays under "Liliʻuokalani … she wanted a new constitution".
- **7:37–7:43:** the ch 8 **"a fine of $5,000"** card plays under "The new government's president … Sanford Dole".
- **9:30–9:37:** the **Kalākaua** card plays under "a military court sentenced her".

The re-render that's running puts the file back in the order the EDL expects, so the old in-points become correct
again, and the re-cut keeps them. **Check:** the copy on disk right now (written 9:49 PM) is 28.83 s long and doesn't
have the Dole card yet. The Dole shot needs 29.18–36.5 s, so re-check once that render finishes.

### 3. Joins: hard cuts where the plan has a move, and cuts in the middle of a move

The scene plan asks for one family of joins: THROUGH, MATCH, RISE, PULL, CARRY and WIPE. The house rule since American
West Ep 1 is a 6-frame dissolve for an ordinary cut, a soft half-second drift in place of a whip, and hard cuts only
for jokes and the Declaration line. The assembler can only hard-cut, so every join is a straight cut, including:

- **Match dissolves played as jump cuts:** 0:21.2 (flag stripes → parchment) and 0:30.6 (parchment → stripes). Joins 1–2
  are meant to dissolve stripe into ruled line.
- **Cuts in the middle of a move:**
  - 3:58.8: `map_pacific` cut at 3.63 of its 4.13 s, into `map_oahu8`, which starts on a dark slab (join 8, RISE).
  - 11:28.1: `23_ledger_off` cut at 5.8 of 7.6 s, while the ledger is still flat, into `map_quiet` at 7.41, already
    on the relief (join 23).
  - 7:07.1: the COUP vocab card is cut at reel 15.4, **before its COUP label appears** (16.0).
- **CARRY and RISE moves that don't arrive:**
  - 5:27.2: the dive stops on the coral relief and jumps to water (`harbor_sack`). It never lands in the harbor wide
    (join 11).
  - 5:29.2: the tariff gate starts at in 3.19, skipping its own carried sack, so olive fill jumps to the dark gate
    (join 12).
- **Hard cut through a bow wipe** at 7:17.4: `harbor_wipe` has no matte yet (join 17).
- **Full-frame colour flashes:** dark desk → the full-teal Mahan card (3:36), → the full-coral "I yield" card
  (7:26), → the teal Cleveland card (8:06). With no dissolve, each one slams.
- **Image–word sync drift:** the shot joins land about 2 frames late by 4:10, because every shot is rounded to whole
  frames on its own and the rounding adds up across the concat.

### 4. Repeated and stand-in footage

- **The ch 2 question card appears three times:** in ch 2, as an 8 s stand-in in ch 4, and as a stand-in at the start
  of ch 9. Both stand-ins carry REUSED labels and long holds.
- **The lecture hall is used twice** (4:23 and 4:40) because `lecture.mp4` is only 4.6 s.
- **Placeholders:**
  - two slates: "The planters' version" (9.9 s) and "Grover Cleveland" (3.5 s);
  - ch 8 opens on the old rough cut (6.6 s, dim, labelled);
  - the WIPE NOT COMPOSITED label;
  - the social Darwinism card, the Britain beat and the book title page don't exist yet.
- **Content in the wrong place:** at 2:42, the question card starts 4 s early, under "the biggest empire on earth:
  Britain's".

### 5. Music: 19 cue entries, 15 different cues, levels 10 dB apart

- **Too many cues:**
  - ch 4 changes cue at every pitcher: `aw_robber_barons` → `w_sea_battle` → `r_revival` → `g_cotton_engine` →
    `r_revival` again.
  - ch 6 has five cues: `aw_iron_horse`, `g_grip`, `m_war_drums`, `rc_backroom`, then `rc_backroom` restarted from
    20 s.
  - ch 9 has three: `aw_promise_theme` twice, then `a_newsroom`.
- **Abrupt edges** (0.1 s fade-outs):
  - `g_cotton_engine` at "It wasn't" (4:42.0);
  - `aw_iron_horse` (6:10.5);
  - `g_grip` (7:02.5);
  - `rc_backroom` (8:22.1), which then restarts mid-phrase at 8:26.6.
- **Levels are flat volumes, not matched to loudness.** The effective bed runs from about −28 LUFS (`w_dawn` at
  0.15) to −38.5 (`rc_resolve` and `rc_backroom` at 0.12–0.13). The channel target is −31 (13 LU under the −18 voice,
  `bed()` in the Paper Bombs `levels.ts`). Each cue change is also a jump in level.
- **Dead patches with no music:**
  - the first 50 s of ch 4 (2:07–2:57);
  - 7:02–7:08;
  - the first 8.5 s of ch 8 and its last 20 s (10:18–10:38).
- **The Declaration and humour silences are only half there.** There's no window for "I yield" or for "Dole refused".

### 6. Chapter openings and closings don't breathe

- **Not enough held tail.** The tail after the last word, including the dip, is 1.0–1.6 s in ch 3, ch 7 and ch 9.
  The channel's gentle ending is about 2 s of hold after the last word, then an 18-frame dip.
- **No music lift** in any tail. Paper Bombs lifts the bed ×1.6 after the last word (`TAIL_LIFT`).
- **Ch 2 hard-cuts** from a frozen badge frame into the intro.
- **The ch 8 rough opening** fades up on a near-black frame.

### 7. Smaller things

- **The 33 s McKinley tariff piece** (6:14–6:47) is one card. It works, but its internal rests read as freezes
  (render note).
- **The "I yield" card** uses a full coral ground. The scene plan asks for the quiet palette for her words: Ellis to
  decide.
- **The Stevens lower third** (`stevens_lower_third.mp4`) exists but isn't composited.

---

## (b) The re-plan, chapter by chapter

**How joins are written below:**

| Code | Meaning |
|---|---|
| **CUT** | Hard cut, 1–2 frames before the word |
| **BAKED** | The move is inside the renders, so a straight cut on the matching frame |
| **D6** | 6-frame dissolve (`xfade 0.2`) |
| **DIS n** | Dissolve of n seconds |
| **DIP** | The chapter's 0.6 s fade to black, to the logo snap |

`hold_push` gently scales any remaining held tail (section c). The brand beats are unchanged: cold open → intro →
title → snap → ch 3 → snap → ch 4 → snap → ch 5 → ch 6 (no snap: the dive) → snap → ch 7 → snap → ch 8 → snap →
ch 9 → end screen.

### The music: 7 cue files, one per scene, 8 pieces with the end screen

The **scenes** are the stretches between logo breaks. Volumes come from `bed()`: 13 LU under the voice, or 14 LU in the
quiet stretches.

| Cue | Where | Cue file | Why it fits |
|---|---|---|---|
| **A** | ch 1 + ch 2 (cold open), and again in ch 9 | `bw_something_in_the_woods` (−15.4 LUFS) | A quiet, curious cold open: a three-note felt-piano question, small swells at about 15 s and 40 s, an unresolved end. Brought back in ch 9 it makes the bookend ("We'll come back to this room"), so it isn't a new cue. |
| **B** | ch 3 | `m_frontier` (−15.3) | A homespun folk tune, open, then uneasy in its second half, just as the frontier closes. |
| **C** | ch 4 | `bw_paper_and_sand` (−14.4) | A curious investigation of the four arguments, long enough (158 s) to carry the whole meeting in one take. Its dips and lift fall on the chapter's beats. |
| **D** | ch 5, carried into ch 6 | `aw_iron_horse` (−16.6) | "The Mechanism": a relentless machine, impressive but not triumphant. Ch 5 and 6 are one continuous scene (the dive, no snap), so it starts on "Four pitches" and drops dead on "Committee of Safety". |
| **E** | ch 6 | `aw_robber_barons` (−16.7) | Gilded Age swagger, smug with menace: the heist pulled off with help. It enters after the dry hold on "This one had help." |
| **F** | ch 7 | `g_founding` (−15.5) | 1790s harpsichord and quartet, stately, darkening into a held low cello note: the Declaration's own era. |
| **G** | ch 8 | `rc_resolve` (−20.1) | A dignified hymn on reed harmonium and cello, with quiet determination. It's new to the channel. |
| (end screen) | end screen | `a_newsroom` | Already baked into `brand/endscreen.mp4` (from 30 s). It's a brand beat, kept. |

Ch 6 has two cues only because no library cue lasts 3.5 minutes. The hand-off is hidden inside a designed silence: the
hard cut to the rifles and the dry "This one had help." Every other chapter has one cue. All of these cues are in at
most two earlier videos (none retired), and they span seven different sound worlds.

### Cold open: ch 1 The Locked Room + ch 2 The Question (0:00–0:56)

**Music A**, `bw_something_in_the_woods`:
- **In-point and level:** cue_in 0 at frame 0, vol **0.166**, fade in 1.0 s.
- **Carry:** it carries straight across the ch 1/ch 2 join (cue_in 20.2 in ch 2).
- **Silence** from "In 1776" to "The men who locked" (the Declaration line). The music returns under the republic line.
- **Swells:** the cue's 15 s swell lands on "aren't a foreign army"; its 40 s swell lands on "betraying its own
  ideals … or living them out?".
- **Lift and end:** ×1.4 after "First, the old rule."; fades over 1.2 s with the chapter dip into the intro.

| (n) | Shot | Join | Note |
|---|---|---|---|
| ch1 0 | `coldopen_blender` 0–19.33 | — | unchanged |
| ch1 19.33 | `co_decl_in` | BAKED | the same camera continues |
| ch2 1.03 | `declaration_pieces` | **DIS 0.5** | stripes → ruled lines (join 1) |
| ch2 10.37 | `co_decl_out` | **DIS 0.5** | lines → stripes (join 2) |
| ch2 12.10 | `coldopen_blender` 32.3 | BAKED | palace wide |
| ch2 13.69 "Just like" | `03_palace_print` from 0 | BAKED | Moved 1 s earlier so the PULL starts from the palace wide. Its last frame holds 1.5 s, eased by `hold_push`, until R2 adds 1.5 s of tipping. |
| ch2 24.80 | `badges` 0–6.03 | D6 | The badges appear on "It starts with four arguments". **No freeze** (was 4.3 s). |
| ch2 30.81 "We'll come back" | `coldopen_blender` from 1.0 (the room) | **DIS 0.6** | New: "this room" goes back to the room. Held 2.0 s after "First, the old rule", then DIP to the intro. |

### Ch 3 The Old Guard (1:08–2:07)

**Music B**, `m_frontier`:
- **In-point and level:** cue_in 0, vol **0.164**, fade in 1.0 s.
- **Silence** over the gold joke (as now).
- **Change:** no longer stops dead after "the continent was full". It plays through "So where next?" and lifts ×1.4
  in the tail.
- **End:** 1.2 s fade with the dip.

| (n) | Shot | Join | Note |
|---|---|---|---|
| 0 | `ch03_long_desk` (the one long desk move) | DIP in | Tail 2.0 s after "So where next?". The 1.7 s left on the sea is held with `hold_push` until render note R3 adds 2 s of sea drift, which matches `pr_j04`'s first frame across the snap. |

### Ch 4 The Pitch Meeting (2:09–5:03)

**Music C**, `bw_paper_and_sand`:
- **In-point and level:** cue_in 0, entering 0.4 s before "So let's do it for them", when the pitchers appear. The
  empty room before that plays dry, as planned. vol **0.148**, fade in 0.8 s.
- **Dips:** its 89–92 s dip falls on "Now look at the Pacific". Its 132–136 s dip falls on "It's called Social
  Darwinism … It sounded like science".
- **Silence** for "It wasn't" (the humour hold).
- **Lift and end:** the last block carries the Strong quote, lift ×1.4, and the cue fades out on its own at the
  chapter end.

| (n) | Shot | Join | Change |
|---|---|---|---|
| 0 | `pr_j04` | DIP in | R4: keep the camera drifting in through 6–18 s |
| 17.99 "So let's do it" | `pr_pitch` | CUT | the pitchers appear, no sound (as planned) |
| 25.69 | `board_push_imperialism` in 2.07 | DIS 0.3 | now ends 33.99, inside the clip |
| 33.99 "and the model" | **N3 empires_britain** (slate for now) | D6 | New: the EMPIRES · 1890 map with only Britain inked, under "the biggest empire on earth: Britain's" |
| 38.67 "So, in this series" | **N1 question_card** (stand-in: `palace_print` in 6.0, labelled) | D6 | The question card now starts on its own line, and runs 6.7 s instead of 10.7 s |
| 45.39 | `pr_j05` | D6 | THROUGH into the docks (baked) |
| 51.85 | `docks` in 1.73 | BAKED | |
| 61.28 | `pr_j06` | BAKED | |
| 66.50 | `quote_cards_3` Admiral, in 1.73, **out 7.95** | D6 | Ends before the card clears, so **no empty desk**. Hold 1.4 s with `hold_push` (was 3.4 s). |
| 74.10 | `explainers` coal map, in 0 (**2.5 s earlier**) | D6 | The gauge drains on "But a navy needs more than ships", and pins drop on "places to refuel". 1.4 s hold. |
| 88.51 "Mahan wrote" | `quote_cards` Mahan | D6 | softens the jump to full teal |
| 99.67 "At the same time" | `07_federation` (rebuilt to end on the EMPIRES map) | D6 | |
| 105.18 | `pr_j08` (the new EMPIRES map on the easel) | BAKED | |
| 107.70 | `map_pacific` (played to its end) | BAKED | |
| 111.58 | `map_oahu8` in 0.25 | **DIS 0.5** | No more mid-move cut. R5: render the two as one move. |
| 115.88 | `pr_j09` in 1.83 | BAKED | |
| 118.45 | `church` | BAKED | |
| 122.45 | `quote_cards_3` Strong, **in 9.0** (was 14.51) | D6 | The card pops on entrance and runs to the end of its reel: **no freeze** (was 5.3 s) |
| 134.15 | `pr_j10` | D6 | |
| 135.72 | `lecture` 1.17–2.17 | BAKED | |
| 136.72 | `quote_cards` Spencer, **out 28.9** | D6 | The card's own 8 s, **no empty desk** (was a 7.9 s freeze) |
| 144.75 "People started" | `lecture` (R6: new in 2.2) | D6 | The pointer climbs under "strong peoples were meant to rule weaker ones" |
| 150.87 "It's called Social" | **N2 SOCIAL DARWINISM** vocab card (slate for now) | D6 | new |
| 152.83 "It sounded" | `lecture` (R6: new in 8.3; interim 2.94) | D6 | |
| 154.49 "It wasn't" | `pr_same` | **CUT** | Moved 0.8 s earlier so the blank chart lands **on** "It wasn't" |
| 157.86 | `quote_cards` Strong quote, in 28.6 | D6 | Tail 2.0 s, then DIP. 1.4 s hold with `hold_push`. |

### Ch 5 The Same Islands + Ch 6 The Heist (5:04–8:57)

**Music D**, `aw_iron_horse`:
- **In-point and level:** cue_in 0 from the top of ch 5, vol **0.191**, fade in 1.0 s.
- **Build:** its quiet ostinato sits under the four questions; the full drive arrives as the dive lands and the tariff
  stacks up ("In 1875"); the low brass comes in with Kalākaua and the Bayonet Constitution.
- **Carry:** it runs unbroken over the ch 5/ch 6 join.
- **Silence** over the Declaration underline (n 44.73–46.54 plus the 1.5 s gap).
- **End:** drops (0.15 s) on the end of "Committee of Safety", as the rifles snap in.

**Music E**, `aw_robber_barons`:
- **In-point and level:** cue_in 0, entering 0.2 s before "The help came", vol **0.193**, fade in 0.6 s.
- **Silences:**
  - "I yield to the superior force …" (n 125.5–129.4), her words in silence;
  - "Yes, Dole. As in the fruit cups." (n 133.4–135.6);
  - the flag Declaration underline (as now);
  - "For a moment, Washington's answer was no. Dole refused." (n 173.6–177.7).
- **Lift and end:** ×1.4 after "a stack of paper", under the subscribe note; 1.2 s fade into the dip.

| (n) | Shot | Join | Change |
|---|---|---|---|
| ch5 0 | `vector_style_test_ch05` | DIP in | |
| ch5 18.84 | **`11_dive`** in 3.0 (stand-in for the extended `map_dive`, R7) | DIS 0.3 | The dive now **lands in the Honolulu harbor wide** |
| ch6 0 | `11_dive` continued (in 7.69: the harbor wide) | — | runs across the join; no snap |
| 1.46 | `harbor_sack` | D6 | R8: start it on the harbor-wide framing |
| 3.41 "a tax at the border" | `12_13_tariff_ends` in 3.14 | DIS 0.3 | Olive sack → gate. R9: re-time so the carried sack lands on screen. |
| 15.54 | `sugar` | **DIS 0.4** | the horizon MATCH (join 13) |
| 27.04 | `map_pearl` | DIS 0.4 | smoke whiteout → relief |
| 31.42 | `15_kalakaua_head` | BAKED | orange match |
| 37.60 | `constitution_1887` | D6 | |
| 44.73 | `declaration_pieces` (underline 1) | **CUT** | Declaration rule |
| 46.54 | `explainers` McKinley | D6 | ends 79.99; 1 s hold with `hold_push` |
| 79.99 | `quote_cards_2` Liliʻuokalani, in 20.03 | D6 | correct with the re-rendered reel (see a2) |
| 88.79 "For the planters" | `committee` from 0 (**1.7 s earlier**) | **CUT** | Its rifle snap (about 6 s in) now lands on "Committee of Safety", and the music drops with it. The Liliʻuokalani card ends where its clip ends, so **no freeze**. |
| 97.40 | `vocab_cards` COUP, **out 17.0** | D6 | The slot runs to 101.25, so the COUP label is seen |
| 101.25 | `committee_window.mov` over `harbor_head` | D6 | THROUGH (join 16); under "This one had help" / "The help came" |
| 103.45 | `harbor_head` in 3.11 | BAKED | |
| 105.20 | `harbor` in 3.53 | DIS 0.3 | |
| 108.64 | `harbor_wipe` | — | R10: comp17 matte |
| 110.15 | `landing` | DIS 0.25 | a stand-in for the matte; becomes BAKED once R10 lands |
| 113.64 | `vocab_cards` INTERVENTIONISM | D6 | |
| 118.71 | `quote_cards` "I yield" | D6 | |
| 129.46 | `quote_cards_2` Dole, in 29.18 | D6 | **Needs the re-rendered reel** (29.18–36.5) |
| 135.75 | `govbuilding` flag up | D6 | |
| 137.83 | `declaration_pieces` (underline 2) | **DIS 0.4** | stripes → lines (join 18) |
| 138.93 | `vocab_cards` PROTECTORATE | D6 | |
| 143.07 "The planters told" | **N5 planters' version** (slate for now) | D6 | 8.6 s |
| 151.69 "In Washington" | **N6 Blount Report** (slate for now) | D6 | 5.6 s, so the Cleveland card keeps its sync |
| 157.27 | `quote_cards` Cleveland | D6 | 1.6 s hold with `hold_push` |
| 173.34 | `ch06_holds` | **CUT** | the deadpan holds |
| 177.81 | `govbuilding` July 4 in 6.43 | DIS 0.3 | now ends 183.33, inside the clip |
| 183.33 "A few years later" | `pineapple` (played in full) | DIS 0.3 | |
| 187.96 | `19_dole_payoff` | BAKED | CARRY |
| 191.56 | `vocab_cards` ANNEXATION in 27.32 | D6 | |
| 198.71 | `senate` out 6.5 | DIS 0.3 | Tail 2.0 s, subscribe note, DIP. R11: hold the stack 1 s longer. |

### Ch 7 He Has, We Have (8:58–9:20)

**Music F**, `g_founding`:
- **In-point and level:** cue_in **33.5**, so its held low cello note lands in the tail. vol **0.168**, fade in 0.6 s.
- **Silence** from "For taking away" to "That was what" (the grievance is read dry).
- **Lift and end:** returns for "That was what a king did to America … Americans did it to a queen" and lifts ×1.3;
  fades with the dip.

| (n) | Shot | Join | Change |
|---|---|---|---|
| 0 | `declaration_pieces` 16.6–36.9 | DIP in/out | The chapter is now 21.4 s (tail 2.0, was 20.3 fixed). 1.1 s hold with `hold_push`. R12: George III piece +1.2 s. |

### Ch 8 Under Protest, the quiet chapter (9:21–10:42)

**Music G**, `rc_resolve`:
- **The first 28 s play dry:** the rising, the arrest, the abdication, the sentence, "My palace was my prison".
  Near-silence is a choice in the heavy chapter.
- **In-point and level:** the hymn enters on **"She wrote."** (cue_in 0), vol **0.254** (14 LU under), fade in 1.5 s.
- **Swell:** its 20–45 s swell carries "Oh, honest Americans …"; it settles under the annexation and the war.
- **Lift and end:** ×1.3 in the tail, 2.0 s fade.

| (n) | Shot | Join | Change |
|---|---|---|---|
| 0 | rough cut 0–6.6 (labelled) | DIP in | **N4**: the new 1895 rising piece |
| 6.64 | `co_later_light` | DIS 0.4 | |
| 10.41 | `21_abdication` | DIS 0.3 | the paper MATCH (join 21) |
| 13.10 | `quote_cards_2` throne room "a fine of $5,000", in 5.88 | D6 | correct with the re-rendered reel |
| 20.96 | `quote_cards` "My palace was my prison" | D6 | |
| 24.34 | `ch08_she_wrote` | BAKED | |
| 28.70 | `20_petition_table` | DIS 0.3 | |
| 41.40 | `senate_reveal` | BAKED | 1.4 s hold until **N8** (book title page, 43.0–45.5) exists |
| 45.52 | `quote_cards` "Oh, honest Americans" | DIS 0.3 | |
| 61.44 | `co_flag_swap` | D6 | |
| 66.10 | `explainers` treaty bars → Pacific map, as **one** shot | D6 | Tail 2.0, DIP. 1.5 s hold with `hold_push`. |

### Ch 9 Back to the Question (10:44–12:10)

**Music A again**, `bw_something_in_the_woods`:
- **In-point and level:** cue_in **18.5**, vol **0.148** (14 LU under), fade in 1.5 s.
- **Silences:**
  - from the Declaration circle through the 2 s "never asked" gap to "This series keeps a ledger";
  - over "Except the asking."
- **Dip:** the cue's own 88–92 s dip lands there too.
- **End:** the cue comes back at 93 s for the Maine tease, and its natural fade (out by 104 s) lands on the chapter's
  dip. The end screen's `a_newsroom` then takes over (brand beat).

| (n) | Shot | Join | Change |
|---|---|---|---|
| 0 | **N1 question_card** (stand-in: `palace_print` in 7.0, labelled) | DIP in | The new card runs 6.1 s with no hold |
| 6.14 | `badges` 6.33–18.37 | D6 | 0.7 s hold with `hold_push` |
| 18.87 | `declaration_pieces` circle | **CUT** | Declaration rule; silence |
| 22.57 | `declaration_pieces` ledger | — | continues the reel |
| 40.20 | `23_ledger_off` | BAKED | |
| 46.00 | `map_quiet` in 7.41 | **DIS 0.6** | Hides the flat-to-relief jump. R13: make it one move. |
| 55.42 | `apology` | DIS 0.3 | |
| 61.68 | `question_level` | DIS 0.3 | |
| 68.40 | `co_window_push` | **DIS 0.5** | THROUGH back to the window (join 24) |
| 70.53 | `co_window_room` | BAKED | "Except the asking." |
| 77.42 | `maine_tease` | D6 | Tail 2.0, DIP to the end screen. R14: +1 s. |

**Length:** 12:30 (was 12:26). The longer tails add about 4 s.

### Render notes and new assets

**Kit (Blender; re-rendered in the new look anyway):**

- **R4 `pr_j04`:** keep the slow push-in going from 6 s to 18 s (it holds dead now). Same length.
- **R5 `map_pacific` + `map_oahu8`:** one continuous move: flat Pacific → rise → Oʻahu relief, with the lochs catching
  the light. About 8.3 s, starting at ch4 107.70.
- **R6 `lecture`:** 10 s instead of 4.6.
  - 0–1 s: the wide landing from `pr_j10`.
  - 1–7 s: the pointer climbs the chart (the redo plan's 2–3 drawings).
  - 7–10 s: the pointer at the top.
  - New in-points: 1.0 at 135.72, 2.2 at 144.75, 8.3 at 152.83.
- **R7 `map_dive`:** extend it to land in the harbor set's wide (as `11_dive` does at 8.0 s), then drift 1.5 s.
  About 7 s, replacing `11_dive` in both chapters.
- **R8 `harbor_sack`:** start on the harbor-wide framing that the dive ends on.
- **R10 `harbor_wipe`:** composite the comp17 matte, with landing behind the bow.
- **R11 `senate`:** hold the stack shot (3–6.5 s) 1 s longer.
- `church`, `committee`, `docks`, `govbuilding`, `pineapple`, `co_*` and `pr_*`: same timing.

**2D (after the margin re-render that's running; these change timings):**

- **R2 `03_palace_print`:** 1.5 s more of the tablets tipping at the end (11.1 s).
- **R3 `ch03_long_desk`:** 2 s more of sea drift at the end, matching `pr_j04` frame 0.
- **R9 `12_13_tariff_ends`:**
  - shorten the carried-sack intro to about 0.8 s, so it can start on screen;
  - land the horizon match on "Plantations boomed" (n 13.4) instead of 15.5;
  - match the sack's colour to `harbor_sack`'s olive.
- **R12 George III piece** (`declaration_pieces` 16.6–36.9): add 1.2 s.
- **R13 `23_ledger_off`:** its last frame must equal `map_quiet` at 7.41 s.
- **R14 `maine_tease`:** add 1 s.
- **"I yield" card:** quiet-palette ground instead of full coral (scene plan). Ellis to confirm.

**New assets:**

| | Asset | Length | Where |
|---|---|---|---|
| N1 | `question_card.mp4`: tablets drop and tip and never settle, no palace print | 12 s | ch4 38.67, ch9 0 |
| N2 | SOCIAL DARWINISM vocab card | 3 s | ch4 150.87 |
| N3 | EMPIRES · 1890 with only Britain inked | 5 s | ch4 33.99 |
| N4 | the 1895 rising, quiet palette: a period photo on the desk, "JANUARY 1895", slow push | 6.6 s | ch8 0 |
| N5 | the planters' version: an 1893 pro-annexation paper, swipe, Britain and Japan pins | 8.6 s | ch6 143.07 |
| N6 | the Blount Report title page, Cleveland tag, ending clear | 5.6 s | ch6 151.69 |
| N8 | *Hawaii's Story by Hawaii's Queen* (1898) title page | 2.5 s | ch8 43.0 |

The Stevens lower third needs compositing too: bake it into the 2D harbor comp, or add video overlays (c8).

---

## (c) Assembler features the plan needs

All of them are optional EDL fields. They default to today's behaviour, and today's assembler ignores them (checked:
the recut file runs through `--list` with `A.EDL` patched).

1. **`xfade` (shot, seconds; default 0 = hard cut).**
   - **What it does:** a dissolve from the previous shot into this one, **centred** on this shot's `at`. The outgoing
     shot is built `xfade/2` longer, taking frames from its clip (the tpad hold covers a short clip). The incoming
     shot is built `xfade/2` earlier: `cin − xfade/2·speed`, holding its first frame if `cin` would go below 0
     (`tpad=start_mode=clone`). Chapter length is unchanged.
   - **Build:**
     - group consecutive hard-cut shots into runs and `concat` each run;
     - chain the runs with `xfade=transition=fade:duration=X:offset=O`, where O is the run boundary minus X/2 in
       run-local time;
     - all shots are built with the same `fps`/`format`/`setsar`, so `xfade` accepts them.
   - Optional **`join: "drift"`** is the house "whip": 0.5 s, the incoming slides from +70 px to 0 and the outgoing
     from 0 to −70 px, `gblur` sigma 6→0 / 0→6, crossfaded (overlay with time expressions). Not used in this EDL;
     available.
2. **`hold_push` (shot, scale delta, for example 0.03).** Only over the **held tail**, once the clip runs out:
   - scale from 1.0 to 1+hold_push, ease-out cubic, centred: `scale=w='iw*(1+p*e)':h=…:eval=frame,crop=W:H`, with e
     the eased 0→1 over the hold;
   - a dead freeze becomes a slow breathing push;
   - `--list` should print `HOLD n.nn s` for any shot whose clip is shorter than its slot, so holds are seen before a
     render.
3. **`tail` (chapter, seconds).** If present, `dur = tl(last word end) + tail + fade_out`, and `post` is ignored. The
   recut sets both, so today's `post` gives the same lengths.
4. **`lift` (music cue, multiplier).** After the chapter's last word, the bed ramps from `vol` to `vol·lift` over 0.6 s,
   starting 0.3 s after the word ends, and holds until the cue's fade-out. Add this factor to the volume expression:
   `*(1+(lift-1)*clip((t-L0)/0.6,0,1))`, with L0 = last-word end + 0.3 − cue start. This is the Paper Bombs
   `TAIL_LIFT`.
5. **`carry_out` / `carry_in` (music cue, bool).**
   - One cue continues across a chapter join (ch 1→2, ch 5→6) with no fade at the boundary: skip the afade at that
     end.
   - `cue_in` for the `carry_in` cue can be computed as the earlier entry's `cue_in` + its chapter length (written out
     by hand in the recut for now).
   - Needs feature 6 to be seamless.
6. **Audio joined from PCM.** Keep each chapter's mixed `audio.wav`. Join video and audio separately: concat the wavs,
   then one `loudnorm` pass, then mux. Today each chapter is encoded to AAC and then concatenated, which adds codec
   priming at every join and can click under a carried cue.
7. **Frame-quantised boundaries.**
   - Compute every shot's start frame as `round(T·30)` on the chapter timeline, with each duration the difference
     between start frames. This fixes the image drift of about 2 frames by 4:10.
   - Also pass `-frames:v` rather than `-t` per shot.
8. **(Lower priority) video `overlays`.** `{"mp4": …, "at": …}` with alpha (`.mov` ProRes 4444 or a webm), placed like
   the PNG overlays: for the Stevens lower third.
9. **(Small) `--edl PATH`** for `--list` and builds, so alternative edit lists can be checked without code patches.
   Optionally **`bed: 13`** on a cue sets `vol = 10^((−18 − bed − LUFS)/20)` from `music/catalog.json`. The recut
   writes the numbers out.

---

## (d) To-do, in priority order

1. **Build features 1, 2, 3, 4 and 7** (dissolves, breathing holds, tail, lift, frame-quantised joins). These alone
   remove most of the sloppy feel. Then swap `EDL.recut.json` in and re-assemble at 720p.
2. **Re-check `quote_cards_2.mp4` and `quote_cards.mp4`** when the margin re-render finishes. The Dole card must sit at
   29.18–36.5 s and the throne-room card at 6–14 s, or the wrong cards play again (a2).
3. **Build features 5 and 6** (carried cues, PCM audio join), so cue A and cue D cross their chapter joins cleanly.
4. **N1 `question_card.mp4`.** It removes both REUSED stand-ins (ch 4 and ch 9) and their holds.
5. **Kit re-renders with timing changes:** R7 (dive lands in the harbor), R6 (`lecture` 10 s), R5 (one Pacific →
   Oʻahu move), R4 (`pr_j04` keeps moving), R10 (wipe matte), R8, R11.
6. **New 2D pieces:** N5 planters' version and N6 Blount Report (they remove the two slates), then N2 social Darwinism,
   N3 Britain, N8 the book title page, and N4 the ch 8 opening.
7. **2D timing tweaks** after the margin pass: R9 tariff carry, R2, R3, R12, R13, R14.
8. **Sound pass** (not cues): room tone under the dry ch 4 opening and ch 8 first half, the George III signature sound,
   the ship's bell and bugles, the voiced subscribe plug. Then feature 8 (Stevens lower third).
9. **After the 1080p renders,** run `freezedetect=n=0.002:d=1.5` on the new cut. Anything it finds that isn't a
   `hold_push` tail or a designed hold is a bug.

### Nov 25: placeholders filled (tools/desk_c.py)

- **N1** `question_card_ch04.mp4` / `question_card_ch09.mp4`: the two-tablet balance; it rocks and never settles (it
  settles only in `question_level`). Replaces both REUSED palace-print stand-ins.
- **N5 + N6** `planters_washington.mp4` (one piece, 14.2 s): the Annexation Club plate under "WHAT THE PLANTERS
  CLAIMED", a whip pan to the Pacific where Britain and Japan reach for Hawaiʻi (still labelled as their claim), then
  Washington: Cleveland's pin and James H. Blount's line to Honolulu (March 1893). Ends on the clear desk for the
  Cleveland card. Replaces both slates. No Blount Report scan was needed.
- **N4** `ch08_rising_1895.mp4`: Honolulu in relief from the episode heightmap; JANUARY 1895; the fights at Diamond Head
  (Jan 6), Mōʻiliʻili (Jan 7) and Mānoa (Jan 9) reach for ʻIolani Palace, then go grey on "failed".
- **N8** `ch08_title_1898.mp4`: the *Hawaii's Story* title page lands on the desk on "In 1898".
- All 720p test renders like the other desk pieces; re-render with the rest at 1080p.
