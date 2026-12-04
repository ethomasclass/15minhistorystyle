# Sprite top-ups, round 3 (Dec 1, 2026)

Flow project "EP3 · Cold Open", own tab, one request at a time, at least 60 s between sends.
Files: `ep3/flow/in/sprites/sprite_<set>_<code>_r3.jpg`. **Nothing cut.**

Reference crops (session scratchpad, uploaded to Flow under the same names):
- `r3_nyc_gent_sit_ref.png`: `c_nyc_gent_sit/ps1.png` (seated on the folding chair, three-quarter back ~135) on #00FF00.
- `r3_nyc_woman_sit_ref.png`: `c_nyc_woman_sit/ps1.png` (same pose) on #00FF00.
- `r3_seaman_front.png`: `c_seaman/ta1.png` (front stand; the set wears a cartridge belt, prompts ask for a plain sailor).
- Round 2 crops still in Flow: `r2_porter98_m_front`, `r2_ph98_manv2_front`, `r2_ph98_womanv2_front`, `r2_phsol98_front`,
  `r2_ph_flee_man_ref`, `r2_bal_man_front`, `r2_brit00_ref`, `r2_jap00_ref`, `r2_rus00_ref`.

## Sheets made

| Set | Code | File | Guide | Figures left to right (ACTUAL bearing) | Hands | Problems / notes |
|---|---|---|---|---|---|---|
| nyc_gent_sit | PP | sprite_nyc_gent_sit_PP_r3.jpg | none (ref `r3_nyc_gent_sit_ref` only) | ~130, ~130, ~130 (three-quarter back, lost profile to image-right) | f1 two pinches at chest, head bowed; f2 NEAR (his left) arm out toward image-right, pinch/pointing hand; f3 near arm out toward image-right, open palm-up hand | Dec 2. Good, on model, one man, same chair, adult scale. f2 and f3 both reach image-right with the near arm (not opposite sides): mirror f3 for a receiver facing image-left. No paper drawn |
| nyc_woman_sit | PP | sprite_nyc_woman_sit_PP_r3.jpg | none (ref `r3_nyc_woman_sit_ref` only) | ~125, ~120, ~120 (three-quarter back; f2/f3 face in near profile to image-right) | f1 two gloved pinches at chest, head bowed; f2 near (her left) arm out toward image-right, pinch; f3 near arm out toward image-right, open palm-up hand | Dec 2. Good, on model, one woman, same chair, thin dark outlines like the set. Same pattern as the gent: both reaches go image-right, mirror for the other side. No paper drawn |
| nyc_gent_sit | PP2 | sprite_nyc_gent_sit_PP2_r3.jpg | none (ref `r3_nyc_gent_sit_ref` only) | 180, ~160, ~195 (f2 head and shoulders turned to image-right, f3 to image-left) | f1 both hands at the shoulders past the torso holding a sheet; f2 right arm out to image-right, clear pinch; f3 left arm out to image-left, open palm-up hand | Dec 2. Good, on model, one man; a narrower straight-back chair seen from behind. **f1 has a cream sheet drawn** between the hands behind his head (the prompt said no paper): the cutter should paint it out to green (the hands are clear of it). Kept, not redone |
| porter98_m | P2 | sprite_porter98_m_P2_r3.jpg | none (ref `r2_porter98_m_front`) | ~55, ~45, ~70 (all facing image-right) | f1 basket held overhead in both hands, looking up (handing up); f2 basket at chest, knees bent, looking up (the lift); f3 bent over, both hands on the basket rim at the shins (taking from below) | Dec 2. Very good: on model, ~7 heads, basket drawn and gripped in all three. f1 basket rim ~25 px from the top edge (inside). A loop f3-f2-f1 works for the chain |
| porter98_m | P3 | sprite_porter98_m_P3_r3.jpg | none (ref `r2_porter98_m_front`) | ~80, ~80, ~70 (facing image-right; torso a little open to the lens) | same three: basket overhead / basket at chest / bent, hands on the rim at the shins | Dec 2. Good, on model. f1 basket top only ~15 px under the top edge (inside, tight). f3 reads nearer 70 than 90 |
| seaman98 (new, plain sailor) | P1 | sprite_seaman98_P1_r3.jpg | none (ref `r3_seaman_front`) | ~80, ~80, ~80 (profile facing image-right) | f1 full basket held at chest (taking); f2 basket at shoulder tipped ~45, coal sliding; f3 basket upside down at arm's length, a spill of coal lumps falling | Dec 2. Very good: plain working dress (jumper, collar, neckerchief, flat cap, bell-bottoms, shoes), NO belt or leggings, coal smudges, ~7.3 heads. The spill is drawn (cutter may keep or erase it for a 3D spill). 45 / 135 versions not made |
| ph98_manv2 | T1 | sprite_ph98_manv2_T1_r3.jpg | PG_T1 | 0, ~20, ~35 | arms relaxed | Dec 2. Good, on model (v2 barong opaque cream, boater, moustache). ~7.3 heads skull-to-heel (the boater adds ~0.4). The 45 figure drawn nearer 35 |
| ph98_manv2 | T3 | sprite_ph98_manv2_T3_r3.jpg | PG_T3 | ~145, ~160, 180 | arms relaxed | Dec 2. Good, on model, opaque barong back, boater from behind |
| ph98_womanv2 | T1 | sprite_ph98_womanv2_T1_r3.jpg | PG_T1 | 0, ~25, ~35 | arms relaxed | Dec 2. REJECTED take: sleeves drawn see-through (green shows through: will key badly) and ~6.1 heads. Kept on disk only for reference |
| ph98_womanv2 | T1 (redo) | sprite_ph98_womanv2_T1b_r3.jpg | PG_T1 | 0, ~25, ~35 | arms relaxed | Dec 2. **Use this one.** Sleeves now opaque cream. Still **~6.1 heads** (head 110 px of 675) despite "7.5 heads, smaller head" stated twice: the reference crop itself is ~6.4. Needs `head_fix.py` like the Kawit sets (or a taller concept). One redo used |
| ph98_womanv2 | T3 | sprite_ph98_womanv2_T3_r3.jpg | PG_T3 | ~150, ~160, 180 | arms relaxed | Dec 2. Good views, panuelo and bun from behind. f1's far sleeve still slightly see-through (the arm shows faintly); f2/f3 opaque. ~6.2 heads like T1b: same head fix |
| porter98_m | T1 | sprite_porter98_m_T1_r3.jpg | PG_T1 | 0, ~25, ~35 | arms relaxed, empty hands (no basket) | Dec 2. Good, on model (head cloth, indigo jacket, sash, sandals, smudges). ~6.5 heads (head cloth included): a light head fix to match the P2/P3 sheets (~7) |
| porter98_m | T3 | sprite_porter98_m_T3_r3.jpg | PG_T3 | ~145, ~165, 180 | arms relaxed, empty hands | Dec 2. Good: head-cloth knot and sash bow at the back, smudged legs. ~6.6 heads, as T1 |

## Rate limit (Dec 2 session)
None. The limit had reset: 15 generations sent, one at a time, each at least 90 s after the last, all came back on the
first try (no "asking too fast"). Stopped at 15 as briefed. Same Flow gotchas: JS `.click()` not used; a real click on
the Start generation ref sent every time. Clicking an asset row in the search list attaches it directly (the
dialog closes), so a second ingredient needs the menu reopened. One assistant session ("Untitled session" created
Dec 2) holds all 15 prompts; each says "a DIFFERENT character" when it switches.

## Rate limit (Dec 1)

Dec 1, round 3. One send only: `sprite_nyc_gent_sit_PP_r3` (reference `r3_nyc_gent_sit_ref.png` attached, no guide,
fresh assistant session). Flow answered "You are asking too fast. Please slow down and try again" on the **first** send.
Waited 10 minutes and retried once (the same prompt and attachment): refused again. Stopped as instructed. 0 generations made.
Another Flow tab (an earlier agent's, left open on the project) was still open in the Chrome group; I did not touch it.
The account limit seems not to have reset since round 2's refusals; probably a longer cooldown (hours) is needed.

## Still to do (after Dec 2)
Done Dec 2: leaflet PP / PP / PP2, porter98_m P2 (45) + P3 (90), seaman98 P1 (90), ph98_manv2 T1 + T3,
ph98_womanv2 T1 (+ redo) + T3, porter98_m T1 + T3.
1. Optional: seaman98 tipping at 45 and 135 (the shot list asked 45 / 90 / 135); seaman98 T1-T3 (none yet).
2. ph98_manv2 / ph98_womanv2: G1, H1, F1 (walks: `PG_front_a`, `PG_q_back_a`, `PG_back_a`). For the woman say "opaque
   sleeves" and expect ~6.2 heads (head fix after).
3. T2 for porter98_m (and T1-T3 for phsol98, ph_flee_man, bal_man).
4. Relief column: brit00 T1, T3, E1; jap00, rus00 T1, T3.
5. Long-skirt walks for ph98_womanv2 and ba_woman with the hem lifted to show both ankles and shoes, the far foot darker.
6. From ch67_BUILDSPEC section 8 (not in this queue): nyc_gent_sit BT (boater variant) and AP (applauding),
   grayson99 P4b / P5, us_vol99 SIT.

Flow gotcha: in this session the helper `__go()` (a JS `.click()` on Start generation) did not send; a real click on
the button's ref did. Screenshots of the tab timed out throughout (renderer not painting), so work by JS and `find`.
