# Ep 4 SET 10 "Port-au-Prince, July 28, 1915: the landing": build spec (scene code `set10`)

Dec 4, 2026, planner (writing only: no Blender, no Flow, no git). Tier B. PLAN row 10 (20 s, 2 shots), script ch 9
"Haiti". Format: `set11_haiti_BUILDSPEC.md`. Log to write: repo `ep4/blender/NOTES_set10.md`.

**Inputs read:** PLAN, BUILD_PLAN, SCRIPT ch 9, FACTS 21, plate `flow/in/h_portauprince_1915.jpg`, archival
`img/archival/ch07_port_au_prince_haiti_c1915.jpg`, sprites `ep4_marine1912`, `ep4_sailor1907`, SET 7's boats, SET 11's
exterior (palms, ridges, the Haiti palette) in `ep4/blender/set11_haiti.py`, FLOW_LOG, NOTES_set11.

**Conventions:** as SET 11 (24 fps, 36 mm sensor, metres, +x east, +y north, sea z 0, 24-frame handles, cards on twos,
walkers on ones when the camera moves, CLIP alpha, torso anchors, framing targets win).

## 0. Facts that bind the picture (sources in section 12)

- **July 28, 1915.** That morning a crowd took President Vilbrun Guillaume Sam from the French legation and killed him.
  The armoured cruiser **USS *Washington***, flagship of Rear Adm. William B. Caperton, anchored off Port-au-Prince at
  about **11:50 a.m.** Caperton decided at about 4 p.m. to land; **the landing force went ashore late in the afternoon**
  ("about 4 o'clock" in the legation's telegram; toward 5-6 p.m. in other accounts): about **340 men: the ship's Marine
  detachment, the 12th Company of Marines and three companies of seamen**, under Capt. George Van Orden, USMC.
- **Where:** at **Bizoton**, the old Haitian navy yard about two miles (3 km) west of the city, one of the two usable
  landing places. They then marched east into the city along the shore road and held it by nightfall.
- **So the PLAN's "pink dawn" is wrong by the clock: it was late afternoon into dusk.** The bay lies **west** of the
  city, so the sun goes down over the water behind the ships: **this spec keeps the plate's pink sky and makes it dusk**
  (see Q1). It is also the better picture: black ships against a pink sky.
- **And the PLAN's "wharf below the city" becomes Bizoton's jetty**, with the city climbing its hills 3 km east along
  the bay, in view.
- **The *Washington*** (Armored Cruiser No. 11, Tennessee class): about 154 m long, **four tall funnels in a row**, a
  **cage mast forward** and a pole mast aft by 1915, twin 10-inch turrets fore and aft, grey. Four funnels are her
  silhouette. (From memory: check a 1915 photo.)
- **The city:** Port-au-Prince in 1915: a low waterfront of warehouses and wharves, the iron market's towers, the
  twin-towered cathedral (new, pale) on rising ground, two-storey wooden houses with galleries and tin roofs, and
  small houses scattered up the steep green hills behind (the plate). The National Palace was a ruin (blown up in
  1912): show nothing that reads as a palace.
- **Uniforms:** Marines in khaki and campaign hats (the sprite set); bluejackets in whites with leggings and rifles.
- Caperton, Van Orden and Captain Beach are real people: not shown. No crowd violence is shown: the killing is told on
  a DESK card with closed gates, before this set.

## 1. Intent

**The moment the nineteen years begin, and it looks peaceful.** Boats crossing pink water, men stepping onto a jetty,
a column walking toward a city whose lamps are coming on. The unease is in the scale (a four-funnel warship black
against the sky) and in who is watching (a few townspeople, still, at the roadside). This set is the quiet door into
SET 11's room.

## 2. Shots and timing

| Line | Words | s |
|---|---|---|
| L1 "U.S. Marines landed the same day." | 6 | 1.8 |
| L2 "The American government said Haiti needed order." | 7 | 2.1 |
| L3 "It also worried that Germany, whose merchants ran much of Haiti's trade, might set up a base close to the new canal." | 22 | 6.7 |

| Shot | Covers | Body | Frames (+48) |
|---|---|---|---|
| **s10_01** boats on pink water | 1.5 s of picture, L1, L2, 1.6 s | 9.0 s | 264 |
| **s10_02** the column and the city | L3 + 1.3 s | 8.0 s | 240 |

**Total 17.0 s body, 504 frames** (PLAN 20 s).

## 3. Geography

```
   north ^      the Bay of Port-au-Prince (north and west); Ile de la Gonave as the faintest far shape NW
         |      WASHINGTON at anchor (-900, +700), bow NE; a gunboat-size shape further out (optional)
         |      boat lane: from the ship SE to the jetty
         |      BIZOTON: a stone-and-timber jetty running NORTH from the shore, x -3..+3, y 0..+55; a ruined navy-yard shed,
         |        a rusting boiler, two beached hulks, coconut palms, a sea wall
         |      the SHORE ROAD runs EAST from the jetty's root along the bay toward the city (x 0 -> +3000, y -10..-40)
         |      PORT-AU-PRINCE: waterfront from x +2200; cathedral towers at (+3100, -700); houses up the hills to z 300
         |      hills: hand-sculpted ridges of the Massif de la Selle rising south and south-east to 900-1500 m (three haze layers)
```

- **Sun:** setting over the bay: azimuth 292 (west-north-west), elevation 7 in s10_01, 3 in s10_02. From the jetty
  looking out, ships and boats are **backlit**; looking east along the road, the city and hills are **front-lit in
  rose and gold** while the road is already in blue shade.
- **Water:** a calm bay at evening: long, slow, glassy swells with a pink and gold reflection path, darker teal away
  from it; distant; boats draw thin dark wakes that catch one bright edge. No surf: wavelets lapping the jetty stones
  as a soft foam line only.

## 4. Materials, texture pass, dressing

| Surface | Base | Built-up detail |
|---|---|---|
| Jetty | coral stone blocks, timber decking at the end | Joints, weed band, missing blocks, iron rings, a rusted narrow-gauge rail from the old yard, a broken crane post, fishing nets drying, two dugout canoes drawn up, crab pots |
| Navy-yard ruins | roofless shed, peeling plaster, rusty boiler | Rust streaks, vines, a goat on the wall (life) |
| Shore road | pale packed earth, a low sea wall | Ruts, puddles holding the sky's pink, palm trunks, a roadside shrine or lamp post, garden walls, a bridge over a ravine mouth |
| City | cream, ochre, faded pink and blue boards, tin roofs | The plate's tall galleried houses; warehouses; the cathedral's two pale towers; **windows and street lamps coming on one by one in s10_02** (warm practicals, 40 small emitters keyed over the shot); cook smoke rising straight |
| Hills | dark green with rose light on the west faces | Hand-sculpted ridges and ravines; scattered houses; terraced plots; haze in every ravine |
| The cruiser | grey, nearly black against the sky | Four funnels with thin smoke, cage mast lattice, boats lowering at the booms, an ensign, a signal lamp winking (no code readable) |
| Boats | white pulling whaleboats under oars and two steam launches towing strings | Oars in real strokes (the only rowing in Ep 4: 12 strokes a minute, blades feathered, no splash: a small ring at each catch) |

**Life:** pelicans in a line low over the water, bats beginning (s10_02, a few flickers), palm fronds, a fisherman's
canoe pulled aside, the goat, cook smoke, the lamps, the cruiser's signal lamp, a church bell (sound), dogs.

## 5. Light and colour script (pink dusk; one idea: black ships, pink sky)

- **Sky (designed):** from the horizon up: molten gold, salmon pink, rose, dusty violet, deep teal-blue at the zenith,
  in soft flat bands, with **long thin cloud bars lit crimson underneath** and one tall anvil far over the Gulf of
  Gonâve. The mirror image lies on the bay. Unlike SET 6's clean sunset (locks, 1999): this is hazier, rosier, with the
  cloud bars.
- **Key:** the low sun, colour (1.0, 0.62, 0.42). **Fill:** sky teal-violet (0.34, 0.36, 0.60). **Rim:** strong: every
  hat, shoulder, rifle barrel and oar blade carries a pink-gold edge (look_v2 rim 0.9).
- **Local volumes:** a low mist slab on the water between ship and shore (0-8 m, 0.004) that glows; a smoke-and-dusk
  haze slab over the city (0.003). `NOVOL=1` for tests.

| Shot | Feel | Light | Grade |
|---|---|---|---|
| s10_01 | Beautiful, ominous | Looking north-west into the light: **the cruiser a hard black shape with four funnels on the gold band**, boats as dark dashes on the reflection path, the men on the jetty near-silhouettes with pink rims; the foreground in blue shade | Rich pinks held under clip; blacks lifted just off zero (levels) so shapes keep detail |
| s10_02 | The door closing | Looking east: the hills and the cathedral towers hold the last rose light and it **drains upward off them during the shot** (the terminator rises 60 m of hillside in 8 s: animate the sun elevation 3 -> 1.5 and a shadow gradient); below, blue dusk and the first lamps; the column in shade with a faint pink back-rim | Cooler toward the end; the lamps are the only warm notes left |

look_v2 `cardlight levels rim contact grade key`, mood `dusk` (or `day` with the key overridden: test which gives the
cleaner card light); `fgdark` on both.

## 6. Every shot

### s10_01: boats on pink water (9.0 s; L1, L2)

- **Camera:** 40 mm, f/4, **1.1 m above the jetty's deck** at (+1.5, +8), looking north-north-west along the jetty to its
  end and out to the ship. **A slow crane up of 0.9 m and a push of 0.8 m**, eased, so the reflection path lengthens
  and the ship rises clear of the men's heads.
- **Foreground:** nets on a drying rack at the left edge and a canoe's prow at lower right, dark and soft (`fgdark`).
- **Subject:**
  - At the jetty's end (45 m off), a whaleboat alongside: **men stepping up onto the stones** (P1; SET 7's
    `step_ashore()`), one after another, small but clear against the bright water (each about 9 % of frame height).
  - **Coming toward the lens down the jetty: a file of Marines** (W1 / G1-style front walk: only W1 exists, so stage
    them on the jetty's left side so the lens sees them at about 30 degrees), rifles slung, the first pair reaching
    35 % of frame height by the end and **passing out of frame left**. They are dark shapes with pink rims: faces don't
    read.
  - On the water: two more boats under oars and a launch with a tow, in a loose line back toward the ship; oars
    flashing pink on the recovery.
  - **The *Washington*** on the horizon band at frame x 0.62: four funnels, cage mast, smoke standing straight up then
    bending.
- **Action that reads:** the stepping ashore; and at local 150 a **bluejacket at the jetty's end plants a boat flag /
  guidon staff** (a 3D staff put down in an arc over 5 eased frames; no national flag ceremony: nothing of the kind is
  recorded).
- **Sound:** oars in rowlocks (a slow knock and drip), boots on stone, quiet orders, pelicans; far off in the city, a
  bell and a few shouts carried on the water. No music until L3 or after.

### s10_02: the column and the city (8.0 s; L3)

- **Camera:** 50 mm, f/4, **1.3 m above the shore road** at (+60, -22), looking east along the road: the sea wall and
  bay on the left, palm trunks and a garden wall on the right, **the city and its hills filling the upper half** with
  the cathedral towers at frame x 0.55. **Tracks east at 0.35 m/s behind the column and booms up 0.5 m**, eased, so the
  city rises over the men's hats.
- **Foreground:** a palm trunk passing the right edge (soft) in the first 2 s; the sea wall's coping along the lower
  left.
- **Subject:** **the column marching away down the lens** (F1 back walk): Marines in twos, 16 in frame, the nearest pair
  5 m ahead (50 % of frame height), then bluejackets in whites further up the road (pale shapes in the dusk), an
  officer's back at the side of the column (a Marine T3 / F1 cell: nobody identifiable).
- **Who watches:** **three townspeople standing still at the roadside on the right, backs or three-quarter backs to the
  lens, 9-14 m ahead**: a market woman with a basket on her head, a man in a straw hat, a boy (Flow F3; fallback:
  `c_ep4_canal_worker` variants in back view, two men only). The column passes them. **They don't move, except that the
  boy's head turns to follow** (a 2-cell swap or a small card turn).
- **Background:** the city's lamps coming on one by one (first at the waterfront, then up the hill); the rose light
  draining off the hills; cook smoke; bats.
- **Keep clear:** the upper-left 35 % x 20 % (sky over the bay) in case the edit wants a date card; none is specced.
- **Sound:** boots on packed earth in step, equipment, a dog barking ahead, the city's evening sounds growing, crickets
  starting; the narration. The cut out goes to the treaty DESK card.

## 7. Card staging rules

- **Paths:** down the jetty toward the lens (W1 at about 30 degrees, straight), down the road away from the lens (F1),
  stepping ashore in profile. No diagonals; turns at stops only.
- **Marching:** one cadence, phases by file, 2 % pace jitter (the SET 7 rule); stepping by distance; feet on the jetty
  deck and the road mesh (sample the height).
- **Silhouette discipline:** in s10_01 the men are backlit; the cardlight must take them to the shade tone with a rim,
  **not** to a flat grey: check on the first still. If cardlight greys them, use the dark material + rim approach from
  s11_10 for men beyond 20 m.
- **The watchers** are still on purpose: breathing only, one head turn. They are never jostled; the column gives them
  room (1.5 m).
- **Rowing:** oars are 3D; the rowers are sunk or seated cards swaying fore and aft with the stroke (card tilt about the
  hips, 6 degrees, in time with the oar), boats out of phase with each other.
- **Variety, heads, known sprite faults:** as SET 7 section 7 (head_fix the Marines to 7.2-7.5; mirror only beyond 15 m).
- No real person, no featured face, no lettering.

## 8. Sprite needs against what exists

| Need | Have | Use / gap |
|---|---|---|
| Marines: standing, back walk, 3/4-front walk, stepping from a boat | `ep4_marine1912` T1-T3, F1, W1, P1 (cut for SET 7) | Both shots |
| Bluejackets with rifles and leggings | `ep4_sailor1907` T cells (whites, no kit) | Far column, the staff planter. **Flow F2** (SET 7's `ep4_bluejacket1912`, with its F1 back walk) is better: without it the sailors stand rather than march, or stay beyond 40 m |
| Seated rowers / passengers | none | **Flow F1** (SET 7's seated Marine). Fallback: sunk standing cells |
| Haitian townspeople, 1915, from behind | none (the lawmakers are frock-coated deputies; the gendarmes didn't exist yet) | **Flow F3** (should: the watchers carry the shot's meaning). Fallback: two canal_worker back views |

## 9. Flow needs

- **F1, F2:** as `set07_corinto_BUILDSPEC.md` section 9.
- **F3 (should) `ep4_haiti_townspeople`:** one sheet, EXACTLY THREE figures on #00FF00, **back and three-quarter-back
  views (135 / 157.5 / 180)**: a market woman in a headwrap and long cotton dress with a flat basket balanced on her head;
  a man in a worn white shirt, rolled trousers and a straw hat, barefoot; a boy of about ten in a long shirt. A second
  cell of the boy with his head turned to his left. "Realistic proportions: adults about 7.5 heads tall, the child about
  6; normal head sizes."
- No plate needed (`h_portauprince_1915` gives the city, hills and pink sky; ignore its wharf-in-the-city layout and its
  small steamers).

## 10. Render plan

As SET 11 section 10. Stills at 50 % / 32 samples -> `set10_contact_r1.jpg`; one detail round; motion at 50 %, 24
samples; mp4s to `C:\15minhistory_renders\ep4\previews\set10\`; frames in `tests/ep4_preview/set10/`;
`set10_animatic.mp4`. 504 frames. Reuse: SET 7's `whaleboat()`, `launch()`, `step_ashore()`; SET 11's palms, ridge
method and Haiti palette (the two Haiti sets should feel like one country: same greens, same cream and pink plaster).
First test: the s10_01 silhouette frame (ship, boats, men against the sky) and a 48-frame lamp-and-terminator test for
s10_02.

## 11. Acceptance checklist

- [ ] **Dusk, sun over the bay** (unless Ellis reverses Q1): black four-funnel cruiser with a cage mast on a gold band;
      pink reflection path; rims on every figure.
- [ ] The landing is at a jetty outside the city; the city climbs its hills in the distance; no palace.
- [ ] Men step ashore in a real sequence; a file comes down the jetty; a column marches away toward the city in cadence
      without cloning; feet planted.
- [ ] In s10_02 the rose light drains off the hills and the lamps come on one by one, never together.
- [ ] The watchers stand still; one head turns; nobody is pushed.
- [ ] Water is calm, distant, moving, with mist; oars leave rings, not splashes.
- [ ] Hills hand-sculpted in three haze layers; designed banded sky with crimson cloud bars; nothing muddy: shapes hold
      in the darks.
- [ ] Every shot moves; three depth layers; life (pelicans, bats, smoke, lamps, palms).
- [ ] Marines 7.2-7.5 heads. No real person, no featured face, no lettering, no violence.

## 12. Sources

- FRUS 1915, Haiti, document 544 (the chargé's telegram of July 29: Marines and bluejackets landed "about 4 o'clock"
  after Captain Beach delivered Caperton's letter) and neighbours:
  https://history.state.gov/historicaldocuments/frus1915/d544 ; https://history.state.gov/historicaldocuments/frus1915/d541
- *Marine Corps Gazette*, "Peacetime Landing Operations" (the *Washington* arrived shortly before noon; Caperton decided
  at 1600; **Bizoton**, about two miles west, chosen in advance; the plan to clear the city from the west):
  https://www.mca-marines.org/gazette/peacetime-landing-operations/
- U.S. Naval Institute *Proceedings*, Aug 1922, "A Brief History of the Intervention in Haiti" (arrival 11:50 a.m.; the
  landing force under Capt. George Van Orden: the ship's Marines, the 12th Company and three seaman companies, about
  340 men): https://usni.org/magazines/proceedings/1922/august/brief-history-intervention-haiti
- NHHC, "History of Flag Career of Rear Admiral W. B. Caperton":
  https://www.history.navy.mil/research/library/online-reading-room/title-list-alphabetically/h/history-of-flag-career-of-rear-admiral-w-b-caperton.html
- FACTS.md item 21; CRS 94-459 (saved: `research/sources/ep4_crs_haiti_occupation_1915_1934.txt`).
- **From memory, not re-checked:** the *Washington*'s 1915 appearance; the exact hour the boats touched (sources give
  about 4 p.m. for the decision or the landing, and later for the move into the city); the look of Bizoton; sunset time
  (about 6:30 p.m. local in late July).

## 13. Open questions for Ellis

1. **Q1 Dawn or dusk (the only question that changes the build).** The PLAN says "pink dawn", but the Marines landed in
   the late afternoon of July 28. **This spec builds pink dusk** (same palette, sun over the bay, ships in silhouette).
   Confirm, or say "keep dawn" (then it is a picture of the morning after, July 29, with the men already ashore, and
   the stepping-ashore action goes).
2. **Q2 Bizoton.** The landing place was a navy-yard jetty two miles west of the city, not a city wharf. The spec
   shows that, with the city in the distance. Say if you would rather keep the plate's wharf under the city for
   simplicity (less accurate, closer to the script note).
