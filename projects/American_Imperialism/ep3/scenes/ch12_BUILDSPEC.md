# Ep 3 ch 12 "He Has, We Have": build spec (Allentown 1777, the crack's left half, Samar burned)

Dec 1, 2026, Fable scene planner. For the Opus builder (`ep3/blender/allentown.py`, `ch12_edit.py`) and the reviewer.
Read with `ch12_SHOTS.md`, `ch12_LOG.md`, `FACTS_ch12.md`, `TRANSITIONS.md` #5. Where this spec differs from
`ch12_SHOTS.md`, **this spec wins**; the differences are listed in section 9. Nothing is built yet.
Times are seconds in `public/audio/ch12_he_has_we_have.words.json`; frames are 24 fps.

## 1. Intent

- **Tender, not heroic.** A few country men at night put a precious thing to bed in straw by one lantern. Hushed, slow,
  careful. The bell is heavy and everyone in the room knows it.
- **The rhyme.** A3 is the same picture as the Balangiga lowering with the roles reversed: same rope lines, same downward
  motion at the same instant, warm on the left, cold on the right. It has to match by numbers, not by feel.
- **Then silence.** The burned town is the coldest frame in the chapter: grey, smoke, nobody.

## 2. The sets

Units metres. Two Allentown sets in one file (`SET=interior|exterior`) and Samar from the ch 8 burned kit.

### 2a. Church interior (shots A2, A3)

Origin **O = the bell's axis at floor level**. +x = frame right, +y = away from camera, z up. The camera always looks
roughly along +y. Only the back wall, 3 m of each return wall, and the floor are built (the ceiling is never seen).

| Piece | Position and size | Surface (what makes it rich) |
|---|---|---|
| Floor | x -6..+5, y -8..+2.4, z 0 | Pine boards 0.30-0.36 wide, 3-4.5 m long, running along x, each a separate slightly tilted facet (+/-0.4 deg), three tones of worn honey-brown, dark gaps 8 mm, nail heads in pairs at the joist lines (every 0.6 m in y), a paler scuffed track where the planks were dragged |
| Opening | x -0.8..+0.8, y -0.85..+0.85 | Sawn board ends on the two x edges; **two joists** (0.10 x 0.25, running along y at x = -0.8 and +0.8) exposed along the edges and **one middle joist sawn out**, its two cut stubs (pale fresh wood) showing at y = +/-0.85. Without the sawn joist a 1.19 m bell cannot pass: keep it |
| Under-floor | 1.5 m deep, rubble stone sides, earth bottom | Dark. **Straw** 0.15 deep on the bottom and heaped to 0.6 against the far (+y) side. **Two small bells** on their sides on the heap: 0.50 and 0.42 m across the lip, mouths toward the camera-left, tops at z -0.35 and -0.45, at (0.25, 0.45) and (-0.35, 0.55). Same bronze as the big bell |
| Lifted planks | A stack of 5 at (-0.6, -2.4), 3.2 long, fanned 6 deg, one leaning on the stack | The undersides paler and dusty, bent nails standing in two of them. A pry bar lying across |
| Straw | On the boards: a trampled scatter along the drag track, a loose armful at (1.4, -1.2), wisps on the opening's edges, 8-10 stalks hanging over the near edge | Flat blade cards in three straw tones, no fuzz. It must read as bedding, not hay bales |
| Back wall | y = +2.4, z 0..4.6 | Whitewashed plaster over fieldstone: broad uneven facets, a few stones ghosting through, a grey scuff band below 1 m, hairline cracks. It is the **screen for the shadows**: keep it light and mostly bare between x -4 and +1.4 |
| Window | In the back wall, x -0.9..-0.2, sill 1.5, top 3.0 | Deep splayed reveal (the wall is 0.6 thick), 12-over-12 small panes, wood muntins. Outside: emissive night blue (#16284a) with 5 dim stars. **It casts no light pool** |
| Pulpit | Against the back wall at x = +1.9 | Wineglass pulpit: octagonal tub 1.0 across, its floor at 1.5, on a turned post, panelled sides, dark walnut brown. The sounding board (at 3.3) may be built but is above every frame |
| Benches | Three plain board benches (2.4 long, seat 0.45, **backless or a single low back rail**) shoved against the back wall between x -4.5 and -1.5, one upended on another. One more in the foreground at (2.3, -4.6), end-on to the lens, **a round black hat hung on its end** | Not the high-backed pew on the detail plate |
| Shear legs | Two squared timbers 0.12 x 0.12 x 3.25, feet at (-1.3, 0) and (+1.3, 0), crossed and lashed at the apex (0, 0, 2.95) | **They stand in the x plane (the plane of the ropes)**, so from the camera they make an open A around the bell and never cross in front of it. Adze facets, a wedge-shaped cleat nailed to the floor behind each foot, 9 turns of rope lashing at the apex with a frapping turn and a hanging end |
| Blocks | Two single wooden pulley blocks (0.26 tall shells, iron strap, visible sheave) hung side by side from the apex lashing, sheave centres at (0, 0, 2.55) and (0, -0.12, 2.55) | Elm-brown, worn pale where the rope runs |
| The bell | See 2c | |

### 2b. Exterior, the gable end (shot A1)

Own origin **D = the centre of the door threshold**. The gable wall is the plane y = 0 and faces -y.

| Piece | Position and size | Surface |
|---|---|---|
| Gable wall | x -5.8..+5.8 (38 ft), eaves at 5.2, **the frame never shows above 6.5** (no roofline, no cupola: unconfirmed) | Rubble **fieldstone**: 250-350 individual stones of 0.2-0.6 m as separate low-relief facets in four grey-brown tones, lime mortar between, **dressed quoins** at the corners, a flat stone lintel over the door. No brick anywhere. No pointed arch |
| Door | 1.25 wide, 2.2 high, two plank leaves opened outward flat against the wall, strap hinges | Inside it: a 3 m deep stub of the interior (floor boards, whitewash) lit amber, and a straw spill over the threshold |
| Steps | Two stone slabs, 1.8 wide | Straw on them, a wisp trail to the wagon |
| Windows | One each side of the door at x = +/-3.4, sill 1.6, flat-arched, small panes, **shutters closed** | The left one shows a thin amber line at the shutter gap |
| Ground | Packed earth yard, cool blue-grey, wheel ruts curving from the road to the door, tufts of grass at the wall foot, a mounting stone | |
| Conestoga wagon | Rear axle at (-1.5, -3.0), the tongue pointing along **f = (-0.94, -0.34)** (away from the door, toward frame left). Bed 4.9 long, 1.2 wide, **boat-shaped: the floor sags 0.25 in the middle and both end boards rake outward 20 deg** (the plates drew it too flat). Rear wheels 1.5 across, front 1.15, 14 and 12 spokes | Bed **blue** (#3f5f86, chalky, worn at the top rail), running gear and wheels **red** (#8e3328), iron tyres, 8 bare ash hoops with the **white cover rolled back to the front three hoops** so the empty bed and straw show, a tool box on the near side, a musket leaning on the rear wheel (nobody holds it) |
| The team | Four 3D horses, see 2d. Wheelers' withers 2.9 ahead of the front axle, leaders 2.7 ahead of the wheelers, the pair 1.0 apart | |
| Beyond | Left of the church, 40-70 m off: a log house and a stone house (dark, one window faintly amber), two bare-ish trees with a few leaves left, a rail fence, a low wooded ridge. A half moon high frame left | Three depth planes, each lighter and bluer |

### 2c. The State House bell (new model, `bell_1777()`)

- **Lip diameter 1.19 m. Lip to the top of the crown 0.91 m. Crown loops (canons) 0.15 m more. Shoulder diameter 0.66 m.**
  It is wider than it is tall: check the silhouette's width:height = 1.3 before anything else. The detail plate's bell
  (taller than wide) is wrong.
- Profile: a flared lip with a thick sound bow, a concave waist, a rounded shoulder, a flat crown with six loops round a
  centre loop. 24 sides, flat shaded.
- Bronze: dark green-brown (#4a4a2c base), a lighter worn lip (#8a7a48), two pairs of raised lines near the lip and two
  near the shoulder, and **between the shoulder lines a faint band of unreadable marks** (darker ticks, no letters).
- **No crack. No yoke. No clapper swinging visibly** (the clapper is lashed: one turn of cord seen in the mouth is enough).
- **Sling:** a doubled rope passes through the crown loops and is knotted 0.30 above them into an eye. The two falls are
  hitched to that eye.
- Weight is 2,080 lb. Everything in section 4 exists to make that believable.

### 2d. The horses (3D low-poly, `horse77()`)

Start from the draught horse in `ep2/blender/parkrow.py` (`horse()`, line 1461): **copy it into `allentown.py`**, don't
edit the Ep 2 file, and raise it to this:

- 1.60 m at the withers, 2.4 m nose to tail, heavy farm type: deep chest, thick neck, feathered fetlocks suggested by one
  flared facet. 350-500 triangles each, flat shaded. Legs in three segments so one hind leg can be **cocked** (resting on
  the toe). Head as a separate object on a neck bone (two bones are enough: neck, head). Ears separate. Mane and forelock
  as a faceted strip, tail as three hanging strips.
- Coats: near leader bay with a blaze, off leader chestnut, near wheeler dark brown, off wheeler bay with two white socks.
- **Harness (it is most of the richness):** a padded collar with wooden hames and brass knobs, bridle with blinkers, back
  band, belly band, **trace chains** back to singletrees and a doubletree, breeching straps on the wheelers only, the
  tongue between the wheelers with a neck yoke, a lead chain to the leaders' doubletree, and the single **jerk line** from
  the near leader's bit back through a ring on the near wheeler's hames to a loop hung on the near wheeler's hames (the
  driver does not hold it: no pose for that).
- **Idle, per horse, different phases (seed by index):** breathing (barrel scale 1.5 %, 0.25 Hz); head bob 3 cm; ear
  flicks (one ear, 4 frames, every 2-5 s); tail swish (every 3-6 s, 12 frames); one weight shift per shot for two of the
  four (the hip drops 3 cm and a hind leg cocks over 20 frames); the **near leader tosses its head once** at t = 14.9 s
  (it is the foreground horse: the toss is the cut-in motion). **Breath steam:** a small soft puff card from the nostrils
  every 3-4 s, rising and fading in 1.2 s, lit blue.
- Hooves stay planted. No walking.

### 2e. Light

**One lantern is the only warm light in the scene and the only light indoors.** It is the pierced-tin lantern drawn in the
elder's hand (card `pa77_elder pa2`).

- **Indoors:** a point light at the drawn lantern (see 4.5), colour #ffab5e (about 2200 K), radius 0.035 for soft-edged
  but definite shadows, power set so the near side of the bell sits at 60-65 % luminance and the back wall at 35-45 %.
  **Flicker:** intensity x (1 + 0.05 noise at 8 Hz + 0.03 sine at 0.4 Hz); the shadows breathe with it. No second lamp,
  no moon pool, no sun.
- **Shadow colour:** the world is a dim blue (#1a2740) at a strength that leaves unlit surfaces deep slate-blue, never
  black. That is ambient, not a light: it casts nothing.
- **In the gap:** the lantern cannot reach the straw under the floor. One shadowless warm area light (strength 12 % of the
  key, #c98a4a) lies in the gap as straw bounce so the two small bells are glimpsed. This is the only cheat.
- **The shadow design (copy plate AL2):** the lantern is low (0.38 m) and on the camera's side of the men, so every shadow
  is thrown **up and back** onto the whitewashed wall, 1.7-2 x life size, hard-shaped and blue:
  - the farmer's shadow, head near z 2.7, centred about x -2.1;
  - the second hauler's, head near z 3.1, centred about x -3.5, overlapping the first by a shoulder;
  - the shear legs as a giant A from the wall foot at x -1.3 and +3.1 up out of frame, with the two rope lines inside it;
  - the bell's shadow at about x +0.9, 1.7 x size, rising behind the real bell onto the pulpit, **sinking as the bell sinks**.
  The shadows move: they sway with the bell, lean with the men, and breathe with the flame. They are half of A2.
- **Card shadows:** a card faces the camera, the lantern is 60-80 deg off that axis, so the cards' own shadows would be
  thin slivers. For the farmer and the hand: turn the card's own shadow off and add a **shadow proxy**, a second plane with
  the same cell, at the figure's feet, rotated about z to face the lantern, visible to shadows only (EEVEE legacy: alpha =
  image alpha x Light Path "Is Shadow Ray"; test this in a still first). **Fallback if that fails in 4.1:** designed
  shadow planes 2 cm off the wall (the cell's silhouette, scaled 1.8 x, sheared up, colour #2a3550 at alpha 0.6, edge
  feather 3 cm), keyed to the same lean and flicker. The elder casts no shadow (he holds the light).
- **Cards must take the light.** Lantern side warm, far side cool. If the card shader is unlit, multiply each card by a
  horizontal ramp (#ffd9a6 on the lantern side to #7f8fb0 on the far side). No evenly lit cut-outs.
- **Outdoors (A1):** night. A blue world (#1c2c4c), a weak moon "sun" from high frame left (strength low, colour #9fb4e0,
  soft long shadows toward frame right) so the horses and stonework have shape; the **doorway is the only warm thing**:
  an amber area light inside the door throwing a trapezoid of light down the steps and across the straw to the wagon's
  rear wheel (the wheel's spokes cast a fan of shadows on the ground). The horses' near flanks stay blue. **No lantern on
  the wagon** (the plate has one: drop it).

### 2f. Atmosphere and life

- Indoors: a light volume cone round the lantern, 25-35 slow **straw-dust motes** drifting up through it, a faint haze so
  the back wall is softer than the men. Life = the ropes, the bell's swing and twist, the men's easing, the shadows,
  the flame, dust knocked off the rope at each check, a straw stalk that falls into the gap in A2.
- Outdoors: breath steam, a thin ground mist over the yard beyond the wagon, the cover's rolled edge stirring, a few
  falling leaves, stars.

## 3. The shots

### Timeline (ch 12 audio)

| Shot | Words | On screen | Render (with 1 s handles) |
|---|---|---|---|
| A1 door | "In 1777, with a British army closing in on Philadelphia," 12.52-16.44 | 12.30-16.60 (4.30 s) | 11.30-17.60 = 151 frames |
| A2 lowering | "Americans hid the city's bells ... couldn't take them." 16.78-21.78 | 16.60-21.95 (5.35 s) | 15.60-22.95 = 176 frames |
| (desk) | "One was the State House bell ... Liberty Bell." 22.10-31.78 | desk | |
| A3 crack L | "That was what a king did to America." 32.14-34.08, beat, "In the Philippines ... allies." 34.98-37.84, then 2 s hold | 32.14-39.84 (7.70 s) | 31.14-41.34 = 245 frames |
| S1 Samar | none | 7.0 s after the parchment push | 1 s head (veil) + 7 s + 1.5 s tail = 228 frames |

`ch12_edit.py` uses these numbers, not 178 wpm.

### A1. The door, outside, night (CAM=door)

- **Camera:** 35 mm, height 1.4. Rig starts at (-13.0, -9.0), aims at the door (0, 0, 1.3), and **trucks 1.2 m to its own
  right** (toward (+0.57, -0.82)) over the 4.3 s, eased in and out with a 3 % drift left at the end (never dead). DOF aim
  on the door, f/2.8.
- **Start framing:** the near leader's head and collar big and soft in the left third, its ear and blinker readable as
  shapes; past it the team recedes to the wagon; the amber door is right of centre.
- **End framing:** the leader's head has slid out frame left (its neck and hames still on the edge); the wheelers, the
  wagon's rear half and the whole door are clear; the door is at least **26 % of frame height** and the farmer at least
  22 % as he reaches it. If the stills show less, slide the rig forward along its aim line; do not change the lens.
- **Foreground:** the near leader (soft). **Crosses frame:** the farmer, two leaves, a breath puff.
- **Cut out on motion:** at 16.60 the farmer is in the doorway, one foot on the threshold, a black shape against amber.

```
                 gable wall  y=0
   ===============[ door ]=====================
                    | F ends here
                   /
           (F path)        F starts (-2.6,-1.6)
        wagon rear axle (-1.5,-3.0)
      [== wagon ==]>>  tongue toward (-0.94,-0.34)
   Dr  W W
  L L            Dr = driver at the near wheeler's shoulder
 ^ near leader's head
CAM (-13.0,-9.0) --truck--> (+0.57,-0.82) x 1.2 m        aim -> door
```

### A2. The lowering, hero (CAM=lower)

- **Camera:** 50 mm. Rig at (-0.8, -6.2). **Height 0.9 rising to 1.5** over the shot while the camera tilts down with the
  bell: a slow crane **up**, so the gap opens beneath us and the two small bells in the straw come into view as the big
  bell goes in. (`ch12_SHOTS.md` says crane down: from below 1 m the gap is hidden behind its own near edge.) Eased, with
  a 2 % push continuing at the end. The aim empty is parented to the bell's lip centre with a -0.8 x offset, so the bell
  rides the right third and the men the left. Focus on the bell's lip, f/2.8.
- **Start framing (16.60):** frame spans about x -3.0..+1.4 at the bell. Left third: the two haulers, hands high on their
  ropes, their big shadows on the wall above them. Centre: the left shear leg and the two rope lines rising to the blocks
  (the blocks just inside the top of frame). Right third: the bell, lip 0.70 above the floor, its shadow on the pulpit
  behind. Bottom left: the elder's shoulder and hat, soft, the lantern just below frame.
- **End framing (21.95):** the bell's lip is at z +0.10, about to cross the floor line; the gap's far side, the straw
  and the two small bells are visible under it; the lantern has risen into the bottom-left corner; the haulers are cut at
  the chest by the top of frame but their fists and ropes are in.
- **Foreground:** the elder with the lantern (left, soft) and the bench end with the hat (right edge, soft). Neither
  covers more than 12 % of the frame.
- **Crosses frame:** dust falling from the ropes at each check, one straw stalk dropping into the gap at 19.5 s.

```
  y=+2.4 ===== wall ==[window]=========[pulpit]====
   benches            shadows land here
                                  
   H2(-2.4,-0.55)  H1(-1.75,0)   /\  apex (0,0,2.95), legs to x=-1.3 and +1.3
        \____ropes____\_________/BELL\      opening x,y +-0.8
                                 (0,0)
          planks (-0.6,-2.4)              bench+hat (2.3,-4.6)
     E(-1.65,-3.4) lantern (-1.3,-3.4,0.38)
            CAM A2 (-0.8,-6.2)     CAM A3 (-0.40,-6.85)
```

### A3. The crack's left half (CAM=crackL): see section 5 for the contract

- Same set, same blocking, same lantern, a different camera. Rendered for **31.14-41.34** on the crack clock.
- The elder's forearm, knee and the lantern sit soft in the bottom-left corner: the light is visibly at the outer edge.

### S1. Samar, a burned town (CAM=samar12, from the ch 8 burned kit)

- **Camera:** 35 mm, height 1.5, a continuous push **2.0 m forward over 7 s**, fast first and easing to a 2 % creep, aim
  on the church wall. Deep focus (f/8) once the veil clears.
- **Head (the 1 s handle and the first 1.5 s):** a smoke veil fills the frame, mid grey (#9a9a94) to match the parchment
  dissolve. It is 6-8 large soft smoke cards at 0.6-2.5 m from the lens that part sideways and thin. By 1.5 s the town
  reads; by 2.5 s the veil is gone. It must not sit as a flat grey fill after that.
- **Framing once clear, near to far:**
  1. a **charred post**, soft, 0.9 m from the lens, passing out frame left during the push;
  2. right of centre at 4 m, an **ash mound** with a collapsed bamboo frame and **one dull ember glow** (the only warm
     pixel in the shot, pulsing slowly);
  3. two rows of **charred house posts** (1.5-2.5 m tall, some leaning, four to a house) receding along a lane, with ash
     rectangles between them and fence stubs;
  4. left of the lane at 14 m, **one palm trunk with its fronds burned off** and a scorched banana clump;
  5. at 30-40 m, the **roofless stone church shell**: soot fans above the door and window openings, sky through the
     windows, at least **25 % of frame height** (not a thin band on the horizon);
  6. low forested hills as two grey silhouettes in haze. **No volcano, no cone, no peak.** No rice terraces as a feature.
- **Sky:** flat overcast, a slightly darker smoke band low on the right. Desaturated like `belfry_empty`.
- **Life:** 5-7 thin smoke threads from the mounds with different lean and speed, 30-40 ash flecks drifting left to
  right, the ember. Nothing else moves. **No figures, no animals, no belongings in close-up, no bodies, no graves.**
- **Tail:** the last 1.5 s hold on the creep for the logo click.

**What I need from ch 8** (`ch8_BUILDSPEC.md` did not exist when this was written; the ch 8 plan is `BURNED=1` on a copy
of `ph_town.py`): burned house = ash rectangle + charred post set + collapsed frame; ash mound with a smoke-thread
emitter and an optional ember; fence stubs; scorched palm (bare trunk, blackened on one side) and browned banana; the
stone church with soot decals and the roof gone; the grey overcast LOOK; no cards. On top of that kit ch 12 needs only:
a ground-level camera on a lane with the church on its axis, the smoke veil, the ash flecks, and hills without the
volcano. If ch 8's kit gives the church a tower, keep it but make sure it does not read as the Balangiga tower from
ch 10 B6 (this is another town).

## 4. Staging the lowering precisely

### 4.1 Who stands where (interior, both A2 and A3)

| Figure | Set, cell | Feet at | Notes |
|---|---|---|---|
| **H1, front hauler** | `c_pa77_farmer`, **`pa3n`** (profile, faces image right, hands above his head) | (-1.75, 0.0) | Fist in set.json: pa3 (273, 126) px in a 403 x 712 cell = 0.18 m right of the card's centre, 1.465 m up |
| **H2, rear hauler** | `c_pa77_hand`, **`pa3n`** (profile, crouched, hands at chest) | (-2.40, -0.55) | **No fist point in set.json** (`pa3: None`). Open `pa3n.png`, take the pixel at the top of the forward fist where the erased rope stub ends, and keep it in a `CH12_FIST` dict in `allentown.py` (don't edit set.json). Expect about 0.2 m right of centre, 1.35-1.40 m up |
| **E, the elder** | `c_pa77_elder`, **`pa2`** (kneeling, profile, lantern in the forward hand) | (-1.65, -3.4), facing +x | Check the cell for a stray second lantern at its left edge and mask it. His cell scale is 0.83 (kneeling): keep it |

- All three are seen within 10 deg of true profile from both cameras, so the 90 deg cells are the right cells. **Do not
  rotate the rope plane toward the lens** to "add depth": it would call for 60 deg cells and change the rope's screen
  angle that the crack contract fixes.
- **Nobody kneels at the opening.** The kneeling man with his hands on the lip (plate AL2, `ch12_SHOTS.md`) has no cell:
  the farmer's P2 sheet came back as rope pulls only. A standing figure placed near the bell would read as doing
  nothing, and 3D hands are banned. The bell is steadied by the two falls. (See 4.6 for the sheet to request.)

### 4.2 The rig: two falls, one per man

Each man has **his own rope**. From the sling eye above the crown, two ropes rise to the two blocks at (0, 0, 2.55) and
(0, -0.12, 2.55), pass over the sheaves, and run down and outward:

- fall 1 to H1's fist at about (-1.57, 0, 1.465): **35 deg above horizontal**;
- fall 2 to H2's fist at about (-2.20, -0.55, 1.38): **28 deg above horizontal**.

Why two: with the drawn ropes erased above the fists and the tails still drawn hanging from each man's hands, a single
rope passing through H1's hands on to H2 would give H1 two ropes out of one fist. Two falls let each 3D rope **end in
one drawn fist** and each drawn tail be that man's own slack. It is also sound rigging for a ton.

- Rope: hemp, radius 2.2 cm (`ROPE18_R`), `soft_rope()` copied from `balangiga.py`. **Under load: sag 0**, straight
  lines. The verticals from the sling to the blocks are straight too.
- **Rope ends, the cold open's method:** build the ropes after the cards are installed; a pre-pass steps every frame,
  reads each hauler card's matrix and maps the fist pixel to world; the rope's end sits there, **2 cm behind the card
  along the view ray**, so the drawn fist covers it. The rope must never cross in front of a forearm.
- **Tails:** the drawn tails stay. Under each man, 5 cm behind his card, a 3D **coil of the same rope** (4 loose turns,
  0.45 across) on the floor where the drawn tail reaches the boards, so the tail lands on something.
- Rope colour: match the drawn tails (sample pa3n's tail: straw-tan, about #b89a5a), not the Balangiga olive.

### 4.3 The descent: pays and checks, not a glide

A ton on hand ropes comes down in short **pays** with a **check** between them. One shared function (the Balangiga half
uses the same one, see section 5):

```python
def descent(T):            # T seconds on the shot's clock; returns p, 0 at the start, 1 at the end of pay 4
    P = [(0.0, 1.1, 0.00, 0.24), (1.5, 2.6, 0.25, 0.50), (3.0, 4.1, 0.51, 0.76), (4.5, 5.7, 0.77, 1.00)]
    if T <= 0:   return 0.03 * T                       # creeping before the first pay (handle)
    for t0, t1, p0, p1 in P:
        if T < t0:  return p0 - 0.01 * (t0 - T) / 0.4  # the check: 1 % creep, never dead still
        if T <= t1:
            s = (T - t0) / (t1 - t0)
            return p0 + (p1 - p0) * s * s * (3 - 2 * s)
    return 1.00 + 0.13 * min(1.0, (T - 5.7) / 2.0) ** 0.8   # the hold: a slow last creep
```

- **A2:** clock T = t - 16.60. Lip height z = 0.70 - 0.60 x p (from +0.70 to +0.10 at T = 5.35; p is about 0.95 there).
- **A3:** clock T = t - 32.14. Lip height z = 0.45 - 0.71 x p (from +0.45 to -0.26 at T = 5.7, then to -0.35 at 7.7).
- **At every check** (T = 1.1, 2.6, 4.1, 5.7): the bell overshoots down 1.2 cm and rebounds (2.2 Hz, damped in 0.5 s:
  rope stretch); both falls quiver (a 1 cm transverse wave, 3 frames); a little dust drops from the blocks; the blocks
  rock 2 deg.
- **Swing:** the bell is a pendulum from the blocks (period 2.7 s). In the rope plane +/-1.2 deg, across it +/-0.5 deg,
  each kicked by 0.3 deg at every check and decaying between. Pivot at the blocks, so the lip moves about 3 cm: small.
  **Twist:** a slow yaw, 5 deg one way over 6 s, then back. The lip never comes within 0.12 m of the opening's edges.
- The sling eye, the vertical ropes and the bell move as one. The ropes above the blocks do not swing.

### 4.4 The men (single-frame cells: what they do and what hides the rest)

There is **one rope cell per man at this bearing and no hand-over-hand cycle.** So the hands cannot be seen changing
grip. Staging that reads today:

- Each pay is an **ease**: over the pay the man's card tilts forward about its heel point by 2.5 deg (H1) / 2.0 deg (H2)
  (his fists travel about 6 cm toward the blocks), and at the check he **leans back** 3 frames, 0.5 deg past upright, and
  settles. H2 runs **3 frames behind** H1. On twos (stepped at 12 fps). The rope end follows the fist every frame.
- The rest of the pay-out is the rope sliding through closed fists, which is how a load is eased. It is invisible here
  because the 3D rope ends at the fist and the drawn tail below it does not move. **Do not animate the rope's twist
  travelling**, and do not add markers or knots on the falls.
- Between pays: breathing only (card scale y +0.4 %, 0.3 Hz).
- **What the camera does about it:** in A2 the focus is on the bell's lip and the men are a stop soft; the tilt takes
  their hands toward the top of frame as the bell goes down, so the eye follows the bell. In A3 H1 is at the outer edge
  and H2 is mostly cut by the frame. Neither shot is a close-up of hands.
- **Feet never slide.** The cards do not translate.

### 4.5 The lantern

- The elder's card does not move except breathing and one small beat: at T = 3.0 in A2 he **lowers the lantern 4 cm**
  (the card dips 4 cm and tilts 1 deg forward over 12 frames, on twos), as if to see into the gap. The shadows on the
  wall rise slightly as he does it: this is the one "individual action" besides the hauling.
- The point light sits at the drawn lantern's panes (measure the pixel as for a fist), **3 cm on the camera side of the
  card**. Over the drawn panes put a small emissive quad (amber, soft edge) with bloom so the lantern glows; the tin body
  stays dark.
- The light is parented to the card, so it dips with it.

### 4.6 A1 actions

- **The farmer** (`c_pa77_farmer`): walks from the wagon's tail to the door, **straight away from the lens**, cells
  `walk_away` fa1-fa6. Path (-2.6, -1.6) to (0.0, -0.2), 2.95 m, then one more step onto the threshold. **Each cell held
  4 frames** (6 cells = 1.0 s = two steps), ground speed 1.2 m/s (0.6 m a step). Starts at 14.10, reaches the threshold
  at 16.55. Before 14.10 he stands at the tailboard with his back to us (`s180`), from 13.6 the turn is none (he already
  faces the door). He walks **empty-handed**: the straw-carry pose (P3) was never drawn, and a 3D armful of straw stuck to
  a walk card would float. The straw is already on the steps.
- **The driver** (`c_pa77_driver`): stands at the near wheeler's shoulder, 0.5 m clear of the horse, cell `s150`
  (three-quarter back, whip in hand), looking toward the door. Breathing only. He touches nothing (no bridle or
  jerk-line pose exists).
- No one else outside.

### 4.7 Flow pose sheets to request (not needed for today's staging)

| Sheet | Figures | Hands | Buys |
|---|---|---|---|
| `pa77_farmer` **P4 rope pay-out cycle**, bearing 90, 4 frames | same man, same lean | frame 1 both hands high; 2 the upper hand opens and reaches down; 3 hands crossed mid-rope; 4 the lower hand takes over | a true hand-over-hand in A2 |
| `pa77_hand` **P3 pay-out cycle**, bearing 90, 4 frames | same | as above, at chest height | the second man in step |
| `pa77_farmer` **P5 kneeling at the bell**, bearings 45 / 90 / 135 | kneeling on one knee | both palms flat on a bell's lip at knee height, head turned to watch the gap | the steadier at the opening (and its mirror for ch 10) |
| `pa77_farmer` **P3 walking with an armful of straw**, bearings 135 / 180, 3 frames each | walking away | both arms wrapped round a straw bundle at the chest | A1's carry |
| `pa77_elder` **standing, lantern held low**, bearings 45 / 90 / 135 | standing | lantern at knee height in the near hand | a standing lantern-holder as on plate AL2 |

All rope sheets: **draw no rope above the hands.**

## 5. The crack contract (`TRANSITIONS.md` #5): for both builders

The **screen-space numbers bind both halves**. World numbers are given for the Allentown side; the Balangiga builder
derives their own to hit the same screen numbers, mirrored left to right.

**The right half is a new camera inside the belfry, not ch 10's shot B7.** `ch1011_SHOTS.md` B7 looks up from the
ground with the bell centred; that cannot mirror a bell sinking into a floor. Keep B7 as ch 10's hero and render a
separate `CAM=crackR` to this contract (B7b's position is the starting point).

| | Left half, Allentown (A3, `CAM=crackL`) | Right half, Balangiga (`CAM=crackR`) |
|---|---|---|
| Render | 1056 x 1080. The **outer 960 px are the visible half**; the 96 px on the **inner (right) edge** are bleed for the jagged matte | The same; bleed on its inner (**left**) edge |
| Lens | Sensor fit vertical, sensor height 20.25 mm, focal 35 mm (vertical FOV 32.3 deg) | Same |
| Camera | Pitch **12 deg down**, no roll, no pan during the shot; a straight push of 2 % of the subject distance over the whole render, linear | Same |
| Clock | **T = 0 at 32.14 s** of the ch 12 audio (the word "That"). Render T = -1.0 to +9.2 (245 frames) | The **same clock and the same frame range**, although the right half is only revealed at T = 2.84 ("In the Philippines"). It appears already in motion, level with the left |
| Bell size | Lip width **33 % of the visible width** (317 px) at T = 0 | Same on screen (their bell is smaller: bring the camera closer) |
| Bell position | Axis at **66 % of the visible width from the outer edge** (px 634 from the left) | Axis at 66 % from **its** outer (right) edge |
| Bell motion | The lip's centre is at **55 % of frame height** (from the bottom) at T = 0, **38 %** at T = 5.7, **36 %** at T = 7.7, following `descent(T)` in 4.3: y % = 55 - 17 x p | Identical, frame for frame |
| Swing | In the rope plane +/-1.2 deg, kicked at each check; seed phase 0 | The **mirror image** (sign flipped), same phase |
| Floor | The bell goes down **into an opening in the floor**. The opening's near edge crosses the frame at about 38 % of frame height; the lip sinks below floor level during the third pay and its near rim goes behind that edge | Down through the belfry floor's opening, near edge at the same height |
| Ropes above the bell | Two straight verticals from the sling to blocks **just above the top of frame** (the blocks are not seen) | Same; the headstock beam is above frame |
| Falls | Two ropes come down from the top edge and run **outward to frame left at 35 and 28 deg above horizontal**, each ending in a hauler's raised fists. They cross the top edge about 14 % and 18 % of the visible width outboard of the bell's axis | The mirror: outward to frame **right**, same angles. If only one soldier is on a rope, use the 35 deg fall |
| Haulers | Front man's body centred at **17 % of the visible width** from the outer edge, standing about 44 % of frame height, fists at about 80 % of frame height, hat at 89 %. The second man mostly cut by the outer edge. **No one at the opening** | The mirror, same sizes. No one at the opening unless a matching pose exists on both sides |
| Men's motion | Ease forward through each pay, lean back at each check (4.4), second man 3 frames late | Same beats on the same frames |
| Light | The key is **low and at the outer edge** (the lantern is in the bottom outer corner, in frame), warm; the inner side falls to blue shadow | Cold grey daylight from the arches on the outer side; the inner side falls to shadow |
| Bleed | Nothing essential within 8 % of the visible width of the inner edge: the matte is jagged | Same |

**Allentown world numbers that give this:** camera at (-0.40, -6.85, 1.70), looking along +y, pitch -12 deg; push
0.14 m along its axis over the 245 frames. Lip height +0.45 at T = 0. Check in a still at T = 0 before rendering: lip
width 317 +/- 8 px, lip centre at y = 594 +/- 8 px from the bottom, axis at x = 634 +/- 8 px.

**Mirror test (the reviewer does this):** flip the right half horizontally and lay it over the left at 50 % at
T = 0, 2.84, 5.7 and 7.7. The two lips coincide within 12 px, and the fall ropes within 3 deg.

## 6. Crowds

None. Five people in the whole chapter (two haulers, the elder, the walker, the driver), each specified above. The
"crowd" is the shadows: they must not move in sync (H2's lags H1's by 3 frames; the bell's swings on its own period).

## 7. Accuracy rules (do not break)

1. The church is **stone**, a plain meeting house. No brick, no pointed windows, no spire, no roofline or cupola in frame.
2. The bell is **whole**: no crack, no yoke, no legible lettering. 1.19 m across, 0.91 m tall. Wider than tall.
3. Farmers wear **round black or flat straw hats**, shirtsleeves, waistcoats, breeches. Only the elder has a tricorn.
4. A **Conestoga** with a **four-horse** team, boat-shaped blue bed, red gear. Not six horses, not oxen.
5. Night, late September: bare-ish trees, breath steaming. No snow.
6. Two or three **smaller bells** already under the floor.
7. Nobody armed; the musket leans on the wheel.
8. Samar: **no figures, no bodies, nothing implying them, no volcano.** Stilt-house posts and a stone church shell.
9. **Ignore from the plates:** AL4's tall narrow bell, flat wagon bed and high-backed pew; AL1's wagon lantern and
   closed cover; AL2's kneeling man and its single rope through two men's hands, and its moonlit window as a light
   source; SM1's volcano, high angle and rice terraces.

## 8. Acceptance checklist

**Set and look**
1. Bell silhouette measures width:height (lip to crown) 1.3 +/- 0.05; no crack, no yoke, a faint band, no letters.
2. Gable wall reads as individual fieldstones with quoins; no brick; nothing above the eaves in frame.
3. Floor shows separate boards, nail pairs, the sawn joist stubs and the stacked lifted planks.
4. Wagon bed sags in the middle and rakes at both ends; blue bed, red wheels; cover rolled back; straw in the bed.
5. Four horses, four different coats, full harness (collar, hames, traces, breeching on the wheelers, jerk line).
6. Every shot has a soft foreground layer, a subject, and a background layer; no flat grey fill; no thin horizon band.
7. Indoors the only light is the lantern: one warm source, shadows slate-blue not black, no light pool from the window.
8. Outdoors the doorway is the only warm thing; no lantern on the wagon.
9. The wall shows the two men's shadows (heads near 2.7 and 3.1 m), the shear legs' A and the bell's shadow, as shapes
   as clear as on plate AL2.
10. Cards are warm on the lantern side and cool on the far side; none looks pasted on.

**The lowering**
11. Each fall rope ends inside a drawn fist on every frame (step through all frames): no gap, no rope over a forearm.
12. Each man has exactly one rope above his hands and one drawn tail below; each tail lands on a 3D coil.
13. The falls and verticals are dead straight under load; they quiver only at the checks.
14. The bell comes down in four pays with a creep between; it is never dead still and never glides at constant speed.
15. At each check: rebound of the bell, lean-back of the men (H2 three frames late), dust from the blocks.
16. The swing is under 1.5 deg, the twist under 6 deg; the lip never touches or passes through the floor edge.
17. The bell's wall shadow sinks and sways with the bell; the shadows breathe with the flame.
18. No figure's feet slide; no card is edge-on; no detached limbs; nobody near the bell without a pose.
19. The two small bells in the straw are visible by the end of A2.
20. The elder's lantern dip at T = 3.0 moves the light and the shadows with it.

**A1**
21. The walker steps at 2 steps a second over 1.2 m/s, faces the door, and is in the doorway on the cut at 16.60.
22. The near leader's head is soft foreground at the start and off frame left by the end; nothing clips the lens.
23. Each horse has its own idle timing; the near leader's head toss is at 14.9 s; breath steam shows; hooves planted.
24. At the end the door is at least 26 % of frame height.

**A3 / contract**
25. The T = 0 still passes the three pixel checks in section 5.
26. Lip at 55 % (T = 0), 38 % (T = 5.7), 36 % (T = 7.7), each +/- 1 %.
27. The lantern is in the bottom outer corner; nothing essential in the inner 8 %; 96 px of bleed rendered.
28. The mirror test against the Balangiga half passes (when that half exists).

**S1**
29. No figure, animal or volcano; the church shell is at least 25 % of frame height.
30. The veil fills the frame at the head and is gone by 2.5 s; one ember is the only warm colour.
31. Smoke threads differ in lean and speed; the push never stops dead.

**All shots**
32. Camera moves are eased with no jerk at the cuts; A1 cuts out on the walker's motion, A2 cuts in on a pay.
33. Shot lengths match the timeline table to the frame.
34. No violence, no weapon in a hand.
35. The builder's notes list every motion problem seen and not fixed.

## 9. Changes from `ch12_SHOTS.md` (so nobody builds the old version)

- **Timing** is from the recorded narration. A3 runs 7.7 s on screen, not 6, and the descent takes 5.7 s, not 4.
- **Contract:** pitch 12 deg (not 15), lip 55 % to 38 % (not 30 %), bell size and position now fixed in pixels, one shared
  `descent()` and one shared clock. At 15 deg and 30 % the haulers' hands sit on the top edge with no rope showing and
  the bell disappears under the floor during the hold.
- **Two falls**, one per man, instead of one rope through four hands.
- **No kneeler at the opening** and no standing lantern-holder: the elder kneels in the foreground with the lantern.
- **Shear legs stand in the rope plane.**
- **A2 cranes up**, not down.
- **A1:** the walker carries nothing; no wagon lantern; the driver holds nothing.
- **The lantern is the only light indoors:** the moon fill from the window is gone.

## 10. Risks and build order

**Risks**
- EEVEE shadow-only proxies may not work (Is Shadow Ray). The fallback planes are specified; decide in the first still.
- Point-light shadows from 3 m can go soft or noisy on the wall: raise the shadow cube size and soft-shadow samples, keep
  the light radius small.
- `pa77_hand pa3n` has no fist point and is drawn slimmer than the farmer in some cells; check his height against H1.
- The farmer's `fa` walk has three mirrored frames: watch it at speed for a hop.
- The drawn rope stubs at the fists point more steeply (about 55 deg) than the 3D falls (35 and 28 deg). The fist
  should hide it; if a stub shows, erase 6-8 more pixels in a local copy of the cell.
- The horse is the largest new model and it is the foreground of A1: a crude head there fails the shot.
- S1 depends on ch 8's burned kit, which is not specified yet.
- The Balangiga half may be planned to the old contract: the main session has to pass section 5 to that builder.

**Order (stills that prove the hard parts first)**
1. The bell alone on grey: silhouette ratio (check 1).
2. Interior set + lantern + shear legs, **no people**: the wall shadows of the legs and bell (checks 7, 9).
3. H1 and H2 cards in, with shadow proxies or the fallback: one still. Then the ropes: stills at T = 0, 1.1, 5.7 of
   A3, zoomed on the fists (checks 11-13).
4. A3 T = 0 still against the pixel checks (25). Send that still to the ch 10 builder.
5. The descent as a 50 % playblast of A3 (checks 14-17).
6. A2 camera, first and last frame.
7. One horse on grey, then the team and wagon, then A1 first and last frame.
8. S1 once the ch 8 kit exists.
9. Motion previews of all four, the contact sheet, the animatic in order A1, A2, (desk slug), A3, (parchment slug), S1.
