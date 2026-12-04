# American Imperialism: production playbook (what Ep 1 and Ep 2 taught us)

Written Nov 29, 2026, at the end of Ep 2 ("Outside the Gate"). It's the one place that says how this series is made: the
look, the 2D pieces, maps, sprites, Blender, sound, music, the edit, and Ellis's standing preferences. Read it before
starting any episode. The details live in the files it points to.

Paths: **project** = `C:\15minhistorystyle\projects\American_Imperialism\` (git repo `15minhistorystyle`);
**render repo** = `C:\Imperialism-Video\` (worktree `.claude\worktrees\american-imperialism-ep2-6731ee`); **renders** =
`C:\15minhistory_renders\projects\American_Imperialism\<ep>\renders\` (on C: since Nov 30, 2026, never in git; the USB SSD
D: has a corrupted file system and is not used until it's repaired).

---

## 1. Ellis's standing preferences (the short list)

- **Visual life everywhere.** Every 3D shot needs movement:
  - no frozen card people, no gliding (feet must step), full-stride walks;
  - varied pace and phase in crowds;
  - wind, birds, smoke and water motion.
- **Real images wherever they exist**, given a physical treatment: photo paper or newsprint on the wooden desk, with
  shadow, curl and wear. Ellis likes period newspaper drawings (Remington, the World's camp pages). **Ask before downloading.**
- **Flow (Google Flow, in Chrome) for anything drawn:** sprites, textures, plates, concept sheets. One output per request
  (x1, never 2x).
- **Map terrain is sculpted by hand**, never from real elevation data. It doesn't have to be accurate.
- **On-screen text must be readable**, but no dead air. Text stays up for its reading time, and holds of 3-4 s or more feel
  long to Ellis.
- **Linger on payoff shots.** Hold on faces after a big transition (the newsboy after the mine).
- **Picture matches the words under it.** Check every insert against its line (the v1 cut had the fever ward after the Hay
  quote instead of after the disease numbers).
- **Say why.** Each new place or attack gets a "why here?" line (Ep 2 added one for Manila and Guam).
- **Give a stylized transition context:** a short VO line telling viewers what they're watching (the wire ride).
- **The first time a person is named on a map,** pop a portrait bubble.
- **The mix must work on a phone.** Ellis checks on his phone first.
- **Ellis decides:** the music cues, the thumbnails (he A/B tests them in YouTube Test & Compare) and titles. Offer options,
  don't pick for him.
- **Process:**
  - Don't commit unless asked; renders never in git.
  - Subagents run on Opus, effort medium. They chain their renders and wake only when a batch is done, and are retired
    once their context gets big. Watch their token use.
  - One Blender process at a time.

## 2. The look

- **3D sets:** soft-lit low-poly worlds (Blender 4.1, EEVEE), travel-poster palette, keyed on twos (12 fps life in 24 fps
  clips).
- **Characters:** flat 2D "card" cut-outs drawn in Flow in a travel-poster style, standing in the 3D sets
  (`imperialism-visual-style-decision` in memory).
- **Series colour code** (from `ep2/tools/ex_style.py`):
  - TEAL: the United States, and anything that explains;
  - CORAL: the people the episode is about (Cuba; later the Philippines, Puerto Rico, Guam);
  - faded OCHRE: Spain;
  - ORANGE strips: labels and dates;
  - BONE/CREAM: paper things;
  - grey: neutral.
- **Fonts** (`Hawaii_Samples/fonts`):
  - Abril Fatface for tape labels;
  - Inter 800 / 600 for UI and body;
  - IBM Plex Mono for credits;
  - Nanum Pen Script for the teal handwritten notes;
  - Playfair, IM Fell and Special Elite for period print.
- **Safe frame:** body text at least 36 px and labels at least 28 px at 1080p, inside 96 px left/right and 54 px top/bottom.

## 3. 2D pieces (all in `ep2/tools/`, built on Ep 1's `ep1/tools/vkit.py`)

| Piece | Tool | How it works |
|---|---|---|
| Explainers (maps, bars, diagrams) | `ex_*.py` + `ex_style.py` | Flat vector look on the desk, rendered by `anim_render.mjs`. Text is keyed to the words in the narration's `words.json` (`Words2`). `read_time()` / `hold_until()` enforce reading time. An explainer whose text needs longer runs long, and the edit holds. |
| Map explainers | `ex_manila.py`, `ex_guam.py`, `ex_why_pacific.py`, ex_maps / PacSheet kit | Same look; badges pop on words, dotted routes draw, a slow push-in all the way through. Covers the Caribbean and the Pacific (Manila, Guam, Hawaii, China). |
| Desk pieces | `desk_kit.py` + `desk_ep2.py` | Real photos and papers drop onto Ep 1's wooden tabletop: `photo()` gives photo-paper prints (cream border, sepia/silver tone, curl, wear); `sheet()`/`news()` give newsprint or card stock, torn edges optional. Plus tape labels, ink stamps, teal handwriting and a credit line. Each piece is keyed to a narration slot (`slot(ch, first words)`, or pass `a, b` yourself). `python desk_ep2.py --stills <name>` gives quick stills. |
| Quote cards | `qcard.py` | Halftone newspaper cutout (Flow, on #00FF00, keyed), the name on an orange strip, and the quote building word by word on the narrator's timing with teal underlines. Layouts: desk, letter, broadside, songsheet. **Vary the background colour per card** (teal / dark / coral / quiet), like Ep 1. `READ_FROM='first_word'`, `MIN_AFTER=1.5`. A teal handwritten "in 2026 terms" callout works well (de Lôme). |
| Term cards | `terms_ep2.py` | Word, pronunciation and a short definition on a card on the desk; at least 4 s readable. |
| Declaration pieces | `decl_ep2.py` | The series' "He has / We have" Declaration device. |
| Portrait bubble | `bubble_roosevelt.py` | A round sprite portrait with a name tag; pops in with overshoot, bobs, shrinks out. ProRes 4444 alpha, overlaid with `overlay_at` in the edit. |
| Like/subscribe reminder | `sub_button.py` | Animated panel timed to `sub_mid.wav`: the cursor clicks LIKE, then SUBSCRIBE, the bell rings, "it really helps!". |
| Brand | `brand_beats.py` | Intro and title card, the logo snap between chapters, the end screen (two video boxes, smaller, with vertical buffer, plus subscribe). |
| Thumbnails | `../thumbs/ep2/thumb_ep2.py` | A Flow base plate plus a cut-out real photo with a teal glow, a black label and coral strips, 1280x720. Make 3 for A/B. |

**Flow textures** to reuse (`ep2/flow/in/`): `tex_photo_paper`, `tex_newsprint`, `tex_parchment`, `tex_ledger`,
`tex_telegraph_form` and `tex_card_stock`.

**Archival sources that worked:**
- Library of Congress / Chronicling America (the loc.gov JSON API, `fo=json`; IIIF images, where the `pct:` size is set in the URL);
- Wikimedia Commons (its API gives sizes and URLs);
- Ellis's own finds.

Two pitfalls:
- Internet Archive book PDFs are often layered scans that pypdf can't decode, so plates come out smeared.
- Old-paper OCR misreads headlines ("PRCOTOR"), so phrase searches miss pages.

## 4. Sprites (card people)

**Making a character:**
1. Flow concept sheet: Ellis approves it.
2. Sprite sheets in Flow, attaching the concept and `TEMPLATE_v3_three_figures.png`. Flow keeps only two attachments.
   - Use the assistant side panel, a fresh session per character, and one image per message.
   - Long prompts fail ("Something went wrong"), so shorten them and retry. Sending during a generation cancels it.
3. Cut the sheets with `ep2/tools/cut_cards_ep2.py` (`cut` / `scan` / `patch`) and `cards_spec_ep2.py`.

Notes for step 3:
- `split_by_legs` separates touching figures; pass `expect=` the figure count (toward-camera walks merge into blobs).
- `_faces` records drawings that face image-left.
- Re-cutting a set overwrites hand edits in its `set.json`.

**Image codes:**
- A1/A2: turnaround (`ta`/`tb`);
- E1: strict profile walk (`ea`);
- F1: back walk (`fa`);
- G1: front walk (`ga`);
- the 3/4 walk is `wa`, and the 3/4-back walk is `ha`;
- P1/P2: poses (`pa`).

**Body proportions (Dec 1, Ellis):**
- Every character concept and sprite prompt says "realistic adult proportions, about 7.5 heads tall, a normal adult head
  size (not big-headed or chibi), long legs".
- Measure the concept before any sheets (total height divided by top-of-head-to-neck: 7-7.5).
- One adult scale for every group in a scene.
- Why: without it Flow draws stocky ~6-head figures. The Ep 3 Kawit sprites came out 5.2-6.4 heads, short and big-headed
  next to the ~7-head soldier sets, and Ellis noticed.

**Facing v3 from Ep 3 on (Dec 1):** standing turnarounds at 9 bearings (22.5-degree steps, mirrored to 16 directions), walks
at 5 bearings, poses at the bearings each shot needs, a crossfade between facings. See `ep3/scenes/FACINGS_V3.md`.

**Walk method from Ep 3 on (Nov 29, approved by Ellis):** Flow will not reliably alternate legs in profile or 3/4 no
matter how it is prompted (it draws the near leg forward), so legs are fixed in post:
1. Attach the concept sheet and ONE pose guide from `flow_templates/pose_guides/` (`PG_<view>_a.png`; README has the
   paste-ready prompt). Guides keep poses and angles consistent.
2. In the prompt, ask for the **near leg and near arm in the normal tones (with any detail like laces) and the far leg
   and far arm in a clearly darker shadow tone with no detail**. Without that, the swap has nothing to work with (us_c9's
   arms were one skin tone, so only its legs swap).
3. Cut with `ep3/tools/cut_cards_ep3.py`; it runs `leg_swap.py`, which repaints near/far to make the opposite-leg frames.
   Front and back walks get the opposite leg by mirroring.
4. Check with `ep3/tools/sprite_tester.py <set>`: cycle loops, a 360° walk-around with the real facing picker, a coverage
   sheet. Nothing goes into a scene until its cycles alternate.
Also: say "flat #00FF00, NOT cream/grey" (Flow copies the concept's background) and "draw no boxes or lines" (it copies
the template's outlines); pull originals from the page with `=s0` image URLs; Flow's Download menu offers 2K upscaling.

**Walks must be "SIX frames of ONE complete walk cycle"** so the legs alternate; a 3-frame half stride reads as one foot
always behind. Check contact sheets by eye for off-angle frames.

**Facing v2** (`render/cards_hook.py`, `"facing": 2` in set.json; full notes in `ep2/blender/NOTES_facings.md`):
- The walk kit is picked by bearing in the card's own frame: toward 0, 3/4 front 45, profile 90, 3/4 back 135, back 180.
  The nearest kit within 50 degrees is used; with none near enough, the turn-table drawing shows with a step bob.
- A mirror dead band stops a walker straight down the lens from flipping. `faces` is honoured by poses.
- Facing changes are snaps, not turns.

**Staging rules** (`tests/lookdev/CARD_CAMERA_RULES.md`):
- Paths go straight across frame or straight down the lens; columns are seen from behind.
- Each gesture gets a `point_at` target, with the presenter standing beside it.
- Check facings with `ep2/blender/facing_test.py` before rendering motion.

**Reuse:** Ep 1 sprites can be reused (nyc_gent and nyc_clerk were built from Ep 1 cells). The hands (c_hand_key,
c_hand_write) were made by hand.

## 5. Blender sets (render repo `ep2/blender/`)

- **Set scripts:** one per set, each with a `NOTES_<set>.md` log.
  - countryside, hills, parkrow, santiago, havana_ep2, maine_blast_ep2, ph_town (built to reuse in Ep 3);
  - map_ep2 (3D map swings);
  - transitions / transitions_parkrow / transitions_cut.
- **Runner:** `motion_run.py`; it carries on past failures. Draft motion clips are 960x540, 24 fps, in
  `tests/ep2_preview/<set>/motion/`. Ellis accepted draft resolution for Ep 2's upload.
- **Life pass** (`life.py`): wind in foliage, cloud-shadow casters, dust gusts, wheeling birds, small animals, embers,
  rain, flickering light (candles, fireflies), and an eased camera drift.
- **Walkers** (`card_extras.py`): stepping is driven by distance (the planted foot holds, then steps). `life.pace` /
  `revary` give each walker its own pace, stride, phase and start.
- **Fixes worth remembering:**
  - **Flicker on water/shore:** z-fighting between the shallows and the deep-sea box. Lower the deep box (1.5 m fixed it).
  - **Flicker on repeating waves:** slow the water about 5×, use smooth light pulses, keep the beam off the lens and lock the camera.
  - **Black "bubbling" blobs:** scrub clumps rocking about the world origin, not their own base.
  - **Gliding:** missing walk kit or no distance-driven stepping; add a walk_side kit.
- **Transitions that landed:**
  - **Wire ride:** sealed inside the wire, never seeing out the sides; tarred green with iron bands under the sea; exits
    on a telegraph form with a writing hand. It needs a context VO line.
  - **Blast to newsprint:** blast, burn, sink, dip to white, paper lands and pulls out to the press room.
  - **Mine to front page:** the drawing becomes the newsboy's paper, then hold on his face. Ellis called this one "freaking awesome".

## 6. Sound

- **Narration** (`ep2/tools/voice.py`): ElevenLabs eleven_v4(_turbo), one take per chapter.
  - Settings: `VOICE_ENV=../ep1/.env ELEVEN_MODEL=eleven_v4_turbo VOICE_STABILITY=0.75 VOICE_STYLE=0 VOICE_MAX_PAUSE=0.25`
    (`record_all.sh`).
  - Gives a WAV plus `words.json` word timings; everything is keyed off those.
  - Fix misreads with `VOICE_FIXES` / `PRONOUNCE` (e.g. "Weyler" is voiced as "Wyler"; "9:40" as "nine-forty").
  - **Watch the tails:** voice.py's room-tone padding clicks every 0.2 s after the last word. Cut it and fade 0.14 s after
    the last word.
  - Pick-up lines (sub_mid, wire_line, why_pacific) are recorded the same way and laid in as extra voice in the edit.
- **SFX library** (`sfx_gen.py`): ElevenLabs sound generation into `ep2/sfx/`, with a manifest in SFX_MANIFEST.md.
  - Crossfade loop ends so the join is seamless; `--redo` overwrites that.
  - `sfx_bed.py` maps each 3D clip to its beds (BEDS), one-shots (SPOTS) and synced hits (HITS, e.g. the Maine boom on
    the flash frame).
  - **Ambience only under 3D shots,** cut at exact length, 0.4 s fades. Nothing under desk, quote, map or brand pieces.
    Use a bed that fits a transition: hum in the wire, not water.
- **Levels and mix** (`draft_cut.py`, the v2 values Ellis approved):

  | Element | Setting |
  |---|---|
  | Voice | -18 LUFS. Chain: highpass 75, de-ess, 2.5:1 compression, -1.5 dB at 180 Hz, +1.5 dB at 3.2 kHz |
  | Music bed | -23.5 LUFS. EQ: highpass 55, -2 dB at 120 and 350 Hz, +2.5 dB at 2.2 kHz (so phones play it) |
  | Duck | Envelope, not sidechain: music -6.5 dB and ambience -4 dB while the voice talks; word gaps under 0.45 s bridged, 120 ms look-ahead, 150 ms down / 700 ms up |
  | Ambience | -35 LUFS, highpass 90, light compression |
  | Master | Two-pass linear loudnorm to -14 LUFS, then a limiter (-1 dBTP target) |
  | Phone check | Target 12-15 dB voice-over-music on the 300 Hz-5 kHz band; draft_cut prints it |

  The v1 sidechain duck sank the music about 27 dB under the voice, and Ellis couldn't hear it on his phone.

## 7. Music (Suno)

- **Planning:** `ep2/music/SUNO_CUES_EP2.md` is the model (and `../SUNO_PROMPTS.md`).
  - One cue per chunk, built on what the viewer should feel; no single motif running through the score (Ellis dropped
    that in Ep 1).
  - Neighbouring cues differ in key and tempo; period colour is only seasoning.
  - Each episode's own "voice" is used narrowly (Ep 2: a tres guitar at the gate and in García's and Martí's words).
- **Two fixed series slots:** "He has / We have" reuses Ep 1's **Charge**, and Back to the Question is a **Cover of Ep 1's
  Reckoning** that runs into the end screen.
- **Ask for enough cues, long enough.** Ep 2 used all 13 and still needed stand-ins (Camps three times). Holds stretch
  chapters, so cues need room. The edit now loops a short cue from a third of the way in, with 3 s equal-power
  crossfades, rather than leaving gaps. Listen to the joins.
- Level-match every cue by LUFS and check the joins (`music-mix-feedback` in memory). Ellis picks the takes.

## 8. The edit (`ep2/tools/draft_cut.py`)

- **The whole cut is one table** (`CUT`): per chapter, a list of shots, each set with `S(src, at, **options)`.
  - `at='words'` starts on a line, `at=None` places a 2D piece by cross-correlating its own narration audio with the
    chapter WAV, so it stays in sync wherever it's cut.
  - **Modes:** 'hold' (play to its end and put silence into the narration), 'over' (run over the next line), 'cut'.
  - **Options:**
    - `maxhold` caps a hold; `min_len` keeps a 3D shot up longer; `pre` adds a silent insert, with `voice=` for a pick-up line;
    - `free=True, inp, length` puts in an unsynced 2D insert;
    - `overlay` / `overlay_at=(mov, phrase)` lays an alpha graphic over a shot;
    - `stretch` slows a clip to fill its slot;
    - `tail_voice` puts a line in a chapter's tail.
  - `ORDER` sets the running order with the brand pieces; `MUSIC` places the cues.
- **Holds always go in a real breath** (at least 0.15 s, the quietest point of the pause). Two Ep 2 blips came from cuts on
  a word onset and between "had" and "seen".
- **Commands:** `python -X utf8 draft_cut.py`, then `plan` (EDL only), `audio` (sound only) or `small` (phone copy).
  Segments are cached, so only changed shots re-encode.
- **Outputs:** the 1080p mp4, a `_small` phone copy under 30 MB to send to Ellis, the EDL (shots, holds, music, checks)
  and a contact sheet.
- **Checks before sending:**
  - the phone check, loudness, and the black-gap scan;
  - no ambience under 2D pieces, and no hold in a gap under 0.15 s;
  - look at frames of every changed moment;
  - nothing still being written when Ellis opens the file (he once saw "corrupt" mid-rebuild).

## 9. Packaging

- **YouTube text** (`ep*/review/YouTube_description.md`):
  - two or three titles and three thumbnails for Test & Compare;
  - the description: hook, question, chapters, "In this video" bullets, APUSH line, sticker link, image credits;
  - tags and the pinned comment.
- **Chapter times** come from the EDL; re-check them against the final file.
- **Upload settings:** Category Education. Tick the altered/synthetic content box, in YouTube Studio only (3D scenes,
  sprites, Flow plates, cloned voice).

## 10. Where to look next

- `LESSONS_EP1.md`: the Ep 1 lessons and checklist.
- `ep3/HANDOFF_EP3.md`: the Ep 3 start, with the Ep 2 lessons list.
- `ep2/HANDOFF_EP2.md`: how Ep 2 was laid out.
- `SERIES.md`, `CONTINUITY.md`, `HUMOR.md`, `EP3_ROAD_TO_CHINA_OUTLINE.md`.
