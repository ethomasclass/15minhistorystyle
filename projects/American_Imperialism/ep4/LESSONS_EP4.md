# Ep 4 lessons: "America's Backyard" (the series finale)

Written Dec 13, 2026, after master v1 and Ellis's notes on it. It replaces `LESSONS_EP4_SOFAR.md` (Dec 4): everything in
that file is in Part 2 below, and the file is deleted.

- P = `C:\15minhistorystyle\projects\American_Imperialism`; repo = `C:\Imperialism-Video\.claude\worktrees\episode-4-imperialism-efb156`.
- Part 1 is the whole-episode retrospective. Part 2 is the Dec 4 look-dev audit, the pre-flight checklist, the lighting
  recipes and the Flow lessons, kept as written then (section numbers in Part 2 refer to Part 2).
- Sources: `FINISH_BRIEF_DEC12.md`, `STATUS_DEC4.md`, `PLAN_EP4.md`, `SOUND_EP4.md`, `build/CUT_STATUS.md`,
  `build/clips3d.md`, `flow/FLOW_LOG.md`, `voice_auditions/README.md`, the repo's `ep4/blender/NOTES_*.md`, the headers of
  `ep4/tools/*_final.sh`, `finals_all.sh`, `landing.sh`, and P's `ep4/tools/draft_cut4.py`, `mix4.py`, `sfx_bed4.py`,
  `master_qa4.py`.
- The how-to version of these rules is in `../PRODUCTION_PLAYBOOK.md` (marked "(Ep 4)"). What to reuse for a new series:
  `SERIES_WRAP.md`.

---

# Part 1: the retrospective

## 1. The episode in numbers

| What | Number |
|---|---|
| Runtime | Planned about 15 min (`PLAN_EP4.md`). Master v1: **17:04** (1024 s), 1080p24 |
| Narration | 13 chapters plus sub_mid, 12:43 after the 1.10 atempo stretch. Testimony: 11 lines (Wilson, Roosevelt, Dottin, Péralte, Butler) |
| 3D | 11 set groups (1, 2, 3, 4/5, 6, 6b, 7, 8, 9, 10, 11) plus a 12-model vehicle and ship kit. 54 final clips; 52 3D rows in the master |
| 2D | 88 pieces planned (`EXPLAINERS_EP4.md`), 11 kinetic quote cards, a 5-panel Flow comic (Péralte), halftone portraits |
| Cuts | v1, v2 (16:51, QA pass 1), v3 (17:04, QA pass 2), v4 = master v1 (3D from finals only) |
| Master v1 | -14.2 LUFS, true peak -1.6 dBTP, LRA 5.9; QA passed (`build/CUT_STATUS.md`) |
| Sound | 13 music cues, all reused from Eps 1-3; 26 new SFX made, 28 copied from Ep 3 |
| Finals | `finals_all.sh` ran Dec 13 from about 04:10 to 10:25 UTC (54 clips), SET 9 by its own script after its approval |

## 2. What worked

### Many set agents, one Blender
- Up to four builder agents ran at once, each on its own set, with its own runner, preview folder, log folder, status
  file (`scenes/<set>_STATUS.md`) and notes (`ep4/blender/NOTES_<set>.md`).
- **One Blender at a time through an atomic lock file:** `C:\15minhistory_renders\ep4\BLENDER.lock`.
  - Taken with an atomic create (`set -o noclobber; echo "<set> <PID>" > LOCK`); the runner waits while it exists.
  - Held **per shot** (or per stills batch), never for a whole set, so four builders take turns.
  - Released on every exit path (`trap ... EXIT`).
  - After taking it, the runner still waits for any stray `blender.exe` (PowerShell `Get-CimInstance` or `Get-Process`,
    never `tasklist`).
  - Never delete another agent's lock unless its PID is dead and no Blender runs. Never edit a `.sh` while it runs.
  - Pattern: `ep4/tools/set06.sh`, `set06b.sh`, `landing.sh`. It replaced the Dec 4 `tasklist` wait, which could let
    two waiters start at once (Part 2, section 6).
- **Shared kits are frozen.** Nobody edits `render/cards_hook.py`, `ep3/blender/look_v2.py`, `set11_kit.py` or
  `vehicles_kit.py`. A set that wants a kit's function copies it (`set06_kit.py` copies the landing kit) or lifts it by
  `ast` without running the kit (SET 6b and SET 9 take `build_sky`, `cloud`, `cloud_mat`, `sea` from `landing_kit.py`).
- Round files that override functions (`set04_r4.py`, `set04_r5.py`, `set06_r2.py`) let a polish round run without
  breaking the earlier round (`R1=1` still renders SET 6 r1).

### Stills first, approved before motion
- Every round starts with stills: the first and last body frame of every shot at 50 %, 32 samples, and a **contact
  sheet** with the value numbers on each tile (`set06b_stills.sh`, `landing_contact.py`).
- The builder runs the pre-flight and pastes the numbers into `NOTES_<set>.md`. The coordinator ("main") reviews the
  sheet. Only then motion previews (50 %, 24 fps), then frame strips of the mp4 itself, then finals after the cut is
  approved.
- **Pre-flight numbers that every set had to pass:**
  - Value check: range (P98 - P2) **at least 0.55**. Day shots: **P98 at least 0.70, median 0.35-0.60**. Interior:
    median 0.15-0.30 with P98 at least 0.65.
  - **Silhouette test:** each hero machine, ship or building filled black at **120 px wide** must read as what it is
    (`vehicles_turntable.sh` builds the sheet).
  - **Camera clearance:** at the first and last body frame, ray-cast from the lens through the centre and the four
    corners; nothing within 0.3 m unless it is a named foreground prop (`ep4/blender/preflight_cam.py`).
  - **Sprite heads 7.0-7.8**, bare head, measured by `ep3/tools/head_fix.py` and written in the status file.
  - The rest of the checklist (orientation audit, walk strips, crowd census, the environment check, side by side with
    the bar) is in Part 2, section 2.
- A sheet without numbers went back. Coordinators accepted a small miss only by name (SET 6b's s6b_01 last frame at
  range 0.53).

### The quality bar rose mid-episode, and it was written down
- The bar at the start was Ep 3's ch 4-5 (`C:\15minhistory_renders\ep3\previews\ch45\ch45_contact.jpg`).
- Mid-episode (Dec 12) the coordinator raised it. Sets came back "below the bar" for **blank skies, flat water and bare
  planes** (bare green hills, pale empty concrete, flat sand). Two things became required:
  1. **A designed sky with layered cream cumulus**, from the SET 7/8/10 landing kit (`landing_kit.py`: `build_sky`,
     `cloud`, `cloud_mat`; cloud cards from `ep4/tools/landing_textures.py`). SET 6 r2, SET 6b r4-r6 and SET 9 all took it.
  2. **Low, backlit, motivated light.** SET 9 went from "flat noon on a beige floor" (main's r6 review) to a low
     late-afternoon sun at 14-15 degrees, three-quarter behind the column, gold emissive dust cards and long shadows
     toward the lens. SET 1's first shot is three-quarter backlit. SET 6b moved its sun so the hulls' lens side is lit.
- Main's SET 6 r2 review is a good model of a "below the bar" note (verbatim in `NOTES_set06.md`): "Bare green hills:
  jungle masses and clumps, varied trees, cut-bank scars. Concrete is pale and empty..." Each line names the fault and
  the fix.

### Restaging when a pose reads wrong
- SET 3 (Colón): the Colombian soldiers' drawn shield-the-eyes cells read as **a salute to the U.S. ship**. The fix was
  staging, not drawing: `ep4/tools/set23_flinch.py` made "flinch" cells (head turned away, forearm low across the
  eyes). A raised forearm seen from behind still read as a salute, so men seen from behind turn away instead.
- Same family of fault from SET 11 (Part 2, section 1): chairs facing the wrong way, a pen page upside down, a "dainty"
  grip. Ask what the viewer reads, not what was drawn.

### Finals scripts and the clip hand-off
- **Each set writes its own `ep4/tools/<set>_final.sh`** while it builds, and does not run it:
  - every shot at 1920x1080, 24 fps, H.264 crf 15, yuv420p, 32 samples (48 on swap frames; the landing sets use 64);
  - output `C:\15minhistory_renders\ep4\finals\<clip>_1080.mp4`, with the 1 s handles;
  - **resumable**: a clip whose mp4 already has the right frame count (read from the set's `_edit.py`) is skipped, and a
    half-rendered frame folder is continued;
  - one clip's frames on disk at a time, **deleted only after ffprobe confirms the frame count**, by literal path;
  - **stops under 9 GB free** on C: (`landing.sh`: under 8000 MB);
  - takes the Blender lock per shot.
- **Each set appends its own rows to `P\ep4\build\clips3d.md`:** clip, frames, body in/out (seconds in the clip),
  chapter, the chapter time it covers, the words under it, and a note: the events with their body times (the flag
  breaks out on "up" at body 1.3 s) and **the holds it needs** ("wordless, hold needed", "anything past body 1.66 s needs
  an opened hold").
- **`ep4/tools/finals_all.sh`** runs the approved sets one after another after the cut is approved, with a disk check
  before each and a log (`finals\finals_all.log`). It is resumable: run it again if it stops.

### The edit flow
- Draft cuts v1 to v3, each followed by a QA pass (`audio_qa4.py`, `read_qa4.py`, frames of every changed moment).
- **Previews drop in by filename.** `draft_cut4.py`'s `C3D()` takes the newest `s07_01.mp4`, `set07_s07_01.mp4` or
  `..._r2.mp4` under `previews\`. A missing clip is a labelled slate. No table edit.
- **Holds opened for wordless 3D moments**, from the clips3d.md notes. **The coordinator decides the length**: the
  builder of SET 1 asked for 15.5 s of storm; the cut gave it 8 s. The locks got a 7.5 s silent hold.
- **The 1080p master is built from finals only:** `draft_cut4.py v4 master`, `sfx_bed4.py stem v4 master`,
  `mix4.py v4 master`, outputs in `C:\15minhistory_renders\ep4\master\`.
- **Automated master QA** (`master_qa4.py` plus the mix report):
  - ffprobe: codec, size, frame rate, duration against the EDL;
  - black frames (blackdetect) anywhere: only the intended blacks may show;
  - duplicate frames across each cut;
  - every 3D row: SSIM of the master frame against the preview cut at the same time (the right shot, the right frame);
  - a softness scan: the detail ratio of each 3D frame against itself through 960x540 and back (about 1.0 means a
    preview was upscaled instead of a final);
  - loudness and true peak (-14 LUFS target, -1 dBTP ceiling) from the mix report and `audio_qa4.py`.
  - Safe area was checked by eye on the 2D pieces in the QA passes (city names inside the safe box, labels clear of
    portraits), not by a script.

### Sound and voices
- **Music only from cues already on disk** (Ep 1-3 Suno cues; `SOUND_EP4.md`), each used once, fitted to its span by
  removing or repeating whole beats at the best-matching point, never by fading early. The weakest joins are listed by
  match score for a listen.
- **No music under testimony** (Dottin, Péralte), and none under the cold open, the locks hold, SIX MONTHS LATER, the
  2 s after the circle and ch 11.
- **Voices:** Wilson and Roosevelt are Ellis's ElevenLabs **Voice Design** voices. The other testimony voices came from
  **auditions**: three library voices per speaker, a reel with a beep before each, Ellis picks (`voice_auditions/README.md`).
  Every take checked word by word with Scribe.
- Narration: the series voice (eleven_v4_turbo), sped up after recording with ffmpeg atempo 1.10, word timings rescaled.
- Water beds are distant and moving (`storm_sea_loop` was rebuilt from two takes because one sounded close).

### Coordination
- **The finish brief** (`FINISH_BRIEF_DEC12.md`): one page every agent reads first, in three parts: settled decisions
  (do not re-ask), standing rules, review and finals. It ended the re-asking and let four builders and an edit agent
  run in parallel. `SERIES_WRAP.md` and the playbook treat it as the template.
- A coordinator state log (`STATUS_DEC4.md`, bottom) with each agent's id and next step, so any agent can be resumed by
  message after a stop.

## 3. What cost time
- **Rounds per set.** SET 9 reached r10, SET 6b r6, SET 4/5 r5, SET 1 r4. Most rounds answered the raised bar (sky,
  light, fuller frames) rather than new notes.
- **Culebra (SET 4/5):** motion round 1 rendered from r2 and deleted; r3 added objects when the problem was light; r4
  went dark. See Part 2, section 3.
- **Building on estimates.** The 2D slot times were keyed to script draft 1: 17 desk pieces and 19 maps had to be
  re-keyed after draft 2 was recorded. Shot lengths in the specs were estimates too; every set re-timed to `words.json`.
- **Looks Ellis did not want:** Flow duotone portraits (redone as Ep 3 halftone cutouts from real photos) and a
  code-drawn Péralte comic (redone as Flow panels). Both were in memory afterwards; brief them up front.
- **Flow:** the tab froze after about 20 generations; the 2K upscale failed for days (1K cells had to be re-downloaded
  later); round 3 of the Haiti sprites cost as much as rounds 1 and 2.
- **Runtime:** 17:04 against a plan of about 15:00. Opened holds and held 2D cards add up.
- **Master v1 sound notes** (section 4): three fixes and a master v2, all in sound.

## 4. Ellis's master v1 notes (all sound) and the rules they made
1. **A buzzing cue head.** The head of the "Gate Open" cue (Ep 2) holds a sustained narrowband tone (about 371-394 Hz).
   Over a quiet shot (the doors, the brand break) it read as a mosquito. Fix: the cue's gain down 8 dB (`mix4.py` GAIN);
   the same scan found a 416-467 Hz tone in "The Question (3)", now given a slow entry.
   **Rule: scan every cue head for sustained narrowband tones before laying it under quiet picture.**
2. **A silent sound source.** The mosquito card (`desk_mosquito`) had no sound. Fix: `mosquito_pass_spot` while the
   mosquito is on screen (`sfx_bed4.py`). **Rule: a 2D illustration of a sound source gets that sound.**
3. **A stray room tone.** The Haitian legislature's empty-hall loop (birds, shutters, creaks) was reused as "never
   digital silence" filler under unrelated 2D cards (Péralte). It read as a stray ambience and ran past the scene. Fix: a
   neutral air floor made in code (pink noise, 120 Hz-1.2 kHz, steady, 20 dB under the room tone) under the Péralte
   desk and quote; the black after his comic stays clean; a bed after a black starts on its cut.
   **Rule: filler room tone is neutral and near-inaudible, and every bed ends with its scene.**
4. **Result:** master v2 (`C:\15minhistory_renders\ep4\master\ep4_master_v2.mp4`, 17:04) has all three fixes; the picture is v1's, copied.
   Left open: with the room tone gone, the Péralte comic's own bed has short digital-silence gaps (14:36.8, 14:42.8,
   14:55.9-14:57.5). Lay the air floor under it if they read as dropouts. **Rule: after removing a bed, scan for new silent gaps.**

## 5. Rules to keep
1. One Blender at a time through an atomic lock file, held per shot, released on every exit.
2. Shared kits are frozen; copy or lift functions, never edit a kit another set uses.
3. Stills and a contact sheet with numbers before any motion; the coordinator approves the stills.
4. Pre-flight before anyone looks: range at least 0.55; day P98 at least 0.70 and median 0.35-0.60; the 120 px
   silhouette; camera clearance; heads 7.0-7.8.
5. A designed sky with layered cream cumulus and low, backlit, motivated light are part of the bar. No blank skies, flat
   water or bare planes.
6. If a pose can be read wrong (a salute, an upside-down page), restage it.
7. Every set ships a resumable `<set>_final.sh` and its clips3d.md rows; nothing renders at 1080p until the cut is approved.
8. Holds for wordless 3D are opened in the edit, and the coordinator sets their length.
9. The master is built from finals only and passes the automated QA before Ellis sees it.
10. Music only from owned cues; none under testimony; scan cue heads for narrowband tones.
11. A drawn sound source gets its sound; filler room tone is neutral, near-inaudible and ends with its scene.
12. Brief Ellis's look rules up front (halftone portraits, Flow comics, documents as vector cards).
13. Usage: check at every milestone; agents stop at the weekly cap in their brief (70 % in the finish push; the default
    is 80 %, agents 78 %) and save state when the 5-hour window passes 90 %, ending with a resume line. Work resumes
    after the reset from the status files.
14. Disk: about 20 GB free on C: during the finish. Frames for one clip at a time, deleted after ffprobe; stop under
    8-9 GB. Never D:, never git for renders.

## 6. What a human or the coordinator must still check
Agents left these unchecked. They are not optional.
- **Listening.** No agent can listen. Someone must hear: every cue head and join (the weakest by match score: Heist loop,
  Back to the Question, Jingo), every bed under a 2D piece, the room tone, the testimony takes, and the names Ellis was
  asked to check (Péralte, Bunau-Varilla, Ancon, Mobile). All three master v1 notes were things only a listener catches.
- **1080p and full speed.** Builders judged 50 % previews and frame strips. Nobody watched the finals at 1080p in real
  time (`NOTES_set03.md`: "1080p frames and full-speed playback not checked"). `master_qa4.py` only proves the right,
  sharp frame is there.
- **The open lists in the notes.** For example: s09_03 range under 0.55; the SET 7 climbers' fists miss the grab iron;
  a tone break on the warship's hull in s03_03; TOP and silhouette audits not run for SET 6b and SET 9 after their last
  restaging.
- **Known sound gaps in master v1:** no searchlight sound (none in the library), the flag rope not synced to the pull.
- **Ellis's own calls:** title, thumbnail, the end card against YouTube's elements.

---

# Part 2: the Dec 4 look-dev audit (carried over from LESSONS_EP4_SOFAR.md)

Written Dec 4, 2026, after SET 11 (Haiti chamber) round 3 was approved and SET 4/5 (Culebra Cut) reached round 4.
- Sources then: `ep4/blender/NOTES_set11.md`, `NOTES_set04.md`, `NOTES_set06.md` (repo); `P\ep4\flow\FLOW_LOG.md`;
  `P\ep3\LOOKDEV_AUDIT.md`; `ep3/blender/NOTES_ch45.md`; the contact sheets in `C:\15minhistory_renders\ep4\previews\`.
- The brief built from it: `scenes/BUILD_BRIEF_EP4_v2.md`.
- What was looked at: `set11_contact_r1.jpg` and `r3`, `set04_contact_r3.jpg` and `r4`, `ch45_contact.jpg`, and one frame
  each of `ch45_cs2_r3.mp4`, `set11_s11_07.mp4`, `set11_s11_16.mp4`. Stills only, not motion. The value numbers in
  section 3 were measured on contact-sheet tiles (small JPEGs), so read them as +-0.03.

### 1. Root causes, not symptoms

Every Ellis note so far was something a builder could have seen first. The pattern: **the builder checked that the
thing was built, not that it was right from the viewer's seat.** Seven of the nine notes are orientation, proportion or
value faults that a two-minute check catches.

| # | Ellis's note | Why it happened | The check that would have caught it |
|---|---|---|---|
| 1 | "walking at start seems shaky and flickery" | Five causes stacked (NOTES_set11 r3 item 1): (a) each cell was centred on its cropped bounding box, which moves as the legs swing, so the body jumped ~4 % of frame width per drawing; (b) the officer's F1g frame 1 had plain boots (a Flow edit) against laced boots in frames 2-3; (c) the root stepped on twos while the camera moved on ones; (d) HASHED alpha re-rolls its noise each frame on card edges and shadows; (e) breathing scale on walkers | **Walk strip** (checklist C). Twelve consecutive frames, cropped on the walker, with a line through the torso: the torso must not move sideways between drawings. Plus a **cycle sheet**: the cycle's cells side by side at one size, checked for costume changes (boots, belts, props). sprite_tester showed the legs alternate; it did not show the anchor or the boots |
| 2 | "Hand holding the paper looks dainty and not correct" | The insert prompt asked for a "pinch grip" on a folded paper, sized so a 3D prop could hang from it. Nobody asked what a Marine officer's hand carrying an order looks like. Inserts also skipped the concept gate that characters go through: `h_inserts_1917` went straight from Flow into the scene | **Insert concepts go to Ellis like character concepts.** In the prompt, describe the grip as an action by that person ("thumb on top, all four fingers wrapped, full grip, big weathered hand"), never as a prop fitting. The builder holds a real sheet of paper the same way before prompting |
| 3 | "more variety of lawmaker sprites" | The plan gave the house one set with two men. Man B had no seated or rising cells, so the seated house was man A mirrored. The planned fix (a blue tint for B) did nothing, because `cardlight` reads the sprite texture directly and ignores an object tint | **Crowd census** (checklist E): for each crowd shot, count the distinct drawn men among figures over 80 px tall at 50 %. A room of 40 needs 5 or more. Variants must be different textures (new Flow art, or `worker_variants.py` style recolours written to their own set folders), never tints |
| 4 | "Seats are facing wrong way in some places" | A sign error in the chair yaw: every chair faced away from the dais. The r1 cameras looked over the chair backs toward the dais, where a reversed chair still reads as a chair | **Orientation audit** (checklist A): a top-down render with an arrow on every object that has a front, plus an assert in code that `front . (target - position) > 0` |
| 5 | "hand writing on paper shot seems upside down?" | The pen art was drawn from the far side of the desk (the page upright for a viewer opposite the writer), then shot from an arbitrary side. The first take also had a khaki sleeve (the officer's) on a lawmaker's hand | In every insert prompt and shot, state **whose side the camera is on**: "seen from the writer's side: the hand enters from the bottom edge, the text is upright for the camera". Orientation audit, line 4: every page, sign and flag reads upright and unmirrored |
| 6 | Fanlight rays "protruding from bottom half" | The rays were built as full diameters (hub through to the opposite rim) instead of radii in the upper half disc. At contact-sheet size the fanlights are 30 px wide, so nobody saw it | **Motif crops** (checklist A, line 5): one 100 % crop of each repeated element (window, fanlight, chair, door, lamp, wheel) beside the same element in the plate. A repeated motif repeats its mistake 12 times |
| 7 | "building exterior seems plain and not in a real environment" | The plate (A3) was straight-on, so the build was one facade on a flat sand plane with cone mountains. All the detail budget went on the interior. The plan's "no big flat fills" rule had no per-shot test | **Environment reality check** (checklist F): seven yes/no questions (ground, neighbours, street, people, vegetation variety, layered distance, sky). r1's exterior fails six of seven |
| 8 | Culebra r3: "more dramatic, better lighting" | Sun at 42 degrees, warm, with one uniform warm haze over the whole Cut. Result: no darks and no lights. Measured on the r3 sheet, the Cut tiles span only 0.25-0.47 of the tonal range (2nd to 98th percentile), against 0.67 for ch 4-5 CS2 and 0.70-0.77 for the pay car in the same sheet. Everything is one orange hue. The r3 polish round added objects (rocks, trains, shovels), not light | **Value check** (checklist D): greyscale thumbnail plus three percentiles per still. Under 0.55 range = flat, relight before adding detail |
| 9 | Culebra r3: "better shapes of trains and things like that" | The ships each had a Flow side-view plate (`sv_*`). The locomotive, flats and steam shovel had none, and the Cut plate (B1) drew the shovels wrong (crawler tracks). So they were built from memory as boxes: a red cab, a small cylinder | **Silhouette test** (checklist B): the machine filled black on white at 120 px wide beside the archival photo's silhouette. If it does not read as "1910 steam locomotive" in black, more rivets will not help. Every hero machine needs a side-view reference before modelling |
| 10 | Flow round with faceless concepts | The prompt said "featureless or simple faces". The rule "no likeness of real people" was stretched to cover anonymous characters | A fixed face line in every character prompt (section 5), and a prompt lint: no character prompt goes out without the face line and the proportion line |
| 11 | Big-headed sets (6-6.5 heads) | Four separate causes in FLOW_LOG: (a) two rows of figures on a sheet halve the figure height and Flow enlarges heads (sailor98 take 1: 4.5-5 heads); (b) PG_T1 plus a single-figure reference filled 85 % of the frame and gave 5.5-5.8 heads for lawmakers C and D; (c) bare-headed cheering poses get bigger heads (sailor1907 P2: 6.6); (d) heads were measured two ways (to the hat top in FLOW_LOG, bare-head by `head_fix.py`), so the same lawmakers are logged as 6.0-6.5 in one file and 7.4-7.8 in the other | One measure only: `ep3/tools/head_fix.py`, bare head, at cut time, written into the set's status line. Gate: 7.0-7.8. Outside it, fix (head_fix scale) or redraw before any scene uses the set |

Ellis also said of SET 11: **"I like the overall cinematic approach though."** Keep: inserts, the follow shot from
behind, silhouettes in a lit doorway, light shafts, the reverse wide, the door closing from inside.

#### Three faults the builders found themselves (worth the same checks)
- **Camera inside geometry.** s04_02 r4 rendered from inside the third flat car after the tender lengthened the train
  (both r4 tiles are a brown blur). r1 had the camera inside the west wall; Ep 3 MB1 was inside a deckhouse. This is
  the most repeated fault in the series. Check: at the first and last frame, ray-cast from the camera to its aim point
  and to the four frame corners at 0.5 m; nothing within 0.3 m of the lens unless it is a named foreground prop.
- **A light that does nothing.** s11_03's door light pointed away from the room; the r1 sky panels blocked the sun
  (legacy EEVEE ignores `visible_shadow`; use `shadow_method = 'NONE'` on glow panels, glass and motes). Check: render
  one still with each key light soloed.
- **Motion rendered before the stills passed.** Culebra motion round 1 (8 clips) was rendered from r2 and deleted on
  the coordinator's note. Rule: no motion until the stills pass the pre-flight and the coordinator has seen them.

---

### 2. Pre-flight checklist (run before anything goes to Ellis)

About 15 minutes per set. The builder pastes the results into the set's `NOTES_<set>.md` under "Pre-flight rN", with
the numbers. A line that fails is fixed or reported as open; it is never left out.

**A. Orientation audit (3 min).** One top-down orthographic still of the set with a 1 m arrow on every object that has
a front, and the cameras drawn as cones.
1. Seats, benches and desks face their focus (dais, stage, window).
2. Doors hinge and swing the way people walk through them. Vehicles face their direction of travel, on their track.
3. Cards: the logged bearing in frame matches the drawing used (no face shown for back-only characters).
4. Pages, signs, flags and lettering are upright and unmirrored **from the camera's side**. For inserts, write whose
   side the camera is on.
5. Motif crops: one 100 % crop per repeated element beside the plate.
6. Camera clearance at the first and last frame (ray-cast, 0.3 m).

**B. Silhouette test (2 min).** Each hero object (vehicle, machine, ship, building) rendered black on white, 120 px
wide, beside its reference photo's silhouette. It must be named correctly by someone who has not seen the set. Also the
subject card in each shot: its outline must not merge with what is behind it (if it does, move the light or the camera,
not the rim strength).

**C. Sprites (3 min per new set).**
1. Heads: `head_fix.py` bare-head measure for every set; 7.0-7.8; the number goes in the status file.
2. Walk strip: `python ep4/tools/set11_strip.py <out.jpg> 1 <shot>` cropped to the walker, 12 consecutive frames.
   The torso stays on one line; feet plant; no costume change between cells.
3. Anchors written (`ep4/tools/set11_anchors.py <sets>`): head-and-torso centroid, never the bounding box.
4. Card alpha is CLIP, not HASHED. No breathing scale on walkers. Walks along the lens step on ones.
5. Every hand that holds something: the grip is a full grip; the prop is the right size against the hand.

**D. Lighting value check (2 min).** For each first-frame still:
```python
# python value_check.py still1.png still2.png ...
import sys, numpy as np
from PIL import Image
for f in sys.argv[1:]:
    a = np.asarray(Image.open(f).convert('L'), dtype=float) / 255
    lo, mid, hi = np.percentile(a, [2, 50, 98])
    print(f"{f}: P2 {lo:.2f}  median {mid:.2f}  P98 {hi:.2f}  range {hi - lo:.2f}",
          'FLAT' if hi - lo < 0.55 else '', 'MURKY' if hi < 0.60 else '', 'CLIPPED' if hi > 0.97 or lo < 0.03 else '')
```
- Range (P98 - P2) at least 0.55. Day exterior: P98 at least 0.70, median 0.35-0.60. Interior: median 0.15-0.30 with
  P98 at least 0.65 (the shafts). Night: lit accents at least 0.45.
- Shrink the still to 160 px wide in greyscale: it should read as three grouped values (lit, shade, dark accent), and
  the subject should sit on the biggest value step in the frame.
- Two hues at least: a warm key and a cool shade (or the reverse). One-hue frames read flat however bright they are.
- Solo each key light once: it must visibly do its job.

**E. Crowd and life (2 min).**
1. Crowd census: distinct drawn people among figures over 80 px tall. 5 or more for a room of 40; no two neighbours
   the same (`assign_men()` in `set11_haiti.py`, `wv(seed)` in `set04_culebra.py`).
2. Subject size: the subject of each shot is at least 1/3 of frame height, unless the shot is a named wide. In a named
   wide, at least one figure group over 60 px tall at 50 % gives the scale.
3. Something moves in every shot besides the camera (name it).

**F. Environment reality check, exteriors (2 min).** Seven yes/no answers:
1. Is the ground more than one flat colour (ruts, paths, puddles, shadow patches, kerbs)?
2. Does the subject have neighbours (other buildings, walls, fences) at its own scale?
3. Is there a street or path that explains how people get there?
4. Are people doing something, with at least one group near enough to read?
5. Is the vegetation more than one tree shape repeated?
6. Are there three distance layers behind the subject, each paler and bluer?
7. Is the sky designed (bands plus large cloud shapes), not a flat fill?
Five or more yes before it goes out. Also: no flat fill over 25 % of the frame (dark walls count).

**G. Side by side with the bar (1 min).** The set's best still beside `ch45_contact.jpg` CS2 and beside
`set11_contact_r3.jpg` s11_07. If it is plainer than both, it gets a polish round before Ellis sees it.

---

### 3. Look-dev audit: SET 11 r3 and Culebra r3 against Ep 3 ch 4-5

**What the bar is** (ch 4-5 CS2 r3, the hull): figures 60-90 % of frame height; a plated surface with strakes, rivets,
seams, streaks and a porthole; three layers (soft basket, men, hull and funnel); blue-violet shadows on cream; values
P2 0.20, median 0.71, P98 0.87. CS1 and MB1 add the designed cumulus sky and far islands in haze.

#### SET 11 r3 (approved)

| Shot | Against the bar | Gap and fix |
|---|---|---|
| s11_07 (the house rising) | **Above the bar.** Five men, soft foreground heads, sun bars through louvres, bright chair backs, deep room | None. This is the Ep 4 reference frame for interiors |
| s11_03b, s11_10 (door, silhouettes) | **At the bar.** The strongest lighting idea in the episode: figures with no `sprite` node stay dark against a lit volume | The closed-door end frames (10 f143, 03b f024) are one flat brown fill over 60 % of the frame. Fix: panel shadows from a raking light, a worn kick plate, a light bar across, or cut 0.5 s earlier |
| s11_02 (hand), s11_06 (pen), s11_11 (latch) | **At the bar** after r3. The latch has the ch 4-5 kind of surface (straps, rivets, grain, a hard sun bar) | The pen page is a flat pale field: add ruled lines or a desk edge and a second sheet for depth. The pen hand reads blocky (logged) |
| s11_01 (corridor) | At the bar for staging and depth | The plaster walls and the white floor are plain: water streaks, a grimed base course and floor wear from the texture pass are faint at 50 %. Raise blotch contrast about 1.5x |
| s11_12, s11_16 (empty chamber) | Close. Good symmetry and shafts | Values are low and narrow: s11_16 measures P2 0.11, median 0.17, P98 0.67. Dark green walls (about 35 % of frame) and dark brown furniture merge into one mass, and the shafts are faint. Fix: a cool rim on the bench tops from the west sky fill (40 W to 80 W), wall panels or a dado line to break the green, `HAZEK` 2.0 to 2.5 for these two shots only, and bounce 60 W to 90 W where the shafts land |
| s11_05 (at the dais) | Below | The dais front is a brown wall behind a khaki back: two mid-values touching. Fix: a shaft edge across the dais panels, the president's lamp as a practical (warm 20 W point with bloom), and a cooler, darker upper wall so the officer's hat cuts out |
| s11_04, s11_08 | At the bar | 04's speaker ends large at frame right; 08 still lacks man B at the door (both logged) |
| s11_13 (exterior) | **Below the bar, still**, though far better than r1 | People are 15-25 px specks, the bottom third is flat sand, there is no foreground layer, the sky is two flat bands with no cloud shapes, and the ridges still read as faceted pyramids. Fix: lower the camera to about 1.7 m behind a foreground element (the railing and gate pier, a palm trunk, or the mule cart at 6-8 m, soft); a group of three or four people at 12-15 m so they stand about 150 px tall; cart ruts and tree shadows across the sand; the ch 4-5 CS1 cumulus cards; ridges with subsurf plus hand-pulled vertices so they roll instead of spiking |

Summary: the interior is at or above the bar for staging, light and people. It is below the bar where a large dark or
pale plane has no surface (green walls, plaster, the door, the sand).

#### Culebra r3 (Ellis: "more dramatic, better lighting, better shapes")

| Area | r3 state | Gap against the bar | Technique |
|---|---|---|---|
| Light | Sun 42 degrees, energy 4.4, warm; haze 0.0045 warm over everything | Flat: range 0.25-0.47, no value under 0.23, nothing over 0.71, one hue | A low raking sun (r4: 19 degrees, 6.5, `(1.0, 0.74, 0.47)`) with a cool violet sky fill, and **the subject placed in the lit lane**. See the r4 note below |
| Volumetrics | One warm box, aniso 0.3, no volumetric shadows | The haze lifts the blacks evenly instead of making shafts | `use_volumetric_shadows = True`, aniso 0.55, and split the haze: thin overall (0.003), thicker local boxes where something happens (blast, slide, floor dust 0.008). The rim and machines then cut shafts |
| Dust and smoke | Clusters of faceted balls | Reads as cauliflower, the weakest element in r3 | r4's soft cards (`smat` / `softpuff` in `set04_r4.py`): camera-facing quads, radial alpha with a noisy edge in three steps, alpha 0.22-0.35 for drift and 0.55-0.8 for bursts. Light them: a puff in the sun is cream, in shade violet-grey. Debris stays solid |
| Terrain | Big facets in a patchwork of orange, ochre and violet | Reads as a harlequin quilt, not strata. No texture beyond `surf` blotches | Colour by **horizontal bed**, not by facet: each riser one hue with a darker joint line every 0.6-1 m, benches lighter. Facet amplitude 0.10-0.14 (audit finding 10) with a second, smaller facet scale on anything nearer than 30 m. Scree fans at the toes, not single rocks. Drill streaks only on near risers |
| Machines | Loco = red box cab plus a small cylinder; shovel = red box with a stick | Fails the silhouette test | r4's 4-4-0 (balloon stack, domes, bell, headlamp, pilot, drivers and rods, cab with an overhanging roof, tender) passes it in s04_05. The shovel still needs the same pass: the house roof line, the A-frame, the boom's lattice, the dipper teeth against the sky |
| People | 10-20 px in the wides | The bar is "figures fill the frame" | One close shot per beat (s04_03 does this well: keep it as the model), and in each wide one crew within 15 m of the lens |
| Pay car (s05_01, s05_02) | **At the bar**: lettering, plank grain, a line of varied men, range 0.70-0.77 | The ground is plain green and tan | r4's puddle with reflection (SSR), crates and cart close the gap |
| Towns (s05_03) | Below | Regular barracks on a faceted green grid | r4's dusk and lit windows help the mood; see below for the cost |

#### Culebra r4, the same check (it answers the note only in part)

| Shot | r4 values (P2 / median / P98) | Verdict |
|---|---|---|
| s04_05 (engine on the east bench) | 0.11-0.14 / 0.43-0.46 / 0.70 | **The best frame of the set.** Range 0.56-0.60, the engine's shadow thrown on the lit wall, warm against violet. This is the recipe |
| s04_01 | 0.14-0.16 / 0.24-0.27 / 0.46-0.58 | Murky. The floor and west wall, where the shovel and men are, sit in shadow; only the far east wall is lit |
| s04_03 | 0.15 / 0.24 / 0.42 | Murky: darker and flatter than r3 (range 0.27 against 0.47). The diggers, the subject, lost their light |
| s04_04 | 0.13 / 0.25 / 0.42-0.48 | Murky. The dust wall is good; the train and men are dim |
| s04_02 | 0.08-0.10 / 0.16 / 0.18-0.24 | Camera inside the flat car (fixed after the sheet; not re-checked here) |
| s05_03 (dusk towns) | 0.08-0.09 / 0.13-0.16 / 0.40-0.55 | Too dark to see the contrast between the two towns, which is the point of the shot |

So r4 traded "flat and orange" for "dark and brown" in four of the Cut's five shots. A low sun is right; a low sun
with the subject in shadow is not. Fixes, in order of cost:
1. **Stage in the light.** With the sun at 288 degrees, the east benches and the east half of the floor are lit. Move
   the shovel, the diggers and the slide's train to the lit side, or turn the sun (azimuth about 250) so the shadow
   line falls behind them. The shadow edge across the floor is the composition: put the subject just on the lit side
   of it.
2. **Fill the shade.** A cool sky fill (area, `(0.70, 0.76, 1.0)`, sized like the floor, 150-300 W by eye) so the
   shadow side sits at 0.25-0.35, not 0.15, and a warm bounce off the lit wall.
3. **Rim the subject.** A warm area light behind and to the sun side of each hero group so hats and shoulders catch.
4. Dusk towns: raise the sun from 3 to about 8 degrees (or sky strength 0.55 to 0.8) so the hills and roofs read, and
   keep the lit windows.
5. Re-run the value check; target the s04_05 numbers.

---

### 4. Lighting recipes (the settings behind the best frames)

All through `look_v2` loaded before the card hook. Values are from `set11_haiti.py`, `set04_r4.py` and
`ep3/blender/look_v2.py` as they stand on Dec 4.

**Render base (every Ep 4 set).** EEVEE legacy (Blender 4.1), view transform Standard, look None. GTAO on, distance
1.6, factor 1.4. Soft shadows; cube 1024, cascade 4096, high bit depth. Bloom threshold 0.9, intensity 0.06, radius
5.0. Volumetrics: tile size 4, samples 48, volumetric lights and shadows on, `volumetric_end` sized to the set (40
chamber, 500 pay yard, 700 Cut). Motion blur shutter 0.5. Sun: angle 0.4 degrees, contact shadows 0.2, 4 cascades,
exponent 0.75. 50 % previews at 24 samples, 48 on swap frames.

**look_v2.** `cardlight levels rim contact grade key`; add `fgdark` only on shots where a near figure frames the
subject (s11_03, 04, 07; s04_03). Mood `interior` set explicitly for rooms (the sun through windows makes the guess
say day), `day` outside. Defaults that held: rim 0.008 wide, strength 0.35 day / 0.6 interior and night; ink
`(0.06, 0.06, 0.082)`; cream `(0.955, 0.925, 0.845)`; grade S 0.22 day / 0.2 interior; interior thresholds
`(0.15, 0.9)`. Silhouettes: build the card without a `sprite` node and look_v2 leaves it dark.

| Recipe | Key | Fill and bounce | Volume | Use |
|---|---|---|---|---|
| **Sunlit room with shafts** (s11_07, 12, 16) | Sun elevation 34, azimuth 92-104 (through the east windows), energy 6.0, colour `(1.0, 0.88, 0.70)`, `volume_factor` 1.3 | World `(0.38, 0.40, 0.56)` strength 0.9. Per shaft: a warm bounce area on the floor where it lands, 60 W `(1.0, 0.8, 0.6)`, and a cool sky fill at the far wall, 40 W `(0.75, 0.82, 1.0)`. One ceiling bounce 120 W | Room-sized box, density 0.024-0.030 (the spec's 0.012-0.015 times `HAZEK` 2.0), aniso 0.5, colour `(1.0, 0.92, 0.80)`. Motes: 900-1400 cream quads of 2-4 mm in a box along each ray, drifting. Bright glow panels outside the windows with `shadow_method = 'NONE'` | Any interior with windows |
| **Doorway wedge and silhouettes** (s11_03b, 10) | Warm area in the corridor aimed into the room: 2.6 m, 1100 W (2600 W when it must flood the aisle), `(1.0, 0.9, 0.75)` | Cool corridor fills 45 W each | A local box at the door, density 0.006; figures without a `sprite` node | Any entrance or reveal |
| **Corridor light bars** (s11_01) | Sun elevation 30, azimuth 92, energy 5.0, `volume_factor` 1.0 | World `(0.52, 0.56, 0.74)` 0.7; cool fills 45 W per bay; floor bounce 160 W | Box density 0.008, aniso 0.45; 2500 motes | Arcades, verandahs, decks under awnings |
| **Insert with one hard bar** (s11_11 latch) | Spot 170 W, 25 degrees, `shadow_soft_size` 0, through a slot made by two blockers, raking | The room's ambient | None | Any close detail: one hard shape of light across it |
| **Pick out one small thing** (the decree, s11_12, 16; the speaker, s11_03) | Decree: spot 700 W, 9 degrees, blend 0.5. Speaker: spot 160 W, 14 degrees, blend 0.6 | A 6 W warm area just above the paper | None | A hero in shade: light him with a real lamp, never a card override |
| **Low raking sun in a cut** (s04_05 r4) | Sun elevation 19, azimuth 288, energy 6.5, `(1.0, 0.74, 0.47)` | Sky: `#f6c88e` at the horizon, `#efb27c`, `#d99a80`, `#a98a9c`, to `#7f7aa0`, strength 0.75. **Needs a cool fill for anything in shade** (section 3) | Overall 0.0055 aniso 0.55 `(1.0, 0.78, 0.58)`; floor dust 0.008; volumetric shadows on | Earthworks, canyons, streets at late afternoon. Subject on the lit side |
| **Golden hour yard with practicals** (s05_01, 02 r4) | Sun elevation 11, azimuth 258, energy 5.0, `(1.0, 0.72, 0.44)` | Window spill: area 260 W `(1.0, 0.74, 0.42)` 1.1 m at each window; inside lamp 420 W. Sky `#f6d7a2` to `#9db3b8`, 0.85. SSR on for puddles | 0.0028, aniso 0.5 | Any exterior with lit windows |
| **Dusk** (s05_03 r4, too dark as built) | Sun elevation 3, energy 1.3, `(1.0, 0.55, 0.30)` | Sky `#f2a462` to `#3a4366`, 0.55; emissive windows `#ffb45e` 2.4; bulbs 8.0 | 0.0035 | Raise to elevation about 8 or sky 0.8 before reuse |
| **Day exterior, plain** (s11_13) | Sun elevation 48, azimuth 232, energy 4.4 | World `#b9d3cf` 1.0; the camera sees a banded sky (`#efe3c8` / `#c3d8cf` / `#8fbcbc`, constant interpolation) while the light stays flat; mist start 60, depth 260 | Volumetric lights off | Correct but the least dramatic recipe. For a hero exterior prefer a sun under 30 degrees |

Three rules behind the table:
1. **Haze makes shafts only with something to cut it** (louvres, a rim, a machine) and volumetric shadows on. A uniform
   box with nothing cutting it is a grey veil.
2. **EEVEE needs about twice the spec's haze density** (0.012 read as nothing).
3. **A recipe is not done until the value check passes on the shot's subject**, not on the frame's best corner.

---

### 5. Flow lessons

**What worked**

| Method | Detail |
|---|---|
| **The layout swap** | Attach an approved three-figure sheet of *another* character as the LAYOUT and a single-figure crop as the CHARACTER: "use image 1 only for the layout, bearings and figure size; use image 2 only for the man and his costume". Gives exactly three figures at the approved size and head. Every kept lawmaker C/D/E sheet used it. Cost: the left figure of a T1 drifts from 0 to about 20 degrees |
| **A single-figure reference** | Crop one figure from the concept and upload it (`ref_<id>_fig.jpg`). With the multi-figure concept attached, Flow copies the concept's layout (five or six figures, a headless one, grey mannequin limbs) |
| **"HOLDS A REAL \<tool\> IN BOTH HANDS ... clearly drawn"** | Text plus concept, no pose guide. The pose guides' prop wording invited empty fists, and empty-hand digging and shovelling did not read. Use empty hands only when a 3D prop will be handed between people, and then say what the hand grips |
| **The face line** | "simple flat faces with eyes, brows, nose and mouth, like the attached series reference (not detailed, not realistic, no recognisable real person)", with `concept_us_c9.jpg` attached. Add the skin tone in words: the reference's light skin was copied onto the gendarmes once |
| **The proportion line (PROP2)** | "PROPORTIONS ARE CRITICAL ... exactly 7.5 heads tall ... SMALL head on a long body ... legs half his height". Worth about half a head. Add "figures about 70 % of the frame height, ONE row" |
| **The viewer's own edit box** | "What do you want to change?" in the image viewer keeps the composition (fan, border, envelope to folded sheet, one figure's back view). The side-panel agent tends to fail and then regenerate a different image |
| **Text only for one object** | Side views and single props with NO attachment and "one subject only" (the JN-3 take 2, the mounted trooper, the hand with the decree) |
| **Housekeeping** | "no cream border, full bleed"; "flat #00FF00, NOT cream/grey, no boxes or lines"; "SHORT lounge jacket, no tails" style negatives when a layout sheet's costume leaks; re-upload a changed concept under a new name (`_r2`) so the picker cannot grab the old one; match downloads on the title prefix (another session shares the Downloads folder); reload the page when the 2K upscale starts failing or the tab freezes |

**What failed**

| Failure | Lesson |
|---|---|
| "Featureless or simple faces" | Faceless concepts. The no-likeness rule is for real people only |
| Two rows of figures on one sheet | 4.5-5 heads. One row, always |
| PG_T1 plus a single-figure ref (lawmakers C, D) | 5.5-5.8 heads even with a size line. Use the layout swap for anyone who must match an existing set |
| "Make the heads 15 % smaller" as an edit | Barely changed the heads and softened the whole image. Fix heads with `head_fix.py`, or regenerate |
| A "turn to profile" edit, or a pose image as the layout for a different angle | Flow copies the pose image. Generate fresh from text |
| A right-facing profile at the right of a sheet | Flow kept drawing it facing left (gendarme P1, P2). Mirror it locally (`flipfig.py`) and note that the prop changes side |
| Plates as fact | The Cut plate put the shovels on crawler tracks; Miraflores had box gates and truck-like mules; Hampton Roads ships had two funnels; the Oregon an extra mast. Plates give layout, palette and light. Shapes come from archival photos |
| Inserts without a gate | The hand read as an envelope, then dainty; the pen had the wrong sleeve, then the wrong side. Inserts are hero art: they get a concept round with Ellis |
| Mixed cells in one cycle | A Flow edit changed one frame's boots. After any edit to one frame of a walk, lay the whole cycle out and compare |
| Cheering, bare-headed poses | Come out big-headed (6.6). Ask for the pose with the hat on, or accept a head_fix pass |

**Budget:** 39 generations for three new lawmakers, B's seated cells and three inserts. A full character with walks is
about 15-20 generations. Order the art a set needs (variety, seated cells, real tools, inserts) in the first round;
round 3 cost as much as the first two.

---

### 6. Process lessons

**Order of work per set (changed)**
1. Spec, with a **reference line for every hero object** (side-view plate or archival photo) and a **colour script
   line with numbers** (sun elevation and colour, shade colour, haze colour, target median and range).
2. Sprites, with the head number and the walk strip in the status file.
3. **A lighting still before the detail pass:** grey set, cards in place, final light. Value check. Ten minutes that
   would have saved Culebra r3.
4. Detail pass, then stills r1, then the pre-flight, then one fix round.
5. Coordinator sees the contact sheet. Only then motion.
6. Motion, then walk strips and a frame-by-frame watch, then Ellis.

**What to put in every agent brief**
- Model and effort set explicitly on the call (Opus, medium; Fable where it is likely to be better: specs, look-dev,
  hard visuals).
- The usage rule in force at that moment (stop at 78 % unless Ellis has lifted it), and "check usage on every wake".
- Read first: `BUILD_BRIEF_EP4_v2.md`, the set's BUILDSPEC, `NOTES_set11.md` as the pattern.
- Ellis's notes **verbatim**, never paraphrased.
- The definition of done: the contact sheet path, the pre-flight block with numbers, and an "open problems" list.
  "Still weak" lists in the notes were honest and useful; keep them compulsory.
- Where files go: renders to `C:\15minhistory_renders\ep4\previews\<set>\`, frames to `tests/ep4_preview/<set>/`
  (deleted after ffprobe), never D:, never git, no commits.
- State on disk: a `<set>_STATUS.md` with a resume line after every step, so a stop at the cap loses nothing.
- What the agent must not touch: `render/cards_hook.py`, `ep3/blender/look_v2.py`, and (see below) `set11_kit.py`.

**Parallel agents and one Blender**
- The runners (`ep4/tools/set11.sh`, `set04.sh`, `set06.sh`) wait with `while tasklist | grep -qi blender.exe`. That
  works for two agents. With three or more, two waiters can start in the same 20 s window when Blender frees up. I did
  not see this happen; it is a risk. A lock directory (`mkdir` is atomic) in the runner would close it.
- **`set11_kit.py` is shared**: SET 4 and SET 6 `exec` it. A change made for one set changes the others' next render.
  Copy it to `ep4/blender/kit4.py`, freeze it, and let sets override in their own files.
- Round files that redefine functions (`set04_r4.py`, exec'd last) let a polish round run without touching the base
  script, but they hide interactions: the longer tender put a camera inside a car. After any change of geometry,
  re-run the camera clearance check on every shot of the set.
- Give each agent its own preview folder and log folder; they already have their own runner.
- Flow: one agent at a time, and it shares the Downloads folder with any other session.

**Usage**
- Agents chain their renders and wake when a batch is done. Each wake re-reads the whole context, so no heartbeat
  polling.
- Retire an agent when its context is large and start a fresh one from the status file.
- Log the weekly percentage at the end of every round (FLOW_LOG did: 66, 68, 70 %). It makes the next round's cost
  predictable.
- The wasted work so far: Culebra motion round 1 (8 clips deleted), three PG takes of lawmaker C, and one Culebra
  round (r3) spent adding objects to a set whose problem was light.

**The coordinator's review**
- Read the contact sheet against Ellis's last notes for *any* set, not only this one: the notes generalise (seats
  facing the wrong way is the same fault as a pen page upside down).
- Ask for the pre-flight numbers. A sheet without them goes back.
- Compare with the bar frame by size on screen, not from memory.

---

### 7. The ten proposed changes (Dec 4): where they went
The Dec 4 file proposed ten edits to `scenes/BUILD_PLAN_EP4.md` and `PRODUCTION_PLAYBOOK.md`: the pre-flight gate, a
lighting still before the detail pass, colour scripts in numbers, a side-view reference for every hero object, crowd
variety planned in round 1, the Flow method, one head measure and gate, the anti-flicker rules, inserts as hero art,
and briefs plus Blender sharing.
- All ten were applied on Dec 4 in `scenes/BUILD_BRIEF_EP4_v2.md`, which every Ep 4 builder read first.
- On Dec 13 they went into `PRODUCTION_PLAYBOOK.md` (mainly sections 4, 5 and 9, marked "(Ep 4)"). `BUILD_PLAN_EP4.md` was
  left as it was.
- The lock directory idea in section 6 became the `BLENDER.lock` file (Part 1, section 2).

### Not verified on Dec 4 (and what happened after)
- Motion was not watched for the Dec 4 audit. From Dec 12 the finish brief required builders to look at
  consecutive-frame strips of the preview mp4 itself (SET 6b and SET 9 logged doing it).
- The value thresholds (0.55 range, the medians) came from five reference frames. They held for the whole episode; white
  ships and bright skies pushed some day medians above 0.60, which the coordinator accepted by name.
- The Culebra relight (cool fill, rim, staging in the lit lane) was a proposal then. It was done in r4b-r5 and approved.
- The Blender start race was an inference, never observed; the lock file closed it anyway.
