# Sprite top-ups, round 5 (Dec 2, 2026)

Flow project "EP3 · Cold Open", own tab, one new assistant session ("1901 Infantry Soldier Pose Sheet", auto-titled,
created Dec 2), one request at a time, each at least 90 s after the last. Nano Banana 2.1, 16:9, 1 output.
Files: `ep3/flow/in/sprites/sprite_<set>_<code>_r5.jpg` (1376x768). **Nothing cut.**
Every prompt says "PROPORTIONS ARE THE MAIN RULE: 7.5 heads tall, the head (with the hat crown) no taller than one
seventh of the total height, small head, long legs, slim; never stocky, big-headed, chibi or cartoon-cute".
Head counts below: hat-top (or skull) to chin vs. total height as drawn (bent poses read shorter).

Reference crops (session scratchpad `r5/`, on #00FF00, uploaded to Flow under the same names):
- `r5_us_c9_front.png` = `c_us_c9/ta1.png`; `r5_us_c9_rope_ref.png` = `c_us_c9/pf3n.png`; `r5_us_c9_slung_ref.png` =
  `c_us_c9/pg3.png` (profile, rifle slung, reading the pass).
- `r5_ba_man_front.png` = `c_ba_man/s000.png`; `r5_ba_man_profile.png` = `c_ba_man/s090.png`.
- `r5_bal_man_sweep_ref.png` = `c_bal_man/pa1.png`.
- `r5_ba_woman_front.png`, `r5_ba_child_front.png`, `r5_ba_woman_child_ref.png` (profile carrying the child): figures
  cropped from `ch1011/concept_ba_woman_child.jpg`, cream flood-filled to green (a faint grey floor shadow stays).

## Sheets made

| Set | Code | File | Attached | Figures left to right (ACTUAL bearing) | Hands / pose | Problems / notes |
|---|---|---|---|---|---|---|
| us_c9 | PF2 | sprite_us_c9_PF2_r5.jpg | r5_us_c9_rope_ref | ~330 (three-quarter front, turned to image-LEFT), ~150, ~170 | hauling overhead, f1 left fist on top | REJECTED take: ~5 heads, figures fill the frame, rope drawn up to the top edge. Kept for reference only |
| us_c9 | PF2 (redo) | sprite_us_c9_PF2b_r5.jpg | r5_us_c9_front | ~20, ~150 (head turned to image-right), 180 | both fists closed overhead, one above the other, knees bent, feet braced | **Use this one.** ~6 heads as drawn in the deep crouch (about 6.8 standing): better than take 1. **Rope still drawn above the upper fist to the top edge**: the cutter erases it (`officer_rope_cells.py`). f1 nearer 20 than 35. One redo used |
| us_c9 | BELL | sprite_us_c9_BELL_r5.jpg | r5_us_c9_front | 0, ~60, ~115 | kneel on the right knee, both palms open forward at chest height, head bowed | REJECTED take: ~5.4 heads (standing equivalent), figures too big. Kept for reference only |
| us_c9 | BELL (redo) | sprite_us_c9_BELLb_r5.jpg | r5_us_c9_front | 0, ~60, ~110 (both turned to image-right) | same pose; palms flat, fingers up, at chest height; head bowed | **Use this one.** ~6.1 heads standing-equivalent (better; a light head fix may still help). f2 nearer 60 than 45, f3 nearer 110 than 135. No bell or floor drawn. One redo used |
| us_c9 | WATCH | sprite_us_c9_WATCH_r5.jpg | r5_us_c9_slung_ref | ~160 (head turned to image-right), 180, 180 | f1/f2 hands on the hips at the belt (fists, not thumbs hooked); f3 arms crossed, elbows past the sides | Good, on model, rifle at the right shoulder. **The rifle hangs with no visible sling on f2/f3** (reads as floating beside the shoulder): fine at B3 foreground distance, or paint a strap. ~6.1 heads with the hat: head fix. Not redone |
| us_c9 | HB | sprite_us_c9_HB_r5.jpg | r5_us_c9_slung_ref | ~80, ~40, ~80, ~45 (all facing image-right) | right arm out at chest height: f1/f2 small folded white paper pinched at the fingertips; f3/f4 same arm, hand empty and open | Very good, on model, sling drawn, rifle on the right shoulder. Hand heights match f1/f3 and f2/f4 within a few px (check the 2 cm paper rule when cutting). ~5.5 heads hat-top to chin, ~7 skull: the tall campaign-hat crown inflates it; looks right |
| ba_man | PG | sprite_ba_man_PG_r5.jpg | r5_ba_man_front | 90, ~15 (near front, reaching to image-LEFT), ~30 (three-quarter front) | f1 near arm out at chest height, open palm up, empty; f2 his right arm out to image-left, open palm up; f3 head bowed, tucking a small white paper into the knotted bundle at the sash | Good, on model (conical hat, cream shirt, sash bundle, rolled trousers, barefoot). ~6.3 heads with the hat. f2 is not a 45-to-image-right (use it as a ~15 receiver facing left); f3 is not 90 but reads clearly. The 45 reach was asked again on the HAT sheet |
| ba_man | HAT | sprite_ba_man_HAT_r5.jpg | r5_ba_man_front | 0, ~20, ~20 (f3 reaches to image-LEFT) | f1/f2 hat off, held flat in both hands at the chest, crown out, head bowed; f3 hat on, right arm out, open palm up, empty | Good, on model; hatless head reads right. ~6.5 heads hatless. f2 nearer 20 than 45. f3 again reaches image-left: mirror it for a reach to image-right. Flow will not draw this reach toward image-right at 3/4 front |
| ba_man | LEAD90 | sprite_ba_man_LEAD90_r5.jpg | r5_ba_man_profile + PG_profile_a | 90, 90, 90 | walk contact / down / passing; BOTH hands closed in fists at hip height (one behind the hip, one ahead); no rope | Good, on model, clean 3-frame walk, far leg slightly darker. Which fist is the rope hand is a cutter choice (the forward fist at hip height reads best: about (345,405), (785,440), (1235,415) in sheet px). ~5.5 heads hat-top to chin (the wide conical hat), ~7 skull |
| ba_man | LEAD45 | sprite_ba_man_LEAD45_r5.jpg | r5_ba_man_front + PG_q_front_a | ~50, ~50, ~50 (three-quarter front, walking to image-right) | walk contact / down / passing; both hands closed fists at hip height; the image-right (his left) fist is the rope hand | Good, on model, true three-quarter front; far leg a little darker. ~5.5 heads hat-top to chin, ~7 skull. No rope drawn |
| ba_man | FIRE | sprite_ba_man_FIRE_r5.jpg | r5_ba_man_front | 0, ~55, ~140, 180 | deep flat-footed squat, forearms over the knees, both hands open forward at knee height (warming at a pot), hat on | Very good, on model, 4 figures, no pot or fire drawn. About 7 heads standing-equivalent. f2/f3 hands reach image-right |
| ba_woman | FIRE | sprite_ba_woman_FIRE_r5.jpg | r5_ba_woman_child_ref | 0, ~40, ~150, 180 | seated on the ground, legs folded (f1 cross-legged, f2-f4 kneeling-sitting on the heels), sleeping child held on the left arm at the chest, right hand open forward at knee height | Good, on model (bun, shawl, dark overskirt, striped skirt). **The "infant" is drawn as a toddler in a grey shirt, not wrapped in a cloth.** Child hidden behind her on f3/f4 (only the head shows). Head in scale. f1's open left hand and f2's knee are close (about 40 px gap): cut carefully |
| ba_child | FIRE | sprite_ba_child_FIRE_r5.jpg | r5_ba_child_front | 0, ~35, ~140, 180 | seated, knees drawn up, arms wrapped round the shins | Good, on model (long black hair, blue shift, barefoot), believable 7-year-old, not chibi. f2 nearer 35 than 45 |
| ba_woman | W90 | sprite_ba_woman_W90_r5.jpg | r5_ba_woman_front + PG_profile_a | 90, 90, 90 | walk contact / down / passing; near hand gathers the skirt at the hip, hem lifted to mid-calf, both bare ankles and feet clear | Very good, on model, ~6.6 heads (the best ratio this round). Far foot only slightly darker. This is the round 3 "long-skirt walk" for ba_woman (profile) |
| ba_woman | W45 | sprite_ba_woman_W45_r5.jpg | r5_ba_woman_front + PG_q_front_a | ~40, ~40, ~45 (three-quarter front, walking to image-right) | walk contact / down / passing; both hands gather the skirt at the thighs, hem at mid-calf, both ankles and feet clear | Good, on model. ~5.8 heads: head fix to match W90. Leg changes between frames are modest (f1 vs f3 differ most). The round 3 long-skirt 3/4 walk for ba_woman |
| ba_woman | SICK | sprite_ba_woman_SICK_r5.jpg | r5_ba_woman_child_ref + PG_profile_a | 90, 90, 90 | slow walk contact / down / passing; child held high on her chest in both arms, its head on her shoulder (image-right side), eyes closed, legs hanging | Good, on model, ~6.3 heads, both ankles show. **Not as asked:** the child wears the grey shirt (not wrapped in a cloth) and no arm hangs loose; it reads as a sleeping child rather than a sick one. Usable at mid distance; ask again if the hanging arm matters |
| bal_man | SW45 | sprite_bal_man_SW45_r5.jpg | r5_bal_man_sweep_ref | ~20, ~20, ~20 | both hands on the broom, broom head to image-right of the feet in all three | REJECTED take: the same pose three times (no stroke). Kept for reference only |
| bal_man | SW45 (redo) | sprite_bal_man_SW45b_r5.jpg | r5_bal_man_sweep_ref | ~25, ~25, ~20 (near front, chest toward image-right a little) | f1 reach: broom head far to image-left, handle leaning left; f2 broom head just right of the feet, handle diagonal; f3 handle near upright, head at the right foot | **Use this one.** Three distinct stroke stages, feet planted alike, both hands on the handle throughout. Not a true 45 (~20-25). ~5.9 heads in the stoop (about 6.5 upright): light head fix. One redo used |
| bal_man | SW90 | sprite_bal_man_SW90_r5.jpg | r5_bal_man_sweep_ref | ~85, ~60 (chest open to the lens), ~80 | f1 reach: broom head ahead of the front foot; f2 broom head ahead and low, handle diagonal; f3 follow-through: broom behind the back foot, **both hands hidden** behind his body | Partly usable: f1 good; f2 is not profile; f3's hands are not visible on the handle. **f2's and f3's broom heads touch (~x 900-930)**: the cutter must split them by hand. ~6.3 heads. Not redone (stopped at 20 sends) |

## Rate limit (Dec 2 session)
None. 20 generations sent in one assistant session, one at a time, each at least 90 s after the last (about 2.5 min
apart in practice); every one came back on the first try (no "asking too fast"). Stopped at 20 as briefed.
Method as round 4, plus: attaching an asset works with a JS `.click()` on the search list's `[role=option]` row (only the
send needs a real click); the Start generation ref stays the same for the whole menu cycle (find it after typing).
Browser batches longer than ~60 s of waits lost the connection once (the send still went through): keep each batch to
about 40 s of waits. Results grabbed from the panel at `=s0` (1376x768).

**Proportions:** the "head no taller than one seventh" wording plus "each figure only about 65 percent of the image
height" helped (first takes filling the frame came out ~5 heads). Standing figures still land at ~5.5-6.6 heads
hat-top to chin (6.5-7 skull); the wide conical and campaign hats inflate the hat-top count. Plan `head_fix.py` for
us_c9 WATCH/BELLb, ba_woman W45, bal_man SW45b.

**Bearings:** Flow still will not draw a three-quarter-front figure reaching toward image-right (ba_man PG f2, HAT f3
both reach image-left): mirror them. 45 requests mostly land 20-40; 135 lands 140-160.

## Still to do (after Dec 2, round 5)
1. ch1011 section 9, not made: bal_man sweep at 135 (and a cleaner 90: f2 at true profile, f3 with hands visible);
   bal_man T1-T3, carrying a flat basket of brush (45/90/135 + 3 walk frames at 90), run toward camera (0, 22.5),
   seated at 90; ba_woman T1-T2 stands. Optional: ba_woman sick child again with the cloth wrap and a hanging arm.
2. ch9: marine00 P7 (seated against a wall at 0/45; field glass at 150/180), sikh00 F1 + T3 (needs a crop uploaded),
   jap00 and rus00 E1, us_c9 E1r / F1r; ch12 pa77_farmer straw walk at 180. None made.
3. Round 3 leftovers, none made: seaman98 45/135 tipping + T1-T3; ph98_manv2/womanv2 G1/H1/F1; porter98_m T2;
   T1-T3 for phsol98, ph_flee_man, bal_man; relief column (brit00 T1/T3, jap00/rus00 T1/T3); the long-skirt walk for
   ph98_womanv2. (ba_woman's long-skirt walks are now done: W90, W45.)
4. Round 4 leftovers still open: nyc_woman_sit offer/receive at a true 180; us_c9 drinking at 45.
