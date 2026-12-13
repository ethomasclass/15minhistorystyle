# Ep 4 SET 9 "The Chihuahua desert, 1916: Pershing's column": build spec (scene code `set09`)

Dec 4, 2026, planner (writing only: no Blender, no Flow, no git). Tier A hero. PLAN row 9 (35 s, 4 shots), script ch 8
"Morals". Format: `set11_haiti_BUILDSPEC.md`. Build log to write: repo `ep4/blender/NOTES_set09.md`.

**Inputs read:** PLAN, BUILD_PLAN (all techniques apply), SCRIPT ch 8, FACTS item 20, plates `flow/in/d_chihuahua_1916.jpg`
and `sv_jn3_1916.jpg`, archival `img/archival/ch07_curtiss_jn3_flying_namiquipa_satevo_1916.jpg` and
`ch07_columbus_nm_truck_train_leaving_for_mexico_1916.jpg` (**the geometry references for the plane and the trucks**),
sprites `flow/in/sprites/ep4_cavalry1916/` and `flow/in/concepts/concept_ep4_cavalry1916*.jpg`, FLOW_LOG, NOTES_set04
(the dust lesson) and NOTES_set11.

**Conventions:** as SET 11 (24 fps, 36 mm sensor, metres, +x east, +y north, ground z 0 at the road, 24-frame handles,
cards on twos, **walkers and riders on ones when the camera moves**, CLIP alpha, torso anchors, framing targets win).

## 0. Facts that bind the picture (sources in section 13)

- March 9, 1916: Villa's raid on Columbus, New Mexico. The Punitive Expedition under Brig. Gen. John J. Pershing crossed
  the border on **March 15, 1916** and left Mexico in early February 1917: about eleven months. About 10,000 men at its
  height (FACTS 20). Villa was never caught.
- **Cavalry led it:** the 7th, 10th, 11th and 13th Cavalry (the 10th were Black "Buffalo Soldiers"), with infantry and
  field artillery behind. Olive-drab wool shirts, breeches, canvas leggings, campaign hats with the "Montana peak",
  M1903 Springfield in a saddle scabbard, a bedroll, a canteen, McClellan saddles.
- **Trucks: the U.S. Army's first campaign supplied by motor truck.** The Army bought trucks in a hurry and ran them in
  truck trains south from Columbus. Makes named in the sources: **Jeffery Quad** (four-wheel drive, 1.5-2 ton), **White**
  1.5-ton (4x2; Detroit Public Library photos "Convoy of White trucks near Ojo Federico"), **FWD**. Open cabs, solid
  rubber tyres, canvas tilts, no doors. (The plate's closed-cab trucks are a decade late: don't copy them.)
- **Aircraft: the 1st Aero Squadron**, Capt. Benjamin Foulois, reached Columbus on March 15 with **eight Curtiss JN-3
  biplanes**, ten trucks, one car and six motorcycles: nearly every plane the Army had outside its flying school. On
  March 19 it was ordered to Casas Grandes. The 90 hp JN-3s were badly underpowered for the altitude and the Sierra
  winds; by late April all eight were wrecked or worn out. They carried messages and scouted; none found Villa.
- **Landscape:** the Chihuahuan high desert around Casas Grandes, Colonia Dublán and Namiquipa: about 1,500-2,000 m, wide
  tan basins, dry lake beds (playas), bare folded mountains of the Sierra Madre to the west. **Creosote bush, mesquite,
  yucca (soaptree), ocotillo, prickly pear, bunch grass. No saguaros** (they don't grow in Chihuahua).
- Pershing, Patton and Villa are real people: **not shown**. Every figure is a generic trooper, driver or flier, and no
  face is held close.

## 1. Intent

1. **A modern army swallowed by empty country.** Machines, horses and men make long plumes of dust, and the desert takes
   the dust back.
2. **Three kinds of motion in one frame:** horses (slow, rhythmic), trucks (grinding, bouncing), the plane (a thin drone
   overhead).
3. **The punchline is emptiness.** The last shot is one fragile biplane, the dust settling, and nobody down there.

## 2. Shots and timing

Timing rule: words x 0.3064 s; +0.6 s per [beat].

| Line | Words | s |
|---|---|---|
| L1 "Wilson sent General John Pershing into Mexico after him with more than ten thousand soldiers, plus trucks and airplanes." | 19 | 5.8 |
| L2 "They chased Villa for eleven months. [beat]" | 6 | 2.4 |
| L3 "They never caught him." | 4 | 1.2 |
| CUT: "the biplane alone over empty desert, the dust settling. Hold 1.5 s." | - | 1.5 |

| Shot | Covers | Body | Frames (+48) |
|---|---|---|---|
| **s09_01** the column, long lens | 1.2 s of picture and sound, then L1's first half | 8.0 s | 240 |
| **s09_02** wheels and hooves, low | L1's second half ("plus trucks and airplanes") + air | 6.0 s | 192 |
| **s09_03** the plane over the column | L2 with its beat, + air | 6.5 s | 204 |
| **s09_04** the lone biplane | L3 at the head, then the 1.5 s hold, then 3.5 s for the hard cut out | 7.5 s | 228 |

**Total 28.0 s body, 864 frames** (PLAN 35 s). `set09_edit.py` holds these; re-time from words.json.

## 3. Geography (one basin for all four shots; hand-sculpted, never elevation data)

```
  north ^                    Sierra Madre: three hand-sculpted ranges, x -9000..-22000 (west), folded, bare, 600-1400 m above the floor
        |      playa (dry lake, pale) x -2500..-600, y +800..+3000
        |      ............ the road: two ruts running SOUTH (-y), gently curving: x = 40 sin(y/900) ............
        |      arroyo (dry wash) crossing the road at y -350, banks 1.5 m, a plank-and-brush crossing
        |      low rocky knoll at (+260, -180), 14 m high: the s09_01 camera
        |      east: a long bajada (gravel fan) rising to mesas, x +4000..+9000
```

- The column moves **south** (deeper into Mexico) at walking pace for horses (1.7 m/s) and 3.5-4.5 m/s for trucks (about
  8-10 mph: the real pace on those tracks).
- **Sun:** mid-afternoon in April, azimuth 245 (west-south-west), elevation 38. The dust is **backlit** from s09_01's
  knoll (looking west-north-west): plumes glow, riders and trucks are near-silhouettes with rims. That is the set's one
  lighting idea.
- **Wind:** light, from the south-west, so dust drifts north-east: away from the road and toward the s09_01 lens, thinning.

### 3.1 Terrain and ground (the texture pass)

- **Floor:** a sculpted mesh with real relief at three scales (basin tilt, gentle swells of 1-3 m, hummocks around each
  shrub of 0.2-0.4 m). Colours: pale tan to pinkish buff, grey gravel on the swells, a cracked pale playa (polygon crack
  texture) to the north-west, darker damp sand in the arroyo bed.
- **The road:** two ruts 1.4 m apart, 8-15 cm deep, powdery (lighter than the ground), braided where trucks went round
  soft spots, with hoof-churned verges and wheel-track spurs. Near s09_02: tyre tread prints (solid tyres: smooth bands)
  and hoof prints as a decal layer.
- **Plants** (instanced, each species 3-4 variants, hand-placed clusters not a uniform scatter): creosote (the commonest:
  dark olive, airy, 1-1.5 m), mesquite (low spreading, grey-green), soaptree yucca (a shaggy trunk and a spike rosette,
  some with dry flower stalks 3 m tall: the foreground silhouettes), ocotillo (a fan of thin whips), prickly pear, bunch
  grass (pale straw). Density falls away from the arroyo.
- **Rocks:** dark volcanic boulders on the knoll, gravel lags, a cattle skull is too much: none.
- **Mountains:** three ranges cut by hand with long diagonal fold lines, dry canyon fans at their feet, each range a
  step bluer and paler (haze ramp), the nearest with visible strata bands and shadowed canyons.
- **Sky (designed):** a huge pale turquoise-to-cream sky, bleached near the sun, with **three small flat-bottomed cumulus
  far over the Sierra and their shadows lying on the far ranges** (the only clouds; they give the mountains scale), and
  a hawk.

## 4. The machines (period-accurate; each must read from silhouette)

### 4.1 The trucks (`truck1916(kind)`): model two makes, mixed in the column

**Geometry from the archival Columbus truck-train photo**, not the plate.

- **Jeffery Quad** (about half the trucks): **four equal-size wheels with solid rubber tyres on wooden-spoke or steel
  disc wheels, the front and rear axles alike** (four-wheel drive and four-wheel steering: the giveaway), a short flat
  radiator standing forward of a snub hood, a high open driver's bench **with no doors and no windscreen**, a canvas cab
  top on four stanchions, a steering wheel on a near-vertical column, a wooden stake-side cargo body about 3.6 m long
  with **bows and a canvas tilt** (laced, sagging between bows, dust-coloured), tool box and water cans on the running
  board, a tow hook, acetylene headlamps. About 5.0 m long, 2.6 m to the tilt top.
- **White 1.5-ton** (the rest): a longer tapered hood with the radiator at the front, smaller front wheels than rear
  (rear duals not needed: single solids), chain or shaft drive (don't show the chain), an open C-cab roof (a curved
  canvas hood over the seat), the same stake body and tilt.
- **Dress:** olive drab under a coat of pale dust (dust gradient: heaviest low and at the rear); a few with the tilt
  rolled up showing crates, grain sacks, fuel drums, hay bales; spare wheels; a bucket swinging under the tail; one
  truck towing a two-wheel water cart. **No lettering** (no "U.S.", no numbers).
- **Motion:** each truck bounces on its own noise (body pitch +-1.2 degrees, heave 3-5 cm, 0.6-1.1 s), wheels turn at
  road speed, the tilt canvas shivers, the front wheels steer along the path, and a truck crossing the arroyo dips its
  nose, then its tail.
- **One touring car** (an open four-seat Dodge-type tourer, top folded, spare tyres on the side, two figures as dark
  shapes in back) passes the column in s09_01 at 7 m/s on the verge with its own plume. It stands for headquarters; no
  one in it is identifiable.

### 4.2 The Curtiss JN-3 (`jn3()`): from the archival Namiquipa photo; the plate's wings are wrong

- A **two-bay tractor biplane**, wingspan upper **13.3 m (43 ft 10 in)**, the **lower wing shorter** (about 10.1 m), so
  the **upper wing overhangs**, braced by **kingposts and wires above the upper wing** at the outer struts. Length about
  8.2 m. Both wings thin, straight, square-tipped, with slight dihedral; **ailerons on the upper wing only**.
- Two pairs of interplane struts per side, cross-braced with wires (model the main wires: they catch the light); four
  centre-section struts over the fuselage.
- Fuselage: a long slim box, fabric aft, metal cowl forward, **two open tandem cockpits** with small cut-outs and a
  padded rim; the **Curtiss OX V-8 partly exposed**, with a **flat rectangular radiator at the nose** and stub exhausts;
  a **two-blade wooden propeller** (laminated, brown, brass tips).
- Undercarriage: two wheels on V-struts with a spreader axle, **bamboo-hoop skids under the lower wingtips**, a tail
  skid. A triangular fin and a rounded rudder; a broad tailplane with wire bracing.
- Finish: **clear-doped linen: a pale straw cream**, translucent against the sun (ribs show as darker lines when backlit:
  a subsurface or translucent shader on the wing fabric), natural wood struts, grey metal cowl. **Markings: a plain
  number on the fuselage is lettering: leave it off.** A red star on the rudder is reported for the squadron in Mexico
  but not confirmed in the sources read: leave the rudder plain unless Ellis asks (Q2).
- **Motion:** the propeller is a motion-blurred disc with two faint blade ghosts; the airframe is never rock-steady:
  slow rolls of +-3 degrees, small yaw hunting, heave in thermals (it was a 90 hp kite at 2,000 m), control surfaces
  twitching; wires vibrate (a 1-frame shimmer on ones).
- Crew: pilot (rear cockpit) and observer as **cards from the shoulders up** (leather helmet, goggles, khaki; Flow F3) or,
  beyond 60 m, simple dark helmet shapes built into the model.

### 4.3 Wagons and horses in the column

One escort wagon behind four mules (the Army still used hundreds): a white canvas top, the mules as profile cards if
drawn, else leave the wagon parked by the arroyo with its team unhitched. Pack mules are optional.

## 5. Dust, heat, life (Ellis: soft volumetrics, never faceted ball clusters)

- **Dust trails = volumes, not meshes.** For every truck and every group of riders, a **trail domain** follows the path
  behind it: density = (a gradient that is thickest 4-10 m behind the source, falling over 150-300 m) x (animated 3D
  noise, scrolled back along the path and sideways with the wind), widening and rising with age (2 m wide and 1.5 m
  high at the wheels, 25 m wide and 12 m high at 200 m), colour (0.86, 0.74, 0.58), anisotropy 0.6 so it **glows when
  backlit**. Hoof dust is lower, thinner and comes in pulses with the gait.
- At the wheels and hooves, add **soft alpha cards** (gaussian-falloff sprites, camera-facing, 8-12 per source, born at
  the contact point, growing and fading over 1.2 s) so the trail has a root. Cards are never visible as discs: check on
  the motion.
- A thin general haze box over the basin floor (0-30 m, density 0.0015) carries the light. `NOVOL=1` drops all volumes
  and leaves the cards.
- **s09_04:** the trails are **stale**: no sources, only long low smears still drifting and thinning over the shot (the
  noise threshold rises 30 % across the shot).
- **Heat shimmer:** compositor displacement on the far plane only (a low horizontal band from the ground to 2 degrees
  above the horizon), driven by a slow vertical noise; **strength capped so the mountains never wobble** (2 px at 50 %).
  In s09_01 the column's most distant trucks swim in it.
- **Life:** a red-tailed hawk circling; a dust devil far out on the playa (a thin volume column, slowly leaning); a
  jackrabbit breaks from a mesquite as the first truck passes (s09_02, 8 frames, far side); horses' tails switch; a
  loose tilt flap slaps; tumbleweed is a cliche: none; the shadow of the plane crossing the ground in s09_03.

## 6. Light and colour script

| Shot | Feel | Light | Grade |
|---|---|---|---|
| s09_01 | Epic, backlit, hot | **Key from behind the subject:** sun 245 / 38, colour (1.0, 0.90, 0.74). Dust plumes glow gold; trucks and riders are dark with a hot rim (look_v2 `rim` up to 0.8); long-lens compression stacks plumes in layers against blue-violet mountains | Warm highlights, violet-blue far shadows, contrast high; shimmer on |
| s09_02 | Physical, close | Side-back light: wheels, spokes and legs cut out of lit dust; the ground under the truck in deep cool shadow (0.36, 0.38, 0.55); a bounce fill from the pale ground | As 01, a little more saturated in the olive drab |
| s09_03 | Thin air | Looking up: the plane's linen **glows translucent** against the sky with the sun behind it, ribs visible; below, the column in its own haze | Sky deepens to turquoise at the top; whites warm |
| s09_04 | Emptiness | The sun 8 degrees lower (later the same day or any day of eleven months): azimuth 255, elevation 30, colour (1.0, 0.86, 0.66); long shadows from every yucca; the stale dust catching the last gold | Lower contrast, warmer, quieter; the plane a small bright cross |

look_v2 `cardlight levels rim contact grade key`, mood `day`; `fgdark` on s09_01 and s09_02 (dark foreground yucca).

## 7. Every shot

### s09_01: the column, long lens (8.0 s)

- **Camera:** **135 mm**, f/8, on the knoll at (+260, -180, 15.5), looking west-north-west across the road (the column
  crossing right to left, 300-900 m away, coming obliquely toward the lens down the curve). **A slow pan left of 3
  degrees with the lead riders and a 2 m crane down**, eased, never stopping.
- **Foreground:** a soaptree yucca's rosette and a dry flower stalk at frame left, dark and soft (`fgdark`), and a
  boulder edge along the bottom; grass heads stirring.
- **Subject, front to back in the compressed frame:**
  1. a cavalry troop in column of twos (16 riders), 300 m off, crossing left: mounted-walk cards in strict profile
     (E1), horses' heads nodding out of phase, a guidon (a small red-over-white swallow-tail, no number) at the head;
  2. behind and beyond them, the truck train on the road: 12 trucks at 40-60 m spacing, bouncing, plumes rising and
     leaning toward the lens;
  3. the touring car overtaking on the verge with a fast thin plume;
  4. more dust and specks back to the arroyo and beyond, swimming in shimmer.
- **Background:** the playa's pale line, the three ranges, the cumulus shadows.
- **Action that reads:** the plane's **shadow** runs along the ground from right to left across the trucks at local
  110-150 (the plane itself isn't in frame yet); a few riders' heads turn up (hat-brim tilt: a 2-cell swap where a
  looking-up cell exists, else a 3-degree card tilt back about the hips).
- **Sound:** wind, hooves on hardpan and leather creak (near), truck engines grinding in low gear and chains (mid), a
  thin drone approaching overhead.

### s09_02: wheels and hooves, low (6.0 s)

- **Camera:** 32 mm, f/4, **0.45 m off the ground** beside the road at (+6, -330, 0.45), just north of the arroyo
  crossing, looking north-north-west up the road at the column coming toward and past the lens on its left side. **A
  slow truck back (south) of 1.2 m and a 3-degree tilt up**, eased. Nothing passes within 1.5 m of the lens.
- **Foreground:** a creosote twig and a prickly-pear pad at the right edge, soft; grit bouncing in the rut nearest the
  lens (a few small particles kicked by the wheel, on ones).
- **Subject:**
  - **A Jeffery Quad passes left of the lens** (local 20-90): the front wheel fills the left third at its closest: solid
    tyre, spokes, the hub turning, the leaf spring working, dust rolling off the tyre. Then the body, the swinging
    bucket, the tailboard, and the truck dips into the arroyo crossing behind the camera's left (out of frame).
  - Behind it a White truck 50 m back, coming on through the first truck's dust, headlamps as two pale discs.
  - **Three troopers ride alongside on the far (west) verge** in profile, crossing right to left at 1.7 m/s, 9-11 m
    from the lens, lit dust behind them: full-height mounted cards, the clearest view of horse and rider in the set.
- **Cards:** the driver and his mate on the Quad's bench (Flow F1: seated driver, profile, hands on a 3D wheel;
  fallback: the concept sheet's standing driver cut at the waist, hidden to the hips by the seat side). Riders E1.
- **Action:** the jackrabbit; the mate on the bench ducks his head and holds his hat as the dust rolls over (if no
  cell: a 4-degree forward card tilt about the hips, eased).
- **Sound:** the engine very close, valve clatter, solid tyres crunching gravel, the bucket's clank, a horse snorting,
  harness; the drone overhead, louder.

### s09_03: the plane over the column (6.5 s)

- **Camera:** 50 mm, f/5.6. **In the air, behind and above the plane's left quarter** at about 180 m above the ground,
  flying south with it at 30 m/s (the JN-3 cruised about 110-120 km/h), 26 m from it. **The camera drifts back 6 m and
  down 3 m relative to the plane**, so the plane climbs slightly in frame and the ground opens up below.
- **Composition:** the plane in the upper-right third, seen from behind-left and slightly above: both wings' top
  surfaces, the kingposts and overhang, the two helmets, the tail close to the lens at lower right (soft: the foreground
  layer, with the rudder twitching). Below and ahead, lower left: **the column as a long thread of dust on the road**,
  trucks as dots, the arroyo, the playa; ahead, the Sierra.
- **Motion:** the plane rocks and sinks 2 m and recovers in a thermal at local 70-100; the observer's helmet turns to
  look down over the side (a 2-cell swap or a 12-degree card turn); the lower-wingtip hoop skid trembles.
- **Action that reads:** on "[beat]" the plane's nose drops a little and it banks 8 degrees right toward the mountains,
  beginning to leave the column behind.
- **Sound:** the OX-5's uneven bark, wind in the wires (a thin whistle), fabric drumming; the column inaudible.

### s09_04: the lone biplane (7.5 s; the gag shot)

- **Arrives by:** a hard cut after the [beat]. **L3 ("They never caught him.") is spoken over the first 1.2 s of this
  shot**, then the 1.5 s hold with no narration and no music, then air for the cut out.
- **Camera:** 85 mm, f/8, on the ground on a low rise, 1.6 m up, looking north-west across the **empty** basin: the
  road's ruts running away with no one on them, stale dust lying in long thin smears and settling, long yucca shadows.
  **A slow push of 1.5 m and a 1-degree tilt up**, eased, still moving at the cut.
- **Foreground:** a yucca stalk at the right edge and bunch grass along the bottom, moving in the wind, soft.
- **Subject:** **the JN-3, alone, small (about 4 % of frame width), crossing the sky left to right at frame y 0.30-0.34**,
  wings catching the sun, rocking slightly, with its tiny shadow sliding over a far swell. It reaches frame x 0.70 by
  the end and is still flying.
- **Background:** the ranges, the cumulus shadows gone (a bare sky now), shimmer on the playa.
- **Nothing else moves except** grass, the settling dust and the hawk (very high, once). **No trucks, no riders, no
  tracks of anyone.**
- **Sound:** the engine far off and thin, wind, a grass rattle; the engine fades as it crosses. No music. Then the hard
  cut to the EXPL pins.

## 8. Card staging rules

- **Riders cross the frame in strict profile only** (the only mounted cells are E1 profile; mirrored for the other
  direction). No rider is ever shown toward or away from the lens unless Flow F2 arrives. s09_01 and s09_02 are framed
  so the road crosses the frame.
- **The mounted walk is a 4-beat cycle from 3 drawn cells:** check it in `sprite_tester.py`; the horse's legs must
  alternate (if the 3 cells give a hobble, build cells 4-6 with leg_guide as for the canal worker E1). Speed solved from
  the cycle so hooves don't slide: log it (about 1.7 m/s).
- **Clean the E1 sheet before cutting:** it has two stray dark leg fragments between the horses (paint them out).
- **Crowd rule:** every rider gets his own phase, a pace within +-6 %, a tint variant (hat and shirt +-5 %, three horse
  colours: bay, chestnut, dark brown; a grey for the guidon bearer), spacing jitter +-0.4 m, and 1 in 5 a different
  bedroll. Never two neighbours identical.
- Horses' hooves on the ground mesh (sample the terrain height under each card every frame); cards tilt with the slope
  across the arroyo.
- Drivers are `riding` cards parented to the truck and bounce with it; their hands meet the 3D wheel (record the grip
  point in set.json).
- Heads: FLOW_LOG says the cavalry concept is ~7.0 heads bare; run head_fix after cutting (target 7-7.5).
- No real person; no close face (the nearest rider is 9 m off, in profile, hat brim down).

## 9. Sprite needs against what exists

| Need | Have | Use / gap |
|---|---|---|
| Mounted trooper, walk, profile | `ep4_cavalry1916/sprite_ep4_cavalry1916_E1.jpg` (3 cells, ~500 px each at 2K: small) | The column. Cut at native resolution; clean the strays; leg_guide 4-6 if needed. At 9 m in s09_02 a 500 px card is about 45 % of frame height at 1080p: just enough. Don't go closer |
| Trooper standing / dismounted (x4 views) and driver (x2) | **only on the concept sheet** (`concept_ep4_cavalry1916.jpg`): not cut-ready turnarounds | Fallback cards for drivers (cut from the concept, hidden below the waist) |
| Seated driver at the wheel | none | **Flow F1** |
| Mounted trooper from behind / 3/4 behind | none | **Flow F2** (should): opens up a shot down the column |
| Pilot and observer, shoulders up | none | **Flow F3** (should); fallback helmet shapes on the model, plane kept 26 m+ away |
| Trooper looking up, shading his eyes | none | **Flow F4** (nice): s09_01's reaction. Fallback: card tilt |
| A 10th Cavalry trooper (Black), mounted, profile | none | **Flow F5** (should): the 10th was a third of the cavalry; one more rider drawing also breaks the clone look |

## 10. Flow needs

- **F1 (must) `ep4_cavalry1916` D_P1, seated driver:** three figures on #00FF00: a 1916 Army truck driver (OD shirt,
  breeches, leggings, cap with goggles pushed up) **seated**, hands forward gripping an **empty** steering-wheel grip at
  chest height, at 90 (profile) / 135 / 180 (from behind). "Seat not drawn, wheel not drawn, about 7.5 heads if
  standing, normal adult head".
- **F2 (should) mounted trooper, back views:** horse and rider walking away at 180 and at 157.5, 3 cells each, same scale
  as E1, text only (the E1 take 2 method: explicit size limits, no concept attached).
- **F3 (should) flier, shoulders up:** leather helmet, goggles, khaki collar, at 135 / 180 and one looking down to the
  left.
- **F4 (nice) trooper mounted, looking up, one hand shading the eyes,** profile.
- **F5 (should) mounted trooper of the 10th Cavalry, profile walk,** 3 cells, same kit.
- **F6 (should) plate `sv_truck_1916`:** flat side view of a Jeffery Quad with an open cab and a canvas tilt, no
  lettering, for proportions (the archival photo is oblique).

## 11. Render plan

As SET 11 section 10 (tasklist check; stills at 50 % / 32 samples; contact `set09_contact_r1.jpg` against the ch 4-5
bar and SET 11 r3; one detail round; motion at 50 %, 24 samples; mp4s to `C:\15minhistory_renders\ep4\previews\set09\`;
frames in `tests/ep4_preview/set09/`, deleted after ffprobe; `set09_animatic.mp4`). 864 frames.

Order: (1) the truck and the JN-3 as turntable stills against a grey sky, **plus a black-silhouette frame of each**,
checked against the archival photos; (2) a 48-frame dust test of one truck from the s09_01 lens (**the dust must pass
before the column is built**: NOTES_set04's puffs failed here); (3) terrain and plants; (4) s09_01, s09_04, then the rest.

## 12. Acceptance checklist

- [ ] Trucks: open cabs, no doors, solid tyres, canvas tilts, two makes distinguishable in silhouette; no closed 1930s
      cabs; no lettering.
- [ ] JN-3: upper-wing overhang with kingposts, two bays, tandem cockpits, nose radiator, two-blade wooden prop,
      wingtip hoop skids, straw-cream linen that glows when backlit. Matches the archival photo in silhouette.
- [ ] Dust is soft, layered and backlit; no ball clusters, no visible card discs; it drifts north-east and thins.
- [ ] Heat shimmer only on the far band; the mountains hold still.
- [ ] Terrain is hand-sculpted with relief; plants are Chihuahuan (no saguaro); the road has ruts and tracks.
- [ ] Riders in profile only, legs alternating, hooves on the ground, no slide, never in sync, three horse colours.
- [ ] A slow move, three depth layers and a silhouette or low angle in every shot.
- [ ] s09_04: nobody on the ground; one plane; dust settling; 1.5 s of clean hold after the line.
- [ ] No real person, no close face.

## 13. Sources

- NARA *Prologue*, "The United States Armed Forces and the Mexican Punitive Expedition", parts 1 and 2:
  https://www.archives.gov/publications/prologue/1997/fall/mexican-punitive-expedition-1.html ;
  https://www.archives.gov/publications/prologue/1997/winter/mexican-punitive-expedition-2.html (saved:
  `research/sources/ep4_nara_prologue_punitive_expedition.txt`): eight airplanes, truck companies, the truck shortage.
- U.S. Army, "Army Aviation's pursuit of Pancho Villa full of lessons": https://www.army.mil/article/195658 (eight JN-3s,
  11 pilots, underpowered, most wrecked); "Flying Down Mexico Way": https://www.army.mil/article/35655 ; U.S. Army,
  https://www.army.mil/article/97537 (Foulois reached Columbus March 15 with eight JN-3s, ten trucks, six motorcycles).
- Smithsonian *Air & Space*, "The First Air Force Mission":
  https://www.smithsonianmag.com/air-space-magazine/the-first-air-force-mission-55247737/ (Casas Grandes March 19; all
  planes gone by the end of April).
- Trucks: U.S. Army, "Long distance logistics: The Mexican Expedition", https://www.army.mil/article/146963 ; Wikipedia,
  "Jeffery Quad", https://en.wikipedia.org/wiki/Jeffery_Quad ; Detroit Public Library, "Convoy of White trucks near Ojo
  Frederico, Mexico", https://digitalcollections.detroitpubliclibrary.org/islandora/object/islandora%3A202213 .
- NPS, Columbus and Camp Furlong (saved: `ep4_nps_columbus.txt`).
- **Not verified from a source (from memory):** the JN-3's exact dimensions; the red star on the rudders; which cavalry
  regiments were in which column; truck speeds. Check the JN-3 against the archival photo and a museum drawing before
  modelling.

## 14. Open questions for Ellis (none block the build)

1. **Q1 The 10th Cavalry.** Add a Black trooper drawing (Flow F5) so the column shows the Buffalo Soldiers? The spec
   assumes yes if the Flow slot exists.
2. **Q2 The rudder star.** Plain rudder (this spec), or the red star if a photo confirms it?
