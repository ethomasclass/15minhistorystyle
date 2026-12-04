# Ep 3 rough cut: progress log

Tool: `draft_cut3.py` (a copy of Ep 2's `ep2/tools/draft_cut.py`, reworked; Ep 2's file untouched). One shot table per
chapter (`CUT`), overlays by chapter time (`OVER`), the running order with the brand beats (`ORDER`).
`python -X utf8 tools/draft_cut3.py plan` (shot list only) / no argument (build) / `clean` (delete the work folder).

## Dec 2, 2026: rough cut v1 (review cut, not the final edit)

**Rules used:** the timeline is the narration (ch01-ch16 WAVs end to end, plus `sub_mid.wav`). 2D pieces are placed by
cross-correlating their own narration with the chapter WAV, then muted; every 2D piece plays to its end (the narration
waits, cut in the quietest point of the nearest breath). Testimony cards come in at their VOICE_SLOTS time and hold to
their length (the voices aren't recorded: the slot is silent with the card up). 3D shots: the latest round of each
(`_r5` cold open, `_r2` ch 3 / ch 8 / ch 9 / ch 10-11 / ch 12, `_r2`/`_r3` ch 6-7, the only round for Kawit and ch 4-5),
placed by each scene's edit timing (`c0` = chapter time of the clip's frame 0: exact for ch 6-12, from the 178-wpm table's
"line starts vo s into the clip" for ch 3, Kawit and ch 4-5). Missing stretches get a dark slate naming the shot.
No music, no ambience, brand beats' own sound muted, hard cuts. 1280x720, 24 fps, H.264 + AAC.

**Choices made in the table (from EXPLAINERS_EP3 gaps 1-5 and the edit scripts):**
- Ch 1: 2 s black, bell2018 (first frame held 1.1 s so it ends on the crowd cut), crowd2018, the slip's 2018 half as a
  3 s silent insert (the wipe) before "The last time...", the 1901 pull-back played out (+2.5 s), breakfast, 1.5 s black,
  belfry_empty slowed to fill to the end of the chapter.
- Ch 3: K0 as a 1.8 s cut-in on "a small town on Manila Bay" (KAWIT_SHOTS), then back to the desk in sync.
  #14 decl_two_declarations is blocked: slate from "and it put the new country..." to "The American Navy".
- Ch 4: SH1 plays on to its glow (+2 s silence after "coal,") so the map's ember match follows it.
- Ch 7: the sub_mid line over a 6 s pre-roll of S3 (S3's first frame held 5 s) with sub_button.mov; the 1.4 s gap at
  10.72 with TWO DAYS EARLIER (ch67_edit).
- Ch 8: the 2.5 s breath before "The American answer" on B1 (ch8_edit); the term card's hold capped at 1 s before it;
  C2 as a 3 s insert at the head of the Riley slot (gap 3); C3 for 3 s after McDonald's slot.
- Ch 10: B1 from "Samar." (gap 4); the planned 5 s black (ch1011_edit).
- Ch 11: the Batangas map first, Z1 from "Bell ordered" (its move's start), Z2 in sync from "by Christmas Day" (gap 2).
- Ch 12: the crack holds 2 s past the last line, then decl_we_have and S1 (8.5 s) as silent inserts.
- Ch 15: slate for the opener (gap 1, no shot exists). K6 = `kawit_k6_ch15.mp4`.
- Order: ch 1, break, intro, title, ch 2 ... ch 6, break, [sub_mid], ch 7, break, content_note, ch 8 ... ch 10, break,
  ch 11 (no break: ex_toll dips to black), ch 12, break, ch 13, break, ch 14, break, ch 15, end screen (ch 16 VO).

**Checked:** the five testimony cards with a weak sync score (0.23-0.35: only 1-2 s of narration before their silent part)
were placed by their slot time, not their sound; their anchors land within 0.1 s of VOICE_SLOTS.

**Result v1:** `C:/15minhistory_renders/ep3/previews/cut/ep3_roughcut_v1.mp4`, 19:23.6 (1163.6 s), 1280x720 24 fps
H.264 + AAC, 189 MB (ffprobe OK: video 1163.50 s, audio 1163.57 s). Narration 920.7 s + 195.9 s of holds/inserts/testimony
+ 29.2 s brand beats + chapter tails. Beside it: `_shots.csv` (213 rows: time, source, in-point, what it covers),
`_EDL.md` (running order, slates, every gap, overlays), `_contact.jpg` (a frame every 20 s), `build_v1.log`.
Black scan: only the planned blacks (0:00 2 s, 0:30.9 1.5 s, 7:42.7 S4 0.8 s, 13:09.9 ch 10 5.1 s).
Slates: 2:46.7-2:51.0 (#14 decl_two_declarations), 17:17.9-17:24.3 (ch 15 opener). Work folder (716 MB) deleted.

**Why it runs ~19.4 min, not 17:** testimony cards hold 68 s (their 150-wpm estimates plus reading holds; the hearing
alone is 17 s), the 2D overruns add ~50 s at 0.2-2.5 s each, the cold open's own clock adds ~9 s, the end screen 10 s.

**Sync / review notes:**
- ch 3, ch 4-5 and Kawit 3D were timed at 178 wpm, not on the recorded VO: action beats can be 0.5-1 s off the words
  (K2's raise, K3's sun lands ~1 s late; K4's "It didn't come" water hold is cut by M1; CS1's chunk title runs 0.7 s into CS2).
- 3D frames held: bell2018 first frame 1.1 s (by design), S3 first frame 5 s under the sub_mid reminder (no pre-roll exists).
- Holds mid-sentence (in a breath, but noticeable): ch 4 after "coal," (+2 s, SH1's glow), ch 5 after "govern
  themselves," (+0.9 s), ch 10 after "Samar." (+0.8 s).
- `crack.mp4` still has the stand-in right half; `ch1011_crackR_r2.mp4` exists: re-run `crack.py --right` with it.
- Unused renders: `kawit_k6.mp4` (the ch 15 cut `k6_ch15` is used), animatics, older rounds.

## v2 (Dec 2): FIXES_V2 section A + Ellis's Suno cues

**Pipeline (resume from any step):**
1. `python -X utf8 tools/revoice_line.py try|splice <take>` (A10). First pass "Tsuh shee#1" (TSUH-shee); then Ellis
   changed it to SEE-shee: 9 takes of See-shee / See shee / Seeshee, the isolated name clip transcribed "see she" for all
   See-shee takes; **"See-shee#2" spliced** into ch09 at 37.54-45.78 s (atempo 1.058, levelled to the old span, chapter
   -18.1 LUFS, word timings unchanged; the sentence transcribes clean). Original: `public/audio/old/ch09_the_siege.take1.wav`
   (draft_cut3 anchors ch 9's 2D pieces on it). voice.py PRONOUNCE: `Cixi: See-shee`.
2. `python -X utf8 tools/draft_cut3.py` (VER v2) -> `ep3_roughcut_v2_vo.mp4` (narration only) + `_shots.csv`, `_EDL.md`,
   `_timeline.json` (brand beats, chapter sync maps). v1 is frozen in `draft_cut3_v1.py`.
3. `python -X utf8 tools/sfx_bed3.py stem v2` -> ambience + hits stems re-timed to the v2 CSV.
4. `python -X utf8 tools/mix3.py` -> music (one cue per chunk, click to click), logo clicks, the duck / EQ / master,
   phone check, join scan -> `ep3_roughcut_v2.mp4`, `_phone.mp4`, `_contact.jpg`, `ep3_mix_v2_report.txt`.

**Cut decisions (draft_cut3.py table):**
- Dead air (A7): `HOLD_CAP` 0.4 s. A 2D piece is cut where its last real event settles (frame-difference scan,
  `last_event()`, + 0.5 s; the slow desk push after it is not missed), then whatever still runs over is absorbed by
  speeding the end of its line (aim 1.2x, max 1.3x). Never a hold after a word that doesn't end a sentence (cap 0 there;
  sh1's mid-sentence hold after "coal," removed). Testimony slots (`slot=True`: Conley, hearing, Riley, Waller, Bell, Wu)
  and the 20 s end screen keep their full length (voices still to record).
- Breaths kept (1.5-2.5 s): opening black 1.5 (bell), the cold-open wipe (slip_2018 at 1.3x, 2.3 s), the ring-out black
  1.5, the "burn" breath 2.5 (ch 8 BV), TWO DAYS EARLIER 1.4 (ch 7), chapter ends ch 3 1.5 / ch 7 1.5 / ch 9 2.5 /
  ch 10 1.5 / ch 12 S1 3.0 / ch 14 desk_bells 1.9. decl_mark1/2/3 are short silent inserts at 1.3x (1.7-2.3 s).
- A4 cap_ceasefire cut. A5 decl_we_have cut, samar12 8.5 -> 3.0 s. A6 qc_mcdonald card under its line + 0.5 s, no C3.
  A8 qc_twain dropped, qc_twain_flag from "Mark Twain proposed" (the flag turns on "a new flag"), its last frame to Gompers.
  A9 K0 over the whole first line (5 s clip slowed to 7.1 s); desk_aguinaldo dropped (its narration IS that line).
- Ch 9 tail 5.9 -> 2.5 s: W4's door no longer runs on to its logo frame (192).
- Testimony voices (coordinator, later on Dec 2): v01-v10 laid into the slots (`tvoice=` on each card): first line 0.35 s
  after the narration stops, lines of the Rawlins/Hughes exchange 0.35 s apart, narration back 0.4 s after the last; each
  wav's trailing silence trimmed (last word + 0.08 s); same level as the narration (they ride in the _vo track, so the
  music/ambience duck follows them). Cards hold or are cut to cover the voice. Riley: C2's 3 s insert stays at the head
  of the slot, so the voice starts over C2 and the card covers its last 3.6 s. McDonald (V7) now a voiced slot at ch 8's end.

**Music (mix3.py):** chunk = click to click (click 0.45 s into break.mp4). Ch 1 rings out after its click until the intro
jingle starts; ch 2 starts where the jingle ends (under the title); ch 8 includes the content note; ch 11+12 one cue;
ch 15 runs through the end screen. Each cue: one beat-aligned splice found by band-spectrum match (keeps its own opening
and ending, the ending lands on the click), 1 s equal-power crossfade; level-matched to -24 LUFS by measured loudness,
EQ (HP 70, -3 dB 110 Hz, -2 dB 320 Hz, -2.5 dB 2.5 kHz), envelope duck 6.5 dB; clicks level-matched by their loudest
400 ms (break -21, intro jingle -17, title stamp -22), not ducked. Ally: A (Ally - 2) 0-47.68 s with a 6-beat repeat
inside it so the march lands on "at his house in the town of Kawit"; B (Ally - 1, the march) 0-14.47 s (ends on "It didn't
come"); C (Part C) from its 4.88 s beat to the click, 1 s crossfade. Report: `ep3_mix_v2_report.txt`.
Sound fixes in sfx_bed3.py: A1 opening = bell_strike_close (HP 110) + the deep sting low-passed 14 dB under;
A3 m3 cannons moved to HITS: -23 / -25 LUFS (+6 dB), a low boom layer and a 0.75 s darker echo, hits duck 3 dB (beds 4).

**Result v2 (Dec 2, ~20:15):** `ep3_roughcut_v2.mp4` 17:31.3 (1051.3 s; v1 19:23.6), 1280x720 24 fps, -14.1 LUFS, peak
-1.2 dBFS. `_phone.mp4` 640x360 (140k video, AAC 48k), 25.1 MB. Phone check: voice -24.5 dB, music under the voice -39.1 dB
(gap 14.6 dB), music in pauses -37.3 dB. Joins: no music drop-out except 0:43.9-0:47.7 (the intro beat: ch 1's cue ends
on its click, then the jingle; 1 s of near-silence before the jingle starts). Black scan: only the planned blacks.
Bug fixed on the way: a 0.06 s sync segment after a sped free insert (decl_mark3) asked for a frame past the clip's end,
encoded 0 frames and broke the concat timestamps (video 933.8 s): seg_cmd now clamps the in-point (holds the last frame).
work_v2/ (3.6 GB: segments, mix stems) is kept for a re-run; delete with `draft_cut3.py clean` when v2 is signed off.
To re-run everything: draft_cut3.py -> sfx_bed3.py stem v2 -> mix3.py.

## v3 (Dec 2): the 2D agent's v2 look + the 3D walk fixes

Tools: `draft_cut3.py` VER v3 (v2 frozen in `draft_cut3_v2.py`), `sfx_bed3.py stem v3`, `mix3.py` VER v3 (v2 frozen in
`mix3_v2.py`). Same three steps as v2.
- 2D: `S()` swaps in `renders/2d/v2/<piece>/<piece>.mp4` wherever one is listed in `v2/v2_pieces.csv` (41 pieces used;
  cap_ceasefire listed but stays cut; qc_twain_flag and the decl/ex pieces not in the list keep their v1 renders). v2
  pieces are fitted to their slots: never cut early or sped up; they hold their own short tail (<= 0.6 s), except after a
  word that doesn't end a sentence (no hold there).
- Testimony cards (v2 cards carry their take: "take from X s"): the card's frame 0 is set so its take starts 0.35 s after
  the narration stops (its narration lead plays under the line before); its own sound from the take start is laid as the
  voice (the separate v01-v10 takes are not laid where a card carries its own: all 7 do); the narration resumes as the
  card ends (~0.4 s after the take). McDonald now anchored on its slot (82.46 s). Riley: the C2 insert is gone (the card
  covers the whole slot). Hearing: the card's 3.3 s lead starts at ch8 54.85, so B3 (the burned-village shot) drops out.
- 3D: N2 = `ch67_n2_r4.mp4`; B1/B2 = `ch8_bv_r3.mp4` (same c0; sfx_bed3 SPLIT gets the r3 name).
- Opening: the empty belfry's wind (belfry_wind_loop, ambience level -1 dB) now runs from 1 s before the first logo click
  to 0.5 s into the intro jingle, so there's no near-silence between them.
- Ch 2's cue now comes in inside the intro's last quiet run (0:46.87), so silencedetect finds no gap anywhere.

**Result v3:** `ep3_roughcut_v3.mp4` 17:35.9 (1055.9 s; v2 17:31.3, v1 19:23.6), 1280x720, -14.2 LUFS, decoded peak -0.2 dBFS (limiter now 4x oversampled at 0.80: with the plain 0.85 a ch 10 sibilant decoded from AAC at +3.2 dBFS; v2 has the plain limiter); `_phone.mp4` 25.2 MB.
Phone check: voice -24.5 dB, music under the voice -39.1 dB (gap 14.6 dB), music in pauses -37.3 dB; one second at 3:44
(ch 4, Stepping Stones in a narration pause) has the music level with the voice. silencedetect: 0 runs. Joins clean.
Ally march lands 0.3 s after "at his house" (the 6-beat repeat in A rounds to the beat). Sped pieces left (not in the
v2 list): ex_luzon, ex_paris3, ex_to_china, crack, ledger3, decl_mark1/2/3, slip_2018 wipe.

## v4 (Dec 2): the re-rendered desk_boxers

Only change: `renders/2d/v2/desk_boxers/desk_boxers.mp4` re-rendered (14.80 s, slot 14.45 s); draft_cut3.py and mix3.py
set to VER v4 (v3 = the same files with VER 'v3'). It syncs at 1.00 from 9:49.09 and holds its own 0.21 s tail. Runtime
unchanged, 17:35.9. Phone check: gap 14.6 dB. silencedetect: 0 runs. `ep3_roughcut_v4.mp4`, `_phone.mp4` 25.2 MB,
`_shots.csv` (+ EDL, contact sheet, phone check).

## v5 (Dec 3): Senate rebuild, three comics (Ellis approved)

Frozen: `draft_cut3_v4.py`, `sfx_bed3_v4.py`, `mix3_v4.py` (v3/v4). draft_cut3.py / mix3.py VER v5; `sfx_bed3.py stem v5`.
- Senate: S1 = `ch67_s1_r4` (276 f, c0 85.40 as before), S3/S4 = `ch67_s3_r5` (305 f, c0 -1.0 as r3): clip frame 270
  (11.25 s) lands at ch 7 10.25, the onset of "needed" (10.26). Gavel: `sfx/gavel_spot.wav` (existing wooden tap, its
  transient 0.031 s in) as a HIT at 6:59.55, -25 LUFS, HP 120, hall echo cut to a ~0.5 s room tail. The old S1 gavel
  spot (1.4 s) is gone (r4 shows no strike). `ov_tally` overlay dropped from OVER[7].
- Clock pieces (new in draft_cut3): `pic='wc'` makes a shot's picture a piece that runs on its own clock (frame = output
  time since its frame 0) across shots and gaps; `cover_to=` lets it cover the head of the next shot.
- comic_otis: replaces desk_otis, frame 0 at ch 8 20.797 (= v4's 7:50.23), full clip (112 f = 4.667 s; the mp4's audio is
  4.686 s): hold after "dead." 0.84 s (was 0.26), everything after +0.58 s.
- comic_watercure: replaces C1, C1b and the Riley card: 8:49.59-9:09.94 (v4 8:49.01 + 0.58). The Riley slot is unchanged
  (6.73 s, the voice = the v2 card's own take, laid once; the card picture isn't used, the comic's mp4 sound is muted, its
  amb wav has no voice). desk_long_bow starts at src 0.07 (9:09.94).
- comic_zones: replaces Z3 dusk: 13:06.44, full 7.49 s, 1.50 s pause after "spread." (13:12.43-13:13.93);
  term_reconcentration src -0.03. The ch 11+12 cue's splice is at 14:02 (cue 1:48.6 -> 1:58.5), not in the pause: music
  under the pause -32 to -36 dBFS (no hole).
- Comic ambience: each `comic_*_amb.wav` laid from the piece's frame 0 over its rows at its own built level (-36.6 to
  -37.5 LUFS), 0.1 s fades at both edges, outside the 3D mask; ducked with the other beds.

**Result v5:** `ep3_roughcut_v5.mp4` 17:37.98 (1058.0 s; v4 17:35.9), -14.2 LUFS, decoded peak -0.25 dBFS; `_phone.mp4`
25.2 MB. Phone check: voice -24.5, music under voice -39.1 (gap 14.6 dB). silencedetect 0 runs; joins clean. Frames
around every swap checked (gavel strike frame on 6:59.6, otis text complete at 7:54.6, the water cure to 9:09.9, the zones
grave field before the term card).

## v6 (Dec 3): prepared, NOT built (waiting for the re-timed 2D pieces, decl_two_declarations and ch15_open_r2)

**Part A, the O'Brien beat (ch 8, after the Hughes exchange):**
- `tools/insert_lines.py` voiced "A corporal, Richard O'Brien, told the committee about a village on Panay in December
  1899." and "His captain called the story false." (same narrator/settings, neighbours as context). Scribe: both sentences
  transcribe exactly; isolated words heard "O'Brien", "panay", "18" + "99" (eighteen ninety-nine). Inserted into ch08 at
  57.75 s (digital silence): +9.45 s; gaps = the chapter's own (0.86 s [pause] before S1 and between, 0.30 s paragraph
  gap before "Some soldiers"); speech levelled to -18 LUFS (chapter -18.1). Word times from forced alignment; later words,
  pauses (hearing slot now before "A corporal, Richard"; new slot 64.19 s before "His captain called"; Riley 79.63) and
  tail_trim shifted. Original: `public/audio/old/ch08_the_war_nobody_named.take1.*`. Script: ch08 txt, SCRIPT.md (with the
  fact note) and VOICE_SLOTS.md (#11) updated.
- `qv2.py obrien`: qc_obrien, 21.76 s: narration lead 6.87 s, take from 7.22 s (v11_obrien), last take word 18.96 s, held
  2.8 s more so the card stays up under "His captain called the story false."; keys "white flag." / "shot down." in the
  testimony accent; illo_white_flag: the printed record (p. 2550) and a small white flag that lifts on "white flag" and
  stops stirring and sinks behind the edge on "shot down". Fact note kept in the CARDS entry. CSV row added:
  `qc_obrien,"testimony (qcard2, take from 7.22 s, take ends 18.96 s)",...`.
- draft_cut3: "take ends" in the CSV -> the narration comes back TV_OUT after the take (not at the card's end);
  `slot_at=` puts the slot inside the shot and the card stays up after it on its clock ('ob'). WC now starts on
  "Some soldiers also" (phrase, not a time); Riley 79.63, McDonald 91.91 (+9.45).
- Plan: hearing 8:35.10 (+14.04 s gap: the re-rendered 17.89 s card), O'Brien card 8:49.14-9:10.60 (take gap 11.52 s),
  water cure 9:10.60.

**Part B:** qc_hearing re-sync is automatic (gap from the card's real length). Ch 15 opener: `CH15_OPEN` =
ch15_open_r1.mp4 (inp 0.3) in place of the slate (16:00.26, 6.38 s); swap to r2 for the final. Ambience: BEDS `ch15_open`
-> bal2018_evening_loop (LUFS-matched main layer, spike-levelled, ducked like the others; not yet heard).
- A missing 2D piece now becomes a "PENDING" slate (S()): decl_two_declarations (another agent added it to the ch 3 table)
  shows as a 9.4 s slate in the plan until it lands.
- Plan total 17:58.51 (v5 17:37.98).

**v6 built (Dec 3):** the 2D agent's 12 re-timed / new pieces (decl_two_declarations, decl_consent, decl_question,
decl_he_has, decl_answer, decl_mark1-3, ex_paris3, ex_to_china, crack, ledger3) all at 1.0x via v2_pieces.csv; their
draft_cut3 edits (the #14 line, S() dropping speed for v2 free inserts) merged cleanly with the v6 edits (no PENDING
slate left). CH15_OPEN = ch15_open_r2. No piece is sped up any more: the cold-open wipe slip_2018 now plays 1.0x for its
full 3.0 s (a 3.0 s breath, was 2.3 s at 1.3x) and ex_luzon (no v2 version) is flagged v2=True: no hold, no speed, cut
at its line's end ("the main island,": mid-sentence), losing ~1 s of its tail.
**Result v6:** `ep3_roughcut_v6.mp4` 17:59.75 (1079.75 s; v5 17:37.98), `_phone.mp4` 25.8 MB, -14.2 LUFS. Phone check:
voice -24.5, music under voice -39.2 (gap 14.7 dB); worst second now 1.5 dB at 15:31. silencedetect 0; joins clean.
Times: hearing 8:34.12 (slot 14.04 s), O'Brien card 8:50.47-9:11.93 (take slot 8:57.39, 11.52 s), water cure 9:11.93,
decl_two_declarations 2:34.43, decl_he_has 14:09.91, decl_answer 16:46.29, ch 15 opener 16:01.62-16:07.99.
Evening bed: spike-levelled loop still peaks +16 dB over its median in 50 ms windows; in the 6.4 s used, the loudest
event is +10 dB over the bed (1.3 s into the opener) at -34.5 dBFS ducked, ~16 dB under the voice. Not heard.

## v7 (Dec 3): Conley and Hughes re-voiced, CS1/CS2 rounds, ch 15 opener r3

Frozen: `draft_cut3_v6.py`, `mix3_v6.py`. VER v7. Swaps: CS1 = ch45_cs1_r2 (156 f, c0 -1.08 as before), CS2 =
ch45_cs2_r3 (173 f, vo 1.2 as before), CH15_OPEN = ch15_open_r3. qc_conley (7.52 s) and qc_hearing (17.45 s) re-sync
from their real lengths and CSV take starts (2.06 / 3.28 s): Conley slot 4.83 -> 4.93 s, hearing 14.04 -> 13.61 s.
**Result v7:** `ep3_roughcut_v7.mp4` 17:59.37 (1079.4 s; v6 17:59.75), `_phone.mp4` 25.8 MB, -14.2 LUFS; phone gap
14.7 dB; silencedetect 0; joins clean. Times: CS1 3:22.21, CS2 3:24.64-3:28.44, Conley card 7:58.45 (take 8:00.29),
hearing 8:34.22 (take slot 8:36.53-8:50.14), ch 15 opener 16:01.29-16:07.66. Levels and frames checked around each.

## FINAL (Dec 3-4): v7 at 1920x1080 (Ellis approved v7)

Frozen: `draft_cut3_v7.py`, `mix3_v7.py`, `sfx_bed3_v7.py`, `gavel2d_r6.py`. VER `final` in draft_cut3.py / mix3.py;
`sfx_bed3.py stem final` (with `NARR_LUFS=-18.2`, v7's measured reference). Everything lands in
`C:\15minhistory_renders\ep3\finals\`.
1. `python -X utf8 tools/finals3d.py full` (style repo tools): all 52 3D clips re-rendered at 100 % with each preview's
   switches/env/frame range -> `<preview>_1080.mp4` beside it (resumable, `render_log.md`). `finals3d_cmp.py` compares
   each with its preview frame by frame.
2. `draft_cut3.py` (final): the plan runs on the preview clips (so the table, syncs, timings are v7's: CSV identical to
   v7's apart from the `_1080` names, total 17:59.37); `hd()` swaps in the 1080 picture at encode; 1920x1080 segments
   crf 12, picture crf 16 slow High; voice WAV 32-bit float (soxr). -> `ep3_final_vo.mp4`, `_shots.csv`, `_EDL.md`,
   `_contact.jpg`, `_timeline.json` (+ `voice_wav`).
3. `sfx_bed3.py stem final` -> stems bit-identical to v7's.
4. `mix3.py` (final): voice from the WAV (not the AAC), 10 ms edge fades, limiter latency compensated, 24-bit master
   `ep3_final_master.wav`, AAC 320k cutoff 20 kHz -> `ep3_final_1080.mp4`, `ep3_final_phone.mp4` (25.7 MB).
5. `audio_qa3.py` -> `audio_qa.md` + `audio_qa/`: -14.2 LUFS, -1.7 dBTP after AAC, no clips, no join clicks, phone gap 14.7 dB.
work_final/ (11 GB segments) can go with `draft_cut3.py clean` once the final is signed off.
