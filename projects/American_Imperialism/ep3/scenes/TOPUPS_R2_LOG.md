# Sprite top-ups, round 2 (Dec 1, 2026)

Flow project "EP3 · Cold Open", own tab, a fresh assistant session per character, one image per message, x1.
Every sheet: a single-figure front crop as the reference (uploaded as `r2_<set>_front.png` / `r2_<set>_ref.png`) +
one pose guide; prompts said "Do NOT copy the reference's layout or views", the costume in words, "realistic adult
proportions, about 7.5 heads tall", flat #00FF00. Walks asked for the far leg and far arm darker.
Files: `ep3/flow/in/sprites/sprite_<set>_<code>_r2.jpg`. **Nothing cut** (for the cutter to add).

Reference crops (in the session scratchpad, uploaded to Flow under the same names):
- porter98_w: `concept_porter98_b.jpg` right half, front woman (x 770-995). Blank face in the concept.
- ph99_sol, grayson99: `c_<set>/s000.png` on green. ph98_manv2 / ph98_womanv2: `flow/in/kawit/ref_*_front.png`.
- porter98_m: `concept_porter98_m.jpg` front (with basket). bal_man: `concept_bal_man_v3.jpg` front. phsol98:
  `ch3/ref_phsol98_front.png`. ph_flee_man: `ch8_concept_ph_flee_man.jpg`. brit00 / rus00 / jap00: `s035` / `s030` cells
  (no front cell exists).

## Sheets made

| Set | Code | File | Guide | Figures left to right (ACTUAL bearing) | Problems / notes |
|---|---|---|---|---|---|
| porter98_w | T1 | sprite_porter98_w_T1_r2.jpg | PG_T1 | 0, ~15, ~35 | Good, on model, simple faces drawn. Scale: ~6.0 heads to the chin (head cloth adds height): apply a head-scale fix like the Kawit sets |
| porter98_w | T3 | sprite_porter98_w_T3_r2.jpg | PG_T3 | ~140, ~160, 180 | Good; head-cloth knot at the back |
| porter98_w | W1 | sprite_porter98_w_W1_r2.jpg | PG_q_front_a | ~60, ~60, ~60 (contact, down, passing) | Drawn nearer 60 than 45. Faces blank again. Far arm/leg darker in f1 and f3; f2 both legs light. Skirt: leg_swap may not split |
| porter98_w | E1 | sprite_porter98_w_E1_r2.jpg | PG_profile_a | 90, 90, 90 | Far leg + far arm clearly dark in all three. Weak cycle: all three have the far (dark) leg back, f3 is not a true passing pose; leg_swap should give the other half |
| porter98_w | P1 | sprite_porter98_w_P1_r2.jpg | PG_P_hold_up_a | 0, ~30, 90 | Basket of coal held overhead with both hands (basket-chain pass). Faces blank. Basket near the top edge but inside |
| ph99_sol | W1 | sprite_ph99_sol_W1_r2.jpg | PG_q_front_a | ~40, ~40, ~40 | Good, rifle slung on the right shoulder throughout. Far limbs dark only in f1 (f2/f3 faint). Thin dark outlines (as the set's concept) |
| ph99_sol | H1 | sprite_ph99_sol_H1_r2.jpg | PG_q_back_a | ~140, ~140, ~140 | Good. Far arm dark in all three; far leg dark in f1/f2, light in f3. Outlines as the set |
| ph99_sol | F1 | sprite_ph99_sol_F1_r2.jpg | PG_back_a | 180, 180, 180 | OK: strides short, right side darker (f3 right leg darker). Usable with mirroring |
| grayson99 | W1 | sprite_grayson99_W1_r2.jpg | PG_q_front_a | ~38, ~38, ~38 | Fixes the old ~70 W1. Rifle slung on his right shoulder (the old set has it on the left in T1/G1/E1: mirror or accept). f3 is a real passing pose. Far leg darker mainly in f1/f3 |

## Not made (Flow rate limit)

From the ninth generation on, every send returned "You are asking too fast. Please slow down and try again" (the
account is shared with the parallel agents). Retried over about 15 minutes (waits of 1-5 minutes, and in a fresh session): still
refused, so I stopped. 9 generations used. Left to do, in priority order:
- ph98_manv2 / ph98_womanv2: T1, T3 (v2 costume), G1, H1, F1.
- porter98_m, phsol98, ph_flee_man, bal_man: T1-T3.
- brit00: T1, T3, E1 (marching); jap00, rus00: T1, T3.

Reference crops for all of these are already uploaded to Flow (`r2_ph98_manv2_front`, `r2_ph98_womanv2_front`,
`r2_porter98_m_front`, `r2_phsol98_front`, `r2_ph_flee_man_ref`, `r2_bal_man_front`, `r2_brit00_ref`, `r2_jap00_ref`,
`r2_rus00_ref`).
