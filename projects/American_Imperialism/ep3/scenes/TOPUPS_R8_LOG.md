# Sprite top-ups, round 8 (Dec 3, 2026): the porter's basket-handoff hands

File: `ep3/flow/in/sprites/sprite_porter_H1_r8.jpg` (1376x768, flat #00FF00). **Cut** into `c_porter98_m` as `ph1 ph2 ph3`
(render repo `tests/lookdev/assets/sprites/`; details in its `ep3/tools/NOTES_sprites.md` "Round 8"). Used by ch45 CS2
round 2 (the basket chain with real hand-to-hand handoffs, `ep3/blender/NOTES_ch45.md`).

## Sheet

| Set | Code | File | Figures left to right (ACTUAL bearing) | Cells | Problems / notes |
|---|---|---|---|---|---|
| porter98_m | H1_r8 | sprite_porter_H1_r8.jpg | ~80, ~75, ~80, all facing image-right; empty hands curled round a rim | ph1 RECEIVE (leaning forward, hands at hip / knee), ph2 CARRY (hands at the chest), ph3 PASS UP (arms raised over and in front of the head) | On model (white head cloth, blue coal-smudged jacket, dark knee breeches, sandals). Fingertips keyed yellow-green: despill + a fringe fix (edge hue > 47 deg turned to the skin's 36 deg); the tips stay a little light |

## Scale and proportions
- No figure stands upright and none holds a basket, so the sheet takes one scale matched to the pc cells (same near-profile
  view, k 1): x1.10 (`_bodyh` 618). At that scale CARRY's belt, tunic hem, head cloth and head height land within ~1-2 % of
  pc2's. **Proportions match the existing porter cells** (~7 heads, as P2 / P3); nothing to flag.
- Old cells byte-identical (28 files checked); only set.json / cells.json entries were added.

## Hands (cell px at the cut size, in set.json)
| Cell | near grip | far grip | rim centre | feet centre |
|---|---|---|---|---|
| ph1 | 247, 337 | 291, 318 | 269, 322 | 98.9 |
| ph2 | 163, 160 | 238, 156 | 200, 150 | 107.6 |
| ph3 | 212, 44 | 244, 37 | 228, 38 | 118.4 |

At 1.62 m per 678 px the ph3 rim is 1.58 m over the sole and ph1's 0.73 m: one 0.85 m stage apart, so a man passing up
overhead lands on the next man's low receive one stage higher. Proof: render repo `tests/ep3_preview/sprite_test/porter_r8_hands.png`,
`porter_r8_scale.jpg`.

## Still missing
- A RECEIVE / CARRY drawn facing image-left would save the mirror (the mirrored cells swap the near and far arm).
- An in-between for the turn (CARRY facing down the chain > facing up): now a 2-frame crossfade on the mirror.

---

## Round 8 (Dec 3): the woman's true touch, c_ph18_woman pt1 / pt2 (ch 15 opener)
File: `ep3/flow/in/sprites/sprite_ph18_woman_T1_r8.jpg` (1376x768, flat green). **Cut** into `c_ph18_woman` as `pt1 pt2`
(render repo `tests/lookdev/assets/sprites/`, script `ep3/tools/woman_touch_r8.py`; details in its
`ep3/tools/NOTES_sprites.md` "Round 8: the woman's true touch"). Used by the ch 15 opener round 3
(`ep3/blender/NOTES_ch15.md`).

| Set | Code | File | Figures left to right | Cells | Problems / notes |
|---|---|---|---|---|---|
| ph18_woman | T1_r8 | sprite_ph18_woman_T1_r8.jpg | 3/4 back facing image-right, both | pt1 right palm flat out at shoulder height, upright; pt2 both palms flat at shoulder height, leaning in, head bowed | On model (white blouse, navy skirt, sandals, bun). pt2's near fingertips keyed yellow-green: despill + fringe + a tip hue fix (291 px) |

- **Scale:** x1.031: pt1 upright = the set's standing height (cell 633 px = ta1); pt2 the same sheet scale. ~7-7.5 heads,
  matches the other cells. Old cells byte-identical (45 files).
- **Palms (cell px, in set.json `palm`):** pt1 (262, 82); pt2 near (259, 74), far (195, 68). `foot_x` pt1 77.2, pt2 78.2.
  At 1.56 m per 633 px the palms sit ~1.36 m over the sole; pt2's two palms are ~0.16 m apart.
- **Still missing:** nothing for this shot. A version facing image-left would save the mirror (she reaches screen-left
  in the shot; the mirror swaps her near and far arm, harmless from the back).
