# Ep 3 ch 9 "The Siege": the Tartar Wall. Build spec

Dec 1, 2026, Fable scene planner. For the Opus builder (`ep3/blender/ch9_wall.py`, `ch9_edit.py`, `NOTES_ch9.md`) and
the Fable reviewer. Sources: `ch9_SHOTS.md`, `ch9_LOG.md`, `../research_v2/FACTS_ch9.md`, `../TRANSITIONS.md` #4,
`../public/audio/ch09_the_siege.words.json`, the coverage sheets. Where this spec differs from `ch9_SHOTS.md` it says so
and why; this spec wins.

## 1. Intent

- **Trapped, and small.** A brick road in the sky, 12 m wide and 13 m up, and a handful of Marines behind a wall of
  sandbags. Nothing fires. The threat is distance: 180 m of empty paving, a far barricade, the Qianmen, smoke.
- **Then the world arrives.** The same wall in gold light with soldiers on it and under it. It looks like a rescue; the
  VO says it was also about railways, ports and trade.
- **The door.** Hay's paper door opens and we walk onto the wall with American soldiers. Same axis as the siege shot, so
  the viewer knows the place and reads the change.

## 2. The set

### 2.1 Coordinates (use these exactly; every number below is in them)

- **Origin** = centre of the paving at the rear (east) face of the Marines' barricade. **Z = 0** = the paving.
- **+X = west** (toward the Qianmen). **+Y = south** (the outer, crenellated side, Chinese City). So a camera looking +X
  has the crenellated parapet on its **left** and the plain parapet and the legations on its **right**.
- Street level both sides: **Z = -13.0**.

```
            N (legations, -Y)                                    top-down, not to scale
   street   ____ramp rises west_____ landing
  x=-74 ___/________________________|gap|T                              plain parapet y=-6
  =========================================================================================== ...  -> Qianmen
     bastion A                 CH9-4 cam        CH9-1 cam     ||B                 (far barricade   x=+345..+415
     (CH9-3 cam at its          -38 -> -28        x=-16       ||B  barricade      x=+180)
      west flank)               y=-1.09                       ||B  x=0..+1
  ====|_______|============================================================|__bastion B__|=== ...
     x=-75..-55                                 crenellated parapet y=+6    x=+90..+110
            S (Chinese City, +Y)        road y=+40..+54, moat y=+58..+78
   T = sandbag traverse x=-12..-11     gap = ramp head x=-18..-12
```

### 2.2 The wall (true scale; this is the drama, do not shrink it)

| Piece | Dimensions | Surface |
|---|---|---|
| Wall body | Top **Z 0**, street **Z -13**. Paved walkway **12.0 m clear** between parapet faces (y -6.0 to +6.0). Both faces battered 1:8 (base about 3.3 m wider than the top). Modelled x **-130 to +345** (meets the Qianmen terrace), then a plain strip on to +700 in haze | Faces: large grey brick in courses 0.12 m high (geometry bevels on the near 60 m of any camera, a course-line colour pattern beyond). Per-brick value jitter +/-6%, rain streaks below every crenel, a darker damp band on the bottom 2 m, patches of lost facing showing rubble core, grass and two saplings rooted in the face |
| Paving | The whole 12 m. Bricks 0.48 x 0.24 m, running bond across the walkway. Real instanced bricks within 45 m of each camera, flat tinted strips beyond | Worn and uneven: z jitter +/-1 cm, 3 sunken patches, 2 areas of broken/missing bricks showing rammed earth, a wheel-worn centre lane slightly paler. Dust drifted against both parapet feet. **Grass tufts in the joints** (about 1 per 3 m2, denser at the edges), 5 or 6 knee-high weeds, 2 saplings 0.6-1.0 m at the parapet foot |
| Outer parapet (south, y +6.0 to +6.6) | Crenellated. Solid base 1.0 m, merlons to **1.8 m**. Merlon 1.5 m long, crenel 0.5 m, pitch 2.0 m, 0.6 m thick. One 0.15 m square loophole low in each merlon. Sloped brick cap | Same grey brick, caps paler and chipped; 1 merlon in 12 broken down to the base; lichen-ochre staining on the caps |
| Inner parapet (north, y -6.0 to -6.45) | **Plain, 0.9 m high**, 0.45 m thick, rounded cap | As above, lower and more broken; a 3 m stretch near x=+30 fallen to 0.4 m |
| Bastion A | x -75 to -55, projects south to y +18.6, same height and parapet as the wall | Its west flank (x=-55) is a 13 m sheer brick face: CH9-3's scale wall |
| Bastion B | x +90 to +110, projects to y +18 | The "bastion bump" seen mid-ground left in CH9-1 and CH9-4 |
| Ramp (north face) | **A sloped brick horse ramp, no steps.** Runs along the wall face, y -6.5 to -10.5 (4 m wide), rising **westward** from the street at x=-74 to the top at x=-18 (13 m in 56 m, about 13 deg). Flat landing x -18 to -12. The inner parapet is open (the gap) x -18 to -12. Ramp's own outer parapet 1.0 m | Brick laid on edge with a raised rib every 0.6 m (anti-slip ridges, 3 cm high). Worn smooth down the middle |
| Traverse | Sandbag wall **1.6 m high, 1 m thick**, x -12 to -11, from the inner parapet (y -6) out to y -3.8. It screens the ramp head from the west (W5) | Same bags as the barricade, 2 coloured ones |

**Ignore from the plates:** P2's narrow walkway and oversized left parapet; P4's stairs (ramp is sloped); P3's column in
a channel between two walls and its striped flag; the red bricks in P1/P2/P4 (the wall's bricks are **grey**; loose
bricks are grey with paler broken faces).

### 2.3 The barricade (x 0 to +1.0, across the walkway)

- Two overlapping wings so men can pass: south wing y +6.0 to -0.6 at x 0..+1.0; north wing y -6.0 to +0.6 at
  x +1.6..+2.6 (a dog-leg gap between them, not a straight opening).
- **1.3 m high**, 7 courses, bags 0.70 x 0.35 x 0.19 m in running bond, two deep. Four bag meshes (plump, sagged,
  split-corner, flat), each instance with random yaw +/-8 deg and slump. About 260 bags. The top course is irregular:
  3 bags slumped, 2 loophole gaps framed by bricks.
- **Colour (W4):** 85% plain sacking (three tans). **15% coloured, clustered, not sprinkled:** dusty pink damask,
  mustard, faded teal, a blue-and-cream ticking stripe, one deep red with a faded gold flower. Two-tone flat patterns
  only (stripe, diamond, a simple flower block), all dusted down toward the sacking colour. Put **two clusters on the
  rear (east) face** at y +3.5 and y -2, where every camera sees them, and 3 single bags on the top course.
- Grey brick revetment at both wing ends (stacks 0.9 m high) and loose bricks at the foot. **Keep the south stack west
  of x=-1.0** (CH9-4 door-edge rule, section 3).
- Dressing behind it (x -4 to 0): a canvas fly on four poles at y -5.5..-3 (2.5 x 2.5 m, 1.9 m high, one edge loose
  and flapping), 3 wooden ammunition boxes, a water bucket, 2 blanket rolls, a tin kettle, an unlit lantern on a box.
  No flag on the barricade.

### 2.4 The far end

- **Chinese barricade** at x=+180: a low brick and bag wall 1.5 m high across the walkway, 3 plain triangular banners on
  poles (dull red, yellow, white; **no devices**) moving in the wind. No figures.
- **Qianmen gatehouse:** terrace x +345 to +415, y -26 to +26, top at Z +0.5. Gatehouse footprint 41 m (along X) x 21 m
  (along Y), so **the cameras see its 21 m gable end.** 27 m tall above the terrace: two storeys, **three eaves**, hip
  and gable roof with upturned corners, grey tiles with a green edge, red columns and walls, a railed gallery. Build it
  as real geometry (about 600 faces), intact. It reads as a two-tone silhouette at dusk and with red and green just
  visible in the gold shots.
- **Archery tower:** a blockier grey tower at x +350..+390, y +95..+115, top Z +25, rows of small dark windows, in
  deeper haze than the gatehouse. Intact (its fire is unconfirmed). It must sit left of the door edge in CH9-4.
- True scale first. If the gatehouse silhouette is too weak in the CH9-4 landing still, scale the gatehouse alone up to
  1.25x and note it; never move it nearer.

### 2.5 Below the wall

- **North (legations), seen in CH9-2 and over the low parapet in CH9-1/4:** a dirt wall-street y -11 to -19; then the
  American legation compound directly below x -45..+35: grey-tiled courtyard buildings (copy and adapt the roof kit in
  `ep2/blender/ph_town.py`, with curved grey tile rows, ridge lines, eave shadows), one two-storey Western brick
  building with a veranda, a stable yard, a well, sandbagged gate, stacked furniture as a street barricade. 14 scholar
  trees (low-poly, 6-9 m). **Bare flagpoles** with halyards near (flags are down at dusk); 3 far flags (over 120 m off)
  as two-colour specks. Beyond 150 m: instanced roof blocks and tree clumps in haze; far NW, a few slivers of
  ochre-yellow roof (the Imperial City) at 800 m+.
- **South (Chinese City), seen in CH9-3:** scrub berm y +10..+40; **dirt road y +40..+54** with ruts and a paler centre;
  moat y +58..+78 (shallow water, reed clumps, mud banks; it carries the sky colour); from y +85 a field of courtyard
  roofs with lanes, awnings, trees, 2 shop signs poles, out to 600 m in haze. Roofs need tile rows and ridges within
  200 m; this field fills half of CH9-3 and must not be flat grey blocks.

### 2.6 Light: three states of one set (`LOOK=dusk|gold|last`)

Sun azimuths are compass degrees (270 = due west = +X). The afternoon sun is placed a little south of the wall axis
so merlon shadows rake the paving; a small licence.

| State | Shots | Sun | Sky and colours | Shadows, haze |
|---|---|---|---|---|
| **dusk** | CH9-1, CH9-2 | **Below the horizon.** Glow centred az 275 directly behind the Qianmen. A weak warm rim light from az 275, alt 2 deg (#ffb37a) | Sky top #5a6a8c, mid #d98a6a, horizon #f2b272, glow #ffd9a0. Paving reads dusty blue-grey #6e7688; cool ambient #6f7fa8 | Shadow tone #4a4f6e. Warm haze #c98f78; the Qianmen at about 35% contrast against the glow. Two legation windows lit (#ffcf7a) |
| **gold** | CH9-3 | az **250**, alt **24** deg, #ffd08a, strong | Sky pale warm blue #9fb7c4 to cream #f0dcae. Bastion A's west flank fully lit; the main south face in raking light that picks out every course | Shadow tone #6a6f8a. Dust haze #e8cf9a over the road, thicker low |
| **last** | CH9-4 | az **262**, alt **7** deg, #ffb866. The disc sits in haze at about frame x 0.36, y 0.23 at the landing frame | Sky #8195ad to #f1c98c | Shadow tone #565a7a. **Merlon shadows rake long across the paving toward the camera and right.** Haze #e6b47c |

Cards: lit as in ch45/kawit (flat, tinted to the state), with a warm rim on the sun side in dusk and last. Card ground
shadows by the kit's method; check they are not hairlines (the sun is nearly in the card plane in CH9-3).

### 2.7 Life (wind from the south-west in every shot)

- **Smoke:** 5 thin columns (copy `smoke_mat` and the ribbon/card method from ch45), 2 over the Chinese City, 2 over the
  Inner City to the north-west, 1 beyond the archery tower (not from it). All lean north-east and drift slowly.
  None within 150 m.
- **Swifts:** 20-30 tiny 3D birds (adapt `pigeon3d.py`: two-triangle wings) wheeling round the Qianmen, plus 3 that
  cross the mid-ground once per shot.
- **Wind on things:** grass tufts and saplings sway (2 phases), the fly's loose edge flaps, the far banners move, dust
  wisps along the paving (use `specks`).
- People on twos. Breath/weight shift on every still figure via `life()` with different periods.

## 3. The shots

Chapter time C = seconds in `ch09_the_siege.wav`. 24 fps. Each clip has 1 s handles; frame numbers are clip frames
(f0 = clip start). `ch9_edit.py` holds these as **absolute word times** (no 178 wpm estimate).

### VO plan (what plays over what)

| C (s) | Line | Picture |
|---|---|---|
| 0.50-5.16 | "In the summer of 1900 ... to China." | Map transition (not this scene) |
| 5.44-22.82 | "In northern China, life had been getting harder ... wrecked the farms of the north." (the causes) | EXPL map. No 3D: the map says it more clearly (SHOTS decision stands) |
| 23.10-43.58 | "In 1899, a movement rose ... the Empress Dowager Cixi, took the Boxers' side" | DESK: Boxers stereo card, then the Cixi card |
| **43.58-50.54** | "...and declared war on the foreign powers. / For fifty-five days, the Boxers and Chinese troops kept the foreign diplomats of Beijing" | **CH9-1.** The cut to the wall lands on "declared war": the picture is the war. Fallback if the desk needs the full line: cut in at C 45.70 (inside this clip) |
| **50.54-54.30** | "...trapped inside their walled neighborhood. / Eight countries sent" | **CH9-2.** The rack lands on "walled neighborhood"; "Eight countries" plays over the small quarter they came for |
| 54.30-60.20 | "...about eighteen thousand soldiers ... straight from the Philippines." | EXPL flag cards, counter, dotted line to Manila |
| **60.20-66.00** | "The soldiers came to rescue their diplomats, and to protect their countries' railways, ports and trade." | **CH9-3.** Recommended: whole line on 3D, with the three EXPL icons as small paper tags over the lower right on "railways" 64.14, "ports" 64.82, "trade" 65.48 (EXPL agent's call). **Alt cut-out at C 63.95** back to the flag cards for the icons; the shot's beats all land before it |
| 66.12-82.64 | The indemnity (two sentences) | EXPL silver counter and the price tags. No 3D |
| 83.54-87.60 | "The Philippines was the doorstep to China, and the United States had just" | DESK: push to the door card |
| **87.60-96.60** | "...walked through it." (ends 88.58) then music and the logo click | **CH9-4** through the door |

### CH9-1. The wall at dusk (LOOK=dusk)

- **Clip:** C 42.58-51.54, 215 f. Cut in f24, cut out f191. "For" f80, "the Boxers" f120, "kept" f162.
- **Camera:** 24 mm, z **2.2**, x **-16**. Crab **north** 2.0 m, y **+4.5 to +2.5**, across the whole clip, one eased
  curve whose velocity is never zero inside f24-f191. Aim empty fixed on the barricade centre (0, 0, 0.9). Focus on the
  aim (16 m), f/2.8.
- **Change from SHOTS:** the barricade is 16 m from the lens, not 25 m. At 25 m a kneeling Marine is 5% of frame height
  (56 px) and fails the "readable subjects" bar. At 16 m he is 8% and standing figures 13%, still small against a
  barricade that spans half the frame and 180 m of empty brick behind it.
- **Start frame:** the nearest merlons of the south parapet fill the left 18% of the frame, soft (they enter the frame
  3 m from the lens). Barricade across the centre, its left end tucked behind the merlons. Qianmen at about x 0.39 on
  the glow. Bastion B a bump on the left parapet line beyond the barricade. Right third: the low plain parapet, tree
  tops and legation roofs beyond it, 2 smoke columns.
- **End frame:** the merlons have slid out to the left 5%; the whole barricade is clear; Qianmen at about x 0.44.
- **Soft foreground:** the merlons (left), plus two out-of-focus grass tufts and a broken brick low in the frame at
  1.5-2.5 m. Nothing nearer than 1.2 m.
- **Crosses frame:** the pacing sentry (below), 3 swifts, a dust wisp.

```
 x=-16 cam (y +4.5 -> +2.5)                  x=-3 lane            x=0 barricade   (top-down, +Y up = south)
 merlon merlon merlon ...........................................[brick stack]
   C>                                         ^                   M1 pa4   y=+4.2
    \  aim -> (0,0)                           | M6 walks          M2 pa5   y=+1.8
     C'                                       | y -5 -> +4.5      M3 pa4*  y=-0.6   (* mirrored)
                                              |                   M4 pa3   y=-2.4
                                    [fly, boxes y -5.5..-3]       M5 s180 -> pb2  y=-4.2, x=-1.5
```

- **Figures (all `marine00`, all face west, seen from behind; x=-0.9 unless given):**
  - M1 y +4.2 kneel `pa4` (3/4 back). M2 y +1.8 kneel `pa5` (back). M3 y -0.6 kneel `pa4` mirrored. M4 y -2.4 kneel
    `pa3` (profile, turned to look along the line). Rifles are upright beside them as drawn; nobody aims.
  - **M5, the sentry:** standing at (-1.5, -4.2), `s180`. f118-f122 cross-fade to `pb2` (back view, arm out toward the
    far barricade) on "the Boxers and Chinese troops"; hold; f166-f170 back to `s180`. Scale and foot position
    identical between the two cells (pin the feet).
  - **M6, the pacer:** `marine00` profile walk `ea` (6 frames, rifle at the trail) along x=-3.0 from y -5.0 (f0) to
    about y +3.5 (f215), heading south = moving image-left, **0.95 m/s**, never stopping in the clip. Step rate:
    measure the stride in the cells (toe-to-toe px / 680 x 1.7 m x 2 per cycle) and set the cell hold so
    stride x cycles/s = 0.95. He passes behind M5 (x -1.5 is nearer the barricade; M6 is nearer the camera: check
    the draw order by depth).
- **SHOTS asked for** men aiming over the bags, one sitting, one with a field glass. **None of those are drawn.** The
  staging above works today; pose sheets in section 4.
- **Cut out** on M5's arm coming down and the crab still moving.

### CH9-2. Over the parapet, into the legations (LOOK=dusk)

- **Clip:** C 49.54-55.30, 138 f. Cut in f24, cut out f114. "trapped" f43, "walled" f67, "neighborhood." ends f85,
  "Eight" f92.
- **Camera:** 50 mm, start (-7.0, -1.2, 2.4) looking north (-Y), tilt **-8 deg**; end pushed 0.5 m north, tilt
  **-23 deg**. One eased move f0-f100, then a creep (never a dead stop). f/2.8.
- **Marine:** `marine00` kneel `pa4` at (-8.3, -5.4), 3/4 back, at the inner parapet, lower-left third, about 60% of
  frame height at the start. **4.4 m from the lens, not 1.2 m** (SHOTS): at 1.2 m the 680 px card would be enlarged
  five times and turn to mush.
- **Focus:** on the Marine f0-f50; rack f50-f72 to the legation roofs (45 m); hold. The rack lands on "walled".
- **Start frame:** Marine sharp lower-left, parapet cap across the lower third, roofs and trees soft beyond, a strip
  of dusk sky with one smoke column across the top 15%.
- **End frame:** no sky. The wall's battered face falls away down the left edge to the wall-street 13 m below; the
  ramp with its ribs climbs along the right side with the traverse at its head; the legation courtyard, veranda
  building, bare flagpole and two lit windows fill the frame; the Marine's hat and shoulder soft at lower-left.
- **Life:** the two windows flicker; a third lights at f80; tree tops sway; smoke; one swift below eye level. No people
  below (no civilian set is drawn).
- If the edit wants one shot only, drop this one and run CH9-1 to C 54.30 (its tail handle must then be rendered
  to f305).

### CH9-3. The relief column under the wall (LOOK=gold)

- **Clip:** C 59.20-67.00, 187 f. Cut in f24, cut out f163; alt cut out f114. "soldiers" f34, "rescue" f54,
  "diplomats" f67-f84, "railways" f119, "trade." ends f160.
- **Camera:** **50 mm** (SHOTS said 35; at 35 the column is 6% of frame height), position (-52.0, +4.0, **2.6**), i.e.
  2 m inside the south parapet and above the merlon tops. Tilt -12 deg. **Pan right 14 deg** (aim from 6 deg east of
  south to 8 deg west of south) with a 0.8 m push south, one eased move over f10-f170. Focus on the road (45 m), f/4.
- **Why here:** Bastion A's west flank (x=-55) stands in the left third as a sunlit 13 m cliff with a Marine on top
  and the column coming round its foot. That one frame shows the wall's height.
- **Start frame:** bottom 7%: the main parapet's merlon tops, soft (the foreground layer; they slide left with the
  pan). Left 36%: Bastion A, its flank dropping out of the bottom of frame, its crenels across the upper left, Marine
  R1 standing on its south-west corner at about x 0.23, y 0.14-0.45. Right of the bastion's corner: the road at
  y 0.8-0.9 with the column, the moat, then the Chinese City roofs in gold haze to the top of frame. **No sky.**
- **End frame:** the bastion is a sliver at the left edge; the road runs across the lower third with the Sikhs marching
  out to the right; long shadows fall left and a little toward us.

```
 top-down (+Y down = south here), camera looks south
        x=-75      -55   -52 cam
  ========[ bastion A ]===C=========================== parapet y=+6
          [        R2 ]
          [        R1 ]  <- R1 at (-56,+17), R2 at (-56,+14.5)
          [___________]y=+18.6
                       \  sight line past the corner: road visible only west of x=-61
  road y=+43 lane:   . . us us us us us us ->                 (marine00 ea, 1.4 m/s)
  road y=+47 lane:  RU RU | JP JP JP | BR BR BR BR |      SK SK SK SK SK ->   (sikh00 ea, 1.3 m/s)
                    -62    -59..-56    -54..-49           -46..-38 at f24
```

- **On the bastion (`marine00`, backs to us, looking south-west at the column):**
  - R1 at (-56.0, +17.0): `s135`, cross-fade f40-f44 to **`pb1`** (pointing, arm out to image-right, toward the
    column) on "came to rescue"; holds to the end. Use the P3-sheet cell with one rifle. Feet pinned.
  - R2 at (-56.0, +14.5): `s150`, turns to `s135` over f70-f90 (the v3 cross-fade), following the column.
  - Both stand behind the bastion's flank merlons: lower legs hidden, which grounds them.
  - **No hat wave today** (not drawn). When the sheet exists, R2 becomes the waver.
- **The column (order from the head, per R2):**
  - **Sikhs (`sikh00` walk `ea`):** 5 ranks of 4, files 0.9 m apart across y +45.6..+48.4, ranks 1.6 m apart. Head at
    x=-38 at f24, **1.3 m/s** west for the whole clip (already marching at f0). They march in step by rank; offset each
    rank by one cell and put 3 men a cell out. Rifles at the slope as drawn.
  - **British (`brit00` `s090`), halted:** 14 men x -54..-49 in loose fours, at ease.
  - **Japanese (`jap00` `s090`), halted:** 8 men x -59..-56.
  - **Russians (`rus00` `s090`), halted:** 6 men x -62..-60, half hidden by the bastion's corner at the start.
  - **Americans (`marine00` walk `ea`, campaign hats, rifles at the trail):** 8 men in twos on the near lane y +43,
    emerging from behind the bastion's corner from f40, **1.4 m/s**, overtaking the halted blocks. (`us_c9` walks carry
    no rifle, so they are not used moving.)
- **The partial sets are only seen as drawn:**
  - Every `brit00` / `jap00` / `rus00` figure is a **standing, halted** man (they have no walk cells; none of them
    moves along the ground). Life is a breath bob and, for 5 of them, a turn.
  - **Yaw each stander so its true bearing to the camera at mid-pan is within 10 deg of its drawn bearing** (90 for the
    files). The halted blocks therefore stand slightly fanned, which is how a halted column looks.
  - 5 men (2 British, 2 Japanese, 1 Russian) cross-fade `s090` to `s035` between f50 and f95, staggered 8-12 f apart,
    turning to look up at the wall; place and yaw them so `s035` is true to within 10 deg. `s145` is not used here.
  - `jap00` has dark outlines and a cap star: keep them at 45 m or more and never in the sharpest plane (put the focus
    aim on the Sikhs).
- **Crowd timing:** breath periods 2.6-4.1 s, random phase. No two adjacent standers share a cell mirror state and
  phase. One British man near the front shifts weight (a 4 cm x slide over 12 f, feet on the far side hidden by the
  next file).
- **Dust:** a low haze sheet over the road, thicker behind the marching feet (`specks` drifting north-east), lit gold.
- **No flags in this shot** (no bearer pose exists, and none may be readable). No gate, no arch, no ladder.

### CH9-4. Through the paper door (LOOK=last). Build and render this first.

- **Clip:** C 86.60-96.60, 240 f. **T0 = f24 (C 87.60): the door leaves start to open; this is "frame 1" of the
  composition spec.** "walked" f31, "through" f37, "it." ends f48. Settle and logo click **f192** (C 94.60).
- **Camera:** 35 mm (sensor 36 mm, 16:9), looking exactly +X, **level (no tilt, no roll, no pan, ever)**, at
  **y = -1.09, z = 1.44**. Put the horizon at frame y 0.44 with **lens shift** (`shift_y` about -0.034; check the
  sign), not with tilt, so verticals stay vertical.
  - x(f0) = -40.4; constant 0.10 m/frame to f48 (so **x(T0) = -38.0**, x(f48) = -35.6); then a smooth deceleration
    f48-f192 from 2.4 m/s to 0.12 m/s (x(f192) = about -28.0); then a 0.12 m/s creep to f240. About 10 m after T0.
    **Change from SHOTS** (6 m in 6 s): the move has to arrive at walking speed out of the door and stay beside the
    walking men.
  - Deep focus: f/11, focus 25 m.
- **Why y -1.09 and z 1.44, not the centre line at 1.6 m:** SHOTS' three numbers (vanishing point y 0.44, left parapet
  at the left edge y 0.62, right parapet at the right edge y 0.70, all measured **from the top of the frame**) can only
  all be true for the paving/parapet joint lines of a 12 m walkway if the lens is 1.09 m north of centre and 1.44 m
  up. The frame numbers win.
- **The landing composition (must hold at T0; a forward dolly on the axis keeps the lines true at every frame):**
  1. Vanishing point of the wall's long lines at **x 0.500, y 0.440**. The Qianmen terrace sits on it; the gatehouse
     rises from it to about y 0.32, about 5% of the frame wide.
  2. The **foot of the crenellated parapet** (paving joint, y=+6) leaves the **left** frame edge at **y 0.62**. Merlon
     tops run above the horizon, from about y 0.40 at the left edge to the vanishing point.
  3. The **foot of the plain parapet** (y=-6) leaves the **right** frame edge at **y 0.70**; its cap at about y 0.54.
  4. The **door rectangle** is x 0.31-0.69, y 0.12-0.90. At T0, **wholly inside it:** the Qianmen, the whole barricade
     (x 0.32-0.63 at 38 m), the Marines at it, the sun disc, walkers W1 and W2. **Wholly outside it:** the ramp gap
     and anyone at it (x 0.74+), the archery tower (x 0.22-0.30).
  5. **Nothing discrete straddles x 0.29-0.33 or x 0.67-0.71 at T0.** Only the paving, the parapet lines, the sky and
     haze may cross the door edges. (The parapet feet cross them at x=-1.7 on the left and x=-12.9 on the right:
     keep stacks, weeds, bags and people 1.5 m clear of those two spots.)
  - Print the projected frame coordinates of (500, +6, 0), (-24.2, +6, 0) and (-28.45, -6, 0) at T0 in the notes:
    they must come out at (0.50, 0.44), (0.00, 0.62) and (1.00, 0.70) to within 0.005.
- **Soft foreground:** none is possible on the axis at T0 (the door card is the foreground). From f60 on, two grass
  tufts and the raking merlon shadows pass low in frame, and W1 is the near subject.
- **End frame (f192):** barricade 28 m off across the middle 43% of the frame, Marines turned toward us, W1 and W2 big
  in the middle distance walking in, the ramp gap at the right edge with a hat and rifle coming up, flag colours
  above the traverse, the low sun left of the Qianmen, swifts.

```
 top-down, +Y up = south.  camera axis y=-1.09
  merlons ................................................................................ y=+6
                          W2 lane y=+1.4  ---------------------------->      B1 pa5 (still watching west)
  C --> (-38 .. -28)                                                         B2 s000   B3 ga walk toward us
                          W1 lane y=-2.6  ---------------------------->      B4 pb3 (hails)  B5 s022
                    ____                 T                         N group: SK s150, BR s145, RU s035, JP s150
  ___________ramp___|gap|________________|__________________________________________________ y=-6
     heads rise ->  -18..-12   traverse -12..-11                    (-7..-4, y -5.2..-4.4)        x=0
```

- **Who walks in (all `marine00`; Marines were in the relief force, and its Marines did go up on the wall).** These
  are the Americans the line is about. `us_c9` is not used walking (no rifles in its walk cells).
  - **W1:** walk-away `fa` on lane y=-2.6, x=-24.0 at T0, **1.25 m/s**, already walking at f0. Stays 11-14 m ahead of
    the lens (about 22-27% of frame height) for the whole shot. Never stops in the clip.
  - **W2:** `fa` on lane y=+1.4, x=-20.0 at T0, 1.2 m/s, phase offset 3 cells from W1.
  - **W3, W4:** come up the ramp (y=-8.5) heading west, `fa`. On the ramp their feet are below the parapet: first a
    hat, then shoulders rise above the plain parapet over the last 6 m of slope. They cross the landing and drift onto
    lane y=-4.2 by x=-8 (a heading change under 20 deg, so the `fa` kit holds; if the v3 picker fades to `ha`, that is
    fine). W3 reaches the gap at f70, W4 at f120. Their z follows the ramp surface exactly.
  - **W5, W6:** on the ramp behind them, heads only, at f150+.
  - Step rate for all: measured stride x cycle rate = ground speed (as CH9-1). The camera's own motion must not be
    mistaken for foot slide: check feet against paving joints in a locked-off test render.
- **Flag colours "moving along the top" without a bearer pose:** two staffs with plain swallow-tail pennants (one dull
  red, one white over blue; **no stars, stripes, discs or crosses**), 0.5 x 0.3 m, on 2.8 m staffs. Each is parented
  to a hidden walker on the ramp (z from the ramp) so that only the top metre and the pennant show above the
  parapet, sliding west at 1.2 m/s from f30. They stop behind the traverse at f110 and f140 and stay there, as if
  planted in the bags. **The bearers are never seen**; if any part of one shows, move the staff.
- **At the barricade (`marine00`):** B1 kneel `pa5` at the south wing, still watching west (the uneasy note). B2
  `s000` and B5 `s022` standing, facing us. **B4 `pb3`** (the arm raised toward the lens: it reads as a hail) from
  `s022` by a cross-fade f84-f88. **B3** walks toward us (`ga`, 6 frames) from x=-1.5 to about x=-8 on lane y=-1.5,
  1.1 m/s, starting f60. W1 and B3 are still 5 m apart at f240: **no meeting, no handshake** (not drawn).
- **The other nations, standing (the group at the north parapet, x -7..-4):** `sikh00` `s150`, `brit00` `s145`
  (mirrored), `jap00` `s150` (furthest from the lens), `rus00` `s035` (turned back toward the others), and one
  `us_c9` `pe5` (back view, rifle at rest). Each yawed so its true bearing at f120 is within 10 deg of the drawn one;
  the dolly changes their bearing by under 4 deg. They are inside the door rectangle at T0 at about x 0.60: keep the
  whole group between x 0.56 and 0.65 there.

### The door card's side of the match (for the desk shot's builder)

The wall footage is a **screen-locked full-frame plate** seen through the door opening as a matte. It is not mapped
onto the card and does not scale with it. The desk pass renders the card, the leaves and the desk with the opening
transparent, and is laid over CH9-4.

- Desk camera at T0: **35 mm, level, square to the card, same lens shift**, so its own vanishing point is at
  (0.50, 0.44). When the leaves stand open, their top and bottom edges point at that point and continue the wall's
  parapet lines.
- For an opening of height H (suggest **120 mm**): opening width **0.866 H** (104 mm; two leaves of 52 mm, each 0.19
  of the frame wide at T0); lens distance from the card at T0 **2.216 H** (266 mm); lens height above the card's foot
  **0.59 H** (71 mm). That puts the opening at x 0.31-0.69, y 0.12-0.90.
- Leaves hinge on the outer jambs and swing **toward the lens**, 0 to **82 deg**, f24-f44, eased with a small paper
  wobble. Card 1 mm thick with a cream cut edge.
- Push: 266 mm at f24, about 200 at f36, 120 at f42, 60 at f45, through the plane at f47. The opening's edges are out
  of frame by f47 (C 88.55, the end of "it."). The lens passes between the leaves with about 50 mm each side: set the
  near clip to 5 mm.
- At T0 the desk frame outside the rectangle is desk; inside it is the closed door. From f25 the crack shows the
  Qianmen on the centre line.
- Light: a warm light (#ffb866) at the doorway in the desk scene, ramping f25-f40, so the wall's light spills onto the
  desk and the leaves' inner edges.
- Sound: paper creak f24-f44, then wind, bugles and drums; no gunfire.

## 4. Poses that don't exist, and the Flow sheets to request

Everything in section 3 works with today's cells. These would improve it (single front-figure crop as the reference,
one pose guide, bearings in words, per `FACINGS_V3.md`):

| # | Set | Sheet | Figures, bearings, hands | Use |
|---|---|---|---|---|
| 1 | marine00 | P4 hat wave | 3 figures: 135, 180, 22. Hat held high in the right hand, crown up; rifle grounded in the left hand, one rifle only | CH9-3 R2, CH9-4 B2 |
| 2 | marine00 | P6 kneel aiming over a rest | 135 (facing image-right), 180, 90. Rifle levelled, fore-end resting forward at bag height, both hands on it | CH9-1 M1-M3 |
| 3 | marine00 | P7 at rest | Seated on the ground, back against a wall, rifle across the knees, at 0 and 45; standing with a field glass in both hands at 150 and 180, rifle slung | CH9-1 |
| 4 | sikh00 | F1 + T3 | Walk away 180 (3 frames, far limbs clearly darker), stands at 135 and 180 | Sikhs walking onto the wall in CH9-4 |
| 5 | brit00, jap00, rus00 | E1 | Marching profile 90, 3 frames, rifle at the slope, far leg and arm clearly darker (jap00: no outlines, no cap star) | A column that moves in CH9-3 |
| 6 | us_c9 | E1r, F1r | Marching profile and walk-away with the rifle at the right shoulder | American infantry moving in CH9-3/4 |

Not requested: a flag bearer (the hidden-bearer staging is enough), Chinese civilians (CH9-2 works empty at dusk).

## 5. Accuracy rules

1. Wall 13 m high, walkway 12 m clear. Ramp sloped, no steps. Bricks grey.
2. Marines face **west**; the Qianmen is far (345 m+), intact, not burning. The archery tower is intact.
3. **No gate is opened by anyone. No gate arch, Water Gate or ladder on screen.** Relief soldiers arrive along the
   foot of the wall and come up the ramp. The British-Indian troops lead the column. The Aug 15 assault is not shown.
4. No Boxers, no Chinese soldiers, no firing, no muzzle smoke, no bodies. The far barricade is empty.
5. No readable flag, badge or lettering anywhere. Pennants are plain colours. Bare flagpoles in the legations at dusk.
6. Marines: blue shirt, sky-blue trousers, khaki leggings, campaign hat (the cells as drawn). One adult scale, 1.70 m,
   for every nation.
7. Sandbags mostly sacking; the coloured ones are curtains and silk, faded.
8. Relief light is late-afternoon gold; the siege is dusk. Don't swap them.

## 6. Acceptance checklist

**Set and look**
1. A standing Marine at the barricade measures 1/7 of the walkway's width in a top view (12.0 m clear, 1.70 m man).
2. The wall face in CH9-2 and CH9-3 is 13 m: about 7.6 Marines tall.
3. The ramp shows ribs and no steps in CH9-2.
4. Coloured bags are visible in CH9-1, CH9-4 and CH9-2's first frame, in clusters, at 10-20% of the bags.
5. Paving shows individual bricks, wear, grass tufts and at least one sapling in every wall-top shot.
6. No frame has a flat grey block filling more than a quarter of it. The Chinese City field in CH9-3 shows tile rows,
   lanes and trees. No thin band of city on a horizon.
7. Each shot has three depth layers in haze steps and a soft foreground element (CH9-4: from f60).
8. Each shot has at least three kinds of life (smoke, swifts, wind on plants/canvas/banners, dust, lamps).
9. The three light states read as dusk, gold and last gold; shadow tones are coloured, not black.
10. The Qianmen reads as a three-eaved gate tower in CH9-1 and CH9-4 and shows no fire or damage.

**CH9-4 and the door**
11. At T0 the three printed projections are within 0.005 of (0.50, 0.44), (0.00, 0.62), (1.00, 0.70).
12. With a x 0.31-0.69 / y 0.12-0.90 rectangle drawn on the T0 still: Qianmen, whole barricade, Marines, W1, W2 and
    the standing group are inside; nothing but paving, parapet, sky and haze touches the bands x 0.29-0.33 and
    0.67-0.71.
13. The camera has zero tilt, roll and pan on every frame; verticals are vertical.
14. The move has no dead stop and no speed jump at f48; the logo frame (f192) matches the end frame described.
15. No bearer is visible under either pennant at any frame; pennants carry no device.

**Motion (frame by frame)**
16. Every walker's planted foot stays on its paving joint (CH9-1 M6; CH9-3 Sikhs and Americans; CH9-4 W1-W4, B3).
17. Walk cycles alternate legs; nobody glides on a still; every walker faces along his path.
18. `brit00`, `jap00` and `rus00` never translate along the ground and are never shown more than 10 deg off a drawn
    bearing. No stand-in cells at other bearings.
19. Every pose change (M5, R1, R2, B4, the five look-ups) is a 4-frame cross-fade with feet pinned and no scale change.
20. No two neighbouring figures move in sync; the Sikh ranks are offset; at least three figures per crowd have their
    own action.
21. No card is edge-on to the lens, flips, or shows a hairline shadow. W3/W4 on the ramp are cut by the parapet, not
    by the card's bottom edge.
22. No prop floats or changes hands anywhere. Rifles are only those drawn in the cells. No detached limbs.
23. Cameras are eased, cuts land on motion (M5's arm, the Sikhs' march, the door), nothing clips the lens.
24. CH9-2's Marine card is not visibly enlarged past its resolution when sharp.

**Accuracy and timing**
25. Section 5 rules 1-8 all hold.
26. Each beat lands within 2 frames of its word: M5's point on "the Boxers" (f120); the rack on "walled" (f67); R1's
    point by "rescue" (f54); door start at T0; opening edges gone by f47.
27. `ch9_edit.py` reads its times from the words.json values above, not from 178 wpm.

## 7. Risks and build order

**Risks**
- **The Qianmen may be too small at true distance** (12% of frame height in CH9-4). Judge it in the first still; the
  allowed fix is the 1.25x scale and stronger haze separation, nothing else.
- **Backlit cards** in dusk and last can go muddy. Tint, add the rim, and compare against P1.
- **Card shadows in CH9-3** with the sun nearly in the card plane.
- **CH9-3's high angle** (about 20 deg down on upright cards). If the cards read as tilted cut-outs, move the road lanes
  5 m further south before changing the camera.
- **W3/W4 on the ramp:** z must follow the slope and the parapet must do the cropping.
- **Brick counts:** instance only near the cameras; keep each shot under the ch45 render time.
- **The shift_y sign** and the door rectangle: prove with the printed projections before anything else.

**Order**
1. Block the wall, parapets, barricade (boxes) and Qianmen. CH9-4 camera. Print the three projections. **Still of T0
   with the door rectangle drawn on it.** Send the T0 numbers to the desk builder (section 3, door card).
2. Paving, bags, parapet detail, the three light states. Stills: CH9-1 start/end, CH9-4 T0/f192.
3. Bastion A, the south ground and roof field. CH9-3 start/end stills with stand-in cards: check the bastion's cliff,
   the road's visible stretch and the bearings table for every stander.
4. Ramp, traverse, legations. CH9-2 start/end stills.
5. Cards and life. Locked-off foot-slide tests for M6, the Sikh block and W1.
6. Contact sheet (first and last frame of each shot at 50%), one fix round, then motion previews and the animatic in
   order CH9-1, CH9-2, CH9-3, CH9-4. Frames in `tests/ep3_preview/ch9/`, mp4s in
   `C:\15minhistory_renders\ep3\previews\ch9\`. Never the D: drive. Don't commit.
