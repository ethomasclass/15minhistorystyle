# CH9 "The Siege" (Tartar Wall): scene log

Dec 1, 2026, scene agent CH9. Shot plan: `ch9_SHOTS.md`. Facts: `../research_v2/FACTS_ch9.md`.
Flow project "EP3 · Cold Open", collections `EP3 CH9 · 01 Plates`, `· 02 Concepts`, `· 03 Sprites · marine00`,
`· 04 Sprites · relief` (02-04 got nested under 01 in the Library panel; results also sit in the main grid).
**Generations used: 32 of ~35.**

## Done
1. Research: `research_v2/FACTS_ch9.md` (wall 40-45 ft high, ~40 ft walkway; Marines' position facing west toward the
   Qianmen; sandbags of curtains/silk; ramp exposed from the west; British in by the Water Gate; Titus/14th climbed the
   30-ft Outer City wall; Marines at Peking in undress blue + campaign hat). Unconfirmed: Qianmen archery-tower fire in
   June 1900; the exact facing of the American barricade (from siege maps, not a fetched source); relief uniforms (GENERAL).
2. Shot plan: `ch9_SHOTS.md` (CH9-1 hero dusk crab, CH9-2 tilt into legations, CH9-3 relief below the wall, CH9-4 door
   landing with the composition spec: VP at x 0.50 / y 0.44, door opening centred, y 0.12-0.90, 35 mm). Countryside:
   no 3D set (EXPL map covers it); one optional plate.
3. Plates (`flow/in/ch9/`, 1376x768):
   | File | Notes |
   |---|---|
   | `ch9_p1_wall_dusk_hero.jpg` | Strong. Silk bags, Marines small, Qianmen silhouette, smoke. CH9-1 reference |
   | `ch9_p2_wall_axis_landing.jpg` | Centred one-point axis + ramp with relief soldiers. Walkway reads narrower than 12 m and the left parapet is oversized: build to W1 numbers, use this for composition only |
   | `ch9_p3_relief_below_wall.jpg` | Column order and mood good; geometry wrong (column in a channel between two walls) and one small striped flag. Characters/mood only |
   | `ch9_p4_wall_detail_sheet.jpg` | Section, crenels, bastion, barricade, Qianmen elevation, courtyard house, legation. Ramp drawn as STAIRS: real wall ramps were sloped brick horse ramps, no steps |
   | `ch9_p5_north_china_flood.jpg` | Optional EXPL card (railway, telegraph, flood, church) |
4. Concepts (`flow/in/ch9/`):
   - `concept_marine00_v3.jpg` = **the marine00 concept** (blue flannel shirt, sky-blue trousers, khaki leggings, campaign hat, Mills-type belt with crossed suspenders, Lee rifle). Measured 6.4 incl. the tall hat crown (~7.5+ hatless, looks right). v1/v2 = earlier takes (6.6 incl. hat, heavier build), superseded.
   - `concept_relief_four.jpg` = **relief concept**: Sikh, British, Japanese, Russian, front view, one scale (British 7.1, Russian 7.7 incl. headgear). Japanese cap has a small star: cutter/paint out. `concept_relief_a_sikh_brit(_v2).jpg` superseded (stocky, ~6.3).
   - Single-figure crops uploaded to Flow as `ch9_marine00_ref1`, `ch9_ref1_sikh/brit/jap/rus` (also `ch9_concept_marine00`, `ch9_concept_relief`).

## Sprite sheets (`flow/in/sprites/`), figures left to right, ACTUAL bearing estimates
| Sheet | Figures | Notes |
|---|---|---|
| sprite_marine00_T0x | 4 figs: ~0, ~35, 90, ~150 (concept layout copied) | spare; usable cells |
| sprite_marine00_T1 | ~0, ~22, ~40 | rifle at his right; good |
| sprite_marine00_T2 | ~30, 90, ~150 | asked 67.5/90/112.5 |
| sprite_marine00_T2b | ~50, 90, ~135 (head turned to profile) | one edit; take best cells from T2/T2b |
| sprite_marine00_T3 | ~150, ~160, 180 | right fig shows legging laces from behind (minor) |
| sprite_marine00_G1 | walk toward, f1-3 | rifle at the trail, right hand; frame 1 left leg fwd |
| sprite_marine00_W1 | walk 3/4 front ~45, f1-3 | far limbs dark; same leg fwd (leg_swap); frame 2 rifle hand dark |
| sprite_marine00_E1 | walk profile 90, f1-3 | good far-limb shading; hat a lighter tan |
| sprite_marine00_H1 | walk 3/4 back ~135, f1-3 | far-limb darkening weak |
| sprite_marine00_F1 | walk away 180, f1-3 | good |
| sprite_marine00_P1 | kneel (rifle upright): 0, 45, 90 | good |
| sprite_marine00_P2 | kneel: ~135 **facing image-LEFT (mirror it)**, 180, ~22 | hero-shot cells (CH9-1 sees them from behind) |
| sprite_marine00_P3 | point: ~135, 180 (**two rifles: bad**), ~22 (points at camera) | use left cell (rifle free-standing beside him) |
| sprite_marine00_P3b | point: left now has two rifles (bad), 180 fixed, ~22 | use middle cell from P3b, left from P3 |
| sprite_sikh00_T2 | ~35, ~80, ~150 | rifle on shoulder |
| sprite_sikh00_E1 | marching profile 90, f1-3 | rifle at the slope on the near shoulder; far limbs dark |
| sprite_brit00_T2 | ~35, 90, ~145 | good |
| sprite_jap00_T2 | ~30, 90, ~150 | drew dark OUTLINES (style drift), sandals; usable at distance |
| sprite_rus00_T2 | ~35, 90, ~145 | good |
All figures on each sheet at the same scale; none drawn small.

## Problems / how-to notes
- With a 4-view concept attached, Flow copied the concept layout twice (T0x, a retry) even with the guide. **Fix: a single
  front-figure crop as the reference** (`ch9_marine00_ref1`). Every sheet after that followed the guide.
- 67.5/112.5 come out ~35-50 and ~135-150; 22.5 comes out ~22-40. Logged actuals above; no more edits spent.
- JS `button.click()` on "Start generation" does nothing (needs a real click): click it by ref; arm the grab with a
  no-click version of `__go` (`__arm`). The grab missed twice (fetched by hand). Picker: type the asset name, then Enter adds
  the top hit. A page reload was needed before the new v3 guides appeared in search.
- The Flow assistant panel opens other agents' sessions after a reload: always "Create new session" first.

## Left to do (budget out)
- marine00: T2 retake for true 67.5/112.5 (optional), poses hat_raised (a/b), point_a, rifle_rest (T sheets cover standing
  rifle rest), climbing/reaching up (no guide exists; would need PG_P_hold_up as a stand-in), turn sheet if a shot needs it.
- Relief: T1/T3 for sikh00, brit00, jap00, rus00; E1 marching walks for brit00/jap00/rus00; us_c9 reuse (has walks).
- cn00 Chinese civilians: concept + T1-T3 (background only; low priority, CH9-2 only).
- Door card (TRANSITIONS #4) camera fit happens after the CH9-4 render.
