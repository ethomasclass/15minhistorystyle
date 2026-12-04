# Facing v3: sprite kits for good-looking movement (Ep 3 on)

Dec 1, 2026. Ellis: "Please make sure we are developing enough sprite facings to get good looking animated movement.
That's the key. Right now, I just feel like our facings aren't robust enough in terms of directions."

## What's wrong with v2
- v2 draws five bearings (0 toward camera, 45, 90 profile, 135, 180 back) and mirrors them: **8 directions, a 45-degree
  snap** every time a figure turns or the camera orbits. In a moving camera that snap reads as a pop.
- Many sets don't even have all five. The Kawit townsman has no 3/4 views, the band's 3/4 back views were drawn facing the
  wrong way, and most Kawit figures have **no walks at all**.
- Walks exist only at the five bearings, and some frames were the same leg forward until leg_swap.

## The v3 kit (every character that MOVES on screen)

Bearing = the angle between where the figure faces and the line to the camera. 0 = facing us, 90 = profile facing
image-right, 180 = back to us. Mirrors fill image-left, so 9 drawings give **16 directions**.

| Code | Sheet (three figures, flat #00FF00, template `TEMPLATE_v3_three_figures.png` + the concept attached) | Bearings |
|---|---|---|
| **T1** | Standing turnaround | 0, 22.5, 45 |
| **T2** | Standing turnaround | 67.5, 90, 112.5 |
| **T3** | Standing turnaround | 135, 157.5, 180 |
| **G1** | Walk toward camera, frames 1-3 (pose guide `PG_front_a`) | 0 |
| **W1** | Walk 3/4 front, frames 1-3 (`PG_q_front_a`) | 45 |
| **E1** | Walk profile, frames 1-3 (`PG_profile_a`) | 90 |
| **H1** | Walk 3/4 back, frames 1-3 (`PG_q_back_a`) | 135 |
| **F1** | Walk away, frames 1-3 (`PG_back_a`) | 180 |
| **P1...** | Poses, each at the bearings its shots need: at least 0, 45, 90, 135; add 180 when seen from behind | per shot |

- **Walk frames 4-6** are made in post: `leg_swap.py` for 45/90/135, mirroring for 0/180. So every walk sheet must be drawn
  with the **pose guide** and the **far leg and far arm a darker shadow tone** (see `../../PRODUCTION_PLAYBOOK.md`, "Walk
  method from Ep 3 on"). **Always attach the concept + the pose guide** (the guide alone gives an off-model person).
- **Background figures that never walk** (crowds, seated, standing guards): T1-T3 + poses. No walks.
- **Hero figures who turn on camera:** add a **turn sheet** (`PG_TURN_a`: a 3-step turn from 0 to 90) if a shot has them
  turn in place.
- Name sheets `sprite_<id>_<code>.jpg` (T1, T2, T3, G1, W1, E1, H1, F1, P1...). If Flow draws four figures where three
  were asked, keep it and note the order in the scene's log; the cutter takes what's there.
- **Proportions:** every concept and sheet prompt states "realistic adult proportions, about 7.5 heads tall, a normal adult
  head size (not big-headed or chibi), long legs". Measure the concept (total height divided by head height, 7-7.5)
  before making any sheets. One adult scale for every group in a scene.
- **Check every sheet before moving on:** each figure is at the asked bearing, on model, both hands right, far limbs shaded
  on walks, nothing touching between figures, no background colour other than #00FF00. Fix with one targeted "redraw
  only figure N" edit. A third edit on the same sheet tends to regress: stop at the best take.

## Engine side (render repo, being built now)
`render/cards_hook.py` gets **facing v3**: the stand picker chooses among the 9 drawn bearings (nearest, with hysteresis),
walks stay on the 5 walk bearings, and a facing change **cross-fades over 2-3 frames** instead of popping. v2 sets keep
working unchanged. `ep3/tools/sprite_tester.py` shows a 16-direction walk-around and flags missing bearings.
