# CH1011 build spec: Balangiga, Sept 1901 and Batangas, Dec 1901 (Ep 3 ch 10-11)

Dec 1, 2026, Fable scene planner. For the Opus builder and the Fable reviewer. Supersedes `ch1011_SHOTS.md` where the
two differ (the differences are listed in section 0). Facts: `../research_v2/FACTS_ch1011.md`. Timings are from the
recorded takes (`public/audio/ch10_back_to_balangiga.words.json`, `ch11_the_howling_wilderness.words.json`), in seconds of
each chapter's WAV; frames are 24 fps, local to the shot. Every shot is rendered with **24 extra frames of handle at each
end** beyond the in/out given here.

Files to write (render repo, don't commit): `ep3/blender/balangiga.py` gets a `CH10=1` dressing flag and new CAMs (don't
break the cold open: every change sits behind `CH10`); new `ep3/blender/batangas.py`; `ep3/blender/ch1011_edit.py` (the
shot list below); `ep3/blender/animatic_ch1011.py`; log `ep3/blender/NOTES_ch1011.md`.

## 0. What changed from the shot plan, and why (read first)

1. **The bell lowering (B7) is inside the belfry, down through a floor opening,** not out of the west arch seen from the
   ground. Reasons: the crack contract in `ch12_SHOTS.md` fixes the right half as an interior at 1.7 m, 15 degrees down;
   two shots of one event can't show two methods; and cards seen from 11 m below read as cut-outs. The hero 16:9 shot and
   the crack half are two renders of **one** staging. Plate P4 is a mood reference only.
2. **The breakfast shot (B4) can't be the ch 1 render reused.** The ch 1 clip is 6.2 s with the bell already ringing; the
   recorded line needs 12.5 s with the bell silent until "rings". It's a re-render on the same camera line, same dressing,
   light and cells, with a longer lead-in (section 3, B4).
3. **Sprite facts differ from the shot plan and the task note.** Checked in `set.json` and the coverage sheets:
   - `bal_man`: **pa = sweeping, one pose at 0 / 45 / 90, no cycle.** pb = seated (pb1-3 front 0 / 20 / 45, pb4-6 behind
     135 / 160 / 180). pc = a 3-frame run at ~75 only. No stands, no walks, no basket carry.
   - `us_c9`: pf = rope pull, hands overhead (pf3 at 35, pf1 at 140, pf2 at 180; fists recorded for pf1 and pf3 only).
     pg = reading a pass, rifle slung (0 / 45 / 90). pe = rifle at order arms (0 / 15 / 45 / 90 / 140 / 180). Stands and
     walks carry **no rifle**.
   - `ba_man`: pa1 (0) reads his pass, pa2 (40) holds it at the chest, pa3 (90) holds it out. Walks at 45 and 90 only.
   - `ba_woman`: stands at 145 / 180 only; walk at 45 with a bundle on her head (4 frames); walk at 90 **carrying the
     child** (3 frames). `ba_child`: a profile walk only.
4. **The Ep 2 carabao has no walk rig** (`ph_town.py carabao()`: fixed leg cylinders; only head, ears and tail pivot).
   The walking carabao is new work (section 2B).
5. **B1 is two shots** (the arrival, then the beach): the recorded line runs 11.7 s and "closing the harbor" needs a picture.
6. **The black after B5 is 5.0 s** at the recorded pace, not 1 s: the casualty count plays over it. Flag for Ellis.
7. **The Batangas cameras sit inside the line, south of the road, looking north along the posts,** in all three shots, so
   "into town" is always left to right and the line splits the frame.

## 1. Intent

- **Ch 10:** the cold open's square again, with what the viewer didn't know: men baking on the ground beside two small
  tents, a town sweeping under rifles. Recognition and discomfort, no verdict. Then the same breakfast, a far tree line,
  black, ash, and the bell that rang in ch 1 going down a hole in the floor, silent.
- **Ch 11:** a row of white posts. By day people walk across it with everything they own and a paper is read. At dusk
  the same row, one side empty, one side packed. The horror is how little is there.
- Nothing violent is on screen at any frame.

## 2. The sets

### 2A. Balangiga (existing `balangiga.py`; coordinates as that file: +x east to the sea, +y north, z up)

Existing and unchanged: church (facade x 20), tower x 20..26.8, y -12.8..-6, belfry floor `BF` = 11.0, interior
x 20.85..25.95, y -11.95..-6.85, arches 1.6 m wide, sill 0.9, springing 2.45; tribunal x -15..3, y 18..26; flagpole
(-4, 0), 12.5 m; huts and mess tables south-west; breakfast camera `BK_CAM` (-38, -28, 1.5) aiming `BK_AIM` (10, -4.5, 5.2).

**New LOOK `hot`** (B1-B3; copy `afternoon`, then): sun direction (0.5, 0.3, -0.8) (about 2:30 pm, high in the
south-west), energy 4.2, colour (1.0, 0.9, 0.74), sun angle 2 degrees; shadows short, hard, blue-violet (#6f7896 in
the fill); sky pale and hazy, horizon bleached. The feeling is heat with no shade. B4-B5 use `dawn` exactly as ch 1.
B6-B7 use `grey`.

**CH10 dressing, afternoon (ERA=1901, LOOK=hot):**
- **Two Sibley tents, 3D.** A true cone (no wall: ignore the plates' bell-tent walls): base 5.5 m, apex 3.7 m, 16 flat
  gores with a seam ridge on each, pale canvas (#e6dcc4, gores alternating +/-4 % value), a soot-grey iron cap ring 0.3 m
  wide at the apex with the pole end showing, a door flap pinned open 1.0 m wide on the west side showing dark inside,
  the skirt staked by 16 pegs with short loops, mud splash and a damp band 0.3 m up the skirt, two patches, a sag between
  pegs. Centres **T1 (-10.2, 5.7)** and **T2 (-7.6, -1.8)** (4 m clear of the flagpole).
- **The held men:** section 5.
- **Nothing to eat or drink** anywhere near them: no pails, cups or baskets within 15 m of the mass.
- **The sweepers' street** at the square's south-west edge, x -30..-18, y -24..-18, running east-west: packed earth with
  **broom fans** (arcs of fine parallel scratches, decal strips 1.2 m wide, lighter than the dirt), 4 brush piles 0.6-0.9 m
  high (cut banana and palm fronds, grey-green going brown), 6 flat bilao baskets and 3 deep baskets of cut brush on
  the ground, leaf litter (300 small flat quads) thick ahead of the brooms and absent behind them, stumps of cut banana
  plants beside two houses (pale cut discs). Thatched stilt houses both sides (existing `nipa_hut`), each with a ladder,
  a water jar, a hanging mat. **No bolo anywhere.**
- **Rice (optional, default OFF, env `RICE=1`):** far east end of that street, a low heap of split sacks with one thin
  grey smoke thread. Ellis decides.
- Flag on the pole lifting in a light wind; the rope tapping.

**CH10 dressing, the day after (ERA=1901_empty, LOOK=grey, CAM=after10):** the existing scorch kit, plus:
- The tents gone: two flattened canvas shapes at T1 and T2 (crumpled low meshes, 0.15-0.4 m high, ash-grey edges).
- Burned houses round the square: black stilts standing, a few leaning, roof frames fallen, ash mounds with 6-8 thin
  smoke threads (lean all one way, downwind = north-west), 2 dull ember glows.
- Church: `streak_mat` soot rising from the door arch, both facade windows, the round window and along the eaves; the
  roof ridge broken in two places with smoke seeping; the door a dark hole.
- The flag still up, hanging. Ash drift: 250 pale flecks crossing low, slow.
- **No bodies, no graves, no mounds, no crosses.** No people (not even far).

**CH10 belfry for the lowering (ERA=1901_empty scorch + CH10=1, LOOK=grey):**
- Bells: **b1889 on the tackle** (the lowered bell); **b1895 still hanging** on its headstock in the physical east
  arch (code key 'S'), dulled with soot; **b1853 gone** from the north arch (bare headstock, straps hanging open, as
  the empty set). The south arch (b1889's) has its bare headstock and open straps. Lever ropes cut and frayed, as
  `belfry_empty`.
- **Floor opening** centred **H = (23.97, -8.94)**: three planks cut out, x 23.12..24.82, y -9.70..-8.18 (1.70 x 1.52 m).
  Saw-pale cut ends, nail holes, two joists exposed 0.9 m apart running north-south with the bell passing between them,
  the shaft below near-black with a faint grey slit of light 6 m down. The three lifted plank lengths stacked askew on
  the floor at about (22.3, -10.3), 0.2 m high: the soft foreground of the crack half.
- **Tackle:** a rope strop round the ceiling joist at y = -8.94, hanging to a **wooden double block** (cheeks 0.28 m,
  two sheaves) whose sheave axis is at **BF + 2.6** directly over H. Two hemp falls (radius 2.2 cm, the three-lobe lay of
  `soft_rope`) run from the bell's crown loops up through the block, 6 cm apart (they read as one doubled line), then
  down and outward to the two haulers' fists. Behind each hauler a 3D coil of slack on the floor (5 turns, 0.5 m across).
- Surfaces: the coursed warm stone under soot streaks (existing), ash drifts in the corners, charred beam ends, fallen
  thatch char on the floor, bird droppings on the sills.
- Light: grey sky through the arches; add a cold area light just outside the **east** arch (colour (0.80, 0.88, 1.0),
  sized to the arch) so the bell and the far hauler take a cold key from frame right, and a weak warm-grey bounce off
  the floor. The `belfry_volume` haze on (add the new CAMs to its list), one soft shaft from the east arch. Outside:
  smoke threads from the town drifting past the arches, slow.

### 2B. Batangas, a town's edge (new `batangas.py`; +x east = into town, +y north, z up, ground 0)

One build, two LOOKs (`morning`, `dusk`), switch `ZONE=0/1` for the dusk dressing.

- **The road** along y = 0, x -200..+200: 5 m wide, widening to 6.5 m for 12 m either side of the line. Pale dust
  (#d9c79d), two darker wheel ruts 1.4 m apart, a cropped grass crown, hoof pocks, dung, a shallow ditch each side with
  dry grass. It rises 0.25 m above the fields.
- **The line of posts** along **x = 0**, y from -64 to +64, one every 4 m, **none on the road** (the posts at y = -4 and
  y = +4 flank it). The line runs **across** the road (plate P5 drew them along it: ignore). Each post: hewn hardwood
  0.14 m square, 1.10 m tall (+/-0.05), four-way bevelled top, whitewashed: brush streaks, wood showing on the arrises,
  a mud-splash band 0.2 m up, a hairline check crack, a lean of 1-3 degrees each its own way. No signs, no wire, no rail,
  no gate, no sentry box (T18).
- **Outside (x < 0):** dry rice stubble in rows (tufted cards 0.15 m, straw-gold), low paddy dikes every 20 m, a
  footpath on one dike from (-45, 30) to the road at (-6, 3), a stand of sugar cane at x -40..-18, y 14..40 (2.5 m,
  leaves moving), two carabao wallows dried to cracked mud.
- **Inside (x > 0), morning:** fallow ground and stubble, 3 new lean-tos going up near (8, 10), bamboo poles stacked,
  one family's cart parked at (10, -9). Nipa houses on stilts north of the road at (9, 14), (15, 23), (11, 35), (23, 41),
  (30, 18), each with sawali walls in a woven two-tone pattern, a ladder, a banana clump, a fence of split bamboo;
  coconut palms 9-12 m among them. Beyond, 2 bahay na bato (stone ground floor, wooden upper floor with capiz-grid
  windows, tile roof) at (48, 95) and (70, 120) and the **stone church tower** at (60, 140), 20 m tall, square, weathered.
- **Background:** a tree line at y = 180, a long blue-green ridge 900 m north, a higher mass to the north-west.
  **2-3 thin far smoke columns beyond the ridge** to the north-north-west (Z1 and Z2 only), leaning east.
- **LOOK morning** (about 8:30, dry season): sun from the east-south-east at 28 degrees, direction (-0.78, 0.42, -0.47),
  warm (1.0, 0.9, 0.72), energy 3.4. From the cameras it lights the scene from the right rear, and **every post throws a
  2 m shadow up-left across the stubble: the "ladder" of shadows is part of the picture.** Shadows blue-grey (#7c88a0).
  Pale gold dust haze, bleached horizon, dust hanging knee-high over the road where carts have passed.
- **LOOK dusk** (the sun down behind the north-west mass): no sun lamp; sky a dull orange band low on the left grading to
  slate blue up and right; ambient blue (#4a5a78); every warm note is a fire. A flat haze layer of cooking smoke at
  1.5-3 m over the inside ground (a noise-alpha sheet plus the volume), catching fire glow from below.
- **ZONE=1 dusk dressing (inside only, x 1.5..60, both sides of the road, right up to the posts):** about 45 lean-tos
  (bamboo poles, one sloped roof of nipa or a woven mat, some walled with a mat on one side, 2.2-3 m wide, each differing
  in pitch and patching), 14 parked carts tipped on their shafts and hung with mats as walls, 9 tethered carabao lying or
  standing (the static Ep 2 model, heads and tails alive), bundles, jars, hen baskets, rolled mats, washing on a line,
  **30 three-stone cooking fires** (emissive, flicker on twos, a point light each, one thin smoke thread each rising into
  the haze layer). Paths between shelters barely 1 m wide. The houses beyond lost in the haze. **Outside the line:
  nothing new. The road outside is empty, the stubble grey-blue, the footpath empty.**
- **The carabao that walks** (`carabao_walk()`, copy the Ep 2 model into batangas.py and re-leg it): each leg two
  segments on a shoulder/hip pivot and a knee/hock pivot. Walk = lateral sequence (LH, LF, RH, RF, quarter-cycle
  offsets), stride 1.10 m, so at **0.70 m/s the cycle is 1.57 s**; upper leg swings +/-16 degrees, lower leg folds 25
  degrees on the lift; the head nods 4 degrees twice per cycle, the hump rolls 1.5 degrees, tail swish and ear flick
  from the Ep 2 life pass. **Stance feet must not slide:** drive leg angles from distance travelled, not from time.
  3D animals move on ones. A dust puff (2-3 soft discs, 8 frames) at each hoof strike.
- **The hero cart** (new model, 3D): two solid plank wheels 1.25 m across with iron tyres and a wobble of 1.5 degrees,
  **rotation locked to travel** (angle = distance / 0.625); bamboo-pole bed 2.4 x 1.3 m, slatted bamboo sides 0.5 m; two
  shafts 2.6 m to a wooden neck yoke on the hump; a nose rope from the carabao's nose ring looped over the near horn and
  tied off on the near shaft. Load, built up above the sides to 1.9 m: 5 sacks of palay, 2 flat baskets of rice, 3 rolled
  sleeping mats, 4 clay pots, a wooden chest, a bamboo hen coop with 3 hens (heads bob), **two sawali wall panels and a
  thatch section of the family's house lashed upright at the back**, a trussed pig lying in a bamboo cage (an ear
  twitches). Everything lashed with visible cord. The load sways 1 degree with the wheel wobble.
- Two more carts for the distance (one with an arched hood of woven mat, one drawn by a pair as in the Brill photograph).

## 3. The shots

Edit list (chapter WAV seconds; local frame 0 = the in-point):

| Shot | CAM | Era / LOOK | In | Out | Frames | VO it carries (start-end) |
|---|---|---|---|---|---|---|
| B1a | arrive10 | 1901 / hot | 15.50 | 20.80 | 127 | "Now go back to Balangiga ... September of 1901," 15.96-20.6 |
| B1b | beach10 | 1901 / hot | 20.80 | 27.85 | 169 | "and seventy-four American soldiers ... guerrillas." 20.88-27.7 |
| B2 | tents10 | 1901 / hot | 27.85 | 35.90 | 193 | "Captain Thomas Connell ... without food." 27.96-35.75 |
| B3 | sweep10 | 1901 / hot | 35.90 | 42.00 | 146 | "According to ... Rolando Borrinaga ... the town's rice." 35.96-41.85 |
| B4 | breakfast10 | 1901 / dawn | 42.00 | 54.50 | 300 | "At about six-thirty ... a church bell rings. [beat] This is where we started." 42.08-54.35 |
| B5 | forest10 | 1901 / dawn | 54.50 | 56.95 | 59 | "Fighters came out of the forest and the church," 54.58-56.9 |
| (black) | - | - | 56.95 | 61.95 | 120 | "and forty-eight ... twenty-eight attackers." 56.98-61.85 |
| B6 | after10 | 1901_empty / grey | 61.95 | 66.45 | 108 | "The next day ... burned the town." 62.16-66.35 |
| B7 | lower10 | 1901_empty+CH10 / grey | 66.45 | 72.70 | 150 | "Within three weeks ... the church bells." 66.56-71.04, logo click 71.2 |
| B7x | crackR | same | (ch 12) | | 192 | the crack's right half: "In the Philippines, Americans did it to their allies." |
| Z1 | line | batangas / morning | 20.90 | 28.85 | 191 | "In the province of Batangas ... December of 1901." 21.14-28.75 |
| Z2 | pass | batangas / morning | 28.85 | 37.30 | 203 | "Bell ordered country people ... in his orders." 29.06-36.9 |
| Z3 | dusk | batangas / dusk, ZONE=1 | 37.50 | 46.40 | 214 | "Inside the zones ... disease spread." 37.78-43.0; "Moving country people ... has a name." 43.16-46.2 |

All cameras: rig empty + aim empty (the aim is the DOF focus object), Bezier keys, no dead stops (every move keeps at
least 2 % of its speed to the last frame), motion blur on, cards stepped on twos, 3D on ones.

### B1a `arrive10`: the descent into the square
- 28 mm. Rig from (78, -84, 52) to (40, -44, 13); aim from the flag's head (-4, 0, 11) to (-6, 1, 3). The move enters
  fast (it continues the map's dive) and eases out over the whole shot; at the out-point it is still creeping.
- Frame at the end: sea and beach canoes low right, the church and tower right of centre, the flag centre, **the two
  white cones small and bright on the open square** left of centre, the dark mass of seated men round them.
- Soft foreground: at frames 95-127 two palm crowns pass the lens left and right (fronds 2-3 m from the camera, blurred):
  a soft wipe that B1b cuts out of.
- Life: surf lines, flag, 3 gulls, heat shimmer off (don't fake it). No smoke.

### B1b `beach10`: the closed harbor
- 50 mm, 1.1 m high, on the beach among the drawn-up outrigger canoes, looking north-north-east along the shore; a slow
  truck left of 0.8 m over the shot. Aim and focus on the sentry.
- **Subject:** one sentry (`us_c9` **pe3**, order arms, profile) standing at the tide line 9 m away, facing the sea,
  about 40 % of frame height. Hulls turned over on the sand, paddles gone, a fishing net dry on poles, **the water empty
  to the horizon** (no sail, no canoe).
- Soft foreground: an outrigger float and its bamboo boom, 0.8 m from the lens, lower left, sliding right as the camera
  trucks.
- Life: small surf, the net lifting, a crab-sized shadow of a gull crossing the sand at frames 60-90. The sentry: one
  weight shift, **pe3 to pe4 is not allowed** (a 50 degree jump); keep pe3 and give him the breath bob only.
- A second soldier 45 m up the beach walking away (`us_c9` fa walk; unarmed cells are fine at 35 px).

### B2 `tents10`: the held men (hero)
- 35 mm, 0.90 m high (the seated men's eye level). Rig from **(-27.0, 3.6, 0.9)** to **(-27.0, 2.4, 0.9)** (a 1.2 m
  truck to camera right), heading about 5 degrees south of east, eased, with the last 30 frames still drifting.
- **Frame (check at the mid frame):** T1 across 7-41 % of the width, T2 across 54-79 %, the **flagpole rising between
  the two cones** at about 54 % with the flag in the top fifth of the frame, the tower's belfry above T2 at about 66 %,
  the church roofline right, the tribunal's corner far left. This is the breakfast shot's flag and tower seen from the
  other side of the square.
- Between the lens and the tents: the mass of seated men, from 3 m out to the tents' skirts (section 5).
- **Guards:** G1 (`us_c9` **pe4**, 140, rifle at order arms) 6.5 m from the lens at 22 % of the width, his back
  three-quarters to us, sharp at the start. G2 (**pe1**, facing us) beyond the mass between the tents at 47 %, 15 m.
- **Focus:** on G1 for frames 0-110, then a rack over 30 frames to the faces of the third row (8 m), held to the end.
  f/2.8.
- **Soft foreground:** one seated man 0.9 m from the lens, lower right, back to us (**pb6**), **a locked card** (fixed
  orientation square to the mid-truck view, fixed cell, no picker), fully soft; the truck slides him out of frame right
  by frame 150. A second locked soft card (**pb5**) enters lower left at frame 120.
- Life (on twos): section 5. The flag lifts twice. The tent canvas breathes (a 2 cm ripple on two gores each). Heat:
  the short hard shadow under every man.

### B3 `sweep10`: forced labor
- 50 mm, 1.6 m. Camera at the street's west end looking east down it: rig from (-32.5, -21.6, 1.6) pushing 0.5 m east.
  Aim on the nearest sweeper. f/2.8.
- **Soft foreground (left third):** the watching soldier, `us_c9` **pe4** (140, order arms) 1.3 m from the lens, a
  locked card, cut at the thigh by the frame bottom, his hat brim at 85 % of frame height. (No slung-rifle or
  hands-on-hips cell exists.)
- **Sweepers (5), all `bal_man` pa, in place** (they have no walk): S1 at 6 m (pa2, 45, facing down-street toward us
  and right), S2 at 8.5 m (pa3 mirrored, profile facing left), S3 at 11 m (pa1, facing us), S4 at 14 m (pa2 mirrored),
  S5 at 18 m (pa3). Stagger them across the street's width; none overlapping another at the mid frame. Their staging is
  in section 4C.
- A second soldier (`us_c9` **pe2**, 45, order arms) standing in a house's shade at 16 m, right side.
- The DESK card ROLANDO BORRINAGA comps over the lower right third: keep that area free of the hero sweeper.
- Crosses frame: dust pulses from the brooms drifting left; a hen walking out from under a house at frames 40-110.

### B4 `breakfast10`: "This is where we started"
- The ch 1 `breakfast` shot re-rendered longer: **same lens (50 mm), height, aim, dressing, LOOK=dawn, the same soldier
  cells at the same places, the same soft foreground soldier.** Rig from `BK_CAM - 0.30 d` to `BK_CAM + 0.42 d`
  (d = the unit vector to `BK_AIM`) over 300 frames, eased, so the framing over the last 6 s matches ch 1's.
- **The bell is at rest until frame 232** (no swing, no strike, lever rope still). First strike **frame 232** (51.66 s,
  on "rings"), then the ch 1 swing (period 1.3 s, amplitude 38 degrees, a strike every 0.65 s).
- `soldier_look`: **pb1 until frame 240, pb2 at 240, pb3 at 260** (the ch 1 spacing: the cup comes down, he looks up at
  the tower). Two other seated men stop moving at 244 and 250 (hold their cell; before that they breathe).
- Birds: the hut birds lift at frame 236.
- Hold through "This is where we started." (53.0-54.35). **Hard cut at frame 300** to B5, the bell mid-swing.
- Match test: put frame 250 beside the ch 1 breakfast frame at its cup-lowered beat: flag, hut, tables, tower and the
  soldier must sit within 2 % of the frame of each other.

### B5 `forest10`: the tree line
- 85 mm, locked off with a 0.1 degree drift, from a house roof at the town's south-west edge: camera (-41, -33, 4.2)
  looking west-north-west **along** the forest edge, so the trees fill the left 55 % and the background, and the cleared
  ground runs across the right. Deep focus (f/11), dawn mist, low gold light from behind the camera.
- **Soft foreground:** a thatched ridge and a bamboo finial across the bottom fifth, 1.5 m from the lens, blurred
  (shorten the focus range for this layer only: place it nearer than the hyperfocal limit and accept the blur).
- **Runners:** 14 `bal_man` **pc** cards, 75-95 m away, 45-55 px tall at full HD. Because the only run cells are at ~75
  (near profile), they run **across** the frame, left to right and slightly toward us, at 5 m/s, the 3 frames on twos.
  Three clumps break out of the thicket at frames 8, 20 and 31 (5, 6 and 3 figures), each figure offset 2-5 frames,
  sizes +/-5 %, starting hidden behind trunks and brush cards so nobody pops on. Empty hands (as drawn). **By frame 59
  the nearest is still 60 m from any house and none has left the cleared ground.**
- Mist: two alpha sheets drifting right. 6 birds going up off the tree line at frame 4.
- **Hard cut to black at frame 59.** No fade.

### B6 `after10`: the next day
- 28 mm, 1.8 m, a push of 1.6 m toward the church: rig from (-21, 3, 1.8) heading east, aim on the church door (19, 0, 2).
- Frame: the flattened canvas of T1 left, the flagpole and limp flag centre-left, the soot-streaked facade centre-right,
  the tower right, burned stilts and smoke threads round the edges, the sky two-thirds grey.
- **Soft foreground:** a charred house post with a hanging strip of burned matting, 0.7 m from the lens, right edge,
  sliding out as the camera pushes.
- Life: smoke threads all leaning north-west, ash flecks crossing left, the flag barely stirring, one ember pulse.
  **No people.**
- Cut out on motion: a smoke veil crosses the lens over the last 10 frames (B7 opens through smoke at the arch).

### B7 `lower10` (hero, 16:9) and B7x `crackR` (portrait half): one staging, two renders

Top view of the belfry (interior 5.1 m square; N up; the camera looks north-east):

```
            N arch (b1853 gone: bare headstock)
   +----------------[   ]----------------+
   |                                     |
   |                  W* (watcher, opt.) |
   |             +------+                |
   |             |  H   |   A  (pf3m)   [ E arch: b1895 still
   |             | bell |  far hauler   [  hanging, cold light
   |             +------+               [  comes in here
   |   planks          \   B (pf1m)      |
   |   (soft fg)        \  near hauler,  |
   |  CAM                  soft          |
   +----------------[   ]----------------+
            S arch (b1889's, now bare)
   block: BF + 2.6 over H.  Falls: block -> A's fists, block -> B's fists.
```

- **Camera position (both renders):** (21.25, -11.55, BF + 1.70), in the room's south-west corner; heading 38.6 degrees
  north of east (so H sits 5.4 degrees left of the axis).
- **Figures** (all `us_c9`, the 11th Infantry wore the same kit):
  - **A, the far hauler:** cell **pf3n mirrored** (three-quarter front, facing image-left, leaning back to the right,
    fists overhead). Feet at about (25.45, -8.80); his fists land near (25.30, -8.83, BF + 1.32). The east arch and the
    hanging b1895 are behind him: he is rim-lit cold. On screen about 60-72 % of the half-frame's width.
  - **B, the near hauler:** cell **pf1n mirrored** (three-quarter back, facing image-left and away). Fists near
    (23.85, -10.14, BF + 1.48), 2.9 m from the lens: large, cropped by the right edge and the bottom, **soft** (he is the
    soft foreground of the hero frame). His fists at about 80 % of the half-frame's width.
  - **W, the man at the opening (optional today):** cell **ta1**, standing on the far side of the opening on the lens's
    line through the bell, at about (24.8, -8.1). The bell hides him at the start and **uncovers his head and shoulders
    as it sinks**. If he reads as a mannequin in the motion preview, cut him and say so.
- **B7 `lower10`, 16:9, 35 mm, 150 frames:** same position and heading; the rig pushes 0.3 m toward H; the aim empty is
  parented 0.45 m above the bell's lip, so the camera **tilts down with the bell**, from about +4 degrees to -15.
  - Start (frame 0, through thinning smoke): the block, strop and the doubled line at the top, the bell just below it
    (lip at BF + 1.55), the bare north headstock at the far left edge, b1895 in its arch behind A.
  - End (frame 132): the bell's lip at BF + 0.25 over the opening; the three states read left to right: **a bell gone,
    a bell going, a bell still hanging.**
  - The bell's descent is one eased move, 0.24 m/s at its fastest, and still creeping (2 cm/s) at frame 150 for the logo
    click at 71.2 s (frame 114). f/2.8, focus on the bell.
- **B7x `crackR`, portrait half-frame, 192 frames:** render **1056 x 1080**, vertical field of view = a 1920 x 1080
  frame's at 35 mm (32.3 degrees), pitch **15 degrees down**, locked off with a 2 % push. The 10 % bleed is on the
  **left (inner)** edge: keep nothing that matters in the left 96 px.
  - **The bell in the inner (left) third:** its axis at 33 % of the width, the mouth about 32 % of the width.
  - **The lip at 55 % of frame height at frame 0, 30 % at frame 96** (4 s, eased; about BF + 0.81 to BF + 0.22: tune the
    heights to hit the percentages, the percentages are the contract), then a slow tail to about 23 % by frame 192 (the
    lip entering the opening). It never stops.
  - On screen each fall drops **toward the outer (right) edge at 50-60 degrees from horizontal**, the cold light comes
    from the outer right (the east arch), the stacked planks sit soft in the lower left corner, B is cropped by the
    right edge.
- Staging of the ropes and hands: section 4A.

### Z1 `line`: one post, then the line
- 35 mm, 1.0 m high, inside the line and south of the road, looking north along the posts. Rig from **(0.17, -12.8, 1.0)**
  to **(2.17, -12.6, 1.0)** (a 2 m truck to camera right); heading 6 degrees east of north; eased; still drifting at the
  out-point.
- **Start:** the post at (0, -12) fills the left-centre of the frame, 0.8 m from the lens, **in focus**: brush streaks,
  the bevel, the crack. Everything beyond is soft colour.
- **Frames 40-90:** the post slides out left; **rack focus** (over 36 frames) to the sentry at the road, 11.5 m off.
- **End frame (frame 191, this is also Z3's start frame):** the posts recede up the left-centre of the frame to the
  road, cross it and climb the rise beyond, **their shadows laddering up-left**; left of them open stubble, the footpath,
  the cane; right of them the fallow ground, the new lean-tos, the first houses and palms, the church tower small at the
  right edge; the ridge and the far smoke columns top left.
- Subject at the road: the sentry (`us_c9` **pg3 mirrored**, profile facing left/west, reading a pass, rifle slung) at
  (0.6, -1.6); a villager (`ba_man` **s090**, facing him) at (-0.6, -1.6). They stand about 26 % of frame height.
- Soft foreground after the post leaves: stubble tufts along the bottom edge, 0.6 m from the lens, and the next post
  (0, -8) as a mid-ground anchor.
- Crosses frame: section 5 (the road and the footpath).

### Z2 `pass`: the paper at the line
- 50 mm, 1.5 m, rig from **(0.4, -8.5, 1.5)** pushing 0.4 m north; heading due north; pitch about 3 degrees down.

```
   west (outside)        x = 0         east (inside, town)
   ------------------------+------------------------------  y = +3  road edge
        cart lane:  [carabao]==[cart] ->    woman+child ->   y = +0.9
   ................................................ road centre
     Q3    Q2     F  (paper)  S                               y = -1.6
    pa1   pa2   s090    |    pg3m
   ------------------------+------------------------------  y = -3  road edge
                         post (0,-4)   <- soft, centre foreground
                           |
                          CAM (0.4,-8.5) looking north
```

- **Frame:** the sentry S right of centre facing left, the farmer F left of centre facing right, each about 60 % of
  frame height; **the white post at (0, -4) soft in the centre foreground, its top at their hip height, the paper
  directly above it**, between the two men. The line runs between them.
- **Focus:** on the paper, frames 0-88 (f/2.8). **Rack frames 88-112** (on "with their rice and animals", 32.5 s) to the
  cart on the far lane. Hold on the cart to the end.
- Soft foreground: the post (throughout).
- Staging: section 4B.

### Z3 `dusk`: the same line
- 50 mm, 1.2 m. **Starts on Z1's end position** (2.17, -12.6), same heading, and drifts 1.0 m further to camera right
  over the shot (the same direction as Z1), still drifting at the out-point. Focus held on the crowd at 10-14 m (f/2.8).
- **Frame:** the post line now splits the picture: **left of it (about 35 %) the empty road, grey-blue stubble and
  the orange band of sky; right of it shelters, carts, people and fire points packed to the posts**, the haze layer
  glowing. The sentry (`us_c9` **pe3 mirrored**, order arms, facing west) a dark shape at the road.
- **The woman with the child:** `ba_woman` **ea** (profile, carrying the child), a locked card, walks **left to right**
  1.9-2.3 m from the lens, entering at frame 52, leaving at frame 128 (on "and disease spread", 41.8-43.0 s = frames
  103-132). Soft, dusk-dark, one warm edge from a fire. Staging: section 4D.
- **End, frames 150-214:** the drift has carried the frame so the empty road outside holds the left half; the fires
  flicker; nothing else moves on the left. This hold carries "Moving country people into guarded zones has a name."
- Soft foreground: the woman, then the mat edge of a lean-to at the right edge from frame 120.

## 4. Staging the actions

### 4A. The ropes and the fists (B7, B7x)

The cold open's method, unchanged (`balangiga.py` round 4, `ep3/tools/officer_rope_cells.py`):
1. Cards A and B are **forced to the n cells** (pf3n, pf1n: the drawn rope above the fists is already erased) by
   patching their cell tables in memory, as the officer's were. Cards A and B are **locked** (no bearing picker): the
   camera barely moves and a crossfade would break the fist point.
2. Fist pixels (set.json `fist`, y down, in the unmirrored cell): **pf1 (213, 74) in a 270 px wide cell; pf3 (205, 66)
   in a 307 px wide cell.** Mirrored, x becomes width - 1 - x: **pf1m (56, 74), pf3m (101, 66).** pf2 has no fist point
   and is not used.
3. After the cards are installed, a pre-pass steps every frame, maps each fist pixel through the card's matrix to the
   world, and pushes the point 7 cm further along the view ray. **Each fall's lower end is that point**, so the drawn
   fist covers the rope's end. Rope radius 2.2 cm.
4. Upper ends: the two sheaves of the block (BF + 2.6 over H). From the sheaves the two falls drop 6 cm apart to the
   bell's crown loops. The bell hangs on them: its top follows the animation curve, the falls stay straight and taut
   (sag 0, no sway on the vertical part; the bell turns 8 degrees about its axis over the shot and swings less than
   1 degree).
5. **Paying out:** the fists don't climb the rope. The rope **runs through the hands**: scroll the lay (the twist
   pattern) of each block-to-fist span toward the block at the bell's speed, frame by frame, and stop it when the bell
   stops (it doesn't). The floor coils behind A and B lose one turn each over the shot.
6. **The haulers' bodies** (cards on twos): each takes the weight and eases in a 1.6 s rhythm: the card leans back 1.5
   degrees about its feet and returns, A and B half a cycle apart, with a 1 cm dip on the ease. The pre-pass in step 3
   runs per frame, so the rope ends stay in the fists through the lean. No other motion.
7. **What the camera hides:** the block is out of the crack frame (above the top edge), so only the diagonal falls and
   the doubled vertical line read; B is soft and cropped, so the 15-20 degree gap between his drawn arms and the true rope
   direction doesn't read; the tails below the hands are the drawn ones.
8. **No one touches the bell.** No 3D hands, arms or gloves anywhere.

Frame beats, `crackR` (B7 hero uses the same beats scaled to its descent):

| Frame | Bell | A (far) | B (near) | Rope |
|---|---|---|---|---|
| 0 | lip 55 %, moving (enter in motion) | lean in | lean back | lay scrolling |
| 0-96 | eased down to 30 % | ease/take every 38 frames | the same, 19 frames later | taut throughout |
| 60 | passes W's chest: his head clears above it | | | |
| 96-192 | slow tail to 23 %, the lip enters the opening | smaller leans | smaller leans | slower scroll |

### 4B. The pass check (Z2): no hand-off on screen

The failure to avoid is ch 6-7's (a paper riding on detached forearms). Here **the paper is never a separate object: it
is always the paper drawn in a cell,** and it never changes hands on screen.
- **The sentry S holds the pass for the whole shot:** `us_c9` **pg3 mirrored** (profile, facing west, the paper held
  out at chest height in his leading hand, his eyes on it, rifle slung). He has already taken it. Locked card.
- **The farmer F stands empty-handed:** `ba_man` **s090** (profile, facing east), 1.2 m from S, arms down.
- **The hand-off is hidden by the cut.** Z1 already shows this pair at the road (S reading, F waiting), so Z2 opens
  mid-check. Z2 ends on the cart, before any hand-back.
- **The men waiting carry their own passes in their own drawn hands:** Q2 `ba_man` **pa2** (holding it at his chest,
  turned a little toward us) at (-1.8, -1.9); Q3 **pa1** (facing us, head down over his paper) at (-2.9, -2.2), cut by
  the frame's left edge. Don't use pa3 (the arm-out offer) anywhere: an offer to nobody reads wrong.
- **The paper pops because of what's behind it:** at frames 36-90 the carabao's dark flank is passing directly behind
  the gap between the two men. Time the cart to that (below).

| Frame | Sentry S | Farmer F | Cart group (far lane, y = +0.9, 0.70 m/s, left to right) | Focus |
|---|---|---|---|---|
| 0 | pg3m, reading | s090, waiting | carabao's head at 12 % of width, soft | paper |
| 36-90 | breath bob | breath bob | carabao's body behind the paper | paper |
| 70 | | **turns to look at the cart: s090 > s120 mirrored-side > s135** (the v3 crossfade, 3 frames each step, steps at 70 and 82) | | paper |
| 88-112 | soft | soft | load centre at about 28 % of width | **rack to the cart** |
| 112-203 | soft | soft, turns back at 150 (s135 > s120 > s090) | load crosses to 77 %; the woman and child follow 2 m behind the tailboard | cart |

- F's turn must go **away from the lens** (toward the far lane): check the mirror flags so he shows his back
  three-quarter, not his front.
- Beside the carabao's near shoulder walks the driver: `ba_man` **ea** (profile walk, 6 frames). **He doesn't hold the
  nose rope** (no cell for it): the rope is tied off on the shaft. He stays 0.5 m clear of the animal so no hand seems
  to float on it.
- Behind the cart: `ba_woman` **ea** (with the child on her hip) and `ba_child` **ea** 0.7 m behind her, 1.10 m tall.
  They enter at about frame 110 and reach 35 % of the width at the end.
- **Feet:** set each walker's cycle rate from its kit's stride so stance feet hold still on the road (overlay three
  consecutive stance frames to check). The woman's walk has 3 drawn frames and a floor-length skirt: play 1-2-3-2 on
  twos; she is behind the pair and soft until the rack, and the load's shadow covers her feet after it. If her feet
  still skate, lower her 6 cm into the road's dust haze sheet.

### 4C. The sweeping (B3)

There is **no sweeping cycle**: one drawn pose per bearing. So the stroke is sold by the ground, not the body.
- Each sweeper keeps one cell. On twos, a **stroke rhythm of 22 frames** (S1), 26 (S2), 20 (S3), 24 (S4), 28 (S5), each
  with its own phase: over the stroke the card rocks **3 degrees about the feet** along the broom's direction and back
  (fast out over 6 frames, slow return), with a 1.5 cm drop at the end of the stroke.
- Record the **broom-tip pixel** of pa1, pa2 and pa3 (the lowest point of the bristles) the way the fists are recorded.
  At the end of each out-stroke, at that world point: a **dust puff** (3 soft discs growing and fading over 10 frames,
  drifting left) and **4-6 leaf quads** that jump 0.3-0.5 m along the stroke and settle. The scratch fans on the ground
  are already under each broom.
- Every 3 or 4 strokes a sweeper pauses for 10-16 frames (no rock).
- **They don't travel** (no walk kit): nobody slides along the street. If a preview shows any drift, it's a bug.
- **No basket carriers** (no cell): the baskets and piles are props.
- The watcher's fg card and the second soldier don't move beyond breath.

### 4D. The sick child (Z3)

- One locked `ba_woman` **ea** card, profile, facing and moving right, 0.6 m/s (slow, careful), 1-2-3-2 on twos.
- She is **framed from mid-thigh up** (the 50 mm frame at 2 m is 1.0 m tall): **her feet are never in frame**, which is
  how the 3-frame walk is hidden. She is fully out of focus and lit as a dusk shape: darken the card to 35 % with a blue
  multiply, and add one warm rim from a fire on her right. The child reads as a small still shape on her shoulder.
- Nothing graphic, nothing lingering: she crosses in about 3 s and is gone.
- Start her just inside the posts (x about 1.0): **she never crosses the line.**

## 5. Crowds

**B2, the held men** (`bal_man` pb, the facts say 143; show 95-110 cards):
- A packed oval about 14 x 10 m centred (-18, 2.5), from 3 m in front of the lens to the tents' skirts, spacing
  0.75-1.0 m, in loose rows, **more men than the tents could ever hold**; 6-8 sit inside each door's shadow, the rest in
  the sun. A 1.2 m lane round the outside where the guards stand.
- Seated height **0.92 m +/- 0.04** to the top of the head (the cells were drawn large: check against G1: a seated head
  reaches a standing man's belt).
- Cells and where: within 7 m of the lens **backs only** (pb4 / pb5 / pb6 and mirrors); 7-11 m mixed; beyond 11 m mostly
  fronts (pb1 / pb2 / pb3 and mirrors), so the far rows show bowed heads and the near rows show backs. **No front-facing
  card within 6 m.** No profile seat exists: give each card a facing that puts its bearing within 8 degrees of a drawn
  one (0 / 20 / 45 / 135 / 160 / 180) at the mid-truck position, and check that **no card changes cell during the truck**.
- Variation: size 0.95-1.05, a per-card multiply tint (shirts from warm white through grey to dust-tan, +/-8 % value), no
  two neighbours on the same cell and mirror.
- Individual actions (on twos): at frame 60 one man in row 3 lifts his head (**pb1 > pb2**, crossfade 3 frames) and at
  130 lowers it; at frame 96 one in row 5 does the same; one near the left settles from pb2 to pb3 (chin onto his arms)
  at frame 150. Six others have a slow breath bob (3 mm), out of phase. Everyone else is still. Stillness is the point.
- G2 shifts his weight once (**pe1 > pe6**, frame 84). G1 doesn't move.
- One unarmed soldier walks far behind, tribunal to huts (`us_c9` ea, 40 m, 30 px).

**Z1 and Z2, the people coming in** (morning):
- On the road, all moving east (left to right) at 0.7-1.1 m/s, profile walks: the hero cart group (Z2's; in Z1 it is
  18-25 m west of the line and approaching); a second cart 45 m back with the mat hood and two `ba_man` ea walkers; the
  pair-drawn cart 80 m back; between them 3 groups of 2-3 (`ba_man` ea, `ba_woman` ea with the child, `ba_child` ea),
  phases and speeds all different, gaps uneven.
- On the footpath (it runs toward the lens at about 45 degrees): 3 `ba_woman` **wa** (bundle on the head, the 4-frame
  3/4 walk) and 1 `ba_man` **wa**, spaced 3-6 m, 0.9 m/s.
- At the line: S and F; Q2 and Q3 behind F (Z2's places).
- Inside: 2 `ba_man` stands at the new lean-tos (s035, s135), a `ba_woman` s180 beside a parked cart.
- Dust lifts behind every cart and hangs.

**Z3, inside the line** (dusk): 70-90 cards, all dark against the fires.
- Standing: `ba_man` stands at all 8 drawn bearings; `ba_woman` **s145 / s180 only** (backs to us), so place the women
  facing the fires with the lens behind them.
- Seated round the fires: **`bal_man` pb cells** (hatless, white camisa: at dusk they pass as Batangas men). Flag this
  reuse in the notes. There are no seated women or children yet: groups read as families through what's round them
  (pots, a child-height bundle, mats), not through seated women.
- Walking: 4 `ba_man` ea / wa and 2 `ba_child` ea on the paths, slow (0.5 m/s), partly hidden by shelters.
- **Nobody lies on open ground.** No shape that could be read as a body.
- Density: so tight the ground barely shows between shelters; thinning to nothing at the posts.

## 6. Accuracy rules

1. Balangiga tents: two, conical Sibley, far too small for the men. No food, no water near the men.
2. Townsmen never hold a bolo or anything bladed. Brooms and baskets only.
3. US rifles are at order arms or slung. **Never raised, never pointed at anyone.**
4. B5: the runners never reach a house; no weapon readable; cut to black, no impact, no sound of it in the picture.
5. B6: no bodies, graves, mounds or crosses; the bells are **still in the tower** on Sept 29 (they're small in B6:
   leave the belfry as the 1901 dressing, sooted).
6. B7: daytime, grey; no townspeople; soldiers in the 1901 field kit (`us_c9`), no unit marks. How the bells came down is
   not recorded: this is staging, so keep it plain (rope, block, men).
7. The bell does not ring, and nothing strikes it.
8. Batangas: posts only. **No fence, wire, gate, barrier pole or sign.** The posts run across the road, not along it.
9. The pass is a small folded paper with no readable writing.
10. Z1-Z2 are before Dec 25: the far smoke is thin, far and ambiguous. Nothing burns near the town.
11. Z3: crowding, fires, a carried child. No one shown dying, no bodies, no burial.
12. Carabao and carts are 3D; the family's load includes house panels, a pig and hens (the Brill photograph).
13. **Ignore in the plates:** conifers and mountains at Balangiga (P1); the tents' walls (P1, P7); P4's exterior
    staging and oversized bell; P5's posts along the road and the sentry's checked shirt (plain navy); P6's Balangiga
    church, tribunal and sea, and its posts along the road.

## 7. Acceptance checklist (the reviewer ticks these)

Stills:
1. B2 mid frame: T1 at 7-41 % of the width, T2 at 54-79 %, the flagpole between the cones, the belfry above T2.
2. B2: at least 90 seated cards; no front-facing seated card within 6 m; seated heads at a standing man's belt height.
3. B2: no food or water vessel within 15 m of the men. Every man has a short hard shadow.
4. B3: five sweepers, none overlapping at the mid frame; scratch fans, litter ahead of the brooms and clean ground
   behind; no bolo; the lower right third free for the credit card.
5. B4 frame 250 matches the ch 1 breakfast beat within 2 % (flag, hut, tables, tower, soldier).
6. B5 frame 58: the nearest runner is 60 m or more from any house, under 60 px tall, hands empty.
7. B6: no figure, body, grave or mound anywhere in frame; soot streaks rise from every opening; the flag is up.
8. `crackR` frame 0: 1056 x 1080; the bell's axis at 33 % (+/-3) of the width; the lip at 55 % (+/-2) of the height.
9. `crackR` frame 96: the lip at 30 % (+/-2). Frame 192: lower still (it never stopped).
10. `crackR`: both falls drop toward the right edge at 50-60 degrees on screen; the key light is on the bell's right
    side and is cold; nothing important in the left 96 px; the plank stack soft at lower left.
11. B7 / `crackR`, every 12th frame at 200 % zoom: **each fall ends inside a drawn fist.** No gap, no rope over a
    forearm, no drawn rope beside the 3D one.
12. B7 end frame: the bare north headstock, the descending bell and the hanging b1895 all readable.
13. Z1 end frame: the posts **cross** the road; none stands on the road; each post throws a shadow; no fence, sign or
    gate; the tower at the right edge; 2-3 far smoke columns.
14. Z2 mid frame (frame 60): the paper is above the soft post's top, between the two men, against the carabao's dark
    flank; both men about 60 % of frame height.
15. Z2: **exactly one paper between S and F, and it is in the sentry's drawn hand, in every frame.** No 3D paper, no 3D
    arm or hand anywhere in ch 10-11.
16. Z3 first frame lines up with Z1's last frame (posts within 1 % of the frame).
17. Z3: the left of the line is empty of people and fires; the right is packed to the posts; at least 25 fire points.
18. Every shot has a soft foreground layer in every frame (list which element, per shot).
19. Quality bar, every shot: a close readable subject; built-up surfaces (canvas gores and pegs, whitewash streaks,
    coursed sooted stone, cut plank ends, thatch, sawali weave, wheel planks and tyres); three depth layers; life in
    frame; strong light. No flat grey block filling the frame; no thin strip of town on a horizon.

Motion (frame by frame):
20. No camera dead stop or jerk in any shot; every cut lands on motion (B4 on the swinging bell, B6 into smoke, Z1 on
    the truck).
21. B2: no seated card changes cell because of the camera; the three head lifts and G2's shift happen at the listed
    frames; nobody else moves; the fg cards never flip.
22. B3: sweepers stay planted; each dust puff and leaf jump starts at a broom tip on the out-stroke; strokes are out of
    sync; no one glides.
23. B4: the bell and its rope are still until frame 232; the cup comes down at 240, the look up at 260.
24. B5: runners appear from behind cover, never pop on; legs cycle; none runs in sync with a neighbour.
25. B7 / `crackR`: the bell descends in one eased move; the rope lay travels toward the block at the bell's speed; the
    haulers' leans alternate; the falls stay taut; the bell passes through the opening without touching a plank edge.
26. Carabao: stance hooves don't slide (check 3 stance frames per leg); the wheels turn at the travel speed; the load
    sways; dust at the hooves.
27. Every walker: stance feet hold on the ground; legs alternate where the kit has 6 frames; figures face their
    direction of travel; no facing pop.
28. Z2: the farmer's turn is a crossfaded step sequence, away from the lens, and back; the rack lands on the cart at
    frames 88-112.
29. Z3: the woman's feet are never in frame; she never crosses the post line; she is soft throughout.
30. No card edge-on to the lens; no card scale jump between a figure's cells; nothing clips through the lens.
31. Nothing violent, and nothing that implies a body, in any frame of any shot.
32. The builder's notes list every motion problem seen and not fixed.

## 8. Risks, and the order to build in

Prove the hard parts with stills before any motion:
1. **`crackR` still at frames 0 and 96** with A and B in and the rope pre-pass working (the fist points mirrored
   correctly is the likely bug: a rope ending 15 cm from a fist means the x flip is wrong). Then the same from
   `lower10`. Send these two stills to the ch 12 builder: **the two halves must be laid side by side before either is
   animated.** Open points for ch 12 to match: the bell's mouth at about 32 % of the half-frame's width, the falls at
   50-60 degrees on screen (the Allentown rope cells are drawn at 44-49), a 192-frame render (4 s descent + 4 s tail).
2. **Z2 still at frame 60:** the post, the paper, the two men, the carabao behind. If the paper doesn't read at 50 %,
   move the camera 0.8 m closer rather than enlarging the card.
3. **B2 still** at the first, mid and last frame: the composition numbers, the seated scale, the cell mix.
4. The carabao walk as a 2 s side-on test before it goes in a shot.
5. Then B3, Z1, Z3, B6, B1a, B1b, B5, B4 (B4 last: it only needs the existing set and the clock change).

Known weak points (say so in the report if they remain):
- Sweepers and haulers are single cells: the motion is in the dust, the leaves and the rope, not the bodies.
- W in the belfry has no purposeful pose; he may have to go.
- `ba_woman`'s 3-frame skirt walk in Z2 (visible, mid-distance).
- The dusk crowd has no seated women or children.
- The room is small: A stands 0.5 m from the east wall. If his card's edge meets the wall, move H 0.2 m west and
  re-aim to keep the percentages.
- B1a's far cards will be a few pixels: fine, but the two cones must read white and separate.

## 9. Flow pose sheets to request (not blocking; swap in when cut)

| Set | Sheet | Figures, bearings, hands |
|---|---|---|
| us_c9 | rope pay-out, second phase | The pf poses with the **other hand uppermost** (hand over hand), at 35 and 140; rope drawn only between the fists; both fists closed |
| us_c9 | steadying a bell | Kneeling on one knee at a floor opening, both open palms forward at chest height, head down; 0, 45, 135 |
| us_c9 | watching, rifle slung | Standing, thumbs in belt or arms crossed, rifle slung; 135, 180 (the B3 foreground) |
| us_c9 | pass hand-back | Rifle slung, arm extended offering a small folded paper at the fingertips; 90, 45. And the same pose with the hand **empty** after release |
| ba_man | pass give and take | Arm extended, open empty hand reaching to take (90, 45); tucking a paper into the waist bundle (90); hat off, held at the chest (0, 45) |
| ba_man | leading a carabao | Walking, the near hand closed at hip height on a rope (fist point recorded), 3 walk frames at 90 and at 45 |
| ba_man, ba_woman, ba_child | seated by a fire | Squatting or seated on the ground, hands to a pot; woman with an infant; a child seated; 0, 45, 135, 180 |
| ba_woman | walks | Profile and 3/4 walks, 3 frames each, hem lifted to show both ankles, far foot darker (already on the round 3 list); T1-T2 stands |
| ba_woman | the sick child | Profile walk, 3 frames: the child wrapped in a cloth, head on her shoulder, one arm hanging |
| bal_man | sweeping cycle | 3 frames (reach, mid-stroke, follow-through) at 45, 90 and 135, both hands on the broom |
| bal_man | stands, carry, run | T1-T3; carrying a flat basket of brush at 45 / 90 / 135 with 3 walk frames at 90; a run **toward** camera (0 and 22.5), 3 frames; seated at 90 |

With the hand-back sheets, Z2 can end on the paper returning: both cards swap cells on the same frame (on twos), and the
two cells' papers must sit at the same world point within 2 cm at that frame.
