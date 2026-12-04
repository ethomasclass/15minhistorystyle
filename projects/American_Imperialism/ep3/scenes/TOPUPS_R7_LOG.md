# Sprite top-ups, round 7 (Dec 2, 2026): the Boxers

Files: `ep3/flow/in/sprites/sprite_boxer*_r7.jpg` (1376x768, flat #00FF00). **Cut** into `c_boxer00` and `c_boxer00b`
(render repo `tests/lookdev/assets/sprites/`; details in its `ep3/tools/NOTES_sprites.md` "Round 7"). Used by the new
`desk_boxers` (`ep3/tools/pv2_boxers.py`).

## Sheets

| Set | Code | File | Figures left to right (ACTUAL bearing) | Cells | Problems / notes |
|---|---|---|---|---|---|
| boxer00 | A1 | sprite_boxer_A1_r7.jpg | 0, ~25, 90 (facing image-right); standing, spear upright at his side | s000, s025, s090 | Good, on model (red headband, blue jacket, red sash, grey trousers, bound shins, spear with red tassel). Spear tip above the head: scaled by the body (`_bodyh` 663), not the cell height. ~7.4 heads |
| boxer00 | E1 | sprite_boxer_E1_r7.jpg | 90, 90, 90; march contact / down / passing, spear sloped on the near shoulder | ea1, ea2, ea3 | Good. Spears overlap the next figure's box but not its pixels (split by connected component). Only one half-cycle (near leg forward at contact): looped in 2D, legs read alike |
| boxer00 | P1 | sprite_boxer_P1_r7.jpg | f1 ~30 body / head in profile, horse stance, spear level; f2 (REJECTED); f3 90, knee raised, spear upright | pa1, -, pa4 | **f1's blade ran into f2's sleeve, f2's spear into f3's leg**: one blob. Cut from a hand-cleaned copy `sprite_boxer_P1h_r7.png` (f2 painted out, f1's blade kept to its point) |
| boxer00 | P2 | sprite_boxer_P2_r7.jpg | f1 ~80 lunge, spear thrust level in both hands; f2 ~80 spear raised overhead | pa2, pa3 | Good, well spaced |
| boxer00b | A1 | sprite_boxer2_A1_r7.jpg | f1 0 front, broadsword low in the right hand; f2 / f3 90 profile walk, sword on the shoulder | s000, ea1, ea2 | On model (grey queue, moustache, brown vest, white shirt, black trousers). f2 / f3 legs nearly identical (no real cycle). **f3's trousers lighter grey (~50 vs ~30)**: recoloured. ~7.3 heads |

Drill order in the cells (pa1-pa4) = the piece's cycle: horse stance > lunge > spear raised > knee raised.
