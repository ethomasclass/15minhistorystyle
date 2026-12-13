# Ep 4 SET 2 "Havana, May 20, 1902: the flag change": build spec (scene code `set02`)

Dec 4, 2026, planner (writing only: no Blender, no Flow, no git). Tier B. PLAN row 2 (25 s, 3 shots), script ch 3 "The
Promise, Rewritten". Format: `set11_haiti_BUILDSPEC.md`. Log to write: repo `ep4/blender/NOTES_set02.md`.

**Inputs read:** PLAN, BUILD_PLAN (rope cells: section 3), SCRIPT ch 3, FACTS 2c, plate `flow/in/d_havana_1902.jpg`,
archival `img/archival/ch03_havana_cuban_flag_raised_may20_1902_stereo.jpg` (**the detail reference**), sprites
`flow/in/sprites/ep4_cuban_crowd/` (CR1-CR3), the cut Ep 2 sets `c_us_inf`, `c_us_vol99`, the repo's
`ep2/blender/NOTES_havana_ep2.md` and `ep1/blender/havana.py` (the harbour), `set06_locks_BUILDSPEC.md` (its flag shot
uses the same rope-cell method), FLOW_LOG, NOTES_set11 / set04.

**Conventions:** as SET 11 (24 fps, 36 mm sensor, metres, +x east, +y north, plaza paving z 0, 24-frame handles, cards
on twos, walkers on ones when the camera moves, CLIP alpha, torso anchors, framing targets win).

## 0. Facts that bind the picture (sources in section 13)

- **May 20, 1902, noon:** the U.S. military government ended at the **Palace of the Captains General** (the governor's
  palace) on Havana's **Plaza de Armas**. The U.S. flag was lowered and the Cuban flag raised on the palace; the
  Republic of Cuba began (State Department, FACTS 2c). The image folder's stereo view is captioned as the Cuban flag
  raised that day.
- A flag change at the Morro the same day is **not confirmed** (FACTS 2c): the Morro stays far and its staff is too
  small to read.
- **Flags:** the U.S. flag of 1902 has **45 stars**. Cuba's: three blue and two white stripes, a red triangle at the
  hoist with one white star.
- **The palace** (plate vs the real building): a two-storey block of pale grey-cream coral limestone filling the
  plaza's west side: a **ground-floor arcade (portales) of heavy round arches on thick square piers** running the whole
  front, a tall central doorway with a carved marble surround, upper windows with **iron balconies** and louvred
  shutters, a cornice and a plain parapet, a flat roof, and **the flagstaff on the roof at the centre**. Heavier and
  deeper than the plate's light arcade: follow the stereo view.
- **The plaza:** a square garden with royal palms, low iron railings, paved walks and a statue on a plinth at the
  centre; El Templete (a small Greek-temple front) and the Castillo de la Real Fuerza (a low star fort with a round
  tower and a small bronze weathervane figure) on the harbour side; the harbour channel 150 m to the north-east.
- **The warship:** a U.S. warship lay in the harbour to carry the military governor home that afternoon (**from memory,
  not re-checked: the armoured cruiser *Brooklyn***, three very tall funnels). The script says only "a U.S. warship at
  anchor": build a white-and-buff 1902 cruiser with three tall funnels, **no name**.
- Leonard Wood and Tomás Estrada Palma are real people: **not shown**. The flag parties are generic and small.
- **Rope-cell rules apply** (BUILD_PLAN section 3): the drawn rope is erased above the fists; a 3D halyard ends at the
  recorded fist point.

## 1. Intent

One flag down, one flag up, a square full of joy, and then the camera rises and the warship is still there. The shot
that matters is the last: **the celebration made small under a grey-white hull in the harbour**. Honest joy first (the
crowd's hats), the asterisk second.

## 2. Shots and timing

| Line | Words | s |
|---|---|---|
| L1a "On May 20th, 1902, the American flag came down in Havana," | 11 | 3.4 |
| L1b "and the Cuban flag went up." | 6 | 1.8 |

| Shot | Covers | Body | Frames (+48) |
|---|---|---|---|
| **s02_01** the flag comes down | 1.0 s of drums and silence, L1a, 1.1 s | 5.5 s | 180 |
| **s02_02** the flag goes up, the hats | L1b at the head, then the cheer | 6.5 s | 204 |
| **s02_03** crane up to the harbour | no VO: the cheer thins, a ship's bell | 8.0 s | 240 |

**Total 20.0 s body, 624 frames** (PLAN 25 s).

## 3. Geography

```
   north ^      harbour channel (from ep1/blender/havana.py), the Morro far NE, the warship at anchor 600 m NE of the plaza
         |      Real Fuerza (NE corner)      El Templete (E side)
         |      +---------------- PLAZA DE ARMAS 90 x 90 m ----------------+
         |      |  garden quarters, palms, railings, statue at centre      |
         |  PALACE (west side), facade along x = -45, facing EAST, roof z 15.5, staff base (-52, 0, 15.5), truck z 27
         |      +----------------------------------------------------------+
         |      crowd: fills the walks and the street in front of the palace, x -40..-5
```

- The palace faces east; the crowd looks west and up at the roof. **The camera looks west in s02_01 / 02 and swings
  north-east in s02_03** (over the palace's north shoulder and the Fuerza to the water).
- **Harbour reuse:** exec `ep1/blender/havana.py` up to its finishing pass, as `havana_ep2.py` does, for the channel,
  the Morro, the far shore and the water; place the plaza block on its west shore. Re-aim the sun (havana's own day sun
  is in the north: NOTES_havana_ep2). Replace the Morro's Spanish flag with a bare staff.
- **Wind:** the trade wind from the east-north-east: flags stream toward the west-south-west, i.e. **away from the crowd
  and across the s02_01 / 02 lens** (they must not be edge-on: test first, as Ep 2 did).

## 4. Materials and the texture pass

| Surface | Base | Built-up detail |
|---|---|---|
| Palace walls | pale grey-cream coral stone | Block courses, pitted texture, dark rain streaks under the cornice and each balcony, a grimed plinth, sun-bleached shutters (blue-green and worn), iron balconies with rust blooms, bunting in Cuban colours hung on four balconies, garlands on the piers |
| Arcade | same stone, deep violet-blue shade inside | Worn paving, doorways with heavy studded doors, two lanterns on brackets, people in the shade |
| Roof | flat, lime-washed | Parapet coping stains, the staff's guy wires and cleat, a small platform for the flag party |
| Plaza | pale flagstones, crushed-shell walks | Joints, wheel scuffs, leaf litter and palm-shadow dapple, low iron railings, clipped hedges, flower beds (the plate's pinks and whites), the marble statue plinth (figure generic, weathered) |
| Flags | cloth | Travelling-wave or cloth sim; **translucent with the sun through them** in s02_02; stitched hems |
| Warship | white hull, buff funnels | As SET 6b's texture pass at distance: streaks, boot-topping, boats, awnings spread (in harbour), ensign |

**Life:** palm fronds (`life.py`), pigeons bursting up from the roof when the cheer breaks (Ep 3 `pigeon3d.py`), bunting
and a dozen small paper flags waving in the crowd (3D), a church-bell tower's bell swinging far left, gulls over the
harbour, harbour craft (two lighters under sail, a ferry) and their slow wakes, smoke from the warship's centre funnel.

## 5. Light and colour script (bright noon, committed)

True noon in Havana on May 20 puts the sun almost overhead (about 87 degrees), which is flat. **Cheat it to elevation
62, azimuth 150 (south-south-east)** so the facade is raked, the arcade is a band of deep shade, and flags are lit from
behind and beside; log the cheat.

| Shot | Feel | Light | Grade |
|---|---|---|---|
| s02_01 | Formal, held breath | Key: sun (1.0, 0.95, 0.84) raking the facade from the left; the roof party and the flag against a hard cobalt sky; the crowd in the foreground half in palm shade (dapple), backs dark with a warm rim | Crisp; shadows blue-violet (0.40, 0.42, 0.68); whites held |
| s02_02 | Release | **The Cuban flag backlit and glowing** as it clears the parapet; hats and hands catch the sun above the shaded heads | Saturation up a notch on the flag's red and blue; warmest shot |
| s02_03 | The asterisk | Rising into open light: roofs of terracotta and lime-white, the harbour a pale turquoise band with glitter, **the warship in clean cool light with a soft haze layer in front of the Morro**; one cloud shadow sliding over the plaza behind us | Cooler and calmer as we rise; the ship's white is the brightest thing in frame |

**Sky (designed):** deep cobalt overhead banding to pale turquoise, with tall cream trade-wind cumulus in a row over
the harbour mouth (their bases level), unlike SET 6b's bare winter sky. look_v2 `cardlight levels rim contact grade
key`, mood `day`; `fgdark` on s02_01 / 02. One local volume box over the harbour (0.002) for the haze layers.

## 6. Every shot

### s02_01: the flag comes down (5.5 s, L1a)

- **Camera:** 50 mm, f/4, **1.25 m high inside the crowd** at (-14, -6), looking west and up 17 degrees at the palace's
  centre and the roof staff. **A slow push of 0.5 m and a tilt up of 2 degrees**, eased.
- **Foreground:** backs and hats of the nearest people (CR3 back cells, 60-80 % of frame height at the edges, soft,
  `fgdark`): a head-wrap at left, a straw hat at right, a child's paper flag between them.
- **Subject:** the roof staff; **the 45-star flag descending** from the truck: 2.6 m of travel in the shot, in short
  hauls (three pulls with pauses, not a constant slide), the fly lifting and falling in the wind.
- **Cards:**
  - **The U.S. flag party** on the roof platform, seen waist-up over the parapet, about 5 % of frame height: a soldier
    hauling the halyard hand over hand (Flow F1, U_P1: three cells; the 3D halyard runs from the truck's sheave to his
    recorded fists; 1-frame swaps on the twos, inside the grip window) and a second standing at attention (c_us_inf
    standing cell).
  - **A line of U.S. soldiers** at the arcade (12, c_us_inf / c_us_vol99 standing cells at their true bearings),
    rifles at the present; one officer shape in front, back to the lens.
  - **The crowd:** 70-90 cards between the lens and the palace, mostly backs (CR3) with some three-quarter (CR1 / CR2
    mirrored), **still and watching** in this shot: heads tilted up, a few fans moving, a man lifting a child onto his
    shoulder (a 2-card stack, if it reads; else leave it out).
- **Sound:** a hush over a big crowd, a snare roll, the halyard block squeaking, a bugle's last notes; the narration.

### s02_02: the flag goes up, the hats (6.5 s, L1b)

- **Camera:** 85 mm, f/4, from a first-floor balcony on the plaza's north side at (-8, +38, 6.5), looking south-west:
  **the staff and roofline in the upper left, the packed plaza in the lower right**, the facade raked between them.
  **Starts tilted up on the staff, then tilts down 9 degrees and pulls back 0.8 m** over local 70-150 (eased) to hold
  both the flag and the crowd.
- **Foreground:** the balcony's iron rail and a strip of bunting along the bottom edge, soft; a palm crown at the right
  edge, moving.
- **Subject and timing:**
  - Local 0-70: **the Cuban flag climbs** the last 4 m in four hauls and **breaks out at the truck at local 70** (the
    fly snaps open, sun through the cloth).
  - Local 70 on: **the cheer.** Hats go up across the plaza as a **wave that starts under the flag and spreads outward
    over 30 frames**: card swaps to the hat-waving and cheering cells (CR1 / CR2 and Flow F2), each on its own offset
    (0-24 frames), **plus 14 real 3D straw hats thrown up** on eased ballistic arcs (1.5-3 m, spinning, different
    apexes), parasols bobbing, paper flags shaking, pigeons bursting off the roof (local 76).
- **Cards:** the **Cuban flag party** on the roof (Flow F1, C_P1: a man in a pale suit hauling up; a second standing);
  the U.S. party stepped back, at attention; the crowd 120-150 cards from above (see section 7).
- **Sound:** L1b lands just before the break; then a roar, church bells starting one after another, a danzón band
  striking up somewhere, a ship's whistle.

### s02_03: crane up to the harbour (8.0 s)

- **Camera:** 28 mm, f/5.6. **Starts 3 m above the crowd** at (-2, +10), looking west-north-west past the palace's
  north corner; **cranes up to 34 m while panning right 75 degrees and pushing 12 m north-east**, an eased S-curve, so
  the frame travels: crowd and waving hats -> the palace's parapet and the flag (passing close at left, large, backlit)
  -> rooftops, bell towers and washing -> the Real Fuerza's tower -> **the harbour, and the warship at anchor, settling
  at frame x 0.58, y 0.42**, with the Morro far beyond in haze. The last 48 frames are a slow creep on the ship. Nothing
  passes within 0.6 m of the lens.
- **Foreground, in turn:** raised hats and a parasol (first 30 frames), the flag's fly sweeping through the left third
  (local 60-90), a bell-tower finial (local 120).
- **The ship:** white and buff, three tall funnels, two masts, awnings spread, boats at the boom, a thin smoke from one
  funnel, her ensign lifting; a launch leaving her side with a small wake. She is **still and large against the small
  bright city**: about 16 % of frame width at the end.
- **Keep clear:** the lower-left 30 % x 18 % of the end frame (rooftops in shade) for a caption if the edit wants one.
- **Sound:** the cheer and bells fall away below us as we rise, wind, gulls; then one clear ship's bell from the
  harbour, and the cut to the Puerto Rico map.

## 7. Card staging rules

- **The crowd is never in sync:** every swap offset 0-24 frames; the hat wave is driven by distance from the staff plus
  jitter; a fifth of the crowd doesn't wave (they clap, hold a child, or just look); heights 1.50-1.78 m, with children
  at 1.1-1.3 m (scaled cards read wrong: **don't scale adults down**; use the bare space and paper flags instead if no
  child drawing exists).
- **Who is in the crowd:** follow the redone concept (about half Afro-Cuban and mixed-race, men and women, workers and
  white suits). With only ~9 distinct people across CR1-CR3, **no two neighbours may be the same person**: assign by the
  `assign_men()` method from SET 11, mirror half, tint clothing +-6 % (through the texture, not object colour: NOTES_set11
  says look_v2's cardlight ignores object tint).
- **Bearings:** CR1 / CR2 face nearer the front than 45, CR3 are backs. From s02_01's lens (behind the crowd) use CR3
  only within 12 m; from s02_02's balcony (above and to the side) mix all three by each card's true bearing.
- **Rope cells:** grips recorded per cell in set.json (`hand_l`, `hand_r`); the halyard is one continuous 3D line from
  the sheave through the fists to the cleat; swaps only when the rope's marked point is within 1 cm of both cells'
  grips; print the max offset per shot (4 mm limit). The flag's travel is tied to the hauls (it moves only while the
  hands pull).
- **Soldiers at the present** hold still (breathing only): correct for a ceremony.
- No real person; the flag parties never larger than 6 % of frame height; no faces held.
- No lettering: no banners with words, no shop signs readable.

## 8. Sprite needs against what exists

| Need | Have | Use / gap |
|---|---|---|
| Havana crowd, cheering, front and three-quarter | `ep4_cuban_crowd` CR1, CR2 (three people each, cheering / clapping / waving; they face nearer front than 45), uncut | Cut; head_fix (FLOW_LOG: 6.6 heads with hats, ~7.8 bare: check); anchors; watch the hat-waver's parasol touching his neighbour when cutting |
| Crowd backs | CR3 (three backs watching to the right: hat-waver, head-wrap woman, white-suit man) | The s02_01 foreground and mid crowd. **Only three back drawings for ~70 cards: thin** -> Flow F2 |
| U.S. soldiers, 1902 | `c_us_inf`, `c_us_vol99` (Ep 2, cut: 1898 kit, close enough at this size) | The line at the arcade; the second man of the U.S. flag party |
| Flag haulers (rope fists) | none in period dress. (`c_ep4_sailor1999` P1 and `c_ep4_panama1999` P2 are 1999 costumes) | **Flow F1.** Fallback: the 1999 cells as **pure silhouettes** behind the parapet at under 4 % of frame height (dark material, no sprite node), which hides the costume but loses the read |

## 9. Flow needs

- **F1 (must for the action to read) `ep4_flagparty1902`:** two sheets, EXACTLY THREE figures each, #00FF00, pose guide
  `PG_P_rope_pull_a` (as official1999 P1 / P2), **fists stacked on one vertical line, hands empty and closed round an
  invisible rope**: (a) **U_P1**, a U.S. soldier of 1902 (campaign hat, blue shirt, khaki trousers, leggings) hauling
  **down**, fists high / at the face / at the chest, profile; (b) **C_P1**, a Cuban man in a pale linen suit and straw
  hat hauling **up**, the same three phases. "About 7.5 heads tall, normal adult head".
- **F2 (should) `ep4_cuban_crowd` CR4 + CR5:** three more **back views** with arms up (a hat held high, both arms
  raised, a woman waving a handkerchief) and three more backs standing and watching, different people from CR3, half of
  them Afro-Cuban, one in a mambí veteran's striped drill and straw hat.
- No plate needed (the stereo view carries the palace).

## 10. Render plan

As SET 11 section 10. Stills at 50 % / 32 samples -> `set02_contact_r1.jpg` (against ch 4-5 and SET 11 r3); one detail
round; motion at 50 %, 24 samples (48 on rope-swap frames); mp4s to `C:\15minhistory_renders\ep4\previews\set02\`;
frames in `tests/ep4_preview/set02/`; `set02_animatic.mp4`. 624 frames. First test: the two flags against the lens in
the wind (12 frames each) and the s02_03 path as a clay move (no textures) to check that nothing clips and the ship
lands where specified.

## 11. Acceptance checklist

- [ ] The U.S. flag comes down in hauls and the Cuban flag goes up in hauls; the halyard never leaves the fists (4 mm);
      neither flag is edge-on; 45 stars is not countable but the canton's proportion is right; Cuba's flag is correct.
- [ ] The palace reads as heavy stone with a deep shaded arcade and iron balconies; no flat cream wall.
- [ ] The hats go up as a spreading wave, never on one frame; real hats fly; pigeons burst.
- [ ] No two neighbouring crowd cards are the same person; the crowd is mixed; adults 7-7.5 heads.
- [ ] s02_03 is one continuous eased move that ends on the warship, still creeping; nothing clips.
- [ ] The warship is white and buff with three tall funnels, unnamed, and reads from silhouette.
- [ ] Committed raking sun, violet shade, glowing flag; designed cumulus sky; harbour water distant with glitter.
- [ ] No real person, no lettering.

## 12. Sources

- State Department, Office of the Historian, Cuba country guide: https://history.state.gov/countries/cuba (saved:
  `research/sources/ep4_statedept_country_cuba.txt`): "On May 20, 1902, the United States relinquished its occupation
  authority over Cuba".
- FACTS.md item 2c (the ceremony at the governor's palace; the Morro unresolved).
- Archival: `ch03_havana_cuban_flag_raised_may20_1902_stereo.jpg` (MANIFEST.md has its source and caption).
- **From memory, not re-checked:** noon as the hour; the *Brooklyn* as the ship; the statue in the plaza in 1902; the
  Fuerza's details. None is named on screen.

## 13. Open questions for Ellis

None block the build. Decisions made: the sun is cheated lower than true noon; the warship is unnamed; the flag change
is on the palace roof only (not the Morro).
