# Ep 4 SET 3 "Colón, the night of Nov 3, 1903": build spec (scene code `set03`)

Dec 4, 2026, planner (writing only: no Blender, no Flow, no git). Tier B. PLAN row 3 (25 s, 3 shots), script ch 4 "Big
Stick". Format: `set11_haiti_BUILDSPEC.md`. Log to write: repo `ep4/blender/NOTES_set03.md`.

**Inputs read:** PLAN, BUILD_PLAN, SCRIPT ch 4, FACTS 7, plate `flow/in/d_colon_night_1903.jpg`, archival
`img/archival/ch04_uss_nashville_gunboat_1898book.jpg` (**the gunboat's geometry: the plate's reads as a trawler**),
sprites `flow/in/sprites/ep4_colombian_soldier/` and `flow/in/concepts/concept_ep4_colombian_soldier.jpg`, the cut
`c_ep4_goldroll_k`, SET 4's locomotive in `ep4/blender/set04_culebra.py`, FLOW_LOG, NOTES_set11 / set04.

**Conventions:** as SET 11 (24 fps, 36 mm sensor, metres, +x east, +y north, street z 0, 24-frame handles, cards on
twos, CLIP alpha, torso anchors, framing targets win).

## 0. Facts that bind the picture (sources in section 12)

- The gunboat **USS *Nashville*** (Cmdr. John Hubbard) reached Colón on **Nov 2, 1903**. In the small hours of **Nov 3**
  the Colombian steamer *Cartagena* landed about **400-500 men of the Tiradores battalion** at Colón. Their generals
  went ahead to Panama City by train and were arrested there that evening when Panama declared independence; **the
  troops stayed in Colón** because **the American-owned Panama Railroad would not carry them**.
- The Navy Department's cable to the *Nashville*: "make every effort to prevent Government troops at Colon from
  proceeding to Panama" (FRUS 1903, d284). Hubbard on Nov 4: "I am protecting water front with ship" and "Have prohibited
  transportation of troops either direction"; he landed about 50 men that day. The Colombians sailed away on Nov 5.
- **The searchlight is staging.** No source read says the *Nashville* played a light on the troops that night. It is a
  fair picture of "protecting water front with ship" and it is the PLAN's lighting idea; nothing in the narration
  claims it.
- **The soldiers:** hastily raised conscripts, mostly mestizo and Afro-Colombian, in light white and pale khaki drill,
  kepis or straw hats, many barefoot or in rope sandals, old rifles (the redone sprite set). Some had their wives and
  children with them (reported in the standard accounts; from memory: keep any women as two far silhouettes or leave
  them out).
- **The *Nashville*** (Gunboat No. 7, 1897): about 71 m long, **two very tall thin funnels set far apart** (her
  signature), two pole masts, a low hull with a ram bow, 4-inch guns behind shields on the upper deck. **White hull and
  buff upperworks in 1903.** At night she is a pale shape with a few yellow lights and one hard blue-white eye.
- **Colón:** a low, wet town on Manzanillo Island. **Front Street** faces the railroad tracks and Limon Bay: two-storey
  wooden buildings with deep verandahs and tin roofs, the railroad's stone-and-wood freight house and station, wharves on
  piles. November is the wettest month: **the street is wet and the air is thick.**
- **The railroad:** the Panama Railroad, 5 ft gauge, American 4-4-0 locomotives, wooden coaches. "Its engine cold": no
  fire glow, no steam, no lamp.
- Hubbard, the Colombian officers and the railroad's superintendent are real people: **not shown**.

## 1. Intent

Five hundred armed men, a train that won't move, and one eye of light out on the water that keeps looking at them.
**Power as a beam:** nobody fires, nobody shouts; the light passes over the soldiers and they shield their eyes. The
soldiers are the human centre: tired, wet, far from home, used by both sides. No villains on the wharf.

## 2. Shots and timing

| Line | Words | s |
|---|---|---|
| L1 "Colombian soldiers landed to stop the revolt." | 7 | 2.1 |
| L2 "But the American-owned railroad wouldn't carry them across Panama," | 9 | 2.8 |
| L3 "and the U.S. Navy was ordered to keep them from reaching Panama City." | 13 | 4.0 |

| Shot | Covers | Body | Frames (+48) |
|---|---|---|---|
| **s03_01** the wharf, the first sweep | 1.4 s of night sound, L1, L2, 1.2 s | 7.5 s | 228 |
| **s03_02** the cold engine | L3 + 1.5 s | 5.5 s | 180 |
| **s03_03** the eye | no VO: the beam turns onto the lens | 6.0 s | 192 |

**Total 19.0 s body, 600 frames** (PLAN 25 s).

## 3. Geography

```
   north ^        Limon Bay (west of the street)                          NASHVILLE at anchor (-420, +60), bow north, 420 m off
         |        ~~~~~~ wharf on piles, x -38..-12, y -10..+45, a freight shed on it ~~~~~~
         |        seawall and mud at x -12
         |        TRACK 1 (x -8) and TRACK 2 (x -3): the idle train on track 2: engine at y +18 facing SOUTH, tender, 3 coaches north of it
         |        FRONT STREET (x 0..+14): wet packed earth and planks, puddles
         |        buildings on the EAST side (x +14..+26): verandah houses, a cantina, the railroad office (lit), palms behind
```

- The soldiers are spread along the street and the track for 80 m: groups round stacked rifles, men sitting on the
  rails and the seawall, a few asleep against the freight shed.
- **The beam** comes from the *Nashville*'s bridge (12 m above the water), a 60 cm searchlight: a tight cone (3
  degrees) that reads as a **blade of light across the bay**, a hot oval where it lands, and scattered glow around it.
- The sea beyond is calm and dark: distant, with a slow swell and the beam's reflection as a broken line. No surf.

## 4. Materials, texture pass, dressing

| Surface | Base | Built-up detail |
|---|---|---|
| Street | dark wet earth | Puddles as real mirror patches (they catch the beam and the windows), wheel ruts, plank walks, horse dung, banana skins, a crushed crate |
| Verandah houses | weathered boards, blue-grey at night | Board joints, peeling paint, tin roofs with rust and a wet sheen, turned verandah posts, shutters, hanging laundry, **warm lamp light in 7 windows and 2 doorways** (practicals), signs as blank boards |
| Railroad office | stone base, wood above | The one fully lit window, a clerk's shape inside, a telegraph pole and wires, a blank notice board |
| Locomotive | black iron, cold | Rivets, boiler bands, a diamond or straight stack with no smoke, a big oil headlamp **unlit** (its glass catches the beam), brass bell, rain beading, rust at the cylinders, a dead firebox (no glow in the cab) |
| Coaches | wooden, dull yellow-ochre gone grey in the dark | Board seams, shuttered windows, link couplers, mud on the trucks, doors closed |
| Wharf | grey timber | Pile caps, bollards, coiled hawsers, cargo (sacks, barrels, banana stems), a hand cart, a lantern on a post (lit, dim) |
| The gunboat | white and buff | At 420 m: hull, two tall funnels, masts, boats, four yellow port and deck lights, the searchlight's lens (bloom) |

**Life:** drizzle visible **only inside the beam** (streak particles gated by the beam volume), moths round the wharf
lantern, palm fronds stirring, a dog trotting across the far end of the street, laundry lifting, the *Nashville*'s
riding lights reflecting, a glow of cigarettes among the seated men (two tiny orange points that brighten and dim),
heat-lightning once on the far horizon (s03_01, silent).

## 5. Light and colour script (night, one moving searchlight)

- **Base:** an overcast tropical night. World very dark blue-violet (0.05, 0.06, 0.12), a faint moon glow behind cloud
  at the upper left giving the bay a dull pewter band. **Never muddy:** the three values are (1) warm windows, (2)
  blue-black night, (3) the white beam.
- **Practicals (real lights):** windows and doorways 2000-2400 K, the wharf lantern, the office window; each throws a
  short warm pool on the wet street.
- **The searchlight (the key):** a spot light, colour (0.80, 0.90, 1.0), on an animated aim empty, inside a **local
  volume box** covering the bay and the waterfront (x -440..+30, y -60..+120, z 0..25; density 0.006, anisotropy 0.7) so
  the cone is visible; `NOVOL=1` skips it. The sweep is slow and deliberate (about 6 degrees a second), pausing on the
  train.
- **When the beam is on the men:** cardlight takes them to a cold white with long hard shadows thrown east across the
  street and up the house fronts; when it passes, they fall back to blue silhouettes rimmed by window light. **That
  alternation is the scene.**
- **Sky (designed):** layered night cloud in indigo and violet with one paler rift over the bay; no stars except in the
  rift.
- look_v2 `cardlight levels rim contact grade key`, mood `night` (set by hand); `fgdark` on s03_01 and s03_03; bloom on
  for the lens of the searchlight and the windows (ch 4-5 values).

| Shot | Beam choreography |
|---|---|
| s03_01 | Local 0-60: the beam lies across the bay off to the right, out of frame except its glow. 60-150: it **swings in along the wharf from right to left**, crosses the seawall, **rakes over the nearest group (local 96-120)**, slides on down the street. 150-228: gone left; the men lower their arms |
| s03_02 | The beam comes back from the left and **stops on the locomotive** (local 50-130): the dead headlamp flares, the men on the pilot beam are cut out in white, and **their shadows stand huge on the coach sides** |
| s03_03 | From behind three soldiers looking out: the beam leaves the train and **turns until it points straight down the lens** (local 110): flare, bloom, the frame whites out at the cut |

## 6. Every shot

### s03_01: the wharf, the first sweep (7.5 s; L1, L2)

- **Camera:** 28 mm, f/2.8, **0.7 m above the wet street** at (+9, -14), looking north-north-west up Front Street: the
  house fronts receding on the right, the track and the black bulk of the train centre-left, the wharf, bay and gunboat
  beyond at the left. **A slow dolly forward of 1.2 m and a rise of 0.3 m**, eased.
- **Foreground:** a tripod of three stacked rifles and a blanket roll, lower right, soft (`fgdark`); a puddle across the
  bottom reflecting the windows.
- **Cards (about 34 soldiers, staged in groups so they aren't a row):**
  - Near group (5 m): two standing (T1 / T2), one **seated on the rail** with his rifle across his knees (Flow F1; or
    a standing man), one squatting (if drawn).
  - Along the track and seawall: clusters of 3-5, standing at ease, mirrored and tinted (white drill / pale khaki / a
    straw hat for every third man).
  - **Two sentries pacing** along the track in profile (E1 march, slowed to a tired 0.9 m/s), in opposite directions,
    paths straight across the frame.
  - At the office door: a **railroad man** (`c_ep4_goldroll_k`, boater and vest) standing with his arms as drawn,
    watching, in the door's light. He does nothing: that is his action.
- **Action that reads:** the beam arrives. As it hits each group, **men raise a forearm to shield their eyes and turn
  their heads away** (Flow F2 cells; fallback: a 2-frame facing swap toward T3 / away, plus a 6-degree backward tilt
  about the feet), each 2-6 frames after the light reaches him, never together. When it passes, they lower their arms
  one by one.
- **Sound:** tree frogs and drizzle on tin, low Spanish murmur, a cough, a harmonica somewhere that stops when the light
  comes; from the bay, the faint hum of a dynamo. Then the narration.

### s03_02: the cold engine (5.5 s; L3)

- **Camera:** 65 mm, f/2.8, 1.3 m high at (-10.5, +9), on the bay side of the track looking north-east at the front of
  the locomotive: the unlit headlamp upper centre, the pilot (cowcatcher) and buffer beam below, the coaches stretching
  away to the left, house lights beyond. **A slow arc right of 0.5 m and a 0.2 m push**, eased.
- **Foreground:** a switch-stand lever and its target disc at the left edge, soft and wet.
- **Cards:** three soldiers on and beside the pilot beam: one sitting on it (F1), one leaning on the smokebox (a
  standing cell tilted 5 degrees about the feet), one standing with his rifle grounded (T1). Two more by the first coach
  steps. A padlocked chain on the coach door (3D) glints.
- **Action:** the beam slides in from frame left along the coaches, **stops on the engine**: the headlamp glass flares,
  rain streaks light up in the cone, the three men freeze in white and their **shadows jump up the coach sides and the
  shed wall**, four times life size. One man slowly stands (seated cell -> T1, a 3-frame swap) and stares back at the
  light. The beam holds.
- **Sound:** a hard electric hum that isn't really audible at that distance (sound design: a thin tone that rises as
  the beam lands), drizzle ticking on cold iron, the chain creaking.

### s03_03: the eye (6.0 s; no narration)

- **Camera:** 85 mm, f/2.8, 1.5 m high on the street at (+5, +2), **behind three soldiers** standing at the seawall,
  looking west-north-west between their shoulders across the wharf end to the bay and the *Nashville*. **A slow push of
  0.4 m**, eased.
- **Foreground:** the three backs (T3 at 157.5 / 180 / mirrored 157.5), kepis and a straw hat, rifle muzzles, from
  shoulders up at the frame's lower third, soft-edged, rim-lit.
- **Subject:** the gunboat: **two tall funnels and two masts cut out against the pewter band of the bay**, yellow
  lights, the white-blue eye on her bridge with its cone standing off to the right, landing on the train out of frame.
- **Action:** the cone **swings left, shortens, and closes into the lens** (local 70-110): the volume brightens round
  the eye, the soldiers' heads become hard black shapes with white rims, the middle man raises his hand (F2 from
  behind; fallback: no gesture), the puddles and wet planks light up, and the frame **blooms to white** over the last 10
  body frames. The edit cuts on white to the EXPL (Panama turns coral).
- **Sound:** the thin tone rises; a ship's bell; on the white, silence for 6 frames, then the EXPL's sound.

## 7. Card staging rules

- **Paths:** only the two sentries walk; straight lanes across the frame; E1 on its cycle slowed (the root speed solved
  from the cycle so bare feet don't slide; log it).
- **The reaction is the action:** it must run on distance from the beam's landing oval (computed per frame from the aim
  empty) with per-man delay and hold; no two men swap on the same frame; a quarter don't react at all (asleep, or
  looking down).
- **Variety:** the set has one man's turnarounds plus the concept's mix. Recolour variants as `worker_variants.py` did
  (white drill, pale khaki, grey-blue trousers; kepi / straw hat by head swap only if clean), mirror half, vary height
  1.60-1.74 m. No two neighbours alike.
- **Bearings** as filed: T1 0 / 22.5 / ~40; T2 ~50 / 90 / ~135; T3 135 / 157.5 / 180. Pick by each card's true angle
  to the lens; avoid 67.5 and 112.5 (not drawn).
- **Feet** bare on wet ground: contact shadows on; in the beam the hard cast shadow must start at the feet (check the
  card's shadow plane isn't offset).
- **Heads:** FLOW_LOG: 6.9 to the kepi top, ~7.5-8 bare: fine; measure after cutting.
- Rifles at rest are drawn; the stacked tripods are 3D.
- No real person. No lettering (signs are blank boards).

## 8. Sprite needs against what exists

| Need | Have | Use / gap |
|---|---|---|
| Soldier standing, all round | `ep4_colombian_soldier` T1, T2, T3 (uncut) | Everywhere. Cut, anchors, variants |
| Profile march | E1 (3 cells, rifle on the shoulder, barefoot) | The two sentries; leg_guide for cells 4-6 |
| Seated, rifle across the knees | only on the concept sheet (overlaps a standing man's feet) | **Flow F1** (should). Fallback: everyone stands or leans |
| Shielding the eyes from a light | none | **Flow F2** (should: it is the action). Fallback: turn-away swaps and tilts |
| Railroad man | `c_ep4_goldroll_k` T1-T3 (cut) | The office door |
| U.S. sailors | not needed: none ashore on the night of Nov 3 | - |

## 9. Flow needs

- **F1 (should) `ep4_colombian_soldier` P1:** three figures on #00FF00: the conscript **seated** on a low rail (seat not
  drawn), rifle across the knees, forearms resting on it, at 45 / 90 / 135; barefoot, pale drill, kepi.
- **F2 (should) `ep4_colombian_soldier` P2:** standing, **right forearm raised across the brow shielding the eyes, head
  turned slightly away**, rifle grounded in the left hand, at 0 / 45 / 157.5 (the last from behind, hand raised).
- No plate needed: the archival *Nashville* picture gives her shape; `d_colon_night_1903` gives the palette.

## 10. Render plan

As SET 11 section 10. Stills at 50 % / 32 samples, **two per shot: beam off the subject and beam on it** ->
`set03_contact_r1.jpg`; one detail round; motion at 50 %, 24 samples (48 on swap frames); volumes tile 4, 48 samples
(expect density x2 in EEVEE; legacy EEVEE: glow panels and window glass need `shadow_method = 'NONE'`, NOTES_set11);
mp4s to `C:\15minhistory_renders\ep4\previews\set03\`; frames in `tests/ep4_preview/set03/`; `set03_animatic.mp4`.
600 frames. First test: a 60-frame beam sweep over a grey-box street to prove the cone, the landing oval and the
cardlight response.

## 11. Acceptance checklist

- [ ] Three clean values: warm windows, blue-black night, white beam. Nothing muddy; the men read as silhouettes when
      the beam is off them and as lit figures when it is on.
- [ ] The cone is visible in air (local volume only), with drizzle inside it; it moves slowly and stops on the train.
- [ ] The *Nashville* reads from silhouette: two tall, widely spaced funnels, two masts; white and buff under her lights.
- [ ] The locomotive is cold: no smoke, no fire, no lamp; its headlamp glass flares only in the beam.
- [ ] Men shield their eyes at different moments; shadows fall away from the beam and jump up the coaches in s03_02.
- [ ] Soldiers are pale-drill conscripts, varied, never identical neighbours, 7-7.5 heads, bare feet planted.
- [ ] Wet street with real reflections; verandahs, tin roofs, laundry; life (frogs are sound; moths, dog, palms, cigarettes).
- [ ] s03_03 ends on a full white-out for the cut.
- [ ] Every shot moves; three depth layers. No real person, no lettering.

## 12. Sources

- FRUS 1903, document 284 (the Navy Department's order): https://history.state.gov/historicaldocuments/frus1903/d284
  (saved: `research/sources/ep4_frus1903_nashville_order_d284.txt`).
- FRUS 1903, documents 291-295 and 302 (Hubbard's and the consul's cables: the *Cartagena*'s troops ashore on Nov 3;
  "I am protecting water front with ship"; "Have prohibited transportation of troops either direction"; "Nashville
  landed 50 men"): https://history.state.gov/historicaldocuments/frus1903/d291 ;
  https://history.state.gov/historicaldocuments/frus1903/d293 ; https://history.state.gov/historicaldocuments/frus1903/d295
- State Department, Panama recognition guide: https://history.state.gov/countries/panama (saved:
  `ep4_statedept_panama_recognition.txt`).
- Wikipedia, "Separation of Panama from Colombia" (the Tiradores battalion, Generals Tovar and Amaya, the railway's
  delay): https://en.wikipedia.org/wiki/Separation_of_Panama_from_Colombia ; "USS Nashville (PG-7)":
  https://en.wikipedia.org/wiki/USS_Nashville_(PG-7)
- **From memory, not re-checked:** the *Nashville*'s length and 1903 paint; Front Street's layout; the soldiers'
  families; the railroad's gauge. **Staging, not record:** the searchlight.

## 13. Open questions for Ellis

1. **Q1 The searchlight** is a dramatization (no source says she used it on the troops that night). Fine to keep, as the
   PLAN has it? The spec assumes yes. If not, the fallback is the gunboat's lights and a signal lamp blinking, with the
   beam only lying across the water.
