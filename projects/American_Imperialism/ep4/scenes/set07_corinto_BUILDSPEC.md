# Ep 4 SET 7 "Corinto, Nicaragua, August 1912": build spec (scene code `set07`)

Dec 4, 2026, planner (writing only: no Blender, no Flow, no git). Tier B. PLAN row 7 (20 s, 3 shots), script ch 7
"Dollars". Format: `set11_haiti_BUILDSPEC.md`. Log to write: repo `ep4/blender/NOTES_set07.md`.

**Inputs read:** PLAN, BUILD_PLAN, SCRIPT ch 7, FACTS 16, plate `flow/in/d_corinto_1912.jpg`, archival
`img/archival/ch06_leahy_and_lee_at_corinto_nicaragua_sep1912.jpg`, sprites `flow/in/sprites/ep4_marine1912/` and
`flow/in/concepts/concept_ep4_marine1912.jpg` (the four sailors are only there), the cut Ep 2 `c_marine`, SET 4's
locomotive and cars (`ep4/blender/set04_culebra.py`), FLOW_LOG, NOTES_set11 / set04.

**Conventions:** as SET 11 (24 fps, 36 mm sensor, metres, +x east, +y north, pier deck z 3.2, sea z 0, 24-frame handles,
cards on twos, **walkers on ones when the camera moves**, CLIP alpha, torso anchors, framing targets win).

## 0. Facts that bind the picture (sources in section 12)

- **Corinto** is Nicaragua's Pacific port and the seaward end of the **Pacific Railroad** to León, Managua and Granada.
  Holding that railway was the point of the landing.
- **August 1912:** about 100 bluejackets from the gunboat **USS *Annapolis*** landed at Corinto and went up to Managua
  on Aug 4. **Major Smedley Butler's battalion (about 350 Marines) came from Panama on the collier *Justin*, reached
  Corinto on Aug 14 and Managua on Aug 15, by train** (FACTS 16). The cruiser *Denver* arrived Aug 27 with another 350
  bluejackets and Marines; more followed. Taft's message: "over 2,000 marines and bluejackets".
- **This set shows Butler's battalion coming ashore on Aug 14** and boarding the train. Butler is a real person: **not
  shown** (no officer is singled out; any officer shape is a back).
- **Uniforms:** Marines in khaki, campaign hats with the Montana peak, canvas leggings, a blanket roll over the
  shoulder, Springfield rifles (the sprite set). Bluejackets ashore in whites with leggings and rifles.
- **The place:** a long timber pier on piles with a railway track on it, a customs house, a low town of wood and
  tin roofs among coconut palms, mangrove shores, and to the north-east the cone of **San Cristóbal volcano** (the
  highest in Nicaragua, about 35-40 km off) with the Maribios chain beside it. August is the wet season: heavy green,
  towering clouds, haze.
- **The train:** a narrow-gauge (3 ft 6 in) wood-burning Baldwin with a wide spark-arrester stack, a few boxcars and
  flat cars, an open-sided coach.
- **The ships:** the *Justin*, a Navy collier (a long low hull, one thin funnel aft of midships, tall kingpost masts
  with coaling booms), and the *Annapolis*, a small gunboat (one funnel, three masts). Both grey in 1912 (the Navy went
  to grey in 1909). **The plate's three-funnel cruiser is not the Aug 14 ship**: leave it out, or keep one two-funnel
  cruiser as a far shape for the later arrivals (the *Denver*).

## 1. Intent

Dollar Diplomacy's fine print arriving by boat. **Routine is the tone:** no fight, no drama, just a battalion stepping
onto a pier and climbing onto a train as if it were a commute, under a volcano that doesn't care. The set is short;
its job is three clean actions: step ashore, march the pier, board the train.

## 2. Shots and timing

| Line | Words | s |
|---|---|---|
| L1 "In 1912, a revolt broke out against the government the bankers had lent to, and Taft sent in the Marines." | 21 | 6.4 |
| L2 "More than two thousand Marines and sailors landed." | 8 | 2.5 |
| CUT: lower third (2D), hold 1.5 s | - | 1.5 |

| Shot | Covers | Body | Frames (+48) |
|---|---|---|---|
| **s07_01** stepping ashore | L1 + 0.6 | 7.0 s | 216 |
| **s07_02** the pier, down the lens | L2 + 2.0 | 4.5 s | 156 |
| **s07_03** boarding the train | no VO: whistle, then the lower-third hold | 6.5 s | 204 |

**Total 18.0 s body, 576 frames** (PLAN 20 s).

## 3. Geography

```
   north ^       volcano San Cristobal far NE (hand-sculpted cone + the Maribios chain, in three haze layers)
         |       town: customs house (two storeys, verandah, tin roof) at the pier's root, sheds, palms, a water tank
         |       shore line y 0 ------------------------------------------------------------
         |       THE PIER runs SOUTH from the shore: x -4..+4, y 0..-180, deck z 3.2; one track down its centre line
         |         landing stage: a floating pontoon + stairs on the WEST side at y -150
         |         the train stands on the pier track, engine at y -20 facing north (shoreward), 2 boxcars, 1 flat, 1 open coach south of it
         |       anchorage: JUSTIN at (-380, -520), ANNAPOLIS at (+260, -640); a far cruiser shape at (-900, -1400)
```

- **Sun:** mid-morning, azimuth 80 (east), elevation 40, **through haze**: a soft-edged but directional key. Looking
  north up the pier (s07_02) the light comes from the right.
- **Water:** a sheltered tropical harbour: flat, milky green, slow glassy swell lifting the pontoon 0.15 m, mangrove
  reflections; seen at a distance in every shot but s07_01, where the lens is 2 m above it and 8 m from the pontoon
  (calm water, no splash; the launch's wash is a soft foam line).

## 4. Materials, texture pass, dressing

| Surface | Base | Built-up detail |
|---|---|---|
| Pier | sun-greyed heavy timber | Plank joints and nail heads, tar stains, the rails' worn bright tops and rusty sides, tie ends, weed and barnacle bands on the piles at the tide line, cross-bracing, a hand crane, bollards, coffee sacks and hardwood logs stacked for export (Nicaragua's trade), a hand car |
| Landing stage | wet dark planks | Rope fenders, a handrail, green slime at the waterline |
| Launch and boats | grey steam launch (brass funnel, canopy), two white pulling whaleboats in tow | Oars shipped, rifle butts above the gunwales, a boat flag (plain stripes at this size) |
| Locomotive | black, dusty | A wide diamond stack with wood smoke (blue-white, soft volume), a wood-stacked tender, brass bell, oil headlamp, cow-catcher, link-and-pin couplers |
| Cars | red-brown boxcars, a grey flat, an open coach with a roof and benches | Board seams, door runners, grab irons and a stirrup step (the climb), faded blank letterboards |
| Town | wood and tin | Verandah posts, shutters, rust streaks, a flagstaff at the customs house with **Nicaragua's blue-white-blue** flag (plain bands, the arms a pale dot), palms, washing |
| Ships | navy grey | Kingposts and booms on the collier, awnings, boats, thin smoke |

**Life:** pelicans gliding low and one diving far off, frigate birds high, palm fronds (`life.py`), the flag, wood smoke
from the engine and two cook fires in town, **townspeople watching from the customs-house verandah and the shore**
(dock workers and women as small still figures: `c_ep4_canal_worker_v1..v7` as dock labourers), a dog asleep on the
pier, heat haze off the tin roofs (compositor, light), a cloud shadow moving across the far hills.

## 5. Light and colour script (humid, volcano haze)

- **Key:** the hazy morning sun, colour (1.0, 0.93, 0.80), soft-edged; **shadows green-blue** (0.36, 0.48, 0.52), not
  the violet of the dry sets: this is the set's signature.
- **Haze:** three layers by distance (pier end, town, volcano), each a local volume slab or a haze ramp in the far
  materials; the volcano is a **pale blue-grey silhouette with a thin plume**, darker at its base where the forest is.
- **Rim:** look_v2 rim on the Marines so khaki figures separate from the pale water and sky (in s07_02 they are
  back-rim-lit down the lens).
- **Sky (designed):** milky turquoise, with **a wall of cream and grey wet-season cumulus building over the cordillera**
  behind the volcano and a clear zenith; different from Havana's trade-wind row.
- look_v2 `cardlight levels rim contact grade key`, mood `day`; `fgdark` on s07_01 and s07_03. One volume box over the
  harbour (0.003) and a small one for the engine's smoke and steam; `NOVOL=1` for tests.

## 6. Every shot

### s07_01: stepping ashore (7.0 s; L1)

- **Camera:** 35 mm, f/4, **2.0 m above the water** on a boat off the pier's west side at (-14, -146), looking
  north-east: the landing stage and stairs in the centre, the pier's piles and cross-bracing rising behind, the pier deck
  along the top third with the train's cars on it, the volcano's pale cone beyond the pier's root at frame x 0.72.
  **A slow drift left of 1.0 m and a tilt up of 4 degrees** following the men up the stairs, eased; the frame breathes
  with our boat (0.1 m, slow).
- **Foreground:** our boat's gunwale and an oar blade, lower left, soft (`fgdark`); a mooring line dipping.
- **Subject:** a whaleboat alongside the stage, a bowman holding on with a boat hook (a standing sailor, back view);
  **Marines step from the gunwale onto the stage one by one** (P1: raised start, step, bent-knee landing; the boat
  dips 6 cm and rocks as each leaves), turn, and **climb the stairs** to the deck (W1 / E1 on the stair's slope, feet
  on the treads), where a sergeant shape waves them on (a 2-cell arm swap if a pointing cell exists; else he stands).
- **Count:** 5 men leave the boat in the shot (staggered 1.1-1.5 s, never a metronome), 4 are already on the stairs
  and deck at the start, 8 sit waiting in the boat (standing cells sunk behind the gunwale so heads, hats and rifles
  show; or Flow F1's seated cells), a second boat waits 12 m off.
- **Background life:** the steam launch backing away with a soft wash, pelicans, townspeople on the shore.
- **Sound:** water slapping piles, boots on wet planks then on timber stairs, an NCO's bark (wordless), the launch's
  engine, far off a locomotive bell.

### s07_02: the pier, down the lens (4.5 s; L2)

- **Camera:** 40 mm, f/4, **0.9 m above the deck** on the pier's centre line at y -120, looking north along the track
  to the train, the town and the volcano. **Tracks north at 0.5 m/s behind the column and rises 0.4 m**, eased.
- **Foreground:** the rails converging from the bottom corners, a bollard and a coil of hawser at the right edge, soft.
- **Subject:** **a column of twos marching away from the lens** up the pier (F1 back walk, 14 men in frame, the nearest
  pair 4 m ahead and 55 % of frame height), rifles slung, blanket rolls, hats bobbing **out of step with each other on
  purpose within the pairs' cadence** (a marching column keeps step: give them **one cadence but different phases by
  file and small pace jitter of 2 %**, so it reads as marching, not cloned).
- **Background:** the train's coach and boxcars with men already climbing in; the engine's smoke rising straight, then
  leaning; the customs house and flag; **the volcano exactly over the vanishing point**, its plume leaning the same way
  as the smoke.
- **Life:** two bluejackets (whites) standing guard at the pier's edge, left (sailor cells; see section 8); a pelican
  crossing; a dock worker with a sack stepping aside (canal_worker E1, profile, straight across).
- **Sound:** boots in rhythm on timber (hollow), equipment clink, the engine panting ahead.

### s07_03: boarding the train (6.5 s; no narration; the lower-third hold)

- **Camera:** 50 mm, f/2.8, 1.4 m above the deck at (+3.4, -52), on the pier's east edge looking north-west along the
  side of a boxcar toward the engine. **A slow truck forward of 0.6 m, then, as the train starts, the camera holds and
  the cars slide past** (the move never stops: it eases into a 0.1 m/s creep).
- **Foreground:** the corner of a stack of coffee sacks at lower right, soft (`fgdark`).
- **Subject:**
  - **Two Marines climb into the boxcar's open door** (P2: reach for the grab iron, knee up, pull up; the hands are
    drawn as fists on an invisible rail: line the 3D grab iron up with the recorded fist point), a third inside takes a
    rifle handed up (a 3D rifle on one eased path between two grip points, the ch 45 hand-off rule: swap inside the grip
    window, hard cut on the twos).
  - Men sit in the open door with their legs hanging (standing cells cut at the thigh by the sill: test; or F1's
    seated cell), and on the flat car beyond on their packs.
  - At local 96 the **engine whistles (a white steam plume), the couplers take up one after another (each car jerks
    6 cm in turn, front to back), and the train starts** toward the shore at 0.3 -> 1.2 m/s; a last Marine trots two
    steps and swings up onto the coach step (E1 sped 20 %, then a P2 cell).
- **Background:** the volcano between the cars' roofs and the engine's smoke; the town.
- **Keep clear:** the lower-left 34 % x 22 % of the frame (pier planks, sacks in soft focus) from local 110 for the 2D
  lower third (DOLLAR DIPLOMACY / Nicaragua, 1912 / Marines and sailors: over 2,000).
- **Sound:** boots on iron steps, a rifle butt on boards, the whistle, couplers clanking down the train, exhaust beats
  slow and heavy; no music under the lower third.

## 7. Card staging rules

- **Paths:** up the stairs (a straight slope seen side-on), down the lens (F1), across the frame (E1). No diagonals.
  Turns only at stops, through the facing cross-fade (as clean swaps: alpha CLIP).
- **The step from the boat** must land: the boat's gunwale, the man's leading boot and the stage are solved so the boot
  meets the stage on the P1 landing cell; the boat's rock is driven by each departure.
- **Marching:** stepping by distance, no slide; phases differ by file; nobody floats above the planks (the deck is
  z 3.2 and cambered 2 cm: sample it).
- **Riders:** men on the cars are `riding` cards parented to the car, and jerk with it.
- **Variety:** one Marine drawing: vary by mirror (the rifle changes shoulder: mirror only men beyond 15 m), hat tilt
  (card rotation +-2 degrees), blanket-roll tint, height 1.66-1.80 m; mix in the Ep 2 `c_marine` set for far men if its
  kit matches at that size.
- **Known faults to handle at the cut:** the Marine's eyes are thin lines (fine at these sizes); T1's front figure lets
  the rifle hang (use the 22.5 figure for front views); T2's right figure is nearer a back view than 112.5 (file it as
  ~135); P2 frame 1's boot soles touch the sheet's bottom edge (pad before cutting); 6.2 heads to the hat top (about 7.0
  bare): **run head_fix** to 7.2-7.5.
- No real person; no officer face; no lettering (the cars' letterboards are blank; the lower third is 2D).

## 8. Sprite needs against what exists

| Need | Have | Use / gap |
|---|---|---|
| Marine standing, all round | `ep4_marine1912` T1, T2, T3 (uncut) | All shots |
| Marine walks | E1 (profile), W1 (3/4 front), F1 (back) | Stairs, pier, column |
| Stepping down from a boat | P1 (profile, 3 phases) | s07_01 |
| Climbing into a car | P2 (profile: reach, knee up, pull up) | s07_03; also the last stair in s07_01 if useful |
| Bluejackets in whites | only on the concept sheet (four overlapping figures) | **Flow F2** (should). Fallback: `ep4_sailor1907` T cells (whites; no leggings or rifle) as the two pier guards and the boat's bowman, kept small |
| Seated in a boat / in a car door | none | **Flow F1** (should; shared with SETs 8 and 10). Fallback: standing cells sunk behind the gunwale or cut by the sill |
| Townspeople | `c_ep4_canal_worker_v1..v7` (cut) | Dock workers, far figures |

## 9. Flow needs

- **F1 (should; one sheet serves SETs 7, 8, 10) `ep4_marine1912` P3:** the Marine **seated** on a boat thwart (seat not
  drawn), rifle upright between the knees, both hands on it, at 90 / 135 / 180. Text + the Marine concept crop.
- **F2 (should; also SETs 8 and 10) `ep4_bluejacket1912`:** a sailor of a 1912-15 landing force (white jumper and
  trousers, canvas leggings, flat white hat, cartridge belt, rifle slung): T1 (0 / 22.5 / 45), T3 (135 / 157.5 / 180),
  F1 back walk (3 cells), and one cell **standing at a tiller from behind**. Single-figure reference method (PG + one
  cropped figure), "about 7.5 heads".
- **F3 (nice) Nicaraguan townspeople:** three people watching (a woman in a rebozo with a basket, a barefoot boy, a man
  in white cotton and a palm hat), front and back.
- No plate needed.

## 10. Render plan

As SET 11 section 10. Stills at 50 % / 32 samples -> `set07_contact_r1.jpg`; one detail round; motion at 50 %, 24
samples (48 on swap frames); mp4s to `C:\15minhistory_renders\ep4\previews\set07\`; frames in `tests/ep4_preview/set07/`;
`set07_animatic.mp4` with a 1.5 s lower-third slug drawn over s07_03's tail. 576 frames. SET 8 and SET 10 reuse this
set's launch, whaleboats and the boat-to-shore solver: write them as functions (`launch()`, `whaleboat(n_men)`,
`step_ashore()`).

## 11. Acceptance checklist

- [ ] Three actions read without sound: stepping from the boat, marching up the pier, climbing into the car as the
      train starts.
- [ ] The volcano is a layered, hazed silhouette over the pier's vanishing point; shadows are green-blue; wet-season
      cloud wall; nothing flat or muddy.
- [ ] The pier is built up (piles, bracing, rails, cargo); the train is a wood-burner with a wide stack; couplers take
      up in sequence.
- [ ] Ships are a collier and a gunboat in grey (no three-funnel cruiser close in); water calm, distant, alive.
- [ ] Marines 7.2-7.5 heads, feet on treads and planks, no slide; the column marches in cadence without cloning.
- [ ] The rifle hand-off stays in the hands (4 mm); the grab iron meets the drawn fists.
- [ ] The lower-left of s07_03 is calm for the lower third.
- [ ] Life in every shot; every shot moves; three depth layers. No real person, no lettering.

## 12. Sources

- FACTS.md item 16; Taft's 1912 annual message ("over 2,000 marines and bluejackets"; saved:
  `research/sources/ep4_taft_1912_annual_message.txt`); State Department Nicaragua guide:
  https://history.state.gov/countries/nicaragua (saved).
- Wikipedia, "United States occupation of Nicaragua" (the *Annapolis* bluejackets Aug 4; 350 Marines from the Canal
  Zone on the collier *Justin*, Managua Aug 15; the *Denver* at Corinto Aug 27 with 350 men):
  https://en.wikipedia.org/wiki/United_States_occupation_of_Nicaragua
- NHHC, "List of Expeditions 1901-1929":
  https://www.history.navy.mil/research/library/online-reading-room/title-list-alphabetically/l/list-of-expeditions-1901-1929.html
- FRUS 1912 (Nicaragua): https://history.state.gov/historicaldocuments/frus1912/d1428
- **Not confirmed in a source read today:** that Butler's men went up by train (FACTS 16 and the PLAN say rail; the
  search found the railway as the objective and the Aug 14 / 15 dates, which only a train allows). **From memory:** the
  ships' appearance, the railway's gauge and engines, the volcano's bearing from the pier.

## 13. Open questions for Ellis

None block the build. Decision made: the date shown is Aug 14 (Butler's battalion from the *Justin*), so the ships
offshore are a collier and a gunboat, not the plate's cruiser.
