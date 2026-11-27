# Lessons learned: American Imperialism Ep 1 ("America Changes Course")

**Part 1** (sections 1 to 11) is the short version: the lessons that matter most, a checklist for Ep 2 and the open items.
**Part 2** is the full record of every request, rejection, bug and decision, by theme.

Written Nov 26, 2026, at the end of Ep 1 (final preview 14:15). Ep 1 was the first full video built in the 3D diorama look:
low-poly Blender sets with flat 2D travel-poster sprite people, plus Flow plates, quote cards, vocab cards and desk shots, all
assembled from `ep1/edit/EDL.recut.json` by `ep1/tools/assemble.py`. This file records what went wrong, what Ellis asked to
change, and what to do from the start next time. Read it before starting Ep 2.

---

## 1. The biggest lessons, in one list

1. **Check every cut point for flashes.** Ellis caught five one-second flashes that should never have shipped (section 2).
   Before showing a cut, look at the first and last half second of every shot, not only the middle.
2. **When a source scene changes, re-render everything made from it.** A board picture taken from an old lecture-hall
   render caused a visible jump when the shot cut into the hall (section 4).
3. **Calm by default.** Camera moves, bounces and pops were turned down twice. Start small (section 3).
4. **Keep word timing safe.** Insert new lines into the existing take; never re-voice a whole paragraph to change a few
   words. Prefer word anchors in the EDL to number anchors (section 6).
5. **Mix music to a measured level and duck it under the voice** from the first assembly, not at the end (section 7).
6. **"First pass" is not "in the cut".** The Maine explosion existed only as test stills until the final render was
   requested. Keep a status list of every planned shot (section 9).
7. **Write decisions down in the repo the moment they are made** (thumbnail pick, title, music picks). The thumbnail choice
   was lost between sessions and had to be asked again.

---

## 2. Flashes and dead frames at cut points

Every one of these came from a reel (one long video holding several cards) cut in at the wrong point, or a shot running
out of footage:

| Where | What showed | Cause | Fix |
|---|---|---|---|
| Ch 4, after the church | Mahan's quote card for a second before Josiah Strong's | `quote_cards_3` cut in at 7.2 s, where Mahan's card was still fading out | `in: 8.6` |
| Ch 6, after the flag raise | a Declaration of Independence card ("the consent of the governed") | a 1 s `declaration_pieces` tease cut into a silence gap | removed; the flag shot holds with `hold_push` |
| Ch 6, after the Dole fruit-cup gag | the protectorate card again | the vocab reel started 0.9 s before its next card | shot starts later, same anchor |
| Ch 6, at 10:00 | 1.6 s of near black | the Cleveland card ran out of footage and the assembler held its last frame, which was the reel's dark transition | the card now ends on "and he asked"; a new shot fills the line |
| Ch 9, the Maine tease | the wreck photo for half a second before the newspaper | the old tease reel cut in at 2.8 s | `in: 3.35` |

**Rules for next time**
- A reel's `in` point goes on the first frame of the wanted card, checked with a 10 fps strip of the half second either side.
- `assemble.py --list` prints `HOLD x s` whenever a shot runs short. Treat every HOLD as a question: what is the last
  frame? A held dark frame reads as a mistake.
- Never leave a one-second fragment of another card at either end of a shot. If a fragment is needed, it is its own shot.
- Make a contact sheet of every chapter at 2 fps before sending a cut, and look for single odd frames.

## 3. Motion and pacing

- **Too much movement, twice.** The lecture-hall camera moves were cut to 40% of their first size, and the lab HUD's
  overshoot "pop" was replaced by a fade with a small grow. Start with small moves and add if Ellis asks.
- **But don't sit on one angle.** Ellis also asked for a variety of shots in the lecture hall: 13 shots, a
  professor who walks between the chart and the board, and a smooth tracking shot along the stage. The balance is many
  calm shots, not few busy ones.
- **Cuts that feel "weird"** came from cutting between two similar angles. Each new shot should change size or
  direction clearly (wide to close, front to side).
- **Desk shots:** pull out far enough that no edge of the tabletop ever shows, keep the camera mostly still, and let each
  photo **fall in from above the top of the frame** onto the pile (speeding up, a small hop, the shadow firming as it lands).
  A camera that chases each photo around the desk was rejected.
- **Hold time on static cards.** Strong's card ran about 9 s and the church about 2.4 s; Ellis asked for the reverse. Prefer
  the 3D scene; keep cards to about 5 or 6 s, and start a card at its most interesting moment (Strong's card now starts with
  the book popping in).
- **Show a debunk, don't just remove the thing.** On "It wasn't", the ladder chart vanishing in one frame felt like a
  glitch. It is now scrubbed off in eraser strokes (`ep1/blender/assets/lecture/make_wipe.py`). Debunks need a visible
  action: erase, cross out, tear down.
- **Give characters screen time before cutting away.** Strong needed about 2 s more in the pitch room before the cut to
  the church.

## 4. Things built from other things (dependencies)

- The pitch room's easel shows a picture of the next scene (`build/pitchroom/board_*.png`), and the cut into that scene
  only works if the picture matches the scene's first frame exactly. After the lecture hall was re-shot (new camera,
  students turned to face the stage), the old board picture caused a jump. **Whenever a scene changes, re-render its board
  picture, then the pitch-room shot that pushes into it.**
- The worktree has its own copy of `ep1/public/audio/*.words.json`. After a re-voice in the main repo, **copy the new words
  file into the worktree before rendering**, or the Blender scenes time themselves to the old take.
- Keep a short list in each scene script of what depends on it (board pictures, reels, stills used elsewhere).

## 5. Writing and narration

- **Section headings need lead-ins.** "The Scientist." on its own felt abrupt. The pitches are now "First pitch. The
  Businessman." / "Second pitch." / "Third pitch." / "And the last pitch." Numbered lead-ins suit a list the narration has
  already counted ("four pitchers").
- **Call back to the cold open.** "It belonged to a queen" became "It belonged to the Queen you met at the very
  beginning." Viewers forget; name the connection.
- **Land the turn out loud.** "But they all fit one place." needed "And that place was Hawaiʻi." Don't leave the payoff for
  the viewer to infer.
- **The video title and the chapter names are different things.** The episode's on-screen title became AMERICA CHANGES
  COURSE; ch 4 kept "The Pitch Meeting". The YouTube title is a third, hookier line ("How America Talked Itself Into an
  Empire") that pairs with the thumbnail without repeating it.

## 6. Re-voicing and timing

- **Patch into the existing take** (`ep1/tools/vo_patch.py`, `vo_ch04_connectors.py`): voice only the new words, with the
  neighbouring paragraphs as context, level to -18 LUFS, align, and splice at the quietest point of a pause. Every word
  outside the patch keeps its timing and its read.
- To change a heading, **insert a lead-in before it** rather than re-voicing the heading. The heading keeps its original
  delivery and every scene keyed to it stays in sync.
- **Number anchors in the EDL break when words move.** After an insert, everything later shifts. `vo_ch04_connectors.py`
  writes an old-to-new time map and `edl_ch04_connectors.py` shifts the numbers with it. Better: use word anchors
  (`"Third pitch-0.05"`) wherever possible.
- **Blender scenes keyed to words must be re-rendered** when an insert lands before or inside their range (pitch room
  j05, j06, j09 after the ch 4 lead-ins). Scenes keyed relative to a word that didn't move (the lecture hall, keyed from
  "The Scientist") don't.
- A shot can start before its anchor: the assembler holds the first frame (`pad_start`), which is how the pitch-room cuts
  land on the new lead-ins.

## 7. Music and mix

- **Measure, don't guess.** The first mix had every bed at a hand-set volume. Measured, the beds sat 12.5 to 15 LU under the
  voice, varying by chapter, with tails lifted up to 1.4x, which read as "music too loud" to Ellis.
- **What the mix does now** (`EDL "mix"` block, `assemble.py`): every bed is level-matched to -32 LUFS from the cue's
  measured loudness (cached in `build/vo_cut/cue_lufs.json`), ducked about 6 dB under the narration by a sidechain
  compressor that recovers in the pauses, and the tail lifts are off. Sound effects (`"sfx": true`) skip both.
- **Check the audio at every join after a mix change.** The first ducking pass cut the music dead when the narration ended
  (ffmpeg's `sidechaincompress` stops when its key input stops), leaving 1.5 s of digital silence before the end screen and
  clipping every chapter tail. The key is now padded with `apad`. Measure across joins with
  `astats` (RMS every 0.1 s); a `-inf` run is a dropout.
- **A cue carried across a join must keep its level.** The end screen continues ch 9's `ai_reckoning`; when the ch 9 level
  changed, the end screen's baked-in level no longer matched (a +1.1 dB step). `brand_beats.py` now computes the same level
  (`end_cue_vol`) and `brand_beats.py endaudio` remixes only the sound.
- **Ask which cue fits a scene, and use Ellis's tracks.** Ch 8's temp (`rc_resolve_long`, an unapproved library cue) was
  wrong; Ellis chose "The Question" (`music/cues/ai_question.mp3`). The planned `ai_under_protest` was never made.
- Channel rules still apply: no AI-music credit in the description; banned instruments in `ep1/edit/MUSIC_PLAN.md`.

## 8. Look and assets

- **Trace from real sources.** The hand-built HUD skull looked bad; the traced public-domain Commons drawing
  ("Human skull side simplified (bones).svg", LadyofHats) worked at once (`ep1/tools/hud_skull_trace.py`). The HUD's
  "tower" image didn't make sense and was cut. Every icon should be instantly readable.
- **Modern screens: cartoon but futuristic.** Thick ink outlines, rounded panels, three flat accent colours, chunky shapes;
  no thin wireframe lines.
- **Use the sprite characters for character moments.** For "put back on her throne", Ellis preferred Liliʻuokalani's own
  sprite (`tests/lookdev/assets/sprites/queen3/pb1.png`) with a teal crown drawn on, over the traced archival portrait card.
- **Logo and title in one shot.** The Chunk lockup lands, lifts and shrinks, and the episode title slaps in under it over the
  dimmed first scene (`brand_beats.py introtitle`). No separate title card.
- **Cheap 3D effects:** the Maine explosion is one Blender run per burst stage (about 2.5 s a frame at 50%), held on twos,
  with the white flash, shake and push added in post (scratchpad `maine/comp.py`, output `renders_cut/maine_blast.mp4`). A
  few stages plus post effects read as a full animation.
- Chalk on a board, a professor's walk with a trapezoid speed profile, students who face the camera when it is in front of
  them: see `ep1/blender/lecture.py` for reusable patterns.

## 9. Process

- **Keep a shot status list** (planned, first pass, in the cut, approved). The Maine explosion sat at "six test stills" for
  two days and nearly missed the final.
- **One render of the whole episode takes about 10 minutes** (720p preview). Batch fixes before re-assembling, and do
  quick checks on the single chapter file in `build/vo_cut/`.
- **Send short clips for review**, not the whole episode, except at milestones. A phone copy must be under 30 MB
  (480p, crf 30).
- **Back up before every change** (`*.pre_<change>` scripts, `*_before_<change>` renders, `EDL.recut.before_<change>.json`).
  They made every rollback painless. The `*_before_*` renders are git-ignored (they total about 1 GB); scripts and EDL
  backups are committed.
- **Git:** never commit renders. Finished videos and previews go to the USB SSD (`D:\15minhistory_renders`); GitHub LFS filled
  to 90% with old masters and previews. Keep any single committed file under 100 MB.
- **Record picks in the repo** the moment Ellis makes them: thumbnail (V4, `thumbs/V4_diagonal_teal_left.jpg`), title,
  music, sprite choices. Write them into `ep1/review/YouTube_description.md` and this project's notes.

## 10. Checklist for Ep 2

- [ ] Packaging first: thumbnail concepts and titles before the script; record the pick.
- [ ] Every planned shot in a status table; nothing "first pass" at final.
- [ ] The `mix` block in the EDL from the first assembly; Ellis picks every cue.
- [ ] Word anchors in the EDL wherever possible.
- [ ] After any re-voice: words file copied to the worktree, dependent scenes re-rendered, number anchors shifted.
- [ ] After any scene change: its board pictures and stills re-made.
- [ ] Before sending a cut: `--list` has no unexplained HOLD; a 2 fps contact sheet per chapter shows no stray frames;
      the first and last half second of every reel shot checked.
- [ ] Calm camera, varied angles, cards about 6 s or less, a visible action for every debunk.
- [ ] Section headings with lead-ins; callbacks to the cold open; payoff lines said out loud.
- [ ] The end screen's carried music re-levelled after any mix change (`brand_beats.py endaudio`).

---

## 11. Open items left at the end of Ep 1

Loose ends the record turned up. Some belong to the Ep 1 master, some to Ep 2.

- **Renders now live on the USB SSD**, not in git (Nov 27): `D:\15minhistory_renders\<same repo path>`. The Ep 1 master is
  `D:\15minhistory_renders\projects\American_Imperialism\ep1\renders\American_Imperialism_Ep1_America_Changes_Course_1080p.mp4`
  (1920x1080, 14:15, -14.3 LUFS). `projects/**/renders/**/*.mp4` and `review/**/*.mp4` are git-ignored. Ep 1's assembler inputs
  (`renders/tests`, `renders/brand`) stay on disk, untracked, with a copy under `_assembler_inputs` on the SSD.
- **GitHub LFS storage** was at about 90%. Removing files doesn't free it; a purged copy of the repo (every branch, no video
  files) is on the SSD at `D:\15minhistory_purge`, with the steps to replace the GitHub repo in `PURGE_STEPS.md` there. Until
  that's done, the usage stays where it is (but won't grow).
- **Silence in the logo-and-title shot:** about 3 s with no sound after the jingle ends and before the chapter-break click.
  The music plan says the intro, title and click carry no music; Ellis's "no silence, click to click" rule may want a soft bed
  there. Ask.
- **`ai_pitches` is too short** for the rewritten ch 4 (4:27 vs 3:10); the preview uses `ai_pitches_long`, a repeated middle.
  Extend it in Suno to 4:30 or more.
- **`ai_under_protest`** was never made; ch 8 uses "The Question" by Ellis's choice. Drop the plan's T7 or make it for later.
- **Beam-in lamplight** tints the Scientist yellow for a moment (pitch room).
- **The flag bearer** card still carries a rifle drawing.
- **The Senate paper stack** holds about 7.5 s under the mid-video subscribe plug.
- **Unverified facts:** the January 1895 rising dates on the map (Diamond Head Jan 6, Mōʻiliʻili Jan 7, Mānoa Jan 9) came
  from memory, not research; confirm them. The moonless night of Feb 15, 1898 should be checked against an almanac before
  Ep 2 leans on it.
- **Sprite prompt inconsistencies:** the Admiral sprite prompt still says "gold shoulder epaulettes" though Mahan, a captain,
  wore flat shoulder straps; the Preacher prompt still has white hair and beard though Strong was about 38 in 1885. Fix the
  prompts before any Ep 2 redraw.
- **The ElevenLabs key** was pasted into chat once; rotate it and keep it only in `ep1/.env`.
- **The Windows reserved filename** `projects/Balloon_War/v2/src/kit/con.tsx` should be renamed (for example `conCard.tsx`)
  so `core.protectNTFS` can go back on.
- **No SFX lane in the assembler:** the Maine boom rides as a music cue with `"sfx": true`. Add a real SFX lane before Ep 2,
  which will need many more sounds.
- **Reference episodes:** the later Gilded Age episodes (the Reform-Era folder) are not on this computer; copy them in as
  brand reference.

---

# Part 2: the full record

Everything Ellis asked for, rejected or decided across the Ep 1 build (Nov 24 to 27, 2026), with root causes, fixes and the
rule for next time, theme by theme. Built from the complete session history. Dates are the message timestamps (UTC as
logged). Sections are numbered R1 to R18 and items R1.1, R1.2 and so on.

## R1. Repo, environment, local sessions and process

**R1.1 Moving the series to local sessions (Nov 24, 04:12 to 04:20)**
- What: Ellis asked whether all the Imperialism work was on this machine and wanted to move to local sessions. Only the Ep 1 render kit (`C:\Imperialism-Video`) was here; the full project lives in `ethomasclass/15minhistorystyle`, branch `ccr-a48a4aa9-h5pap9`, under `projects/American_Imperialism`. The local clone at `C:\15minhistorystyle` had downloaded history (11.7 GB) but never unpacked.
- Root cause: a file named `projects/Balloon_War/v2/src/kit/con.tsx`. `con` is a reserved Windows device name, and Git for Windows' `core.protectNTFS` check rejected the whole checkout, even with the file skipped.
- Fix: with Ellis's approval, `core.protectNTFS=false` set for that repo only, `con.tsx` kept skipped (never written to disk). A leftover lock file from a stopped download was removed and half-updated videos re-indexed. Ellis chose "Keep everything" (no sparse trim of other projects).
- Rule: on Windows, check for reserved names (con, prn, aux, nul, com1...) before cloning; the permanent fix is renaming the file (for example `conCard.tsx`). Start local sessions in `C:\15minhistorystyle`; Blender renders stay in `C:\Imperialism-Video`.

**R1.2 Two repos, two commit targets (Nov 26, 04:07; Nov 27, 02:38)**
- What: work is split between the render kit (`Imperialism-Video`, Blender scenes and cut renders) and the main project (`15minhistorystyle`, assembler, EDLs, audio, scripts, tools, research).
- Fix: commits made in both: render kit `5b240c1` then `ee5f424`; main project `d8fb8d41` then `e3d2436c`. Nothing pushed.
- Rule: every "commit everything" means both repos. State both hashes and the branch. Leave dated full-cut backups and phone copies out of git.

**R1.3 Work sat uncommitted for days (Nov 24 to Nov 26)**
- What: nearly every reply through Nov 25 ended "Nothing is committed", including sprites, card hook, set scripts, edit and tools; the Ep 2 to 4 research also sat uncommitted. The assistant flagged on Nov 25 17:24 that it was worth committing before long renders.
- Fix: first commit only on Ellis's request (Nov 26, 04:01).
- Rule: commit at each milestone (after a set is approved, before long renders), not only at the end.

**R1.4 Backup sprawl (Nov 26 to Nov 27)**
- What: every fix left `*_before_*`, `_olive`, `_hull`, `_posts`, `_oldpalace`, `.pre_*` copies; about 770 MB of old backup renders.
- Fix: a `.gitignore` rule keeps them out of git; they remain on disk.
- Rule: keep a single backup convention and prune after each approved preview; rely on git commits for code rollback.

**R1.5 Agents planning against the old test cut (Nov 25, 02:46)**
- What: Ellis noticed planning agents were working from the original test cut while all 3D scenes were being redone.
- Rule: when delegating, state explicitly which assets are obsolete (old 3D people, old sets) and that the plan must be built around the new 2D card approach.

**R1.6 Ellis gave the assistant creative latitude (Nov 25, 02:59)**
- What: "im good with you creating the characters in your own new vision. No need to redo him."
- Rule: for supporting cast, the assistant can design characters without per-character sign-off; pause for approval on hero characters.

**R1.7 Cloud vs local rendering (Nov 24, 13:23)**
- What: Ellis asked whether local Blender would look better than cloud.
- Finding: same Blender/EEVEE/scripts; local wins because cloud has no GPU (cloud tests ran at 50% size, 8 samples, every other frame, software GPU stand-in). Local allows bloom, soft shadows, volumetrics and fast iteration.
- Rule: do look development and finals on the local GPU; use cloud only for parallel or unattended renders.

**R1.8 Preview resolution (Nov 24, 13:21)**
- What: "no need for a full 1080 render yet, 480 or 720 will be just fine for now."
- Rule: review cuts at 720p (desktop) and 480p/360p (phone); 3D motion tests at 40 to 50% size and 15 fps; full 1080p only for the master.

---

## R2. Series planning, research and content scope

**R2.1 Ep 2 outline from the classroom deck (Nov 24, 04:21 to 04:28)**
- What: Ellis supplied the 14.2 Spanish-American War deck and handout ("heres what i typically go over with students") and asked to use the script-clarity lessons.
- Fix: deck copied to `source-decks/`; `EP2_WHOSE_WAR_OUTLINE.md` opens with clarity rules (say what a place is first time, gloss abstract words, step-by-step mechanics, name people, one term per paragraph), voice-study rules, Ep 2 traps, and a hard word budget.
- Rule: build outlines from Ellis's own slides; put the clarity and voice rules at the top of every outline so drafts follow them from the start.

**R2.2 Classroom deck corrections (Nov 24, 04:28 and 06:13)**
- What: research found errors in the deck: 1868 revolt led by Céspedes (Martí was a teen); de Lôme called McKinley "weak"; war about 16 weeks; Congress declared war; "millions" in camps too high; the 5,500 deaths figure has no source (VA: 385 battle, 2,061 other); Maine toll 260 not 266; no evidence for Cleveland "racist reasoning" in his own words.
- Rule: fact-check the teaching deck as a source like any other; corrections go on the outline's verify list and back to Ellis's deck.

**R2.3 Keep the fictional scenario out of the video (Nov 24, 05:02)**
- What: "No need to mention fictional scenario. I can [j]oin a comment later. Keep it out of video."
- Fix: the Imperial Isle activity removed from the Ep 4 outline, its Flow prompt, `CONTINUITY.md` and `SERIES.md`; noted as a classroom/pinned-comment item.
- Rule: classroom activities never appear in the video; they can be a pinned comment.

**R2.4 Continuity across the series (Nov 24, 04:33 to 04:43)**
- What: Ellis asked for a continuity check across all four episodes.
- Fix: `CONTINUITY.md`: repeated lines (George III frame, "So let's go back to the question", answer line, spoken Ledger), four pitch badges return every episode, Ep 2 answers Ep 1's hand-off line, banned phrases removed ("Hold on to that", "Remember that promise"), word cap 1,700 at ~178 wpm.
- Rule: run a continuity pass whenever an outline or script changes; keep recurring lines verbatim.

**R2.5 Image sourcing rules (Nov 24, 04:33 and 05:05)**
- What: "Download from anywhere we can reasonably attribute." Researchers pulled from LOC, Wikimedia Commons, Internet Archive, National Archives, NHHC.
- Rule: only pre-1931, U.S. government, "no known restrictions" or free-licence with author; anything else goes to a "Not found" list. Each folder gets a credits manifest. Wikimedia and loc.gov rate-limit bulk downloads ("too many requests"); stop retrying and fetch the rest later (or through Ellis's browser). Confirm LOC rights statements before publishing. Do not download the photograph of Péralte's body.

**R2.6 Hold changes until Ep 1 is seen (Nov 24, 05:11)**
- What: "I think we keep most language from ep 1 but I want to see the finished product first so let's not do anything yet."
- Rule: do not apply research corrections to later outlines until Ellis approves Ep 1.

**R2.7 Visual variety inventory (Nov 24, 05:09 to 05:10)**
- What: Ellis asked for all visual options in the repo to keep variety.
- Fix: inventory of four Ep 1 languages (World, Explainer, Voice, Evidence), series pieces, and the channel technique library (`techniques/README.md`); newspapers proposed as Ep 2's new language.
- Rule: each new episode should add at least one new visual language and avoid repeating the previous episode's rhythm.

---

## R3. Art style search and character modelling

**R3.1 MakeHuman test for "a more real likeness" (Nov 24, 16:38 to 16:57)**
- What: one scene with a locally modelled character. Built with MPFB2 (MakeHuman Blender add-on) in Blender 5.3 with its CC0 pack; compared skin texture vs flat palette.
- Finding: anatomy right, flat palette fits sets better; static pose only; eyes rendered as dark red dots; walks tied to the kit skeleton.
- Ellis: "Yes, flat palette."
- Rule: flat palette over textured skin for this channel.

**R3.2 "Game designer" Queen with rig (Nov 24, 16:59 to 17:17)**
- What: Ellis asked for a game-style design and rig, "not trying to be realistic looking but also respectful."
- Fix: `build_queen_rig.py`, `QUEEN_DESIGN.md`: 4,300-tri faceted body, 31-bone CMU-named rig, retargeted walk/idle, costume from 1890s photos, no feather lei or orders (would read as fancy dress).
- Issue: skirt moved like two trouser legs in some frames.

**R3.3 Style menu (Nov 24, 17:19)**
- What: Ellis asked what game art styles could lower the bar for likeness.
- Options given: paper cut-out/toy theatre, faceless mannequin, stylised low-poly, painted miniature, toon/cel, PS1 retro, silhouette.
- Lesson: the earlier "looks weird" came from proportions, not the missing face.

**R3.4 Toon / cel-shading test (Nov 24, 17:20 to 17:33)**
- What: Ellis: "lets try the toon, cell shading approach? Maybe a 2.5d?... start from scratch."
- Root cause of first failure: renders looked like a colouring book because fill light did all the work and the sun patch was hidden behind the bed (lighting, not shader).
- Fix: `tests/toon/STYLE.md`, `queen_room_toon.py`; light rule written into the style sheet. Not adopted.

**R3.5 Fresh-start look bible, "low poly but high details" (Nov 24, 17:37 to 17:54)**
- What: Ellis wanted a high-budget channel-identifying look, "low poly - but maybe more cute, while maintaining a certain maturity", reusable high-impact set pieces; supplied reference images.
- Fix: `tests/lookdev/LOOK_BIBLE.md` ("paper-cut low poly, lit like a film"): one real sun, coloured sky in shade, haze, detail by count. Palace built from the 1896 stereo card.
- Rule: "high budget" comes from lighting and dressing density, not polygon polish.

**R3.6 "More detail, more immersion" and the Queen being the weakest (Nov 24, 18:06 to 18:09)**
- What: "more detail, more immersion, textures, more occlusion lighting and shadows. The queen is the least good of all of this."
- Fix (sets, in shared `look.py`): ray-traced AO, screen-space GI, more shadow rays, per-material grain and crevice wear, film grain. Vignette pulled because Blender 5's compositor blur drew a bright ellipse.
- Options for the Queen: A 2D cut-outs, B hybrid drawn face, C stylised pack body, D generated video. Ellis chose C "faceless except dots doe eyes maybe."

**R3.7 "Why does she look like a fish?" (Nov 24, 18:19 to 18:22)**
- Root cause: smoothing away the MakeHuman proxy's features melted nose, lips and chin into a snout, with eyes on the sides.
- Fix: replaced the head with a designed faceted oval; hair cap then read "like a beret".
- Rule: do not smooth a proxy face to make "faceless"; build the head as its own designed part.

**R3.8 Ceiling of code-built figures (Nov 24, 18:22 to 18:44)**
- What: "Still not good... What other poly techniques can you do? More research needed?" then "Go for all the options!"
- Bake-off: Blender Studio Human Base Meshes (CC0) mannequin-of-parts won; sculpt-and-decimate produced a stern face with the collar on her mouth; Quaternius pack discarded (chunky fantasy, game textures). Option 4 (Flow sheet to Meshy/Tripo to Mixamo) and option 5 (commission brief) written up.
- Lesson: primitives in code reach "clean" but never "designed".

**R3.9 Rigging looked off, eyes out of sockets, unnatural hair (Nov 24, 18:46 to 18:55)**
- What: "do you see how her rigging seems off?... eyes arent in the sockets... hair style... not natural."
- Root cause: clothing built as shells per body part; the next build also regressed (bodice missing, doe-sized eyes).
- Fix (research, `CLOTHING_RIGGING.md`): fitted clothes are the body mesh; loose pieces get Data Transfer weights (Nearest Face Interpolated); skirts get 4 to 8 bones; puffs rigid on one bone; fake secondary motion; pose-test sheet every build.
- Rule: for any future 3D character, follow game-industry clothing practice, not separate shells.

**R3.10 Pivot to Paper Mario style: 3D world, 2D characters (Nov 24, 18:58 to 19:01)**
- What: Ellis supplied a Flow sprite sheet and asked about Paper Mario style.
- Fix: card figure in the look kit: sprite plane facing camera, lit by the room's sun with some of its own colour mixed in, dithered shadow of its real outline; turnaround cell swapped at 30° bearing steps.
- Ellis: "I'd like to see her movement first before I commit."
- Rule: drawing quality comes from the generator; a card cannot be orbited; heavy backlight needs a hand rim.

**R3.11 Final style decision: 3D sets with flat travel-poster cut-outs (Nov 24, 19:51 to 20:26)**
- What: from a six-style Flow concept test Ellis chose "the travel poster style". Then asked to see cut-outs in the existing 3D sets; then to restyle sets to match ("more depth and texture... more dramatic"); then: "Honestly I like the original set better. I think pairing the 3d style with 2d flat works."
- Fix: poster restyle left as an off-by-default switch; look bible and memory updated. Kept from the experiment: thin foreground silhouettes, keeping cards near their printed colours.
- Lessons from the poster restyle: soft lights print as rings in three tones (suns only), cream wall went grey in shadow (shadow colour per wall), doorway silhouette too heavy.
- Rule: soft-lit 3D sets plus flat poster people is the series look; the contrast is what makes it work.

**R3.12 Anatomy references for the Queen and respectful depiction (Nov 24, 17:17 to 17:54; 20:58)**
- What: costume from 1890s photos; no likeness attempted; "miniature" framing called the respectful option.
- Decision: avoid hanging the realistic Cogswell oil portrait of Liliʻuokalani beside the stylised Queen (invites comparison).
- Rule: dignified, never caricature or comic; no fancy-dress regalia that reads as costume at small scale.

---

## R4. Sprite sheets and Google Flow prompting

**R4.1 First sprite-sheet prompt (Nov 24, 18:52 to 18:55)**
- Fix: `FLOW_SPRITE_SHEET_PROMPT.md`: 4x6 grid on #00FF00, turnaround/walk/poses/details, palette hex codes.
- Tip: if a grid comes back inconsistent, request one row at a time as a strip.

**R4.2 Resolution too low on a 24-cell sheet (Nov 24, 19:01)**
- What: 1376 px sheet gave ~80x160 px figures; soft in close shots.
- Rule: one strip (row) per image for roughly 4x sharper figures.

**R4.3 Template for exact layout (Nov 24, 19:06 to 19:09)**
- Fix: `TEMPLATE_sprite_sheet.png` with ground lines; instruction "use the attached template for the layout only; do not draw its labels, boxes or lines."

**R4.4 Standing Queen too tall and lean (Nov 24, 19:29 to 19:32)**
- What: "the standing one might be to[o] tall and lean because it based it on your reference template."
- Root cause: Flow copied the tall grey placeholder silhouette (and labels) on the template.
- Fix: v2 templates with boxes and a ground line only, no silhouettes and no text; pose sheet attached as the character reference; "five and a half heads" pinned.
- Rule: templates must never contain figure shapes or text; they will be copied.

**R4.5 Purple cast and scale mismatch between strips (Nov 24, 19:32 to 19:41)**
- Root cause: lighting mix on the card (purple); strips came back at different scales and were matched by eye.
- Rule: all strips must state "same scale" and the cutter should normalise height; keep card lighting close to printed colour.

**R4.6 Sprites touching (Nov 24, 19:58 and 20:27)**
- What: Ellis asked for an add-on prompt to stop touching sprites, then diagnosed: "part of issue with sprites touching is trying to squeeze too much onto one line."
- Root cause: six per strip left a sixth of the width; the train or a raised arm is wider.
- Fix: follow-up "redo with gaps" text; then v3 templates `TEMPLATE_v3_three_figures.png` and `TEMPLATE_v3_three_details.png`: three boxes per image (~550 px each, 90 px gaps), numbered layout rules first, "if it won't fit, draw it smaller", per-box ground line, self-check before delivery, walk split across two images. Result: 30 sprites cut cleanly, standing figures within a few pixels of 539 px.
- Rule: three sprites per image with wide gaps is the standard.

**R4.7 Green background had paper grain (Nov 24, 19:53)**
- Fix: prompt demands flat #00FF00, grain inside shapes only.

**R4.8 Walk frame order ambiguous (Nov 24, 20:48)**
- Root cause: walk arrived as two images of three frames with nothing saying which half is first.
- Rule: label each output with its code (A1, A2, B1...) and require the second half to "continue the same cycle so frame 6 leads back to frame 1".

**R4.9 Pitcher concept art (Nov 25, 00:45 to 00:51)**
- What: Ellis asked for concept prompts first ("basic concept art... use as reference for their sprites"), asked whether to reference the Queen art, wanted prompts in chat as "one long agent prompt".
- Fix: `FLOW_PITCHERS_CONCEPT_PROMPT.md`: Queen sheet attached for STYLE ONLY ("DO NOT copy the woman herself"), photos for real people (Mahan, Josiah Strong), composites for Businessman and Scientist; line-up image to check heights.
- Review of results (five problems): too tall (7 to 7.5 heads) and too detailed vs the Queen; Preacher too old (Strong was ~38 in 1885); Scientist became a "mad professor" caricature; four grey beards; Admiral in fringed admiral epaulettes though Mahan was a captain with flat shoulder straps.
- Ellis: "im good with these likenesses."
- Decision: taller pitchers acceptable because they never share a frame with the Queen; change "five and a half heads" to "the same proportions as the attached concept" or Flow shrinks them.
- Note: the later Admiral sprite prompt text still says "gold shoulder epaulettes" and the Preacher block says "thick white hair and a full white beard", following the approved concept art rather than the earlier correction.
- Rule: deliver Flow prompts in chat as one paste-ready block; crop each character from the line-up into its own reference image (Flow blends people in a line-up); download at full resolution.

**R4.10 Flow dropped the key reference (Nov 25, 02:58)**
- What: first automated Flow run (Businessman A1) came back off-model (bald, white beard).
- Root cause: the picker kept only two references; the concept sheet was dropped (info card showed only room plate and template).
- Fix: attach only the concept sheet and the template.
- Rule: check Flow's info card for which references actually went in; put the character reference in, drop the scene plate if needed.

**R4.11 Driving Flow through the browser (Nov 25, 02:53 to 02:58)**
- What: Ellis asked whether the agent could keep things organised in Flow.
- Fix: one Flow project per character ("Ep1 - Businessman sprites"), code labels per image, files saved under each character's `src` folder by code. Ellis signs in; the credits are Ellis's; approvals at sign-in/terms/first download.

**R4.12 Full cast generation (Nov 25, 03:54)**
- What: 21 characters made in Flow; `FLOW_CAST_PROMPTS.md`; `cut_sets.py` produced 279 card cells and a `set.json` per character.
- Problems caught: wrong clothes (lieutenant's trousers, townsman's sash, Japanese worker's trousers, holokū neck lei); extra figures (Admiral A1, townsman A1, lieutenant B1 with four; Scientist P2 overlapping); props drawn in (stool, bench, door).
- Fix: redo failing images; cutter takes the first three figures; avoid the door pose.

**R4.13 Cutting concept sheets (Nov 25, 01:04)**
- Fix: `cut_concept.py` keys cream, keeps only parts joined to the feet, cuts at ground line.
- Bugs: Admiral's bald head and pale beard keyed out with the cream (tightened key); cream halo (trim one pixel); Preacher's book-at-chest pose triggered his raised-hand drawing (stricter gesture check).

**R4.14 More facings needed (Nov 25, 12:56 to 13:28)**
- What: "All the facings of characters are wrong... businessman... flickers with a look directly at camera then forward again... We need to get more sprite facings."
- Root cause: Flow drew each "side walk" frame at a different angle (some profile, some 3/4 face toward us); plus a card hook bug.
- Fix: 12 characters got a profile walk and a back walk drawn at one fixed angle. Scientist and Hawaiian worker middle profile frames still faced us; they walk on two frames.
- Rule: every walking character needs fixed-angle profile, back and front walks; check each frame's facing before wiring.

**R4.15 Front walks for walkers toward camera (Nov 25, 13:35 to 13:57)**
- What: "Guys in the red shirts need front facing movements... sideways posed but walking forward."
- Fix: front walks for both dock workers, guard and Marine.

**R4.16 Flag bearer carries a rifle drawing; middle march drawing faced us (Nov 25, 13:28 and 14:46)**
- Fix: Marines march on their two good drawings; flag bearer issue remained on the to-do list.

**R4.17 Lecture hall students (Nov 26, 16:34 to 17:00; 21:44)**
- What: Ellis asked to add students via Flow sprite cards.
- Fix: three sheets of seated student sprites (97 students), later front-facing cards for the reverse angle.

**R4.18 Flow vs real documents (Nov 25, 21:42)**
- What: Ellis said to use Flow to fill placeholders; the assistant built them from archival scans and real elevation data instead.
- Reason: real documents or accurate maps should not be faked by a generated "1893 paper".
- Rule: Flow for illustration and characters; real scans for documents and evidence.

**R4.19 Flow prefers over grainy archival (Nov 26, 16:28)**
- What: "Use flow to generate whatever visuals you need. I'd prefer that over grainy boring images."
- Fix: 16 Flow images in `ep1/flow/in/pitch2/` (missionary-era plates, phrenology/Morton charts, skull ladder, DNA plate, student sheets).

**R4.20 Flow adds borders and gets ship details wrong (Nov 26, 04:07)**
- What: Maine plates all had a cream border; side view showed both turrets on the near side.
- Rule: treat Flow plates as mood/reference; model historical hardware from photographs.

---

## R5. Card staging, camera and set rules

**R5.1 Camera and set strategy for cards (Nov 24, 19:13 to 19:15)**
- What: "Do we need to adjust our camera angles strategy and set strategy so movement doesn't look weird?"
- Fix: `CARD_CAMERA_RULES.md`: stay near eye level; move along/toward the stage, never orbit a close card; change facing on a cut or quick snap; 40 to 70 mm on figures; sets as stages with one or two fronts; straight walk paths on flat floor; foreground objects overlapping cards; hands-on-objects cheated; light from the camera's side with cast shadow always on.

**R5.2 Stages with marks, lanes and fronts (Nov 24, 19:17 to 19:23)**
- Fix: `stage_queens_room.py` (two fronts), `stage_palace.py` (gate, upper lanai, wide, drive). The drive front had a palm trunk across the frame; flagpole moved off centre.

**R5.3 Pitchers on the wrong side of the board; dancing soldiers (Nov 25, 12:56 to 13:28)**
- What: "All pitchers are also on the wrong side of the board so it looks like they are pointing off to nothing... The soldiers marching look like they are dancing because we should be seeing their backs... design the sets and shots... around the sprite cards."
- Root cause: the presenting pose always reached screen-right regardless of target; walkers away from camera were given the "toward us" drawing.
- Fix and new rules: every walk runs straight across or straight toward/away from the lens; columns shown from behind; every gesture has a target with the presenter beside it; facings change in a snap.

**R5.4 Docks restaged around cards; jib shot (Nov 25, 13:28 to 13:32)**
- Fix: low lateral truck with carriers in profile (tall crate stacks removed between lens and lane); Ellis: "These work well! Any way to get that jib shot of the docks too?" Jib opens at eye level among goods, booms up so figures shrink.
- Rule: when going high, let the figures get small so the cards don't reveal themselves.

**R5.5 Board pictures must match the shot they push into (Nov 25, 13:32 to 13:57; Nov 27, 02:13)**
- What: J05 pushed into a board still from the old docks wide. Later Ellis noticed "a quick change in the image of classroom on board and what it shows once it's in. It's a bit jarring."
- Root cause: board images were frames from older renders; the camera and students had since changed.
- Fix: re-render board pictures from the current shot's first (or last) frame.
- Rule: any board/print that hands off into a shot must be regenerated whenever that shot changes.

**R5.6 Scientist on wrong side of chart, desks too tall, podium wrong way (Nov 26, 16:56 to 17:00)**
- What: "scientist on wrong side of chart. Desks too tall so you can [not] see students well. Also podium wrong direction"; "desks probably need to be fully rebuilt to fit the sprite cards."
- Fix: lecturer on the chart's left in every shot, pointing into it; benches rebuilt with steeper rake, low seat backs, thin writing shelves; lectern top slopes toward the speaker.
- Rule: furniture in front of cards must be built for the card height; presenters stand on the side they point into.

**R5.7 Lecture hall coverage and camera variety (Nov 26, 21:15 to 21:44)**
- What: "Work on a smooth pan on the stage. Also vary camera angles... so it doesn't sit on an angle for too long. Maybe make the professor walk... Some of the transitions and cuts between camera angles seem weird."
- Fix: 13 short shots, each cut changing angle or size (wide, stage track, board, reverse on students, behind rows, pan on phrenology head, profile, skull, seed jar, ladder wide, hat, side, square-on blank chart); professor walks to the board; jump cut from hat to a near-identical angle removed; render every frame to stop judder.
- Rule: no two consecutive shots at nearly the same angle; long holds get broken up.

**R5.8 Movement was too much (Nov 26, 22:12)**
- What: "maybe movements were a bit too much."
- Fix: every lecture-hall camera move cut to about 40%; HUD panels fade with a small grow instead of bouncing.
- Rule: gentle drifts, not showy moves.

**R5.9 Pitcher entrance pattern (Nov 25, 04:20)**
- Decisions (assistant's recommendations, applied): camera is "the investor" at the head of the table; Preacher and Scientist cards slide together gag kept; guard drawn as a soldier of the Republic; seated rowers until rowing drawings exist.
- Pattern: each pitcher crosses side-on in front of the board, the board changes behind his card as he passes centre, he turns and presents, camera pushes into the board.

**R5.10 Harbor and landing restaged (Nov 25, 14:04 to 14:46)**
- Fix: harbor wide drifts with a foreground schooner; low on the water for the cutter; landing tracked side-on under the veranda then crane behind the column.

**R5.11 Senate wide was straight down (Nov 25, 15:59)**
- Root cause: high angle exposes flat cards.
- Fix: less distorted lens aimed into the chamber, darker room, lamp on the stack.

**R5.12 Foreground objects hiding the subject (Nov 24, 20:39 and 20:48)**
- What: writing table hid her legs (removed from that camera side); wardrobe took a lot of the frame; she ended cropped at the knees after the push.
- Rule: check first and last frames of every move for crops and blockers.

---

## R6. Set design, lighting, textures and dressing

**R6.1 Textures on the bedroom (Nov 24, 20:35 to 20:48)**
- Fix: wallpaper stripes, plaster mottling, wood grain, cloth weave, woven rug, panelled wainscot with dado rail.

**R6.2 Period art on the walls (Nov 24, 20:56 to 21:13)**
- What: "could we add any public domain artwork as a picture or two on the wall?... something that would have been on the wall back then."
- Fix: LOC 1880s photo of Kalākaua; Tavernier's *Wailuku Falls* (c. 1886) from Commons. Second painting download blocked by "too many requests". `assets/art/SOURCES.md` lists sources and rights; framed-picture helper added to the kit.
- Rule: any wall art must have existed by the scene date and be public domain; record it in SOURCES.md; state that it is plausible dressing, not documented.

**R6.3 Objects breaking through others (Nov 24, 21:25 to 21:55)**
- What: "do a detail pass on the bedroom scene set checking for objects breaking through others like the blanket draped on chair."
- Fix: shawl drapes over a real top rail; bed frame outside mattress on slatted base, moved off the rail; trunk clear of bed; shoes on floor; curtain rod brackets; QA tool reports 0 problems in 248 objects; floating-object check made more accurate.
- Root cause of a blocked camera front: back-wall pictures and panels, which the overlap checker cannot catch.
- Rule: run the QA overlap tool and also check by eye in renders.

**R6.4 QA on the other 12 scenes (Nov 24, 21:55)**
- Findings: 49 floating sacks on the docks, lamp-post caps at the palace, Senate wall emblems, banyan roots on King Street.
- Rule: most QA flags are hidden overlaps; triage for the visible ones.

**R6.5 Palace lacked darker details (Nov 25, 13:35 to 13:57)**
- What: "the palace lacks darker details like door and window cutouts and glass."
- Fix: glazed double doors with transoms behind veranda arches; three floors of glazed tower windows with frames, hoods, sills.

**R6.6 Relight/redesign of weak sets in recommended order (Nov 25, 15:59 to 16:13)**
- What: Ellis asked which scenes needed redesign for "dramatic textures and lighting and depth", then "Do it in your recommendation order."
- Fixes: sugar fields (low warm west sun, olive-gold cane, ruts and spilled cane); pineapple (early morning cross-light, cross-lane, missing plants; backlighting failed because flat leaves went dark); church (darker, beams, lime-wash, sun shafts, warm pulpit); Queen's room and hall (dark wallpaper, red hall walls, runner, portraits, lamps); Senate; government building (late-day sun, deeper sky); lecture hall (less fill); committee room (deeper darks, moonlit window).
- Rule: avoid noon light; use low raking sun, foreground depth, and different times of day for similar sets.

**R6.7 Pineapple model above the cart (Nov 26, 02:11 to 02:43)**
- What: "Can we remodel the pineapple that is above the cart in the field?"
- Fix: plumper, golden, raised scales, full crown, sits on the load (was floating); shot starts exactly at "A few years later" (was ~0.9 s late).

**R6.8 Maine and Havana harbor set (Nov 26, 04:01 to 04:27)**
- What: Ellis wanted a built set for the Ep 1 ending tease, Flow plates for inspiration, built with Ep 2 reuse in mind; then "reflection and movement in water? More detail to night sky... buildings around harbor?"; "Keep it moonless."
- Fix: `ep1/blender/maine_ship.py` and `havana.py` from Sigsbee's 1899 account (dark overcast night, buoy heading NW, *City of Washington* astern, *Alfonso XII* to starboard); forward section as a separate group for the wreck; water reflections and slow 12 fps heave; three-tone cloud banks; arcades, balconies, piers, Castillo de la Real Fuerza.
- Rule: build hero sets as reusable files across episodes; follow the historical record (no moon) over looks.

---

## R7. Cuts, transitions and pacing

**R7.1 First assembly felt sloppy (Nov 24, 13:38; Nov 25, 02:41)**
- What: "our original test cut just felt waaaay sloppy and not polished - lots of bad transitions." First cut ran 11:55 with placeholder slates, borrowed footage and a hard cut where a wipe should be.
- Root cause: the assembler ignored the dissolves, pushes on held frames, music carries and tails; every join was a hard cut. The re-cut plan also found 19 frozen holds and wrong quote cards.
- Fix: `RECUT_PLAN.md`; assembler now does dissolves, slow push on frozen frames, held tails, music lift in tails, music carried across ch 5 to 6, uncompressed audio joining, frame-exact boundaries.
- Rule: no dead holds; every join is designed.

**R7.2 Single music cue per scene, max 7 to 8 (Nov 25, 02:41)**
- Fix: music plan of 8 tracks, one per chunk (old cut had 15 cues).

**R7.3 Magnates-style transitions around cards (Nov 25, 02:51)**
- What: Ellis asked to redo all 3D animations, environments, shots and "magnates media style transitions" around the 2D sprite card plan.
- Fix: `EP1_3D_REDO_SHOTS.md` with shared camera language.

**R7.4 Committee of Safety scene (Nov 26, 14:50 to 15:34)**
- What: "The transition to the committee of safety scene is weird... timing on the guns being on table doesn't make sense... there is no punchline... The timing is off. Also the transition out the window is weird and looks unprofessional."
- Root cause: room was rendered before the sentence got longer, so rifles appeared ~2 s before "Committee of Safety" was said; the room also appeared 1.5 s before the logo click.
- Fix: bare table holds through the name; new VO "Safety, it turned out, came with rifles." with the rifles on "rifles"; window flight and black blocks removed, straight cut to daylight harbor on "The help came from..."; Liliʻuokalani card holds to the click. Ellis: "Keep it."
- Rule: re-time renders whenever narration changes; every set-up line needs a payoff (voiced or on screen).

**R7.5 Beam-in for pitchers and rifles (Nov 26, 15:47 to 16:00)**
- What: "some sort of animation the 4 pitchers appearing like beamed up from the ground... All at same time? ... guns... teleport in too."
- Fix: shared `render/beam_fx.py`; cream and mustard light columns in poster style; rifles flash in nearest first. Known rough spot: lamplight tints the Scientist yellow briefly.

**R7.6 Pitch meeting felt rushed (Nov 26, 16:24)**
- What: "it feels rushed script wise and also rushed visuals wise. The scientist visuals also are generic... Business and navy parts are fine." Preacher had ~15 s, Scientist ~20 s vs Admiral ~50 s.
- Fix: script additions (see section 9), hold on each pitcher's name, new visuals.

**R7.7 Too much time on Strong's card vs church (Nov 27, 01:37 and 02:06)**
- What: first "we don't have enough time with the Strong sprite before we duck into the church. Maybe add 2 seconds"; then "More time in the church scene and less time on the image of Strong with the doc."
- Fix: Strong stays ~2 s longer in the room; later church holds until "His pitch was" (~5.5 s, played at 82% speed to avoid freezing), Strong card down from ~9 s to ~5.5 s, *Our Country* pops in immediately.
- Rule: avoid long static portrait holds; slow a shot rather than freeze it.

**R7.8 Mahan picture before Josiah Strong (Nov 26, 22:12 to 22:27)**
- Root cause: Strong card clip in-point at 7.2 s while Mahan's card was still fading out.
- Fix: in-point moved to 8.6 s.
- Rule: check in-points of reused reel clips for the previous card's fade.

**R7.9 Stray document flash after the flag raise (Nov 26, 23:36 to 23:42)**
- What: "After American flag raises and before Dole, something appears for a second that shouldn't be there. A doc of some sorts."
- Root cause: a Declaration of Independence card flashing between flag raise and protectorate card; also a protectorate card flicker before "annexation".
- Fix: card cut; flag holds; later shot starts after the card clears.
- Rule: scan every join frame by frame for one-second leftovers from neighbouring clips.

**R7.10 Gray frames around harbor and palace (Nov 26, 02:54 to 03:31)**
- What: "weird camera cuts on 3d scenes around the harbor and palace? Like you don't see anything but gray?"
- Root causes: sugar-sack camera stopped so close the sack filled the frame (flat olive); unfinished boat wipe whose blank hull panel filled the frame (EDL labelled "not composited yet"); out-of-focus veranda post near the lens as a gray bar.
- Fix: camera pulled back; boat removed from last second; posts removed.
- Rule: never ship a shot labelled "not composited"; check for near-lens geometry and full-frame fills.

**R7.11 Palace openings and texture disappear at end of pull-back (Nov 26, 03:34 to 03:45)**
- Root cause: the drawn palace print card opened on a saved still from an older render (blank towers); the flag moves were also old renders.
- Fix: swapped the still and re-rendered the flag moves.
- Rule: when a set changes, list every derived still, print and board that used it and regenerate them.

**R7.12 "It wasn't" wipe instead of vanish (Nov 27, 02:06 to 02:13)**
- What: "find a better way to show that the science wasn't real than just the image immediately disappearing... Maybe it getting wiped away."
- Fix: five back-and-forth eraser strokes top-down over ~2/3 s.

**R7.13 Drop effect on desk photos (Nov 27, 01:37 to 02:01)**
- What: "can we add a true drop effect to the photos on desk... like dropping from the top?"
- Fix: each print falls from above the frame, accelerating, lands on its cue word with a hop and wobble, shadow firms up; first print drops on "was already old" so it is seen falling.

**R7.14 Desk shot showing black and roaming camera (Nov 26, 21:15 to 21:44)**
- What: "pull out more and ensure we don't see any black when the camera moves. Have each image drop on top of another instead of moving the cam all over."
- Fix: wide hold with slow creep, prints pile slightly off and turned, view stays inside the tabletop.

**R7.15 Placeholder slates in the cut (Nov 25, 20:41 to 21:42)**
- What: "How can we address the placeholders with graphics you produce?"
- Fix (`tools/desk_c.py`): two-tablet rocking balance question card (settles only in ch 9); planters' version under WHAT THE PLANTERS CLAIMED with map pins and the Blount line; January 1895 rising map; *Hawaii's Story* title page. Blount Report scan not needed.

**R7.16 Old 3D people still in the cut, including the cold open (Nov 25, 22:57 to Nov 26, 00:04)**
- Root cause: only ch 4 shots had been re-rendered with cards; every other 3D clip was a copy of the old render used as a stand-in, and this had not been flagged.
- Fix: 13 shots re-rendered with cards (Queen window shots, flag swap, harbor sack, sugar fields, harbor crew, landing marines, crowd, pineapple workers).
- Rule: keep a shot status table (old render / new render / draft / final) and never let stand-ins go unflagged.

**R7.17 Old pineapple fruit-cup drawing instead of the can (Nov 25, 02:41; 23:00; Nov 26, 03:31)**
- What: "the fruit cup illustration probably not needed. maybe we use this image as a cutout of the can?" then later "noticed the old pineapple can drawing was there and not our new image."
- Fix: cubes drop into the real Dole can photo; "Dole refused." hold card also re-rendered.
- Note: the can label was not in use until the 1930s (flagged in code).

**R7.18 Tariff explainer dotted box misplaced (Nov 26, 02:11 to 02:43)**
- Root cause: box left edge at the middle of the first U.S. sack, ran ~100 px past the last, stopped mid-sack when widening; Cuba overlapped Hawaiʻi ("SUGAFSUGAR").
- Fix: box wraps the two U.S. sacks and coins, then grows over the whole Hawaiʻi sack; Java/Cuba spaced.

**R7.19 Explainer reel length drift (Nov 25, 03:54 and 15:37)**
- Root cause: re-rendered explainers reel came out 0.57 s longer; later in-points slid, so the coaling map ran into a "SUGAR" card at 1:25.
- Rule: after re-rendering any reel, re-check every in-point that references it.

**R7.20 Episode runtime growth**
- Ep 1 went 10:31 (script) to 11:55, 12:26, 12:46, 12:50, 12:53, 14:09, 14:07, 14:15 (final preview). Most growth was requested content.
- Rule: track runtime against the series budget after each change.

**R7.21 10-minute black screen (Nov 27, 02:57 to 03:00)**
- What: "10 min mark - there is blank black screen with nothing... maybe fill it with a simple illustration of Liliu being put back on throne or having a crown drawn on our vector sprite of her?" then "what about the sprite cards we made for her instead?"
- Root cause: the Cleveland quote card ran out of footage and the assembler held its last frame, which was the reel's dark transition (1.6 s, flagged as `HOLD 1.64 s` in `assemble.py --list`).
- Fix: the Cleveland card now ends on "and he asked"; a new shot (`ep1/tools/liliu_crown.py`) shows her sprite (`queen3/pb1`) with a teal marker crown drawing itself on above her head, sparkle ticks and a slow push. A first version used the traced archival portrait card; Ellis preferred the sprite.
- Rule: every `HOLD` in the shot list gets looked at; character beats use the character's sprite.

---

## R8. Reels, quote cards, explainers, maps and HUD

**R8.1 Empire map redesign (Nov 24, 23:25 to Nov 25, 00:45)**
- What: "I don't like this map design. Can we make a vector version of our own that fits the canvas size?" then "similar illustrations but vector would be cool"; "I love the map!"
- Fix: `ep1/tools/empire_map.py` makes SVG and PNG at 1920x1080: Pacific-centred, Hawaiʻi uncoloured, ribbon title "THE EMPIRES · 1890", steamer routes, 15 coaling anchors, ships, compass rose, old-map border, legend. People left out because the original poster's figures were colonial stereotypes.
- Rule: generate our own vector replacements for period art with problematic content.

**R8.2 Safe-frame padding on all scenes (Nov 25, 01:23 to 03:54)**
- What: "ensure everything is centered on screen with padding on all 4 sides with no runoff."
- Root cause: layouts baked into 2D renders overran the 5% margin (Alaska panel, tariff, Strong/Cleveland/Liliʻuokalani quotes, apology page, Maine).
- Fix: `qcard.py` centres portrait and quote as one block inside the margin during the push; book pages capped at 600 px; credits above the bottom margin. Fonts had been silently falling back on Windows (fixed).
- Rule: audit every 2D generator against the 5% safe frame; confirm fonts load on Windows.

**R8.3 Social Darwinism card framing (Nov 25, 15:37 to 15:43)**
- What: "be careful with the way we present social darwinism graphic so it doesn't seem like we are presenting that as fact."
- Fix: "WHAT ITS BELIEVERS CLAIMED" label, definition in quotes, "a pseudoscience" tag, card held ~1/3 s longer; the dominant slab changed from teal (the series' U.S. colour) to neutral grey.
- Rule: present discredited ideas as claims, with a verdict on screen; watch colour coding that implicitly endorses.

**R8.4 Same treatment for the planters' argument (Nov 25, 20:42)**
- Fix: WHAT THE PLANTERS CLAIMED label in coral.

**R8.5 Images on the chart board vs full-screen AI plates (Nov 26, 17:00 to 17:14)**
- What: "Can we find a way to animate some of the images so they don't just seem like we used AI images raw"; "If they are full scenes, i don't think they will look good. Maybe... drop onto a wooden desktop, looking like old vintage photos with crinkled paper and white borders?"; "a brand new vector style wooden tabletop"; "even more damage to photos please."
- Fix: eight missionary-era plates drop onto a new vector wooden tabletop as aged sepia prints with white borders, creases, stain rings, foxing, scratches, torn nick, folded corner.
- Rule: never show Flow plates raw full-screen; present them as physical objects in the world.

**R8.6 Modern image on an 1890s board (Nov 26, 17:19 to 17:26)**
- What: "does it make sense to have the image of modern teens on an old board in the 1890s?... maybe a modern HUD of some sorts like in a lab?"
- Fix: hard cut to a modern lab HUD for the modern-science lines (SKULL VOLUME, NO LINK TO INTELLIGENCE; RANKING BY RACE, NOT VALID; helix with 99.9%). The lecturer leaves the stage so an 1880s scientist doesn't present modern genetics.
- Rule: keep anachronistic content out of period sets; switch visual language for modern facts.

**R8.7 HUD refinements (Nov 26, 21:15 to 21:44)**
- What: "the skull outline looks bad... source one to trace... Wikimedia Commons or flow... not sure the image of the tower in the modern HUD makes sense"; "Make the HUD look more cartoon like but still futuristic."
- Fix: skull traced from a public-domain Commons drawing (Mariana Ruiz Villarreal, LadyofHats); tower replaced by three overlapping variation curves with struck-out rank tags; chunky rounded panels with thick outlines; fade-outs bug fixed (they never faded).

**R8.8 Herbert Spencer image (Nov 26, 20:56 to 21:09)**
- What: "Not sure we need the Herbert Spencer image any more. Maybe keep it in the classroom and write survival of the fittest on the board?"
- Fix: Spencer card cut; "Survival of the Fittest" chalks onto the board with "H. Spencer, 1864".

**R8.9 Lecture chart content (Nov 26, 16:24 to 17:26)**
- Fix: board changes with narration: phrenology head, Morton's skull and seed jar, ladder of identical skulls with a top hat on "His own came out on top", wiped on "It wasn't."
- Rule: ranking shown as identical skulls; no racial caricature on screen.

**R8.10 Rising map dates (Nov 25, 21:42)**
- Note: Diamond Head (Jan 6), Mōʻiliʻili (Jan 7), Mānoa (Jan 9) came from the assistant's knowledge, not repo research; flagged to confirm before final.

---

## R9. Narration, script and re-voicing

**R9.1 Re-voicing method (Nov 25, 17:29 to 17:45)**
- What: "Go ahead with transitions and vo... Make sure to do it as we did the others."
- Fix: Ellis's cloned "Ellis" voice, chapter settings, levelled to channel voice level, same word-timing step. Lines inserted into existing pauses at their quietest point, so no other word moved; originals in `public/audio/_pre_vo_patch/`.
- Rule: never re-voice a whole chapter for a single line; it breaks all word-synced 2D pieces. Patch into pauses and shift later timings.

**R9.2 Four chunking-review lines (Nov 25, 14:46 to 17:45)**
- Lines: ch 4 closer "These pitches came from different men in different decades, and nobody ever put them in one room. But they all fit one place."; ch 5 "...They lived in Honolulu."; ch 6 "the planters acted"; ch 8 "That was the stack of paper."

**R9.3 Dole mention held until the can (Nov 26, 02:11 to 02:43)**
- What: "Maybe we hold off on mentioning Dole until the actual comment with the can?"
- Fix: Sanford line ends "...a lawyer named Sanford Dole."; James line: "Yes, Dole. As in the fruit cups."; company sentence removed; reused existing recording.

**R9.4 Committee punchline (Nov 26, 15:01)**
- Line: "Safety, it turned out, came with rifles."

**R9.5 Preacher and Scientist rewrite (Nov 26, 16:24 to 16:37)**
- What: Ellis suggested working in White Man's Burden and phrenology, with about a minute to add.
- Decision on Kipling: poem published February 1899, after annexation, written about the Philippines and planned for Ep 3; using it here is out of order. Tease later removed.
- Ellis: "Not sure I like the same man beat... I don't think the same man part is needed." Cut.
- 8th-grade pass ("Maybe we do a pass on being worded for 8th graders?"): vague phrases made concrete ("an alphabet so it could be written down", "started sugar plantations"); Morton's assumption stated (bigger skull meant smarter race); phrenology moved to its own paragraph (one vocab term per paragraph); sentence not starting with "And"; signpost removed.
- "We need to make sure the did well comment is explained and also the science not being real is worded to include modern science has disproven the studies": added "In other words, families that came to help ended up rich, and several of the planters in this story came from them." and "Scientists today have shown that skull size doesn't measure intelligence, and that races can't be ranked at all. Any two people share about 99.9 percent of their DNA."
- "a bit more explanation and context on the Christian missionary part and also mention we'll come back to it in another episode": added kapu ended 1819 before missionaries arrived 1820, Kaʻahumanu, alphabet, pressure against hula, advisers to kings, and "We'll meet missionaries again later in this series, in China." (one allowed signpost, at Ellis's request).
- Rules: balanced (help and pressure side by side, narrator not taking sides); "did good, did well" kept unattributed ("an old line") because it has no single source; hula shown respectfully (an ipu drum set aside, not dancers being stopped).

**R9.6 Line changes before final (Nov 27, 01:37 to 02:01)**
- "and that place was Hawaii" added after "they all fit one place".
- "It belonged to a queen" became "It belonged to the Queen you met at the very beginning."
- Pitcher lead-ins: Ellis wanted something like "and then there was the scientist" instead of an abrupt name; assistant chose numbered pitches ("First pitch. The Businessman." ... "And the last pitch. The 'Scientist.'"), each voiced separately into the pause.

**R9.7 Subscribe reminder lines (Nov 25, 01:39; Nov 26, 14:31 to 14:40)**
- What: Ellis asked whether a subscribe reminder had been recorded; neither had.
- Lines: mid-video "Quick favor: hit subscribe. It's free, and unlike that treaty, it doesn't need two-thirds of the Senate." (end of ch 6 after "Partly because of a stack of paper."); end screen "Thanks for watching. If you want more stories like this one, subscribe, and I'll see you next time." (starts 1 s in).
- Issue: picture holds on the Senate paper stack ~7.5 s under the mid-video plug (long).

**R9.8 Unheard audio**
- The assistant repeatedly noted it could not listen to new VO or watch at full speed; Ellis's ear is the check for tone match and seams.
- Rule: always flag new VO spots for Ellis to listen to.

**R9.9 Voice study rules applied (Nov 24, 04:28; Nov 26, 16:29)**
- From `VOICE_STUDY.md`: grade 7 to 9 spoken level, long then short sentences, contractions, no "we" for America, no announcing the question, every dry line literally true, one vocab term per paragraph, plain meaning first then the word, no signposts, gloss terms in the sentence.

---

## R10. Music and mix

**R10.1 Placeholder music from catalog (Nov 24, 13:13)**
- What: "Still not sure on music yet so feel free to use placeholders from our current catalog." `MUSIC.md` lists choices.

**R10.2 Music plan, 8 tracks (Nov 25, 14:46)**
- Cold open hushed unease; old guard daylight to unease; pitch meeting; same islands cool mechanical; heist dark thriller; "he has, we have" grave irony; Under Protest grief with a spine on reed organ; ending reflective, darkening.
- Caveat: `rc_resolve` (ACE-Step) is not approved for release.

**R10.3 Suno prompts with lengths (Nov 26, 14:09 to 14:19)**
- What: "give me the new suno prompts in the chat? Be sure to include length needed for each"; "same rules as the other 4. They don't have to be period specific."
- Settings: Custom, Instrumental on, structure tags in Lyrics, exclude "vocals, choir, humming, wordless vocals" plus per-track extras, 2 to 4 takes, keep the one whose first 30 s already work, Extend if short, MP3 named exactly.
- Files: `ai_locked_room`, `ai_old_rule`, `ai_pitches`, `ai_same_islands`, `ai_heist`, `ai_charge`, `ai_under_protest`, `ai_reckoning`.
- Rule: neighbouring tracks in different keys; state the chunk length plus margin.

**R10.4 Pitches must not feel optimistic (Nov 26, 14:11)**
- What: "i don't want the pitches to feel optimistic tbh."
- Fix: T3 rewritten in D minor, "confident, calculating, hungry", excludes "uplifting, happy, triumphant, inspirational"; kept short of ominous so the heist stays darkest. This contradicted the plan's "believe the pitch"; plan file not updated.

**R10.5 Track runs click to click, no silence (Nov 26, 14:31 to 14:40)**
- What: "Make sure there is no silence. Tracks should run chunk click to chunk click."
- Fix: seven new tracks each start at the opening click and run to the closing one; all music drop-outs (Declaration lines, "I yield", "It wasn't.", joke holds) removed; drop-out points kept in the cut list. Levels matched about 13 units under the voice. Reckoning starts 20 s in so it fades with the end screen.

**R10.6 Under Protest cue (Nov 26, 14:40 to 15:42; Nov 27, 02:57 to 02:59)**
- What: chunk 7 had no new track; `rc_resolve` looped as a stand-in. A new T7 prompt (1:40+) mapped sections to narration and warned to regenerate rather than trim if the melody arrives in the first 20 s. Later Ellis: "The music cue for the captive scene of Lili at 11 min is not the right cue" and supplied `2- The Question.mp3`: "use the question cue instead of under protest."
- Fix: copied to `music/cues/ai_question.mp3`; ch 8 now plays it from the start (level-matched like every bed). `ai_under_protest` was never made.
- Rule: never ship an unapproved temp cue; when a planned track is missing, ask Ellis which existing track fits.

**R10.7 Pitches track too short after rewrite (Nov 26, 17:26)**
- Root cause: chapter 4 grew to ~4:18; track is 3:10.
- Fix (preview only): middle repeated with crossfade at 3:02 (`ai_pitches_long`). Real fix: Extend in Suno to 4:30+.
- Rule: when script grows, re-check every cue length against its chunk.

**R10.8 Music levels too loud (Nov 27, 02:57)**
- What: "all music levels need to be lowered and mixed better with appropriate voice levels."
- Root cause: measured, the beds sat 12.5 to 15 LU under the -18 LUFS voice and varied by chapter; tails lifted up to 1.4x; no ducking.
- Fix: EDL `"mix"` block read by `assemble.py`: every bed level-matched to -32 LUFS from the cue's measured loudness (cached in `build/vo_cut/cue_lufs.json`), ducked about 6 dB under the narration by a sidechain compressor that recovers in pauses, tail lifts off; SFX cues (`"sfx": true`) skip both.
- Rule: set the mix block at the first assembly; measure, don't eyeball.

**R10.9 Music into end screen without a blip (Nov 27, 03:06)**
- What: "make sure music carries smoothly from end of final scene to the end screen without blipping."
- Root causes (three, found by measuring RMS every 0.1 s across the join): (1) the end screen's baked-in `ai_reckoning` was at the old fixed level, 1.1 dB above ch 9's new level-matched bed; (2) the new ducker cut the music dead when the narration ended, because ffmpeg's `sidechaincompress` stops when its key input stops, leaving 1.5 s of digital silence before the end screen (and clipping every chapter tail); (3) the chapter's 0.6 s dip-to-black also faded the audio, pulling down the carried cue.
- Fixes: `brand_beats.py end_cue_vol()` computes the same level as the assembler and `brand_beats.py endaudio` remixes only the sound; the ducker's key is padded with `apad`; a chapter whose cue carries out (or in) skips the audio fade, so only the picture dips.
- Rule: after any mix change, scan every join with `astats` and `silencedetect`; a `-inf` run is a dropout.

**R10.10 Explosion sound (Nov 27, 02:38)**
- Root cause: the assembler has no separate SFX track.
- Fix: distant-explosion sound added as a short music cue.
- Rule: add an SFX track to the assembler.

**R10.11 Loudness**
- Target −14 LUFS; measured −14.3 overall (Nov 25, 17:45). Audio joined uncompressed before encoding to avoid clicks.

---

## R11. Brand beats: intro, logo click, subscribe, end screen, title card

**R11.1 Openings, stingers, end screen from Gilded Age videos (Nov 25, 01:23 to 01:39)**
- What: "Ensure we also have the chunk logo click between each scene. Look at openings and scene transition stingers from the gilded age videos... fun end screen... sub reminder near the end."
- Fix: *Paper Bombs* (Balloon War v2) used as reference; 5.5 s Chunk intro with jingle; logo snap (~1.5 s, cut from the *Paper Bombs* render because Remotion was not installed) before chapters 3, 4, 5, 7, 8, 9, not between 5 and 6 (the map dive runs through); subscribe note ~72% in; 20 s end screen. `edit/BRAND_BEATS.md`.
- Note: the Gilded Age episodes themselves were not on this computer.

**R11.2 Extra logo click in chapter 6 (Nov 25, 14:46 to 17:45)**
- Fix: new break at "In January 1893..." splitting a ~4-minute chunk.

**R11.3 End screen within YouTube limits (Nov 26, 14:37 to 14:38)**
- Finding: copied from channel's published end screens: two video boxes 604x340, subscribe circle 300; within ~10 px of a third-party template (615x345, 294x294); 130 px from bottom, 196 from right; 20 s, three elements. YouTube publishes no pixel spec.
- Rule: verify in YouTube Studio on an unlisted upload.

**R11.4 Logo intro and title in the same frame (Nov 27, 00:20 to 00:28)**
- What: "The chunk logo intro and episode title should be in same frames like we did them in the later gilded age episodes."
- Fix: logo assembles, lifts and shrinks to the top while the pitch room fades in; title slaps in under it; saves ~2 s. Built without the reference episode (Reform-Era folder missing).
- Rule: keep the later Gilded Age episodes' files available locally for brand reference.

**R11.5 Episode title (Nov 27, 00:20 to 01:24)**
- Ellis proposed "America Changes Course"; assistant offered alternates; Ellis chose "America Changes Course". Type made smaller to stay in safe area. Subtitle "How America Talked Itself Into an Empire" kept, so "America" appears twice (flagged). Chapter 4 stays "The Pitch Meeting".

---

## R12. Blender rendering technical issues

**R12.1 Blender 5 compositor blur drew a bright ellipse (Nov 24, 18:19)**: vignette disabled.
**R12.2 Card hook checked each card twice per frame (Nov 25, 04:20)**: second check saw no movement, so walkers slid in standing drawings; fixed.
**R12.3 Card hook alternate-frame standing swap (Nov 25, 13:28)**: walker mistaken for standing on alternate frames, dropping in the front-facing drawing; fixed.
**R12.4 Card swap hid props attached to the body (Nov 25, 14:46)**: flag vanished; props can opt out.
**R12.5 3/4-back drawings turned faces toward camera (Nov 25, 16:13)**: anyone facing away uses full back view, applied to every scene.
**R12.6 Facing turn was gradual not a snap (Nov 25, 04:20)**: noted for fix.
**R12.7 Cards slightly brighter/darker than room (Nov 25, 01:04; Nov 24, 20:16)**: keep cards near printed colour; dim if needed.
**R12.8 `render/cards_hook.py`** swaps people for cards without editing scene scripts; normal runner did not use it at first (one-line change); costume mapping so the Businessman pitcher does not appear in the church crowd (crowd uses the gentleman).
**R12.9 Every-other-frame renders judder (Nov 26, 21:44)**: render pans and walks on every frame.
**R12.10 Lamplight tints a card during beam-in (Nov 26, 16:00)**: Scientist goes yellow briefly.
**R12.11 Flash lit the water in hard patches (Nov 26, 04:18)**; reflection may be too strong.
**R12.12 Sugar-sack shot failed in first full render (Nov 24, 13:38)**: bug fixed and re-rendered.
**R12.13 Runner carries on past up to 8 failures in a row** (commit `5509ddf`, listed in git status).
**R12.14 Scripts read text as UTF-8 on Windows; church_scene.py added** (commit `45c653c`).

---

## R13. Assembler / EDL technical issues

**R13.1 Edit is `edit/EDL.json`, built with `python tools/assemble.py`** (Nov 24, 13:38).
**R13.2 Transition support missing**: see R7.1.
**R13.3 Per-chapter EDL** (`edit/EDL.ch04_cut.json`) used to cut one chapter without touching the main list (Nov 25, 15:37).
**R13.4 Reel length drift breaking in-points**: see R7.19.
**R13.5 Stand-in clips without status**: see R7.16.
**R13.6 Clip in-point catching previous card's fade**: see R7.8.
**R13.7 Backup EDLs** saved before each change (`EDL.before_brand_pass.json`, `EDL.recut.before_placeholders.json`, `before_cards`, `before_dole_move`, `before_doc_fix`).
**R13.8 No SFX track**: see R10.10.
**R13.9 Placeholder captions on screen** ("new VO to record", labelled stand-ins) were useful for review.

---

## R14. Review and delivery

**R14.1 Phone previews and the red triangle (Nov 24, 13:38; Nov 26, 14:40 to 14:41; 21:09)**
- What: "Can't view the video on my phone. There's a red triangle."
- Root cause: files over the 30 MB phone/web limit (74 MB, later a 39 MB phone copy).
- Fix: 480p with more compressed audio (25 to 28 MB); 360p at 27 MB earlier.
- Rule: always send a phone copy under 30 MB alongside the 720p desktop file.

**R14.2 Assistant cannot watch or listen at full speed**
- Every preview was checked by stills, contact sheets and silence scans; Ellis caught motion issues (flicker, dancing, gray frames, flashes, jarring board change).
- Rule: Ellis does a full-speed watch on every preview; the assistant lists exactly what it could not verify.

**R14.3 YouTube metadata (Nov 27, 03:03 to 03:06)**
- Title recommended: "How America Talked Itself Into an Empire" (alternates "The Queen Americans Locked in Her Own Palace", "Why Did America Take Hawaiʻi?"). Description in `ep1/review/YouTube_description.md` with chapters, "In this video", APUSH line, stickers, image credits; tags listed; pinned comment "Betrayal or expression? Where do you land after this one?". AI disclosure goes in the Studio checkbox ("Yes"), not the description.
- Ellis: "give me the description and tags in chat so i can copy and paste."
- Thumbnail: Ellis chose "the bottom right one on the sheet" (V4).

**R14.4 Final preview (Nov 27, 02:23 to 02:38)**
- 14:15; 720p 80 MB desktop, 480p phone. The harbor explosion ending had not actually been in the cut (only stills); built then: night harbor, bow erupts in poster burst with flash, shake, push; cut to the *Journal* "TORPEDO HOLE" page on "Or with a newspaper."
- Rule: verify a requested element is in the cut, not just built.

---

## R15. Tooling and installs

**R15.1 Playwright (Nov 25, 01:39 to 02:26)**: needed to re-render 2D scenes; installed in `projects/Hawaii_Samples` with Chromium.
**R15.2 OpenCV and SciPy (Nov 25, 02:26 to 02:28)**: permission check blocked pip; Ellis ran `python -m pip install --user opencv-python-headless scipy` in their own terminal; asked "how do I open the terminal" (Run button or Windows key, powershell).
- Rule: list all dependencies of the 2D generators up front; give Ellis step-by-step terminal instructions.
**R15.3 Remotion not installed (Nov 25, 01:39)**: logo click cut from an existing render.
**R15.4 ElevenLabs plugin (Nov 25, 17:11)**: the `/plugin` commands couldn't be run by the assistant; equivalent entries written to `C:\Users\ellis\.claude\settings.json` (marketplace `elevenlabs/plugin`, plugin `elevenlabs@elevenlabs`); loads in a new session.
**R15.5 ElevenLabs API key (Nov 25, 17:29 to 17:45)**: a key was pasted in chat (value omitted here); stored in `ep1/.env` (git-ignored); ~400 of 55,491 characters used; recommended rotating it.
- Rule: never paste keys in chat; put them in `.env`.
**R15.6 MPFB2 and Blender versions (Nov 24, 16:57; 13:23)**: renders on Blender 4.1 EEVEE; character tests in Blender 5.3.
**R15.7 Claude in Chrome for Flow (Nov 25, 02:53)**: Ellis's signed-in session; no password handling.

---

## R16. Content sensitivity and accuracy

**R16.1 Fictional scenario out of the video**: see R2.3.
**R16.2 Social Darwinism not presented as fact**: see R8.3.
**R16.3 "Did well" explained**: see R9.5.
**R16.4 Modern science disproves the studies**: see R9.5; 99.9% DNA figure.
**R16.5 Respectful Queen**: dignified, never caricature; no Cogswell portrait beside her; no fancy-dress regalia; "miniature" framing (3.12).
**R16.6 Pitchers never caricatured**: Scientist "mad professor" redrawn as a neat lecturer; "the point is that his idea sounded respectable."
**R16.7 Empire map without colonial stereotypes**: 8.1.
**R16.8 No racial caricature in the skull ranking**: 8.9.
**R16.9 Hula respectfully shown**: 9.5.
**R16.10 Kipling chronology**: 9.5.
**R16.11 Royal Guard in 1895**: Royal Guard no longer existed; guard drawn as a soldier of the Republic.
**R16.12 Missionary history accuracy**: kapu ended 1819, missionaries 1820.
**R16.13 Dole can label anachronism**: label from the 1930s.
**R16.14 Moonless night**: from Sigsbee and lunar dates; not checked against an almanac.
**R16.15 Unverified items to confirm**: 1895 rising dates; Maine findings; various Ep 2 to 4 facts on verify lists.
**R16.16 Péralte**: describe rather than show; do not download the photo of his body.
**R16.17 Real people from photos**: Mahan and Strong faces from public-domain photographs, likeness kept, never caricatured.
**R16.18 AI disclosure**: Studio checkbox, not description.

---

## R17. Ellis's stated preferences and standing rules

Style
- 3D soft-lit low-poly sets with flat 2D travel-poster cut-out characters ("pairing the 3d style with 2d flat works").
- High-budget look the channel can be identified with; low poly but high detail; "cute, while maintaining a certain maturity".
- More detail, immersion, textures, occlusion, shadows, drama, depth.
- Faceless or simplified faces; respectful, not realistic, never caricature.
- Prefers Flow-generated visuals over "grainy boring images", but never raw AI images full-screen: present them as objects (damaged vintage prints on a vector wooden tabletop).
- HUDs: cartoon-like but futuristic.
- Camera: varied angles and shot sizes, smooth pans, not too much movement, no weird cuts, no black edges, no gray frames.
- Characters gesture toward their targets; marching columns from behind; walkers toward camera use front walks.

Script and wording
- Clarity rules from the writing study; 8th-grade wording.
- Explain dry lines ("did well"); state that modern science disproved race science.
- Pitcher introductions need connective lead-ins, not abrupt names.
- Remind viewers of earlier characters ("the Queen you met at the very beginning").
- Keep the fictional classroom scenario out of the video.
- No optimistic music under the pitches.

Audio
- One music cue per chunk, 7 to 8 total, running click to click with no silence.
- Music lower than voice, mixed well.
- Music must carry into the end screen without a blip.
- Subscribe reminders voiced mid-video and on the end screen, as in the Gilded Age videos.

Workflow
- Prompts for Flow and Suno delivered in chat, paste-ready, as one long agent prompt; include lengths for Suno.
- Wants to see motion before committing to a style.
- Low-res previews during iteration (480/720); phone-viewable copies.
- Use Ellis's browser if needed; download anything reasonably attributable.
- Commit everything at milestones; write a lessons-learned doc for future videos ("very extensive").
- Comfortable letting the assistant design supporting characters.

## R18. Decisions made

- Series look: 3D sets plus flat travel-poster 2D card characters (Nov 24, 20:26); poster-restyled sets rejected.
- Travel-poster style chosen from the six-style Flow test (Nov 24, 19:51).
- Flat palette over textured skin (Nov 24, 16:58).
- Queen sprite production: three sprites per image, v3 templates.
- Pitcher likenesses approved (Nov 25, 00:51); taller pitcher proportions accepted.
- Guard: soldier of the Republic; camera as "the investor"; Preacher/Scientist slide-together gag kept; seated rowers (Nov 25, 04:20).
- Empire map: own vector map with illustrations (Nov 25, 00:45).
- Pineapple beat uses the real Dole can cut-out; Dole name held until the can.
- Committee punchline kept ("Keep it", Nov 26, 15:34).
- Beam-in effect for pitchers and rifles.
- "Same man" beat cut; Kipling held for Ep 3; missionaries to return in Ep 3 (China).
- Herbert Spencer card removed; chalk on board instead.
- Maine ending built as a 3D Havana harbor set, moonless, reusable for Ep 2.
- Title card: "AMERICA CHANGES COURSE" (Nov 27, 01:19); chapter 4 stays "The Pitch Meeting"; subtitle "How America Talked Itself Into an Empire".
- YouTube title proposed: "How America Talked Itself Into an Empire"; tags and description as in `ep1/review/YouTube_description.md`.
- Thumbnail: bottom right (V4).
- Music: eight Suno cues (`ai_locked_room`, `ai_old_rule`, `ai_pitches` minor-key, `ai_same_islands`, `ai_heist`, `ai_charge`, `ai_under_protest`, `ai_reckoning`); seven delivered into a new music folder; captive-scene cue switched to "The Question" (`2- The Question.mp3`) instead of Under Protest.
- ElevenLabs cloned "Ellis" voice for all added lines.
- End screen layout copied from the channel's published end screens.
- Ep 2 answer options A/B and other series decisions (episode length, Péralte photo, Ep 3 endings) were raised but are not recorded as decided in the source files.
