# CH8 scene agent log (Ep 3 ch 8: trenches, burned village, Igbaras convent)

Dec 1, 2026.

## Done
- Read AGENT_BRIEF, FACINGS_V3, SCRIPT ch 8, FACTS_testimony, KAWIT_SHOTS; checked render repo `ep2/blender/ph_town.py`
  (no burned variant) and sprite sets c_us_inf, c_us_c9, c_ph_*.
- Research: `research_v2/FACTS_ch8.md`. Key: Igbaras was **the convent**, not a town hall; Riley arrived "at daylight", so
  night is a staging choice (proposed blue hour with lanterns); volunteers carried trapdoor Springfields; Kansas trouser
  colour unconfirmed.
- Shot plan: `scenes/ch8_SHOTS.md`.
- Flow: own tab, collection `EP3 CH8 · 01 Plates`, plates session.

## Generations (running count)
| # | File | Result |
|---|---|---|
| 1 | `flow/in/ch8/ch8_trench_line_wide.jpg` | A1. Good: dry paddy, curving parapet along bamboo, blockhouse (reads a bit like a house), far tower, smoke, hats as warm accent |
| 2 | `ch8_trench_inside_hats.jpg` | A2. Very good: hats, bamboo tube, cartridge cases, two volunteers walking the parapet away |
| 3 | `ch8_village_before.jpg` | B1. Good; the family walks along the lane toward the right edge (not away): staging only |
| 4 | `ch8_village_burned.jpg` | B2. Very good, same view: ash beds and posts, fence stubs, scorched church, roof fallen, pot and mortar, smoke threads |
| 5 | `ch8_convent_igbaras_wide.jpg` | C1. Very good: convento arcade, lit capiz window, lantern, tank on stand, horses, two small sentries, cart wheel and wall foreground |
| 6 | `ch8_detail_sheet.jpg` | Modelling sheet: trench section with bamboo revetment, blockhouse, hat, bamboo tube, burned house site, pot and mortar, tank on stand, convento bay |
| 7 | `ch8_convent_tank_close.jpg` | C2. Good: tank, wet patch, lantern, sentry legs and rifle soft at left |
| 8 | `concept_us_vol99.jpg` | Concept, 4 views. ~6.0-6.3 heads (too stocky), camo-like smudges, no rifle in profile. Rejected |
| 9 | `concept_us_vol99_b.jpg` | Edit of #8: smudges gone. Measured with a script (top to narrowest neck): front 6.74, 3/4 7.27, back 7.0 heads. **Accepted** as the concept (eyeball measure of #8 was too pessimistic) |
| 10 | (deleted) | concept_b + PG_T2: Flow returned the concept unchanged |
| 11 | `sprites/_superseded/sprite_us_vol99_T2_rej_stocky.jpg` | Ep 2 concept_us_inf + PG_T2: copied the old stocky sheet (6.1 heads), wrong bearings. Rejected |
| 12-13 | `sprites/_superseded/sprite_us_vol99_T1(b)_rej_offmodel.jpg` | Style ref + PG_T1 + text only: off-model, 5.2-6.4 heads, blank faces. Rejected |
| 14 | (deleted) | concept_b + PG_T1 again: returned the concept again |
| -- | `ch8/concept_us_vol99_cut.jpg` | **Fix:** cropped concept_b to front + profile and uploaded it (Flow asset `ch8_concept_us_vol99_cut.jpg`). A 2-figure concept is never returned as a sheet. Use this asset for all further us_vol99 sheets |
| 15 | `sprites/sprite_us_vol99_T1alt.jpg` | cut concept + PG_T1: 0, ~22.5, then a PROFILE (90) with no rifle. 6.9-7.0 heads. Fig 3 is a usable bearing-90 cell |
| 16 | `sprites/sprite_us_vol99_T1.jpg` | Edit of #15, fig 3 redrawn at 45. **T1 = 0, ~22.5, ~45**, 6.9-7.0 heads, rifle slung on right shoulder |
| 17 | `sprites/sprite_us_vol99_T2.jpg` | PG_T2: ~50 (not 67.5), 90 profile, ~150 (not 112.5). Profile good; the in-betweens are off-bearing |
| 18 | `sprites/sprite_us_vol99_F1.jpg` | Walk away (180), 3 frames, ~6.8-6.9 heads, rifle on right shoulder. Good |
| 19 | `sprites/sprite_us_vol99_W1.jpg` | Asked for H1 (PG_q_back_a); Flow drew a **3/4 FRONT walk** (45), so filed as W1. Good |
| 20 | `sprites/sprite_us_vol99_E1.jpg` | Profile walk (90), 3 frames. Good |
| 21 | `sprites/sprite_us_vol99_H1.jpg` | 3/4 back walk (135), 3 frames. Bearing right; thin dark outlines crept in; rifle crosses the back from the left shoulder (minor) |
| 22 | `sprites/sprite_us_vol99_G1.jpg` | Walk toward camera (0), 3 frames, small stride. OK |
| 23 | `sprites/sprite_us_vol99_T3.jpg` | ~135, 180, 180 (157.5 not distinct). Thin outlines. Usable for 135 and 180 |
| 24 | `ch8/concept_ph_flee.jpg` | Flow asset "concept_ph_man.jpg" in this project is NOT the Ep 2 villager: came out modern (polo shirt, jeans, cap, flip-flops) with outlines. Rejected |
| 25 | `ch8/concept_ph_flee_b.jpg` | Text-described 1900 costume, style from the soldier concept: man (salakot, camisa, rolled trousers, bolo, carrying pole with two bundles) front/back; woman (baro, plaid saya, bundle on head, basket) front/back. Good look; proportions ~6.5-7 (bundles confuse the script) |
| 26 | `sprites/sprite_ph_flee_man_F1.jpg` | uploaded crop `ch8_concept_ph_flee_man.jpg` + PG_back_a (see below) |

29 generations used (of ~35).

## Sprite sheets (figures left to right)
ACTUAL drawn bearings (estimated by eye), and figure height in px (standing reference about 660 px). Use these numbers
when cutting, not the asked bearings.

| Sheet | Figures: actual bearing | Height px | Scale note |
|---|---|---|---|
| sprite_us_vol99_T1 | ~0, ~30, ~45 (standing, rifle slung on right shoulder) | 660 / 662 / 663 | OK |
| sprite_us_vol99_T1alt | ~0, ~30, ~90 (fig 3 has no rifle visible; use only if T2's profile fails) | 660 / 662 / 656 | OK |
| sprite_us_vol99_T2 | ~50, ~90, ~150 (asked 67.5 / 90 / 112.5) | 664 / 661 / 664 | OK |
| sprite_us_vol99_T3 | ~135, ~180, ~180 (asked 135 / 157.5 / 180) | 660 / 664 / 664 | OK |
| sprite_us_vol99_G1 | ~0 walk, frames 1-3 | 586 / 561 / 589 | **drawn ~12% small**; frame 2 a further ~4% lower (down pose) |
| sprite_us_vol99_W1 | ~40 walk, frames 1-3 (Flow's answer to an H1 request) | 562 / 552 / 569 | **drawn ~15% small** |
| sprite_us_vol99_E1 | ~90 walk, frames 1-3 | 636 / 642 / 641 | ~3% small (the rifle muzzle sets the top) |
| sprite_us_vol99_H1 | ~140 walk, frames 1-3 (thin outlines) | 626 / 627 / 609 | **~6% small**, frame 3 ~8% |
| sprite_us_vol99_F1 | ~180 walk, frames 1-3 | 651 / 648 / 663 | OK |
| sprite_ph_flee_man_F1 | ~180 walk, frames 1-3; villager man with carrying pole | 665 / 665 / 666 | OK (widths include the pole and bundles) |

Heights include the rifle muzzle where it rises above the hat (T1, T2, F1, G1), so normalise on the hat top or the
shoulder line, not the bounding box.

Concepts: `flow/in/ch8/concept_us_vol99_b.jpg` (accepted, ~7 heads), `concept_us_vol99_cut.jpg` (uploaded Flow asset
`ch8_concept_us_vol99_cut.jpg`), `concept_ph_flee_b.jpg` (+ crops `ch8_concept_ph_flee_man.jpg` uploaded,
`ch8_concept_ph_flee_woman.jpg` not yet uploaded).

## Left to do
- **Every remaining sheet prompt** (coordinator, Dec 1, lesson from ch 12) must include: "Do NOT copy the concept sheet's
  layout or views: the directions come ONLY from the attached guide", plus a short word description of each figure's turn.
  Don't spend edits chasing a true 22.5 (Flow draws ~30-45); log the actual bearing instead. Filing into collections is
  not needed.
- us_vol99: re-roll T2 for 67.5 / 112.5 and T3 for 157.5 only if the cutter needs them (PG_T2 / PG_T3 + the uploaded cut concept); P1 rifle_rest
  (PG_P_rifle_rest_a, 0/45/90) and _b (135/180/22.5) for standing guard; optional in-between walks PG_W22/W67/W112/W157.
- ph_flee: woman F1 (upload `ch8_concept_ph_flee_woman.jpg` + PG_back_a), man and woman H1 (PG_q_back_a). The child uses
  c_ph_child's walk-away cells. Fallback: c_ph_man/woman fa cells without bundles (they read at a few pixels).
- c_us_c9 (Igbaras sentries): T1-T3 + P rifle_rest + PG_P_sit_chair (seated on the step), using one of its cut cells as
  the concept (upload a crop; do not attach a 4-view concept: Flow returns it).
- Flow collections: results stay in the project grid, not inside `EP3 CH8 · 01/02/03`. Per the coordinator that's fine;
  no filing needed.
- Script note for Ellis: ch 8's "stone town hall" should read "convent" (Riley: "present in the convent"); time of day at
  Igbaras is flagged (Riley arrived "at daylight"); plan uses the blue hour with lanterns, LOOK=dawn|night.
- Blender queue: `ph_town.py` BURNED=1 + CAM=ch8v + FLEE=1; new `ch8_trench.py`; new `ch8_igbaras.py` (see ch8_SHOTS.md).

## Problems / lessons
- **Flow returns a 4-view concept unchanged** when it is attached with a turnaround guide (twice). Cropping the concept to
  two figures and uploading it fixed it every time after.
- Edits keep geometry: asking an edit to fix proportions changes nothing.
- A text-only character with a guide drifts off-model and gets shorter (5.2-6.4 heads), not taller.
- The project asset named `concept_ph_man.jpg` is not the Ep 2 villager (it produced modern clothes). Check before reuse.
- After a page reload the Assistant panel opened ANOTHER agent's session; always create a new session after reloading.
- Results come back as webp; `scratchpad/mv.py` converts to jpg. `scratchpad/heads.py` measures heads-tall per figure
  (unreliable with hats seen in profile and with carried loads).

## Main-session review of round 2 (Dec 2)
A1, B1, B2, C1b and C3 are at or near the bar. For the final polish pass:
- A2: the trench walls are a flat checkerboard of grey-brown facets. Give them earth texture, root strands and sandbags.
- B3: the coals read as gold coins; the smoke is faint.
- C2: a black soft mass sits right of the tank; the drip is still tiny.
- C1 wide: the sentries are tiny, which is fine now that C1b exists.
