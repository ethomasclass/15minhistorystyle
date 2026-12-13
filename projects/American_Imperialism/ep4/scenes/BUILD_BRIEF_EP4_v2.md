# Ep 4 set builder's brief, v2 (read this first)

Dec 4, 2026. A copy of `BUILD_PLAN_EP4.md` with the ten changes proposed in `../LESSONS_EP4.md` applied. The
plan and the playbook themselves are unchanged until Ellis approves the changes. Where this page and the plan differ,
this page is the newer one; tell the coordinator if that matters for your set.

This page is self-contained. The reasons behind each rule are in `../LESSONS_EP4.md`.

## 0. Paths and standing rules

| What | Where |
|---|---|
| P (project) | `C:\15minhistorystyle\projects\American_Imperialism` |
| Repo | `C:\Imperialism-Video\.claude\worktrees\episode-4-imperialism-efb156` |
| Your spec | `P\ep4\scenes\<set>_BUILDSPEC.md`; status `P\ep4\scenes\<set>_STATUS.md` |
| Your log | repo `ep4/blender/NOTES_<set>.md` |
| Pattern to copy | `ep4/blender/set11_haiti.py`, `NOTES_set11.md`, `ep4/tools/set11.sh`, `set11_stills.sh`, `set11_moves.sh`, `set11_contact.py`, `set11_strip.py`, `set11_anchors.py` |
| Renders | `C:\15minhistory_renders\ep4\previews\<set>\`. Frames in `tests/ep4_preview/<set>/`, deleted after the mp4 passes ffprobe |
| Reference frames | `C:\15minhistory_renders\ep3\previews\ch45\ch45_contact.jpg` (the bar), `ep4\previews\set11\set11_contact_r3.jpg` (s11_07 is the interior reference), `ep4\previews\set04\set04_contact_r4.jpg` (s04_05 is the exterior lighting reference) |

- Never D:, never git, no commits. One Blender at a time: use the runner, which waits.
- Do not edit `render/cards_hook.py`, `ep3/blender/look_v2.py` or `ep4/blender/set11_kit.py` (other sets exec it).
  Override in your own file.
- Real people are never modelled. Map and terrain are sculpted by hand.
- Usage: stop at 78 % weekly unless your brief says Ellis has lifted the cap. Check on every wake. No heartbeat polling.
- Write a resume line in the status file after every step.
- Load order: `render/utf8.py`, `ep3/blender/look_v2.py`, `render/cards_hook.py`, your scene. Blender 4.1, EEVEE legacy.

## 1. Order of work

1. **Spec check.** Your BUILDSPEC must have (add them if missing, and say so):
   - a reference for every hero object (a Flow side view `sv_*` or an archival photo). Plates give layout, palette and
     light; they get shapes and facts wrong (crawler-track shovels, two-funnel battleships);
   - a colour script line with numbers (section 3);
   - the people each shot needs, by cell (seated, rising, back, holding what).
2. **Sprites.** Cut, anchors, head number, walk strip (section 4).
3. **Lighting still on a grey set.** Block the set in plain grey, place the cards, set the final light, render the
   first frame of each shot. Run the value check (section 6 D). Do not build surface detail until it passes.
4. **Detail pass**, then stills r1 (first and last frame at 50 %), a contact sheet.
5. **Pre-flight** (section 6), then one fix round, then the pre-flight again.
6. **Coordinator review of the stills.** No motion render before this.
7. **Motion** at 50 %, 24 fps, 24 samples (48 on swap frames). Walk strips. Watch every clip frame by frame for
   floating props, sliding feet, pops, edge-on cards. Animatic.
8. **Report:** contact sheet path, the pre-flight block with numbers, and the open problems you could not fix.

## 2. Set building (the bar)

- **Close, readable subjects.** The subject of a shot is at least 1/3 of frame height unless the shot is a named wide.
  A named wide has one figure group over 60 px tall at 50 % for scale.
- **Three depth layers:** a soft foreground prop, the subject, the background in haze.
- **Built-up surfaces:** rivets and seams on steel, stone courses, plaster with streaks and a grimed base, plank grain,
  scuffs. Raise blotch contrast until it reads at 50 %.
- **No flat fill over 25 % of the frame.** Dark walls, doors, sand and sky count. Break them with panels, courses,
  shadows or a light bar.
- **Earth and rock:** colour by horizontal bed, not by facet (a facet patchwork reads as a quilt). Joint lines every
  0.6-1 m on near risers, lighter treads, scree fans at the toes, a second smaller facet scale within 30 m.
- **Machines and vehicles:** silhouette first (section 6 B), detail second. The model for this is the r4 4-4-0 in
  `set04_r4.py` (balloon stack, domes, bell, headlamp, pilot, drivers and rods, overhanging cab roof, tender).
- **Dust and smoke:** soft cards (`smat` / `softpuff` in `set04_r4.py`): camera-facing quads, radial alpha with a
  noisy edge; alpha 0.22-0.35 for drift, 0.55-0.8 for bursts. Never clusters of faceted balls. Debris is solid.
- **Water:** distant, moving, with air. Never close and splashy.
- **Exteriors live in a place:** street or path, neighbours at the subject's scale, ground with ruts and shadows,
  people doing something, more than one tree shape, three paling distance layers, a designed sky (bands plus large
  cream cloud shapes, as in ch 4-5 CS1).
- **Life in every shot:** name the thing that moves.
- **Legacy EEVEE:** glow panels, glass and motes need `shadow_method = 'NONE'` (`visible_shadow` does nothing).

## 3. Lighting

**Base settings.** View transform Standard, look None. GTAO distance 1.6, factor 1.4. Soft shadows, cube 1024, cascade
4096, high bit depth. Bloom 0.9 / 0.06 / 5.0. Volumetrics: tile 4, samples 48, lights and shadows on, `volumetric_end`
to fit the set. Motion blur shutter 0.5. Sun angle 0.4 degrees, contact shadows 0.2, 4 cascades.

**look_v2.** `cardlight levels rim contact grade key`; `fgdark` only where a near figure frames the subject. Set the
mood explicitly: `interior` for rooms, `day` outside. A card built without a `sprite` node stays a dark silhouette.
Tints on cards do nothing under cardlight.

**Colour script line (write it in the spec and the notes):**
`sun elev / azimuth / energy / colour; shade (world) colour and strength; haze density, aniso, colour; target median
and range; where the subject stands relative to the shadow line.`

**Recipes that produced the best frames**

| Recipe | Settings |
|---|---|
| Sunlit room with shafts (s11_07) | Sun 34 / 92-104 / 6.0 / `(1.0, 0.88, 0.70)`, volume_factor 1.3. World `(0.38, 0.40, 0.56)` 0.9. Per shaft: floor bounce area 60 W `(1.0, 0.8, 0.6)`, far-wall sky fill 40 W `(0.75, 0.82, 1.0)`; ceiling bounce 120 W. Haze box 0.024-0.030, aniso 0.5, `(1.0, 0.92, 0.80)`. 900-1400 motes per shaft |
| Doorway wedge and silhouettes (s11_03b, 10) | Warm area behind the door, 2.6 m, 1100 W (2600 to flood), `(1.0, 0.9, 0.75)`; local haze box 0.006; cool fills 45 W; figures without a `sprite` node |
| Corridor light bars (s11_01) | Sun 30 / 92 / 5.0. World `(0.52, 0.56, 0.74)` 0.7. Cool fill 45 W per bay, floor bounce 160 W. Haze 0.008, aniso 0.45 |
| Insert with one hard bar (s11_11) | Spot 170 W, 25 degrees, soft size 0, through a two-blocker slot, raking |
| Pick out one small thing | Spot 700 W at 9 degrees (a paper) or 160 W at 14 degrees (a man); real lamps, never card overrides |
| Low raking sun (s04_05 r4) | Sun 19 / 288 / 6.5 / `(1.0, 0.74, 0.47)`. Sky `#f6c88e`, `#efb27c`, `#d99a80`, `#a98a9c`, `#7f7aa0`, strength 0.75. Haze 0.0055 aniso 0.55 `(1.0, 0.78, 0.58)` plus floor dust 0.008; volumetric shadows on. **Add a cool fill `(0.70, 0.76, 1.0)` for the shade side and keep the subject on the lit side** |
| Golden hour with practicals (s05_01, 02 r4) | Sun 11 / 258 / 5.0 / `(1.0, 0.72, 0.44)`. Window spill areas 260 W `(1.0, 0.74, 0.42)`; inside lamp 420 W. Sky `#f6d7a2` to `#9db3b8`, 0.85. SSR on. Haze 0.0028 |

**Rules**
1. A low sun is dramatic only if the subject is in it. Stage on the lit side of the shadow line, or turn the sun.
2. Haze needs something to cut it (louvres, a rim, a machine) and volumetric shadows on. EEVEE needs about twice the
   density you expect.
3. Two hues: warm key, cool shade (or the reverse).
4. Solo each key light once and check it does its job.
5. Relight before adding objects. More detail does not fix a flat frame.

## 4. Sprites and cards

- **One adult scale:** men 1.70 m, women 1.60 m.
- **Heads:** measured bare-head by `ep3/tools/head_fix.py` at cut time. 7.0-7.8 passes. Write the number in the status
  file. Outside the range: head_fix scale, or redraw. Do not quote hat-top figures.
- **Anchors:** `python ep4/tools/set11_anchors.py <sets>` (head-and-torso centroid). Never the bounding box.
- **Card alpha CLIP**, not HASHED. Swaps are 1-frame cuts on the twos.
- **Walks:** 6-frame cycles where the legs alternate; walks along the lens step the root on ones; no breathing on
  walkers; stepping by distance. After any Flow edit to one frame, lay out the whole cycle and compare costume and
  props.
- **Crowds:** 5 or more distinct drawn people for a room of 40, each with the cells the shot needs. No two neighbours
  the same (`assign_men()` in `set11_haiti.py`; `wv(seed)` in `set04_culebra.py`). Variants are separate texture sets
  (new art, or recolours like `ep4/tools/worker_variants.py`). Pace, phase and pose staggered.
- **Hands and props:** a tool that stays in the hands is drawn in the art. Empty hands only for a 3D prop that changes
  hands; then record the grip pixels in `set.json` and solve the positions.
- **Staging:** paths straight across the frame or straight down the lens; every gesture has a target; feet never sink.

## 5. Flow (when you need new art; one agent drives Flow at a time)

- Project EP4, Image x1, one output per request. Every prompt starts "Generate exactly one 16:9 image".
- **Character prompt lint.** Every prompt has:
  - the proportion line: "PROPORTIONS ARE CRITICAL: realistic adult, exactly 7.5 heads tall, a SMALL head on a long
    body, legs half his height";
  - the face line: "simple flat faces with eyes, brows, nose and mouth, like the attached series reference (not
    detailed, not realistic, no recognisable real person)", plus the skin tone in words;
  - "ONE row of figures, each about 70 % of the frame height";
  - "flat #00FF00 background, NOT cream/grey, no boxes or lines, no border".
- **The layout swap** (default for any sheet that must match an existing set): image 1 = an approved three-figure
  sheet (for example `ref_ep4_lawmakerA_T1/T2/T3.jpg`) as LAYOUT only; image 2 = a single-figure crop of the character
  (`ref_<id>_fig.jpg`) as CHARACTER only. Name costume differences in words ("SHORT lounge jacket, no tails").
- Never attach a multi-figure concept for a sheet: Flow copies its layout.
- **Tools:** "HOLDS A REAL <tool> IN BOTH HANDS, clearly drawn", text plus concept, no pose guide.
- **Single objects and side views:** text only, no attachment, "one subject only".
- **Edits:** the image viewer's "What do you want to change?" box. Not the side panel. Do not ask an edit to shrink
  heads or turn a figure; regenerate.
- **Inserts are hero art.** The prompt says whose hand it is, the grip as an action ("thumb on top, four fingers
  wrapped, full grip"), and whose side the camera is on ("seen from the writer's side: the hand enters from the bottom
  edge; the text is upright for the camera"). The insert concept goes to Ellis before it goes into a scene.
- Re-upload a changed reference under a new name. Match downloads by title prefix. Reload the page if the 2K upscale
  fails or the tab freezes. Log every take in `P\ep4\flow\FLOW_LOG.md` with a resume point and the weekly usage.

## 6. Pre-flight (before anyone else sees the set)

Paste the results, with numbers, into `NOTES_<set>.md` under "Pre-flight rN".

**A. Orientation audit.** A top-down orthographic still with a 1 m arrow on everything that has a front, and the
cameras as cones.
1. Seats, benches and desks face their focus. Assert it in code: `front . (target - position) > 0`.
2. Doors swing the way people walk; vehicles face their travel, on their track.
3. Each card's bearing in frame matches the drawing used; back-only characters show no face.
4. Pages, signs, flags and lettering are upright and unmirrored from the camera's side.
5. Motif crops: one 100 % crop of each repeated element (window, fanlight, chair, door, wheel) beside the plate.
6. Camera clearance at the first and last frame: nothing within 0.3 m of the lens except a named foreground prop.
   Re-run on every shot after any geometry change.

**B. Silhouette test.** Each hero object black on white at 120 px wide beside its reference's silhouette. The subject
card in each shot does not merge with what is behind it.

**C. Sprites.** Head number per set (7.0-7.8). Walk strip: `python ep4/tools/set11_strip.py <out.jpg> 1 <shot>`, 12
consecutive frames, torso on one line, feet planted, no costume change. Anchors written. Alpha CLIP. Grips are full
grips.

**D. Value check.** On each first-frame still:
```python
import sys, numpy as np
from PIL import Image
for f in sys.argv[1:]:
    a = np.asarray(Image.open(f).convert('L'), dtype=float) / 255
    lo, mid, hi = np.percentile(a, [2, 50, 98])
    print(f"{f}: P2 {lo:.2f}  median {mid:.2f}  P98 {hi:.2f}  range {hi - lo:.2f}",
          'FLAT' if hi - lo < 0.55 else '', 'MURKY' if hi < 0.60 else '', 'CLIPPED' if hi > 0.97 or lo < 0.03 else '')
```
- Range at least 0.55. Day exterior: P98 at least 0.70, median 0.35-0.60. Interior: median 0.15-0.30, P98 at least
  0.65. Night: lit accents at least 0.45.
- At 160 px wide in greyscale the frame reads as three grouped values and the subject sits on the biggest value step.
- Reference numbers: ch 4-5 CS2 0.20 / 0.71 / 0.87; s04_05 r4 0.11 / 0.43 / 0.70; Culebra r3 (rejected as flat) range
  0.25-0.47; Culebra r4 floor shots (murky) P98 0.42-0.48.

**E. Crowd and life.** Distinct people count per crowd shot; subject size; the moving thing in each shot, named.

**F. Environment reality (exteriors).** Yes or no: varied ground; neighbours; a street or path; people doing something
near enough to read; more than one tree shape; three distance layers; a designed sky. Five or more yes. No flat fill
over 25 % of the frame.

**G. Side by side.** Your best still beside ch 4-5 CS2 and s11_07. Plainer than both means a polish round first.

## 7. What "done" means

- `<set>_contact_rN.jpg`, the shot mp4s (ffprobe frame counts match), the animatic, frames deleted.
- `NOTES_<set>.md`: files, decisions that differ from the spec and why, the colour script line, the pre-flight block,
  rounds, and **"Still open"**: every problem you saw and did not fix.
- `<set>_STATUS.md` with the resume line and the weekly usage at the end of the round.
- Ellis's notes on your set are quoted verbatim at the top of the round that answers them.
