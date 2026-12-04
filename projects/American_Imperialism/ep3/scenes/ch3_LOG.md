# CH3 log: Hong Kong 1898, Manila Aug 1898, and the Kawit sprite redo

Dec 1, 2026, CH3 scene agent. Project "EP3 · Cold Open", my tab only. Collections made: `EP3 CH3 · 01 Plates`,
`EP3 CH3 · 02 Concepts` (images were not filed into them; the files on disk are the record). Sessions: one per
character / one for plates.

## Done
- Research: `../research_v2/FACTS_ch3.md` (McCulloch confirmed by USCG/NHHC titles + Wikipedia, May 17 > May 19;
  barkentine rig, composite hull; Praya reclamation under way in 1898; Fort San Antonio Abad; 14 miles of Filipino trenches;
  rayadillo / white cotton + straw hats; c_us_inf, c_spanish, c_seaman fit).
- Shot plan: `ch3_SHOTS.md` (HK1; M1-M5).
- Plates `../flow/in/ch3/` (5).
- Kawit redo concepts `../flow/in/kawit/concept_*v2.jpg` (finals) + takes, and sheets in `../flow/in/sprites/`.
- New hero: `phsol98` (Filipino revolutionary soldier) concept `../flow/in/ch3/concept_phsol98.jpg` + sheets.

## The proportion problem (read this before more Kawit / Flow character work)
Measured with a scratch script (top of figure to the narrowest row 7-22 % down = the neck; total / that). On the cut
cells of the soldier sets this gives **front 6.96-7.07** (`c_us_inf`, `c_us_c9`), 3/4 about 6.2-7.0, profile about 5.8
(the tool reads the profile neck low; compare front views only). Old Kawit concepts: front 6.0-6.2.

1. **Flow copies an attached concept's proportions and layout almost exactly.** "Redo with 7.5 heads" + the old concept
   attached gave 6.1 > 6.5 > 6.9 (bautista take 1/2). A 4-figure concept also makes Flow ignore the pose guide: the
   `bautista98v2_T1/T2` sheets came back as copies of the concept's views (see table). **Don't attach the old concepts.**
2. **What worked:** attach `PG_TURN_a` (the 7.4-head mannequin, 3 slots) + a style/scale reference character, and
   describe the costume in text. Then, if the head is still big, one follow-up edit "keep everything, make every head
   25-30 % smaller on a longer neck" (+0.4). Results, front view: aguinaldo98v2 **6.78**, bautista98v2 **6.84**,
   ph98_manv2 about 6.8 under the hat (5.8 with the hat counted), ph98_womanv2 **6.2** (best of 2 tries), phsol98 6.35 with
   the hat. That is level with the soldier sets (~7.0), not 7.5: Flow's style pulls heads big, women most.
3. **Suggestion for the cutter (not done, render code is off-limits for me):** a per-set `head_scale` (e.g. 0.9) that
   shrinks the region above the neck line would fix the last 0.5 head reliably for every set at once.
4. The 3-slot v2 concepts make the v3 guides work: `aguinaldo98v2_T3`, `bautista98v2_P1`, all walks follow the guide.
5. **Band:** the new band concept (`concept_band98v2.jpg`) measured no better than the old one (instruments and the tall
   cap confuse the measure; by eye both about 6.5 under the cap). Recommendation: keep the old band98 sheets, or apply the
   cutter head scale.

## Sprite sheets made (figures left to right)

| Sheet | Figures | Notes |
|---|---|---|
| `sprite_bautista98v2_T1.jpg` | front 0, 3/4 front R ~35, profile R 90, profile-ish ~80 (4 figures) | OFF-GUIDE: copied the old 4-view concept (made before the 3-slot concept). Usable only as extra stands; old proportions (~6.9 front). Redo T1 from the final concept |
| `sprite_bautista98v2_T2.jpg` | (empty slot), 3/4 front R ~45, profile R 90, back-ish ~150 | OFF-GUIDE, same cause. Redo |
| `sprite_bautista98v2_T1b.jpg` | ~0, ~40, ~55 | Guide `PG_T1`, final concept. Usable T1 (22.5 came out ~40: log real bearings) |
| `sprite_bautista98v2_P2.jpg` | reading the Act: 0, ~45, 90 | Guide `PG_P_read_a`. Good |
| `sprite_bautista98v2_P1b.jpg` | flag overhead: 3/4 back ~150, back 180, near-front ~15 | Guide `PG_P_hold_up_b`. Cloth flag, reverse correctly mirrored from behind. For K4 |
| `sprite_bautista98v2_P1.jpg` | flag held overhead with both hands: front 0, 3/4 front R 45, profile R 90 | On guide (`PG_P_hold_up_a`), final concept. Flag drawn rigid like a board, modern-looking colours; the flag itself is a Blender cloth card anyway (use the arms/pose) |
| `sprite_aguinaldo98v2_T3.jpg` | 3/4 back ~150, 3/4 back ~150, back 180 | Guide `PG_T3`; left two came out alike (both ~150, not 135/157.5). Some stray lines on the back of the head of fig 3 |
| `sprite_aguinaldo98v2_T2.jpg` | ~40, 90, ~120 | Guide `PG_T2` |
| `sprite_ph98_manv2_P1.jpg` | cheering, hat raised in RIGHT hand: 0, ~45, 90 | Guide `PG_P_hat_raised_a`. Moustache dropped (minor off-model) |
| `sprite_ph98_womanv2_P1.jpg` | waving a handkerchief: 0, ~45, 90 | Guide `PG_P_wave_a`. Figs 1-2 wave with the LEFT hand (wrong hand); mirror those cells if handedness matters |
| `sprite_ph98_manv2_E1.jpg` | walk profile R, frames 1-3 (contact, down, passing) | Guide `PG_profile_a`. Far leg only slightly darker |
| `sprite_ph98_manv2_W1.jpg` | walk 3/4 front R, frames 1-3 | Guide `PG_q_front_a`. Far arm drawn as a flat grey sleeve (recolour in the cutter or accept as shadow). Frame 3 reads as a second contact, not passing |
| `sprite_ph98_womanv2_E1.jpg` | walk profile R, frames 1-3 | Good; skirt swings, feet show |
| `sprite_ph98_womanv2_W1.jpg` | walk 3/4 front R, frames 1-2; frame 3 drifted to profile | Fix with one "redraw only figure 3 at three-quarter front" edit |
| `sprite_phsol98_E1.jpg` | walk profile R, frames 1-3, rifle slung on the back | Good |
| `sprite_phsol98_P1b.jpg` | rifle at rest: 3/4 back ~150, back 180, ~20 front | Guide `PG_P_rifle_rest_b`. For M1/M5 trench foreground |
| `sprite_phsol98_H1.jpg` | walk 3/4 back R, frames 1-3, rifle slung | Guide `PG_q_back_a`. Far arm/leg shaded grey-blue (good for leg_swap) |

All sheet figures are the same scale within each sheet (checked by eye); flat #00FF00, no labels.

## Plates (`../flow/in/ch3/`, 1376x768)
| File | Notes |
|---|---|
| `ch3_hk1_harbor_establishing.jpg` | Praya arcades, domed City Hall, clock tower, reclamation wall with cranes, Peak, two junks, grey warship + steamer. Good |
| `ch3_hk2_deck_rail_hero.jpg` | HK1's hero angle: cutter deck, shrouds top-left, covered gun, rope coil, dark-suited figure at the rail from behind. Good |
| `ch3_mn1_manila_from_trench.jpg` | M1: trench parapet + baskets + two rifles foreground, paddies, Pasig, Intramuros with dome, towers, Spanish flag, warships on the bay |
| `ch3_mn3_fort_san_antonio.jpg` | M3: low mossy fort, turret, Spanish flag, three ships with neat smoke puffs, puddled beach, palms right |
| `ch3_detail_sheet.jpg` | Cream modelling sheet: cutter profile (drawn with 2 masts, the real one had 3; has a tiny US flag), junk, wall bastion + moat, trench section, nipa hut, fort |

Not made (budget): a separate wall/bastion plate for M2/M4 (use mn1 + detail sheet).

## Generations used: 35 of ~45
Concepts 13 (12 Kawit incl. retakes + phsol98), Kawit sheets 14, plates 5, phsol98 sheets 3. Stopped to leave slack.

## Left to do
- **Kawit:** bautista98v2 T2, T3; aguinaldo98v2 T1 + poses (hands on sill, applauding); ph98_manv2 T1-T3, F1/G1/H1 walks,
  applaud, look_up; ph98_womanv2 T1-T3, F1/G1/H1, applaud/hand_heart; fix woman W1 fig 3 and the wave hand. Band: keep old
  sheets (no gain from the redo concept; see above), or cutter head scale.
- **phsol98:** T1-T3, W1, G1, F1, rifle_rest_a (0/45/90), rifle_shoulder.
- **Reused sets** (top-ups, none made): `c_us_inf` (W1, H1, T1-T3, rifle_shoulder for M5's column), `c_spanish` (T1-T3,
  look-out pose 135/180 for M2), `c_seaman` (T1-T3 unarmed, coiling a line; distant only, low priority). Concepts for these:
  `ep2/flow/in/concept_us_inf.png`, `concept_spanish.png`, `c_seaman/src/concept.jpg`. Note: these are on cream and
  4-5-view layouts; give Flow the coordinator's "do NOT copy the concept's layout" line.
- **Prompt rule learned (also from the coordinator):** every sheet prompt says "Do NOT copy the concept sheet's layout or
  views: the directions come ONLY from the attached guide" + a word description of each figure's turn. Flow rarely draws
  22.5; log the drawn bearings (done in the table above).
- Agent-side: Flow's side-panel session list is shared between agents; after a page reload the panel opened another
  agent's session. Always "Create new session" after a reload.

## For the next pass: single-figure references (coordinator tip, after hand-back)
Flow copies a multi-view concept's layout instead of following the guide. Agents on ch 8 and ch 9 stopped this by
uploading a **single-figure crop** (front view only) as the character reference. I cut the crops (no generations used):
`../flow/in/kawit/ref_bautista98v2_front.png`, `ref_aguinaldo98v2_front.png`, `ref_ph98_manv2_front.png`,
`ref_ph98_womanv2_front.png`, `../flow/in/ch3/ref_phsol98_front.png`. They are not uploaded to Flow yet. For every
remaining sheet, attach the crop + one guide (not `concept_*`), and still say "Do NOT copy the concept sheet's layout".

## Main-session review of build round 1 (Dec 1), the polish punch list
HK1 reads well. The Manila shots are thin next to the cold open and Kawit:
- **M1:** the walls are a grey band on the horizon. Lift the camera or come in closer so the walls, church domes and bastions
  read as a city (plate `ch3/` Manila-from-trench is the target).
- **M2:** an empty field of roofs, then a flat flag pan. Add life (Filipino trench line with smoke and figures, the city
  skyline) and the ships at a readable size.
- **M3/M4:** big flat stone blocks fill the frame. Add the plate's detail: stone courses, embrasures, weathering, sentries
  on the walls, the Spanish flag at a readable size; the white flag must be readable in M4.
- **M5:** good concept (the Filipino soldier watching the US column walk in); the causeway reads green-grey; add the crowd
  of Filipino soldiers held back.
- Every shot: more depth layers, haze, and a soft foreground.

## Main-session review of round 2 (Dec 2)
A big step up: there's now a city with domes, paddies, the Filipino line with flags, coursed walls with moss, and look v2.
Fix list for round 3:
1. M2 end: the Spanish flag fills a third of the frame and is cropped at the top. Pull back, so the flag is about a fifth
   of the frame and fully inside it.
2. M2 mid-pan: mostly empty sea. Add the US squadron's smoke on the horizon and a banca or two near the shore.
3. M3: the firing ships are tiny. Bring them closer or use a longer lens; make the flashes and smoke bigger.
4. M4: the foreground Filipino flag competes with the white flag. Shrink it, put it out of focus, or move it to the
   frame edge.
5. M5: the gabions read as wooden crates. Make them woven wicker cylinders filled with earth. Check foot slide on the
   marching column.
6. M1 first frames: the soft tan crest is too big. Lower it, or give it grass and stones.
