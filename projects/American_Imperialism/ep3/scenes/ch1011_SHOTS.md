# Ep 3 ch 10-11: Balangiga, Sept 1901 and Batangas, Dec 1901 (shot plan, scene CH1011)

Dec 1, 2026. Scene agent CH1011. Script: `../script/SCRIPT.md` ch 10 ("Back to Balangiga") and ch 11 ("The Howling
Wilderness", the Batangas beats). Facts: `../research_v2/FACTS_ch1011.md` (S1-S5, Z1-Z4), `FACTS_bells_kawit.md` B1-B4,
`FACTS_testimony.md` T11-T19. Cinematography rules as `../COLD_OPEN_SHOTS.md` (eased moves, no dead stops, a soft
foreground in every frame, lens = feeling, focus as a reveal, light tells the time, cut on motion).
**Serious material: no violence shown.** Cut away before any attack; aftermath only as smoke and empty places.

## The director's read

- **Ch 10 is the cold open seen again, with the context the viewer didn't have.** In ch 1 the square at dawn looked
  peaceful and the bell felt like an ambush. Now we come back in **afternoon light a few days earlier** and see what the
  soldiers had done to the town: men packed on the ground outside two small tents, the town sweeping under rifles. The
  feeling is **discomfort and recognition**, not a verdict: the same square, the same flag, a different story. So the
  framings deliberately **rhyme with ch 1**: the tents shot is staged on the breakfast shot's axis (same flag, same
  tribunal, same tower) but from the townsmen's side, low, at their eye level.
- **"This is where we started."** The ch 1 breakfast shot plays again **exactly** (re-use the render). Then the one
  violent moment is told only by a far tree line and a cut to black: the viewer fills it in, and nothing is shown.
- **After:** grey light, smoke, the scorched church, the square empty. Then the bell coming down on ropes: the bell we
  heard ringing in ch 1 now hangs silent in the air. That image is also the right half of the "crack" (TRANSITIONS #5),
  so it must read as **a bell lowered on ropes, top to bottom, centred**, mirrored against Allentown's.
- **Ch 11 Batangas is about a line.** One white post, then another, across a road: an ordinary-looking thing that decides
  who is an enemy. First by day (people coming in with everything they own on carts, a paper checked), then **the same
  line at dusk**, the far side now empty and the near side packed. The camera stays **at the line** in both shots so the
  posts become the subject. No fence, no gate (T18): the horror is how little is there.

## Accuracy notes
- Balangiga tents: **two conical Sibley tents** (one pole, ~5.5 m across), 143 men held overnight without food, each tent
  meant for 16, so most sit **outside**, on the ground, guarded (S1, S2). No food or water near them.
- Forced labor = the town's cleanup (S1): brooms, baskets, cut brush. **No bolos** in townsmen's hands (they were
  confiscated); soldiers armed with Krags, rifles at rest or slung, never aimed.
- Rice: Borrinaga says stored rice was confiscated and destroyed (credit card on the DESK). Shown at most as a smouldering
  heap of rice sacks far in the background of shot B3 (optional; flag to Ellis).
- The attack: figures running from the trees, **cut before they reach the square**; no weapons drawn on the cards.
- Sept 29: Company G buried their dead in the plaza and burned the town; the church burned. Show smoke, char, ash, an empty
  square; **no bodies, no graves close** (S4).
- Bells: taken by the 11th Infantry (Companies K and L) by Oct 18; the method is not recorded: ropes over the headstock
  beam is staging (S3). The 11th's kit = `c_us_c9`'s kit.
- Batangas: "plainly marked limits", posts are staging (Z1); people moved in with rice, palay, chickens, livestock, and
  some moved their **houses** (Brill photo: a house, goods, pig and chickens on a carabao cart) (Z3); men need passes
  (Circular No. 14). Dusk: crowding, too little food, disease (May). A sick child carried, wrapped, nothing graphic.
- Carabao: 3D (the Ep 2 `ph_town.py` model), carts 3D. Batangas houses: bamboo/nipa on stilts at the edge, the stone church
  tower and a bahay na bato or two at the town centre beyond (Z4).

## The shots (VO under each; timings at 178 wpm plus holds)

### Ch 10: SET Balangiga 1901 (render repo `ep3/blender/balangiga.py`, ERA 1901 / 1901_empty, new dressing + cameras)

| # | VO line | Shot | Camera, lens, rig | Light, life, sound |
|---|---|---|---|---|
| B1 | "Now go back to Balangiga, on the island of Samar. It's September of 1901, and seventy-four American soldiers have been here for seven weeks, closing the harbor so supplies can't reach the guerrillas." | **Arrival (the bell transition lands here):** the map's dive ends in a high view over the sea and the beach canoes, descending toward the square: the church and tower right, the flag mid, the **two white tents** small on the open square, a sentry on the beach line, an empty harbor | 28 mm, crane down and forward from (60,-70,45) toward the square, aim on the flag (rig: the existing cam_rig, a new 'arrive10' key list), 7 s, eased out as palm fronds pass the lens (soft foreground wipe) | LOOK=afternoon (exists): sun high in the west behind the tribunal, long-ish shadows toward the sea, hazy. Surf, gulls, distant voices. No smoke |
| B2 | "Captain Thomas Connell has put the town's men to forced labor and held about a hundred and forty of them overnight in two tents without food." | **The tents (hero):** low among the seated men (their eye level), the two Sibley tents filling mid-frame with ~40 men sitting packed outside them, knees up, heads down; two soldiers standing over them, rifles at rest; the flagpole and tower beyond (rhymes with the breakfast axis, seen from the other side). **Foreground: a seated man's shoulder and head, soft** | 35 mm, 0.9 m high, slow lateral truck right (1.2 m over 6 s) along the row; focus on the nearer guard, rack to the faces of the row as the truck ends | Afternoon sun hard on the canvas, the men half in the tents' shadow. Life on twos: small shifts, a head lifting, a guard's weight change. No speech. Flag rope tapping the pole |
| B3 | "According to the Filipino historian Rolando Borrinaga, his soldiers have also destroyed the town's rice." | **The sweeping (forced labor):** a dirt street at the square's edge between thatched houses; six townsmen sweeping with brooms and carrying baskets of cut brush toward a pile; a soldier in the foreground watching, rifle slung, his back three-quarter to us; a second leaning on a post further off. Optional, far right: a **thin smoke from a heap of rice sacks** | 50 mm, 1.6 m, over the watching soldier's shoulder (**soft foreground**, left third); slow push (0.5 m over 5 s); focus on the sweepers | Same afternoon. Broom scratch on dirt as the bed. DESK card ROLANDO BORRINAGA comps over |
| B4 | "At about six-thirty on Saturday morning, September 28th, the soldiers are at breakfast. The town's police chief grabs a sentry's rifle, and seconds later a church bell rings. [beat] This is where we started." | **Breakfast, exactly as ch 1** (re-use the ch 1 render, `breakfast` CAM, dawn, the soldier lowering his cup). The bell strike on "rings" | as ch 1 (50 mm, 1.5 m, the slow push) | Dawn. The ch 1 sound, then the strike. Hold through "This is where we started" |
| B5 | "Fighters came out of the forest and the church," | **The forest edge, wide and far:** from the town's south-west edge, over the thatched roofs of the last houses (**soft foreground**), the tree line 70-90 m off in dawn mist; small figures break from the thicket and run toward camera across the open ground. **Hard cut to black after ~1.5 s, while they are still far** (~50 px tall, no weapon readable) | 85 mm locked off (one tiny drift), deep focus on the tree line | Dawn mist, low gold light from behind camera (the sea). Sound: the bell continuing, conch shells (budyong), then black, 1 s. VO "and forty-eight of the seventy-four Americans were killed, along with about twenty-eight attackers" plays over black |
| B6 | "The next day, American reinforcements buried their dead and burned the town." | **The square the next day:** empty square, the two tents gone (flattened canvas), burned house stilts and collapsed thatch smoking at the edges, ash drifting, **the church facade soot-streaked above the door and windows, roof smoking**; the flag still on its pole. Foreground: a charred house post, soft | 28 mm, 1.8 m, slow push across the square toward the church (2 m over 7 s), aim on the church door | LOOK=grey (exists) with low smoke haze; smoke plumes off the town (1901_empty kit). Wind, crackle, a far bugle. No people, or two distant soldiers small by the tribunal |
| B7 | "Within three weeks, soldiers of the Eleventh Infantry had taken down the church bells." | **The bell lowered (hero, + crack right half):** from the ground at the tower's foot looking straight up at the belfry's west arch: the middle bell (b1889) swings out of the arch on a rope and comes down toward us, centred, turning slowly; two soldiers in the arch paying out the rope over the beam, leaning back; a guide line runs down out of frame to a third soldier (his hat and shoulder in the **soft foreground**, bottom right). Logo click | 35 mm, low (0.6 m), tilting down very slowly as the bell descends (the tilt follows the bell; ends with the bell mid-frame, tower top above it). For the crack half: same shot, framed with the bell on the vertical centre line, 4 s, bell moving downward | Grey overcast (the town burned on the 29th), smoke drifting across the tower; the rope's creak, the bell's lip knocking once on stone. **No ring.** |
| B7b (option) | (same line, if the cut wants a second angle) | **Inside the belfry:** the soldiers on the floor paying out rope (us_c9 rope-pull), the empty headstock above them, the bell gone below the sill, the arch opening on smoke | 24 mm, inside, low by the floor hole, locked off | Grey shaft through the arch (the co4 framing, before the ropes are cut) |

### Ch 11: SET Batangas, a town's edge, Dec 1901 (new set: road, posts, fields, houses, hills; one build, two LOOKs)

| # | VO line | Shot | Camera, lens, rig | Light, life, sound |
|---|---|---|---|---|
| Z1 | "In the province of Batangas, south of Manila, General J. Franklin Bell drew a line around each town in December of 1901." | **The line (establishing):** a dusty road into town crosses a row of **white-painted posts** (waist-high, ~4 m apart) that runs away left and right through dry rice stubble and cane; a US sentry at the road; beyond him the town edge (nipa houses on stilts, coconut and banana, a stone church tower small at the centre); **smoke beyond the hills** (2-3 thin far columns) | 35 mm, 1.0 m, starts tight on one post (**soft, close foreground**, frame left), trucks right along the line of posts (2 m over 6 s) to reveal the road, the sentry and the carts coming; aim on the sentry | Morning, dry season: high hazy sun, pale gold dust; cicadas, cart wheels creaking, a carabao's grunt, distant voices |
| Z2 | "Bell ordered country people to move inside it by Christmas Day, with their rice and animals, or lose them, and he explained why in his orders." | **The pass:** reverse-ish, over the sentry's shoulder (**soft**) at the post line: a farmer holds out a folded paper pass; the sentry checks it; behind them a **carabao cart** rolls in, loaded with sacks of palay, mats, pots, a chest, a hen basket and wall panels of the family's house; a woman walks beside it with a bundle on her head, a child holding her skirt; a pig on a rope; more families further down the road | 50 mm, 1.5 m, slow push (0.4 m over 5 s); focus on the pass, then racks to the cart as it passes behind | Same light. Bell's voice line ("Neutrality should not be tolerated...") plays over the EXPL map that follows |
| Z3 | "Inside the zones, people were crowded together with too little food, and disease spread." | **The same line at dusk:** the same posts from just outside the line, now looking in: the ground inside packed with **lean-tos of bamboo and woven mats, parked carts as walls, tethered carabao**, families sitting close; many small **cooking fires with smoke** gathering into a low haze; the road outside empty. A woman carrying a **sick child** (wrapped, head on her shoulder) walks past close to the lens, **soft foreground**, left to right, as the camera drifts | 50 mm, 1.2 m, slow drift along the posts (1 m over 6 s, the same direction as Z1), focus held on the crowd; the woman passes soft | Dusk: sun gone behind the hills, a dull orange sky, blue shadows, firelight points. Coughing in the crowd bed, a baby, low voices, crickets. Hold 1 s on the empty road at the end for the "reconcentration" lines |

## Plates (Flow, x1, series style) and what each serves
| Plate | File | Serves |
|---|---|---|
| P1 Balangiga square, afternoon: the two Sibley tents with men seated packed outside, guards; tribunal, flag, tower | `flow/in/ch1011/ch1011_p1_tents_afternoon.jpg` | B2 (hero), B1 |
| P2 Balangiga street: townsmen sweeping, soldiers watching | `ch1011_p2_sweeping.jpg` | B3 |
| P3 Balangiga square the next day: smoke, scorched church, empty | `ch1011_p3_square_after.jpg` | B6 |
| P4 Belfry from below: a bell lowered on ropes out of the arch | `ch1011_p4_bell_lowered.jpg` | B7, crack right half |
| P5 Batangas town edge, Dec 1901: posts across a road, sentry, carts | `ch1011_p5_batangas_line.jpg` | Z1, Z2 |
| P6 Batangas zone at dusk: packed shelters, cooking smoke | `ch1011_p6_batangas_dusk.jpg` | Z3 |
| P7 Detail sheet on cream: Sibley tent, white post, carabao cart loaded, lean-to shelter | `ch1011_p7_details.jpg` | modelling |
(The forest edge B5 uses the existing set and plate co2; no plate.)

## Sprites
| id | Who | Set | Kit needed | Shots (bearings seen) |
|---|---|---|---|---|
| **bal_man** | Balangiga townsman 1901 (Samar): loose camisa, rolled trousers, barefoot, some hats | **new concept** (`c_ph_man` 1898 is a different, poorer kit with no 3/4s; one adult scale with `c_us_c9`) | T1-T3; poses: **P1 seated on the ground** knees up, head down / head up / arms on knees (0, 45, 90, 135, 180); **P2 sweeping** with a walis tingting, 3-frame loop (45, 90, 135); **P3 carrying a basket of brush** (45, 90, 135); **P4 running** toward camera, 3 frames (0, 22.5, 45) for B5 | B2 seated (0-90), B3 sweeping (45-135), B5 running far (0-45) |
| **us_c9** | 1901 US infantry (9th/11th); reuse | `c_us_c9` (has ta tb, walks ea fa ga ha wa, poses pa-pd incl. P4 rope pull at 0/90/180) | **v3 top-up T1-T3**; **P5 guard, Krag at order arms** (0, 45, 90, 135, 180); **P6 watching, rifle slung, hands on hips / arms crossed** (45, 90, 135, 180); **P7 rope pull** at 45 and 135 (completes P4); **P8 checking a pass** (holding a paper, 45, 90, 135) for Batangas | B2 guards, B3 watcher (135 = over-shoulder), B7 rope, Z1-Z2 sentry |
| **ba_man** | Batangas farmer 1901: camisa de chino, rolled trousers, salakot, barefoot | **new concept** | full v3 (walks into town): T1-T3, G1 W1 E1 H1 F1; poses: **holding out a pass** (45, 90, 135); **leading a carabao by a rope** (90, 135); **pole and bundles on the shoulder** (45, 90) ; seated by a fire (dusk) | Z1-Z3 |
| **ba_woman** | Batangas woman 1901: baro, striped saya, tapis, bundle/bilao on head | **new concept** | full v3: T1-T3, G1 W1 E1 H1 F1; poses: **carrying a sick child** wrapped on her shoulder (45, 90, 135; walk frames with the child for Z3: E1 variant); seated by a fire; standing with a child at her skirt | Z2, Z3 |
| **ba_child** | Batangas child, about 7 | concept with ba_woman's sheet (child proportions) | T1-T3 + E1 (walks beside the cart) | Z2, Z3 |
| (bal_woman / bal_child) | Balangiga women and children | **not needed** in ch 10's shots (the men were held; women and children left before the 28th): skip; the Flow collection "EP3 CO · 04" is left for the cold open's plan | - | - |
| carabao, carts | animals and carts | **3D** (Ep 2 `ph_town.py` carabao(); new cart model) | - | Z1-Z3 |

## Set work for the Blender queue (not started; one build at a time)
- `balangiga.py`: `ERA=1901` + `LOOK=afternoon` dressing flag `CH10=1`: two Sibley tents at about (-14, 6) and (-8, 9),
  seated bal_man crowd (~60 cards) round them, 2 guards; the sweepers' street at the square's south-west edge (x -30..-20,
  y -24..-18) with brush piles; cameras `arrive10`, `tents10`, `sweep10`. `ERA=1901_empty` + `CAM=after10` (square, smoke,
  scorch on the church facade: reuse streak_mat on the facade) and `CAM=lower10` (bell b1889 animated down out of the west
  arch on soft_rope; us_c9 rope cells in the arch, a soldier fg). `CAM=forest10` (dawn, from (-40,-40,4) toward the SW
  tree line, ~12 bal_man running cards, 1.5 s).
- New `batangas.py`: road, posts, fields, nipa houses, church tower far, hills; carabao + carts (from ph_town.py); LOOK
  morning / dusk; `CAM=line`, `pass`, `dusk`.
