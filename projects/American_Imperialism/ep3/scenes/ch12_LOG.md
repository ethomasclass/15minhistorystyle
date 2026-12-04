# Ep 3 ch 12 scene log (code CH12)

## Dec 1, 2026

- Read AGENT_BRIEF, FACINGS_V3, SCRIPT ch 12, FACTS_bells_kawit B8-B9, TRANSITIONS #5, COLD_OPEN_SHOTS, KAWIT_SHOTS.
- **Research** -> `research_v2/FACTS_ch12.md`. Key: the 1773-74 Zion church was **stone** (Roberts, *History of Lehigh
  County* 1914, "the stone building erected by Zion Reformed congregation in 1774"; Wikipedia's "brick" is unsourced);
  floor 38 x 44 ft; replaced 1838, today's church is 1880s Gothic (keep it out). Seven 4-horse wagons; the State House
  bell's wagon broke down at Bethlehem; 18 bells under the floor. Bell: 2,080 lb, ~3 ft 11 in across, no crack in 1777,
  probably no yoke (unbolted). Clothing: shirtsleeves, waistcoats, breeches, round black hats; militia in linen hunting
  shirts. **Unresolved:** the 1773 church's exterior (drawing "Zion's Church (1773)", Roberts vol. 1 p. 496, not yet
  viewed), cellar vs crawl space, whether the yoke travelled.
- **Shot plan** -> `scenes/ch12_SHOTS.md` (A1 door/wagon, A2 the lowering, A3 the crack's left half, S1 Samar burned).
  `ch1011_SHOTS.md` did not exist, so the **crack framing contract** is in ch12_SHOTS.md for the ch 10 agent to match.
- Flow: my own tab, collections `EP3 CH12 · 01 Plates`, `· 02 Concepts`, `· 03 Sprites · pa77_farmer`.

### Flow plates (session 1, style ref + `concept_ph_town_1901`, then "same style"), `flow/in/ch12/`, 1376x768

| File | Result |
|---|---|
| `ch12_al1_church_exterior_night.jpg` | Good: fieldstone church, no steeple, open plank door with amber light, blue Conestoga with red wheels and a 4-horse team, log and stone houses, moon. Cream paper border (crop). Cover not rolled back; door is on the long side, not the gable (fine). |
| `ch12_al2_lowering_hero.jpg` | **Excellent, use as the A2/A3 layout**: shear legs + block, bell going into the floor gap, two haulers on the rope at left, kneeler steadying the lip at right, elder with lantern at far left, pulpit with sounding board, huge shadows on the white wall, two small bells in the straw below. Already the mirror layout the crack needs. |
| `ch12_al3_reverse_from_below.jpg` | Strong: from under the floor, bell mouth toward us, faces lit by the lantern above. Alt angle. |
| `ch12_al4_detail_sheet.jpg` | Bell front/3q (drawn **too tall and narrow**: model it at the real ratio, about 3 ft tall x 3 ft 11 in wide), shear legs + block, Conestoga (bed not boat-shaped enough), horse side + 3/4 with harness, tin lantern, floor section on a stone wall, high-backed bench. |
| `ch12_sm1_samar_burned_town.jpg` | Followed the ph_town kit render: charred posts, ash mounds with smoke, scorched church with tower, palms, paddies. High angle, not eye level, and **a volcano that Samar doesn't have: drop it**. Palette/dressing reference for ch 8 and S1 only. |

### Concepts (session 2, style ref + plate AL3), `flow/in/ch12/` (paper cream, 5-panel)

Proportions measured as the brief says, but the **tall hats skew the count**: with the hat 6.3 (farmer), to the skull top under
the brim about 7.4-7.5. Bodies and legs are long and adult; one scale across all four. Accepted.

| File | Who | Notes |
|---|---|---|
| `concept_pa77_farmer.jpg` | young farmer, red waistcoat, tan breeches, round black hat | front, 3/4, profile, two heads (no back, no rope pose drawn) |
| `concept_pa77_hand.jpg` | second hauler, ~45, grey beard, straw flat hat, butternut waistcoat, blue neckerchief | front, 3/4, profile, back, rope pull profile, head |
| `concept_pa77_elder.jpg` | pastor/lantern holder, brown coat, tricorn | front, 3/4, profile, back, kneeling with lantern (drawn small), head |
| `concept_pa77_driver.jpg` | militia teamster, fringed hunting shirt, whip | front, 3/4, profile, bridle-hold pose, head |

### Sprite sheets (`flow/in/sprites/`, concept + v3 guide attached, flat #00FF00)

**Lesson:** with the plain v3 prompt Flow copies the concept's own layout (front/3q/profile) and ignores the guide's bearings.
Adding "Do NOT copy the concept sheet's layout or views: the directions come ONLY from the guide" plus a words-description of
each figure's turn fixed it for T3, the walks and the poses. 22.5-degree steps still come out about 35-45.

| Sheet | Figures, left to right | Notes |
|---|---|---|
| `sprite_pa77_farmer_T1.jpg` | 0, ~35, 90, stray hat at far right | Copied the concept layout; strip the hat |
| `sprite_pa77_farmer_T1b.jpg` | 0, ~40, ~45 | One edit; Flow won't draw 22.5. Use T1b fig 2 as "22.5-45" |
| `sprite_pa77_farmer_T2.jpg` | ~45, 90, 90, ~125 (four figures) | Use fig 4 as 112.5-135 |
| `sprite_pa77_farmer_T3.jpg` | ~135, ~160, 180 | **Figs 1-2 face image-LEFT (mirror when cutting)** |
| `sprite_pa77_farmer_G1.jpg` | walk toward camera, frames 1-3 | Frame 2 drawn crouched and smaller: rescale or drop |
| `sprite_pa77_farmer_W1.jpg` | walk 3/4 front, frames 1-3 | Good |
| `sprite_pa77_farmer_E1.jpg` | walk profile, frames 1-3 | Good; far-limb shading weak |
| `sprite_pa77_farmer_H1.jpg` | walk 3/4 back, frames 1-3 | Frame 2 a deep lunge, lower: check in the tester |
| `sprite_pa77_farmer_F1.jpg` | walk away, frames 1-3 | Good |
| `sprite_pa77_farmer_P1.jpg` | rope pull: 0, 45, 90 | Good; ropes run off the top edge (by design: the 3D rope continues) |
| `sprite_pa77_farmer_P2.jpg` | rope pull: 135, 180, ~22.5 | Good |
| `sprite_pa77_hand_P1.jpg` | rope pull 0 (one hand only), standing ~30 (no rope), rope pull ~45, rope pull 90 (four figures) | Fig 2 = a bonus standing cell |
| `sprite_pa77_hand_P2.jpg` | rope pull ~135, 180, ~60 | **Figs 1-2 drawn about 20% smaller and slimmer: scale up when cutting**; fig 3 not 22.5 |
| `sprite_pa77_elder_P1.jpg` | kneel+lantern: 0, 45, 90 | **Fig 1 is off (kneeling but stretched tall): drop it**; figs 2-3 good |
| `sprite_pa77_driver_T2.jpg` | 0, 45, 90, ~150 (four figures, whip in hand) | Copied the concept layout, but usable as a 4-bearing turnaround |

**Generations used: 27** (5 plates, 4 concepts, 18 sheets incl. one T1 edit).

### Not done (for the next pass)
- farmer: P3 carrying straw (PG_P_carry_a), turn sheet if a shot needs it; a true 22.5 cell.
- hand: T1-T3 (the concept's front/3q/profile/back cells can stand in), walks not needed (he doesn't walk).
- elder: T1-T3 (concept cells stand in), standing lantern-held-low pose at 135/180.
- driver: T1/T3, bridle and jerk-line poses at 45/90/135 (PG_P_wave_a is the nearest guide; or a custom guide).
- Horse team: plan is a **3D low-poly horse** (AL4 for reference), not a card.
- The Flow outputs sit in the project's main grid; I created `EP3 CH12 · 01 Plates / 02 Concepts / 03 Sprites · pa77_farmer`
  but did not move the images into them.
- Check the drawing "Zion's Church (1773)", Roberts 1914 vol. 1 p. 496, before modelling the exterior.

## Notes for other agents

- **ch 10 agent (Balangiga bell lowering):** please mirror the left half in `ch12_SHOTS.md` "Framing contract for the
  crack": portrait half-frame 1056x1080, camera 1.7 m above the belfry floor, 15 degrees down, 35 mm-equivalent, the bell
  in the inner (left) third descending from 55% to 30% of frame height over 4 s, rope up to a block on the headstock beam
  and down/outward to soldiers at frame right, cold daylight from the outer (right) side. Tell me here if that conflicts
  with your plan.
- **ch 8 agent (burned village):** ch 12's S1 reuses your burned dressing on the Ep 2 town kit: post stubs, ash mounds,
  scorched palms (fronds gone), thin smoke threads, one ember glow, a roofless scorched stone wall or church shell, grey
  overcast LOOK, **no figures**. I need a ground-level camera (35 mm, 1.5 m, a 2 m push over 6 s) and a smoke veil that can
  fill the frame at the start (the push through the parchment dissolves into it). Plate `ch12_sm1_samar_burned_town.jpg`
  is a palette reference only; your plates win if they differ.

**Main-session note (Dec 1):** the rope-pull sheets (farmer P1/P2, hand P1/P2) have the rope drawn in. In the cold open, a
drawn rope fighting the 3D rope was the "weird arm" Ellis flagged. When cutting, erase the drawn rope and record the fist
points with `ep3/tools/officer_rope_cells.py` (render repo), so the 3D rope ends in the drawn fists.

## Main-session review of round 3 (Dec 2)
- The door and lowering shots are at the bar. The bell now reads as bronze, and the floor streaks are gone.
- Samar still needs a polish pass:
  - The façade is a checkerboard of flat blocks. It needs courses, mortar, a pediment silhouette, char streaks running
    upward from the openings, and a roofline broken against the sky.
  - The road reads as a plank deck. Make it a dirt and ash track.
  - The fog-to-clear (f024) is still a big grey frame. Start the haze thinner.
  - The smoke is light.
- Round 4 cells are cut and go in the same polish pass:
  - the pay-out cycles, pa77_farmer pb1-4 and pa77_hand pb1-4;
  - the farmer kneeling (pc1-3) and carrying straw (pd1-3);
  - pa77_elder holding the lantern (s030/s090/s150).
  Swap them in as NOTES_ch12.md describes.
