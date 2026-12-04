# CH67 build spec, round 2 (fix and polish): Faneuil Hall, the Senate vote, Santa Mesa

Dec 1, 2026. Planner spec for the Opus builder. Builds on `ep3/blender/ch67.py`, `senate_set.py`, `ch67_edit.py`,
`animatic_ch67.py` (render repo). Round 1 previews studied frame by frame: `C:\15minhistory_renders\ep3\previews\ch67\`.
Read with `ch67_SHOTS.md`, `ch67_LOG.md`, `FACTS_ch67.md`, `BUILD_BRIEF.md`. Where this spec and the shot plan differ,
this spec wins. Don't commit. Never touch D:.

## 1. Intent
- **Boston:** dissent was respectable and it was many people. Warm, full, calm. One cream leaflet goes from one drawn
  hand to the next, and the viewer learns the object.
- **The Senate:** the people who said no are shut out. Empty benches, shut doors, one leaflet left on the rail. It falls
  and blacks out the lens.
- **Santa Mesa:** one small light in a huge dark. A challenge, one flash, then the dark fills with flashes. Nobody falls.

## 2. What round 1 got wrong (seen in the frames), and the change list

| # | Shot | Seen in round 1 | Change |
|---|---|---|---|
| 1 | B2 | The leaflet rides on dark 3D sticks with beige blocks for hands. Sticks stretch to 1 m, cross a man's hat, point at nothing. Two passes and an unfold in 3.4 s | **Delete `hand_mesh` and `arm_track`.** Restage per section 5: the paper is always gripped by a **drawn** hand |
| 2 | B1/B2 | B2 is too short to read (3.4 s) | Re-cut: B1 ends at 4.70 s, B2 runs 4.70-10.80 s (6.1 s). Section 4 |
| 3 | B1 | Every man wears a top hat; everyone is black; the crowd is a pattern | Hat and coat variants (section 6), bare heads, straw boaters, light summer cloth, more individual actions |
| 4 | S1 | Galleries packed, spectators at the rail | **Galleries empty, doors shut,** no spectators anywhere (executive session). Section 7 rule 1 |
| 5 | S1, S3 | The grey-green rail V fills 35-40% of every frame; the floor shows few senators; the top third is flat brown and blue rectangles | New camera pitch and position: rail at most 20% of the frame, 50+ senators in view, benches (not wall) at the top. Parapet and benches get surface detail |
| 6 | S1 end | The rack lands on the leaflet with the cap filling 55% of the frame | End low and grazing: the cap is a thin band, the chamber fills the upper two-thirds, soft |
| 7 | S4 | f228-270: the rail corner fills 50-60% of the frame; the sheet then flies **up** from below at the lens | The camera clears the cap in the first 10 frames of the fall. The sheet swings out and back on a falling-leaf arc into the lens |
| 8 | N1 | Grayson faces the lens (not the dark); the comrade stands; the ground is bare | He's in profile, looking north. Comrade low and soft. Ground dressing |
| 9 | N2 | Grayson's shoulder is a black blur over 30% of the frame; the four figures are black on navy and don't read; frame 0 shows them lit pale with red hats (a shade glitch) | Shoulder at most 18% of frame width with a warm rim; pale road and horizon band so the figures read as silhouettes; fix the frame-0 shade |
| 10 | N3 | A pale blob (the cheated soldiers) floats at frame right like a ghost | Remove the cheat. His profile against Manila's glow |
| 11 | N4 | He pops from a back view to the aim with a ghost double frame; **he aims east at the lantern, not up the road**; the smoke appears fully grown as grey balls; the comrade stands still beside the shot | Open already at the aim; camera on the side where the 70-degree aim cell truly points north; smoke grows from the muzzle as flat layered puffs |
| 12 | N5 | The plain is black; the flashes are identical orange dots sitting on the horizon next to identical city-light dots: it reads as street lamps | Flashes at three depths with lit ground and smoke; city lights smaller and steady; the plain lifted; start closer on the post |
| 13 | all | `ch67_edit.py` times from 178 wpm | Time from `ch06/ch07 *.words.json` (section 4) |

## 3. The sets (only the changes; keep everything else)

### 3a. Faneuil Hall (existing: 22 x 32.5 x 11.2 m, galleries at 4.4 m on Doric columns, Healy painting, bunting)
- Keep the room, painting, bunting, globes, shafts and dust.
- **Floor:** add wear to the aisle runner (a paler centre strip 0.5 m wide, darker edges) and 6-8 scuffed boards.
- **Chairs:** the seated cells carry their own drawn folding chair. Empty chairs (section 5) are the 3D ones: add the
  two back slats and the X legs so they match the drawn ones (wood `#7a5434`, slats `#8a6440`).
- **Light:** unchanged, plus one soft warm area light (300 W, `#ffd9a8`, 1.5 m square) 2.5 m above the B2 pair so the
  leaflet is the brightest cream in frame (target: paper 1.5 stops over the coats, not clipped).
- **Life:** the bunting swags sway 1-2 cm on a 4 s cycle (two phases); globes flicker as now.

### 3b. The Senate (existing: floor 20 x 16 m, parapet cap at z 6.25, five bench rows to z 8.2, skylight at 12 m)
- **Parapet, inner face and cap** (it is the soft foreground of three shots, so it can't be a flat block):
  - cap: three stepped mouldings (a 3 cm lip, a 2 cm cove, the 45 cm flat), cream stone `#d9d2b8` with a paler worn
    inner edge and a faint darker line where hands rested;
  - a joint line every 1.6 m across the cap;
  - the face toward the benches: recessed panels 1.2 x 0.6 m with a 4 cm frame.
- **Benches:** slatted backs (5 slats), dark leather seat pads `#5a2a22` with a button row, an end scroll at each aisle.
  Bench wood `#6a4630`, two tones. On the empty benches leave **traces of the cleared public:** 6-8 small props in
  view (a folded newspaper, a glove, a fan, a second and third leaflet on a seat, a walking stick against a back).
- **Gallery doors:** all shut, panelled, a brass handle each.
- **Upper wall** (if in frame): pilasters every 3.2 m and a cornice shadow line; no bare flat rectangles.
- **Floor:** keep carpet, desks and dressed desk tops. Add brass spittoons at 8 aisle ends, and 3 page stools on the
  dais steps.
- **Light S1 (the debate, midday):** skylight bone white as now; add visible soft pane shadows on the carpet (a gobo
  grid, 15% contrast). **S3 (the vote, about 3:25 p.m. in February):** greyer and 0.7 stop darker than S1, teal-grey
  shadows `#5d6f72`, the low grey-gold shaft as now, the gas globes on (emission 2.0, they read as warm points).
- **Life:** dust in the skylight column as now; both flags hang still; see 5c/5d for people.

### 3c. Santa Mesa (existing: road north along +y, post at the origin, lantern at (0.12, 1.25, 1.95), fence x -2.6)
- **Ground at the post (N1, N3, N4 see it close):** ruts in the road (two shallow wheel tracks, a hoof-pocked centre),
  10-15 stones, dry grass tufts along the breastwork foot, three sandbags slumped with stitched seams, a tin cup and
  a blanket roll on the breastwork, a haversack hung on the lantern post. Sandbag cloth `#8a7a5c`, earth `#4a3c2c`.
- **Bamboo fence:** poles with node rings every 35 cm, split-bamboo lashings, two poles broken short.
- **Road value:** dusty pale, clearly lighter than the paddies under starlight (road `#3c4660`, paddy `#161d2e`,
  dikes `#222b40` with a thin paler top edge). This is what makes N2 and N5 readable.
- **Sky:** a paler horizon band (`#2b3a5c` at the horizon to `#0c1220` by 25 degrees up). Manila's glow stays WNW.
  City lights: 20-30 small steady points, pale yellow `#e8d8a0`, half the size of round 1, no bloom.
- **Lantern:** key as now (110 W, `#ff9e4d`). Its pool reaches 6 m. Moths as now.
- **Life:** banana leaves and bamboo move 2-3 cm on a slow cycle; one bat or night bird crosses the sky in N1.

## 4. Timing from the recorded narration (replace the 178 wpm table in `ch67_edit.py`)

Times are seconds in the chapter's audio file. Handles: 24 frames each end. `words.json` keys: `w`, `s`, `e`.

**ch06_the_anti_imperialists** (95.08 s)

| Shot | Live from-to | Frames live / clip | VO in it (start-end) | Beats (seconds, audio time) |
|---|---|---|---|---|
| B1 | 0.00-4.70 | 113 / 161 | "Plenty of Americans said no. In 1898, a group in Boston" 0.48-4.62 | push runs the whole clip; the man stands at 2.6 |
| B2 | 4.70-10.80 | 146 / 194 | "formed the Anti-Imperialist League, and within months it claimed more than twenty-five thousand members," 4.76-10.58 | section 5a table. Cut to the DESK at 10.80 ("including" is 10.88) |
| S1+S2 | 86.40-95.90 | 228 / 276 | "The anti-imperialists' best chance ... two-thirds of the Senate." 86.50-91.32; "The Senate voted two days after the shooting started." 92.16-94.94 | 2/3 NEEDED card (edit overlay) 89.5-91.6; rack floor to leaflet 92.2-93.3; hold to 95.90; logo click after |

**ch07_the_first_shot** (31.78 s). **Ask the edit for a 1.4 s gap in the audio at 10.72** (after "needed."): the
recorded pause before "Two nights before the vote" is only 0.28 s, too short for the black, the 6 silent frames and
TWO DAYS EARLIER. All times after 10.72 below are audio time; picture time = audio time + 1.4.

| Shot | Live from-to | Frames live / clip | VO in it | Beats |
|---|---|---|---|---|
| S3+S4 | 0.00-10.72 | 257 / 305 | "On February 6th, 1899 ... fifty-seven votes to twenty-seven." 0.46-7.90; "That was one vote more than it needed." 8.72-10.58 | tally (edit overlay): 57 at 6.00, 27 at 7.26, 56 NEEDED at 9.20. Leaflet edge lifts 7.95; slips 8.72; covers the lens 10.50; black from 10.50 |
| N1 | 10.72-17.22 (+ the 1.4 s gap in front) | 190 / 238 | "Two nights before the vote ... at the edge of Manila." 10.86-17.10 | clip local: black 0-0.6 s (caption on black, edit), lantern flares 0.6-1.8 s, VO starts at 1.54 s |
| N2 | 17.22-19.56 | 56 / 104 | "Filipino soldiers walked toward his post" 17.36-19.52 | |
| N3 | 19.56-21.50 | 47 / 95 | "and didn't stop when he called out," 19.60-21.32 | the call cell from 20.60 ("called" is 20.78) |
| N4 | 21.50-22.72 | 29 / 77 | "so Grayson fired," 21.64-22.62 | flash at 22.30 ("fired" starts 22.26); cut 10 frames after |
| N5+N6 | 22.72-33.00 | 247 / 295 | "and fighting broke out all along the line." 22.90-25.12; "The war with Spain was over ... against the Filipinos." 25.30-31.62 | ripple starts 23.14, spreads to 25.1; thins from 27.2; the move eases to its near-stop over 30.1-31.6; hold to 33.0 |

Animatic: keep the 2 s DESK slug after B2 and the 1 s logo slug after S1.

## 5. Each shot, and every action

Coordinates are the existing ones in `ch67.py`. All people on twos. All camera keys Bezier, eased, no dead stops.

### 5a. B1: the hall from the back (ch06 0.00-4.70)
- **Camera:** 35 mm, z 1.40. From (0, 0.85, 1.40) to (0, 2.05, 1.40) over the clip (1.2 m), aim (0, 28.6, 2.35).
  f/2.2, focus on the speaker. Still moving at the cut.
- **Foreground:** the near rows' hats and shoulders, soft, sliding out of the lower corners as we push.
- **Changes:** the audience per section 6. Nothing else.
- **Cut to B2 on motion:** in B1's last 12 frames a man in row 7 left (x -4.10, the B2 "A" man) turns to his neighbour
  (ps3 to ps1). B2 opens on him already turned.

### 5b. B2: the leaflet passes along the row (ch06 4.70-10.80). TOP PRIORITY

**What the cells give us** (I looked at `c_nyc_gent_sit` and `c_nyc_woman_sit` ps1/ps2/ps3):
- ps3 = straight back view, no hands visible.
- ps1 = three-quarter back (about 135): the body angled toward one neighbour, **one drawn hand resting flat on the
  near thigh, clear of the body.** Mirrored, it angles toward the other neighbour.
- ps2 = profile, the same drawn hand on the knee.
- Nobody has a reach, a grip or a reading pose. So no arm can extend. **The hand that exists is the knee hand.**

**The idea that works today:** two neighbours who turn toward each other (left person ps1, right person ps1 mirrored)
bring their two drawn knee hands to within a hand's width of each other in the gap between them. The leaflet stands
on the knee, pinched under the drawn hand. It only has to slide 12-16 cm from under one drawn hand to under the next.
It is under a drawn hand at every frame. The body turns (ps3 to ps1 and back) are the reach and the withdrawal.

```
top view, row 7 (y 8.65), camera behind in row 5          screen: A's back   paper   B's back
      stage (+y)                                                    [A>]  |##|  [<B]
  A(-4.10)   B(-3.44)   C(-2.80)   D(-2.24)                          hand_A^  ^hand_B  (12-16 cm apart)
     \_ps1    ps1M_/\_ps1    ps1M_/
  row 6 (y 7.70):  occ   EMPTY  EMPTY  EMPTY  occ     three empty chairs = the window; their top rails soft at
  row 5 (y 6.75):  cleared within 1.3 m of the camera     the frame bottom, the two occupied seats' shoulders
              camera (-3.77 -> -3.12, 6.45, 1.20)         soft at the frame edges
```

**Setup**
- People: A = `nyc_gent_sit` at x -4.10; B = `nyc_woman_sit` at x -3.44; C = `nyc_gent_sit` at x -2.80 (nudged from
  the grid so the hand points land right); D and the rest of the row as cast. A wears the drawn top hat, C a boater
  variant (section 6) so the two men differ.
- **Hand points:** add a `hand` entry to each seated set's `set.json`, like the rope `fist` entries: the px of the
  knuckles of the drawn knee hand in ps1 and ps2 (measure them; by eye gent ps1 about (231, 286) of 266 x 477, woman
  ps1 about (210, 272) of 280 x 512). Write a helper that returns the world point of a card's hand for cell + flip.
- **Seat spacing rule:** with A in ps1 and B in ps1 mirrored, their two hand points must be **12-16 cm apart** in x
  and within 5 cm in z. Tune B's and C's x (and a 2-3 cm z shim) until that holds for A-B and B-C. Print the gaps.
- **The leaflet:** the existing folded prop, 14 x 22 cm, cream. It is a card in a plane **3 cm behind** the row's
  figure cards (figure cards at the row's y, A 1 cm nearer the lens than B so A's knee overlaps B's skirt cleanly).
  So the drawn hand and thigh always lie **in front of** the paper's lower edge: the paper stands up out of the hand.
  Its bottom-centre is the anchor. At rest: anchor = holder's hand point minus 3 cm in z; the sheet leans 12 degrees
  toward the holder's knees and 8 degrees back.
- **Camera:** 50 mm, f/2.0. Position (-3.77, 6.45, 1.20) to (-3.12, 6.45, 1.20): a 0.65 m track right, eased, still
  drifting at the cut. Aim at the row's plane, height so that **the frame top sits 5 cm above the hat brims (crowns
  cut) and the frame bottom 10 cm below the knee hands.** Focus follows the leaflet anchor. Row 8 and beyond go soft.
- **Foreground:** the three empty row-6 chairs' top rails across the bottom 8% of frame, soft; a top hat resting on
  one empty seat; the row-6 neighbours' shoulders soft at both frame edges (each at most 8% of width). Nothing nearer
  than 1.2 m to the lens.

**Beats** (seconds from the live start, i.e. audio 4.70; frame = live frame, add 24 for the clip frame)

| t (s) | Frames | Who | Cell | The leaflet |
|---|---|---|---|---|
| 0.00 | 0 | A already turned toward B | ps1 | Under A's hand, upright on his knee. He has been reading it: it's the brightest thing in frame |
| 0.00 | 0 | B faces the stage | ps3 | |
| 0.50 | 12-15 | B turns to A: 2-frame anticipation (her card leans 2 cm away), then the swap with a 2-frame crossfade | ps3 to ps1 mirrored | still A's |
| 1.00-1.50 | 24-36 | **Pass 1.** Six poses on twos | A ps1, B ps1M | Slides from A's hand point to B's hand point on a shallow arc (2 cm lift at the middle). Lean swings from 12 degrees toward A to 12 degrees toward B. Poses 1-3: A's drawn hand overlaps its edge. Poses 3-6: B's drawn hand overlaps it. Pose 3: both do (the grip) |
| 1.70 | 41-44 | A turns back to the stage | ps1 to ps3 | B's. It settles 1 cm (a 2-pose overshoot) |
| 1.70-2.90 | 41-70 | B holds it and looks at it. Her card dips 1.5 cm and returns (a nod at the paper), breathing | ps1M | Upright under her hand; a 2-degree tremble on fours |
| 2.90-3.50 | 70-84 | B turns from A's side to C's side, **through** the back view | ps1M (to 74), ps3 (74-80), ps1 (from 80) | It travels with her: from her A-side hand point it slides **behind her torso** (hidden for frames 74-80: it's in her lap), and comes out under her C-side hand point at frame 80. Never visible without a hand or her body over its lower edge |
| 3.40 | 82-85 | C turns to B | ps3 to ps1 mirrored | |
| 3.90-4.40 | 94-106 | **Pass 2,** the same six poses | B ps1, C ps1M | B's hand to C's hand |
| 4.60 | 110-113 | B turns back to the stage | ps1 to ps3 | C's |
| 4.60-5.50 | 110-132 | C looks down at it (card dip), then turns to D's side through ps3 | ps1M, ps3, ps1 | With him, behind his torso during ps3 |
| 5.50-6.10 | 132-146 | D turns to C. **Pass 3 starts: cut on the slide** at 6.10 (pose 3 of 6, both hands on it) | C ps1, D ps1M | Mid-pass at the cut. The DESK's *Address* falls in on the same screen direction |

- **Also in frame:** two other people in rows 8-9 already hold a leaflet on the knee (ps1, static, soft): the leaflet is
  going round the whole hall. One woman in row 8 fans herself. Heads in the far rows breathe.
- **How the camera hides what the sprites can't do:** nothing is hidden by a trick limb. The paper's lower edge is
  always behind a drawn hand or a torso; the turns do the acting; the track follows the paper so the eye stays on it.
- **Checks on the proof still (do these first, section 9):** the hand reads as *holding* (if the paper looks like it
  stands behind the knee, raise the anchor 2 cm and tilt it 5 degrees more toward the lens side); the two facing
  knees overlap without a muddle (A's in front); the woman's dark glove reads against the cream (it does on paper;
  add a 1 px `#4a4640` edge to the glove in the cell only if it vanishes).
- **If the proof still fails** (the hold doesn't read): fall back to "B2-min": A holds it on his knee (ps1), B turns
  to him, the sheet tips 30 degrees toward her about A's hand point, and **cut to the DESK on the tip** at 10.80.
  No paper changes hands on screen. Say so in the log.

**The better version, when the pose sheets exist** (requests in section 8). Same camera, same row, same timing:
1. A is `PP f1` (reading: sheet in both hands at chest height, head bowed). The leaflet card is parented at the
   cell's two hand points, drawn hands in front of its edges.
2. A looks right (2-frame head anticipation), goes to `PP f2` (right arm out to the right at chest height, pinch grip):
   the leaflet is parented to that hand point, edge-on tilt 20 degrees.
3. B goes ps3 to `PP f3` (left arm out to the left, open hand closing): her hand point meets the paper. 4 frames with
   both drawn hands over it. Then the parent switches to B.
4. A returns to ps3 (arm withdrawn). B brings it in to `PP f1` (reading), holds 1 s, unfolds it (the prop's two
   halves open, each half under one drawn hand), then offers it on with `PP f2`.
5. Rule: the parent switches only in a frame where both hand points are within 3 cm of the paper's edge.

### 5c. S1+S2: the Senate in debate, doors shut (ch06 86.40-95.90)
- **Camera:** 28 mm, f/2.8. Start (11.0, -9.0, 7.75), aim (-2.0, 2.5, 1.0): a pitch of about 21 degrees down. The cap's
  inner corner is just below the frame's bottom centre; the two caps rise into the lower corners only.
  **The rail covers at most 20% of the frame** (check with a mask count).
- **Move:** drift left along the south rail to (10.2, -8.9, 7.35) by 92.0, same aim. Then, with the rack (92.2-93.3),
  sink and turn to the end frame (9.55, -8.75, 6.62), aim (7.2, -5.2, 5.2): 37 cm above the cap, 0.75 m from the leaflet,
  looking along the cap at a grazing angle. The cap is a band across the lower 30%; the leaflet sits in the lower
  third, sharp, one corner over the inner edge; the chamber fills the rest, soft. Still creeping at the end.
- **Leaflet:** on the south cap at (8.80, -8.12, 6.252), turned 17 degrees, one corner 3 cm over the inner edge and
  curled up 1 cm. A soft contact shadow.
- **Galleries:** empty (delete the `PACKED` spectator loops and `nearrail`). Doors shut. The bench props of 3b.
- **Floor:** 90 desks, about 70 occupied. Seated senators are `nyc_gent_sit` ps cells picked by bearing (from this
  camera most show ps3/ps1 backs). Use the section 6 variants **without boaters** (it's winter: top hats off,
  bare heads, grey and white hair, 6-8 bald). One senator on his feet at (3.9, -2.6) speaking (`businessman` pa1 /
  pa2 / pa1 at 87.0, 89.2, 91.4, facing the chair). Three or four others turn in their chairs toward him (ps3 to
  ps1). The presiding officer and two clerks at the dais as now. One page (`child` or `newsboy` stand cells, no
  bundle; if neither reads as a page, use a `nyc_clerk` at 0.85 scale) walks from the dais steps to a desk
  on the east side with the profile walk, step rate matched to 1.1 m/s, and stops facing the desk.
- **Life:** dust in the skylight column; the page; the speaker's arm; two senators' heads turning; a desk paper lifted
  and laid down is **not** attempted (no pose).

### 5d. S3+S4: the vote and the fall (ch07 0.00-10.72)
- **S3 camera:** the S1 start position and aim. A very slow push: 0.3 m toward the aim over 0-8.7 s.
- **S3 people:** as S1, about 76 desks occupied, no speaker. The roll call: the clerk's head turns each 1.6 s as now.
  **12-14 senators rise in turn** (seated ps cell to a standing cell of `gentleman` / `businessman` / `preacher` /
  `nyc_gent` picked by bearing, 1.4-2.2 s up, then down), spread over 1.5-7.8 s, never two within 0.4 s, sweeping
  roughly left to right across the arc. Each swap: 2-frame crossfade, the standing card's feet at the chair's side
  (not on the seat). Check no standing card intersects a desk.
- **Leaflet:** at (9.40, -8.10, 6.252), turned -24 degrees, a corner over the inner edge.
- **S4 the fall, frame by frame** (seconds, audio time; 43 frames from the slip to the cover):

| t | The leaflet | The camera |
|---|---|---|
| 7.95-8.70 | A draught: the overhanging corner lifts 1 cm and flutters (3 beats, growing) | still on the slow push |
| 8.72-9.00 | It tips over the inner edge: slides 25 cm inward, pitches 40 degrees, drops 5 cm | **moves forward and inward over the cap** to (9.2, -7.3, 7.35): past the cap's inner edge by 9.00. Tilt starts |
| 9.00-9.75 | **Swing 1, out and down:** to (7.0, -5.6, 5.5), banking 35 degrees, turning 100 degrees about its normal | tilts down to 48 degrees, aim eased onto the sheet (lag 4 frames). Behind the sheet: the desks and senators from above, soft |
| 9.75-10.20 | The swing stalls, flattens, and **swings back and slightly up** (the falling-leaf return) toward the lens | booms down 0.5 m to z 6.85, holding the sheet in the centre third |
| 10.20-10.50 | The last 8 frames: it sweeps at the lens, flat, growing from a quarter of the frame to all of it. It darkens over the last 6 frames as it blocks the light | steady (a 1-degree settle). Black at 10.50, hard |

  - From 9.00 on, **no part of the rail is in frame.** Between 8.72 and 9.00 it may cover at most 25%, falling.
  - The sheet's print is right way round and not mirrored when it fills the frame. Motion blur on.
  - Focus: floor until 8.72, then on the sheet (reach it within 10 frames).
- **After the black:** the clip holds black to 10.72. The caption is the edit's.

### 5e. N1: the post (ch07 10.72-17.22, with the 1.4 s gap in front)
- **Screen direction for the whole night:** north (where the Filipino soldiers come from) is **frame right**.
  N1, N3 and N4 are all shot from the east side of the road.
- **Camera:** 35 mm, z 1.0, f/2.8. From (4.6, -1.4, 1.0) to (4.0, -0.7, 1.0), aim (-0.8, 0.6, 1.25): a slow push in.
  From here Grayson (at (-1.0, 0.3), facing north) is seen in profile facing right: cell **pa3** (rifle at rest).
- **Layers:** foreground right, soft: the lantern post and the haversack on it (the flame itself 0.6 m inside the
  frame edge, not behind anything), a sandbag corner bottom left. Subject: Grayson, lit warm from the front-right.
  Behind him: the breastwork, the bamboo fence, the nipa roofs of Santol black against Manila's glow (right of
  centre, low). Stars.
- **Comrades:** one seated low on the breastwork's south end at (-2.4, -0.8), soft and dark. No seated `us_vol99`
  cell exists: use the profile stand cell lowered so the breastwork hides him below the chest, shaded to 0.35. The
  third man is a hat-and-shoulder silhouette beyond the fence. Neither moves except breathing.
- **Action:** black to 0.6 s; the flame catches (a point), the pool spreads outward from the lantern over 0.6-1.8 s
  (as round 1). At 13.6 Grayson shifts his weight (card sways 1.5 cm, 12 frames). At 15.4 his head lifts: swap pa3
  to the stand cell `s090` and back over 16 frames **only if the two cells match in scale and hat line within 2 px**
  (check on a still pair); else skip. Moths; one bat across the stars at 14.5.

### 5f. N2: over his shoulder, up the road (ch07 17.22-19.56)
- **Camera:** 85 mm, f/2.8, (-0.55, -1.7, 1.25) pushing 10 cm, aim (0.9, 45, 1.0). Lower than round 1 so the far
  figures' hats and shoulders stand above the horizon line against the pale sky band.
- **Grayson:** back view (pa5), frame left, soft: his hat brim and right shoulder only, **at most 18% of the frame
  width,** with a warm lantern rim along the right edge of hat and shoulder (the lantern is to his right).
- **The four:** `ph99_sol` front walk, on the pale road from y 44 to y 41 during the shot, 0.9-1.2 m apart, staggered
  0.4-1.6 m in depth, phases offset 0.7. Step rate matched to 1.0 m/s (short strides in the cells). Dark silhouettes
  with a cool rim (card emission so jackets sit 1 stop over the paddies, still below the road). Rifles carried.
  They take up 9-11% of the frame height. Fix the frame-0 shade glitch (the shade must apply from clip frame 0).
- **Right edge:** the lantern's flare soft, top right, as round 1. Blockhouse 7 small and black right of the road.

### 5g. N3: he calls out (ch07 19.56-21.50)
- **Camera:** 50 mm, f/2.0, from the east: (2.4, 0.9, 1.45) drifting to (2.4, 0.5, 1.45), aim (-1.0, 0.45, 1.45).
  Chest-up profile, facing right, Grayson on the left third, looking room to the right.
- **Background (west):** the fence, a nipa roof, and **Manila's glow behind his head and shoulders** so his profile
  cuts out clean. No far figures (the round 1 cheat is deleted).
- **Foreground:** the lantern's glow soft at the right edge (top right), a moth through it.
- **Action:** pa3 until 20.52. Two frames of anticipation (the card pulls back 1.5 cm), then **pb3** (palm up, mouth
  open) at 20.60, 2-frame crossfade. Hold. The card pushes 1 cm forward with the call and settles. Cut at 21.50 with
  the arm still up.

### 5h. N4: the flash (ch07 21.50-22.72)
- **Why round 1 was wrong:** the only aim cells are pc1/pc2/pc3 (30/50/70 degrees: front three-quarter). From behind
  the post they point sideways. The camera must be **north-east of him looking back** for a pc cell to aim up the road.
- **Camera:** 28 mm, f/4, locked with a 3 cm drift, at (5.2, 2.5, 2.6), aim (-1.0, 0.5, 1.1). From here a man facing
  north shows at about 70 degrees: **pc3**, mirrored as the picker says, aiming frame right. The road's far end and
  the four soldiers are behind the camera: **no target in frame.**
- **Layers:** foreground: the lantern post's top and glow at the left-centre edge (soft), smoke later. Subject:
  Grayson at the breastwork. Behind: the fence, Santol's roofs, Manila's glow, stars.
- **Action:** the shot **opens already at the aim** (pc3 from clip frame 0: the cut hides the raise). Live frame 19
  (22.30): the flash.
  - Flash: 2 frames. An orange-white bloom 0.5 m long at the muzzle (a stretched emissive, not a ball) plus a point
    light (2000 W falling to 0 in 3 frames) that lights the fence, sandbags and his front.
  - Recoil: his card kicks back 2 cm and returns over 4 frames.
  - Smoke: flat layered puffs like the ch 4-5 smoke (look at `ch45.py`), **born at the muzzle** at 15 cm and growing
    to 1.6 m over 10 frames, 6-8 overlapping soft-edged discs, warm on the lantern side, blue-grey on the other,
    drifting 0.3 m/s to frame right and a little toward the lens. No low-poly balls.
  - The comrade behind (dark, at (-2.4, -0.8)) flinches: his card drops 3 cm for 4 frames, starting 3 frames after
    the flash.
- **Cut** 10 frames after the flash (22.72), the smoke still swelling.

### 5i. N5+N6: the line (ch07 22.72-33.00)
- **Camera:** 24 mm, f/5.6. Start (-4.0, -13.0, 4.5), aim (20, 300, 0): the post is clear in the lower-centre (the
  lantern, the smoke still hanging, three small figures). Crane up and back to (-7.0, -30.0, 11.0), aim (30, 420,
  -30), reaching it at 30.1 and easing to a near-stop by 31.6 (smoke and flashes keep moving).
- **Exposure:** lift the plain. Targets on the end frame: road and dike tops readable to 300 m; mean luma of the
  lower half between 6% and 10% (round 1 was under 3%).
- **Foreground:** a bamboo clump's top leaves, soft, upper left corner, sliding out as we rise.
- **The flashes** (replace the 110 identical horizon points):
  - **Near line** (the American outposts, 120-350 m, running east-west): 14 positions. Each flash: 2 frames; a small
    orange-white core; a horizontal glow 3:1; **a ground pool** (a soft warm disc, 20-30 m, 6 frames) that shows dikes
    and a tree for an instant; a pale smoke puff that hangs.
  - **Middle line** (the Filipino line, 450-800 m): 30 positions, smaller, same parts, pools 10-15 m.
  - **Far** (beyond 900 m, to both sides): 40 points, tiny, no pool.
  - Sizes fall with distance. No two flashes alike in size. None sits exactly on the horizon line.
  - **Order:** the first answers come at 23.14 from the middle line straight up the road; the firing spreads **outward
    both ways** along both lines and reaches the frame edges by 25.1. Then sporadic everywhere, 6-9 flashes a second
    until 27.2, thinning to 1-2 a second by 31.6.
  - A low smoke haze builds along both lines (a thin flat layer 3 m up), catching each flash near it: this is what
    draws the **line**.
- **City lights** at left: steady, small, pale yellow, so they can't be mistaken for flashes.
- **No figures fall. No flash from the post after N4.**

## 6. Crowds

### Faneuil Hall audience (about 770 seated on the floor, the galleries standing)
No straw-boater or summer sprite exists and Flow is rate-limited, so make **derived cells** offline:
- Write `ep3/tools/aud_variants.py`. It reads `c_nyc_gent_sit` / `c_nyc_woman_sit` ps1, ps2, ps3 and writes new sets
  (`c_fh_gent_a..f`, `c_fh_woman_a..c`) with the same cell names, `hand` points and bearings. **Don't edit the Ep 2
  sets.**
- Men's variants (the hat is repainted flat, in the sprites' poster style, same outline weight):
  - **boater:** erase the top hat above the brim line, paint the head's top in the hair colour, then a straw boater:
    low flat crown 9 cm high, flat stiff brim 7 cm wide, straw `#dcc48e`, shade side `#b99d66`, a ribbon band
    (black, navy, or navy-red-navy);
  - **bowler:** crown lowered to 12 cm and rounded, black or brown;
  - **bare head:** hat removed, hair dome in brown, black, grey, white, or bald with a fringe;
  - **top hat:** the original.
- Coat tints for men: black (original), charcoal `#3a3a3e`, navy `#252c3a`, brown `#4a3a2e`, summer grey `#8a8a84`,
  tan linen `#b9a888`. Trousers: grey (original), cream, charcoal.
- Women: original dark dress; a white shirtwaist (torso and sleeves `#e6e0d2`, skirt stays dark); a pale grey-blue
  dress; hats: the original, a straw sailor hat with a ribbon, a flowered hat (2-3 flat colour dabs).
- **Mix on the floor:** men 68%: boater 35%, bare head 25%, bowler 22%, top hat 18%. Women 32%: shirtwaist 45%, dark
  40%, pale 15%. No two identical neighbours. Neighbouring coat tints differ.
- **Output a variant sheet** (`tests/ep3_preview/sprite_test/c_fh_variants.jpg`, every variant ps1/ps3 at 300 px) and
  judge it before use. If a repaint looks fake large, keep that variant farther than 4 m from the lens.
- **Galleries:** standing `nyc_gent` / `nyc_woman`, 2-3 deep at the fronts as now, with the same hat and coat
  variants applied to their stand cells if the tool manages it cleanly; else leave them and thin them by 20%.
- **Individual actions in B1** (staggered, nothing in sync):
  - 14 fans as now, periods 0.5-0.8 s, phases random;
  - 10 head turns to a neighbour (ps3 to ps1 and back), starting at different times from 0.6 s;
  - 3 pairs who turn **to each other** (ps1 + ps1 mirrored) and hold 1.5-2.5 s: people talking;
  - the man who stands to see (row 7 right) at 2.6 s;
  - 6 people with a cream leaflet on the knee (ps1 + the leaflet card, as in B2), rows 2-6;
  - one latecomer walking away down the left side aisle (x -7.0, between the seats and the columns) with the
    `nyc_gent` back walk at 1.0 m/s, step rate matched, hat variant boater in hand is not possible: he wears it;
  - the speaker's three gesture cells at 0.8, 2.4, 4.0 s;
  - gallery: 6 head turns.
- Breathing scale only on cards within 9 m of the lens, as now.

### Senate floor
Section 5c/5d. Winter: no boaters, no shirtwaists. Bare heads on 80% of seated senators (hats were off in the chamber).

### Santa Mesa
Grayson, two comrades (never featured, never lit above 0.35), four Filipino soldiers. No one else.

## 7. Accuracy rules the builder must not break
1. **The Senate galleries are empty and the doors shut in S1 and S3.** The treaty was debated and voted in closed
   executive session. No spectators, no hand on the rail. (Still to VERIFY in the Senate Executive Journal: keep
   that line in the log.)
2. The vote is 57 to 27; 56 were needed. The tally is an edit overlay, not in the set. 45-star flags.
3. The leaflet is a **generic** anti-imperialist leaflet, the same design in Boston and the Senate, illegible type,
   no title readable, not the 1899 *Address*.
4. Faneuil Hall, June 15, 1898, evening: summer dress. No lettering on bunting or walls. The speaker is generic;
   name no one. No busts of Douglass or Lucy Stone. Bare heads and boaters are a staging choice (men often took
   their hats off indoors): note it in the log.
5. Santa Mesa, Feb 4, 1899, about 8:30 p.m.: **no moon.** Light is the lantern, stars, Manila's glow to the WNW.
6. Grayson: plain navy shirt, campaign hat, single-shot trapdoor Springfield, black powder: one flash and **white
   smoke**. Three-man patrol: two comrades soft. **Four** Filipino soldiers, rayadillo and wide straw hats, rifles
   carried, not aimed.
7. **No one is hit, no one falls, no target is in frame when he fires.** The far flashes are light and smoke only.
8. Ignore in the plates: the benches in plate 2 (use folding chairs), the plaid shirt and cream border in plate 4, the
   salakot hats in plate 5, the sentry box, campfire and green sky in plate 6.

## 8. Sprite poses to request (Flow, when the limit resets), in priority order
All on #00FF00, x1, the reference crops already uploaded (`r3_nyc_gent_sit_ref.png`, `r3_nyc_woman_sit_ref.png`),
"same man / same woman, same folding chair, same scale in all three figures, do not copy the reference's pose".
**Draw no paper in any hand:** the leaflet is a separate card. Hands end in a clear pinch (thumb over fingers).

| Sheet | Figures, left to right | Bearing | Hands |
|---|---|---|---|
| `sprite_nyc_gent_sit_PP_r3` | f1 reading: both hands raised to chest height as if holding a sheet, head bowed. f2 offering: right arm out straight to his right at chest height, torso leaning that way, head turned right. f3 receiving: left arm out to his left at chest height, hand open, head turned left | three-quarter back, about 135 (seen from behind and to his left), all three | f1 two pinches 14 cm apart; f2 one pinch at arm's length; f3 open hand at arm's length |
| `sprite_nyc_woman_sit_PP_r3` | the same three for the woman (gloved) | about 135 | the same |
| `sprite_nyc_gent_sit_PP2_r3` | the same three seen straight from behind | 180 | f1: only the elbows show past the torso; f2/f3: the arm out to the side |
| `sprite_nyc_gent_sit_BT_r3` (new) | the seated man in a **straw boater and a light summer suit:** back, three-quarter back, profile | 180, 135, 90 | hands on knees |
| `sprite_nyc_gent_sit_AP_r3` (new) | applauding, seated: hands apart, hands together, hands apart | 135 | both hands in front of the chest, visible past the shoulder |
| `sprite_grayson99_P4b` | rifle raised and aiming, seen from behind | 135, 160, 180 | both hands on the rifle |
| `sprite_grayson99_P5` | the raise: rifle coming up from rest to the shoulder, two in-betweens | 70 | so N3-N4 can be one move later |
| `sprite_us_vol99_SIT` | seated on a low wall, rifle across the knees | 90, 135 | |

## 9. Build order (prove the hard parts with stills first)
1. `set.json` hand points + the hand-point helper. **Proof still A:** B2 at live frame 12 (A holding), 30 (pass 1,
   pose 3, both hands on it), 77 (behind B's torso), 100 (pass 2). 100% scale crops of the hands. Stop and fix until
   the paper reads as held. If it can't, switch to B2-min and log it.
2. `aud_variants.py` + the variant sheet. **Proof still B:** B1 first frame.
3. Senate: empty galleries, parapet and bench detail, the new camera. **Proof still C:** S1 first and last frame, S3
   first frame, with the rail mask percentage printed.
4. S4: **Proof strip D:** every 4th frame from 8.72 to 10.50 on one sheet.
5. Santa Mesa: values (road, horizon band), then **proof stills E:** N1 mid, N2 mid, N3 at the call, N4 at flash +2
   and +8, N5 at 23.5, 25.0, 31.6.
6. `ch67_edit.py` from words.json (section 4); `animatic_ch67.py` lengths.
7. One contact sheet (first / mid / last of every shot). One fix round. Then motion previews at 50%, the animatic,
   and a frame-by-frame watch of B2, S4 and N4.

## 10. Acceptance checklist (the reviewer ticks these on stills or frames)
**Leaflet hand-off (B2)**
1. No 3D arm, forearm, hand or glove mesh exists in any shot (`hand_mesh`, `arm_track`, `RESTHAND` gone).
2. In every B2 frame the leaflet's lower edge is overlapped by a drawn hand or hidden behind its holder's torso.
3. In each pass there is at least one pose where both drawn hands overlap the paper; the paper moves at most 16 cm
   between hands.
4. The leaflet never crosses in front of a hat, head or torso, and never jumps (max 6 cm between successive poses).
5. Each turn (ps3 to ps1) has anticipation and a 2-frame crossfade; no card flips or goes edge-on; the cells of one
   person keep the same scale and seat position (chair legs within 1 cm).
6. The paper is the brightest cream in frame and in focus throughout; nothing nearer than 1.2 m to the lens.
7. B2 is 146 live frames; the cut to the DESK lands mid-pass.

**Faneuil Hall crowd (B1)**
8. In the first frame, of the men whose heads can be seen: top hats under 25%, boaters at least 25%, bare heads at
   least 15%. At least four coat tones and some white shirtwaists are visible.
9. At least 12 separate individual actions start at different times (fans, turns, pairs talking, the man standing,
   the latecomer); no two start within 6 frames of each other except by design.
10. The latecomer's feet don't slide (step rate matches speed) and he faces where he walks.
11. No lettering anywhere. The speaker stays small and generic.

**Senate (S1, S3, S4)**
12. No person in any gallery in S1 or S3. Gallery doors shut. 45-star flags.
13. The rail covers at most 20% of the frame in S1's first frame and S3's whole hold; at most 30% in S1's last frame.
14. At least 50 senators are in frame in S3's hold; 12-14 rise in turn, none standing on a seat or through a desk.
15. S1 and S3 differ at a glance: S1 brighter with a speaker on his feet; S3 greyer, gas globes lit, the roll call.
16. No flat single-colour surface fills more than 15% of any frame (parapet, benches, upper wall all have detail).
17. S4: from 9.00 no rail in frame; the leaflet stays inside the frame from the slip to the cover; it approaches the
    lens from its own swing, not from below; the type isn't mirrored; black is hard at 10.50.
18. The S3 hold and S4 are one shot; the camera never jerks (check the F-curves: no kinks at 8.72 and 9.00).

**Santa Mesa (N1-N5)**
19. No moon; shadows only from the lantern and the flashes.
20. North is frame right in N1, N3 and N4. In N4 he aims frame right, away from the lantern, and no target is in frame.
21. N2: Grayson's shoulder covers at most 18% of the frame width; all four figures read as separate silhouettes with
    hats and rifles at 50% preview size; frame 0 of the clip matches frame 1.
22. N3: no far figures; his profile is clean against the glow; the call cell arrives at 20.60 with anticipation.
23. N4: no pose pop inside the shot; the flash is 2 frames; the smoke is born small at the muzzle, grows, and is made
    of flat soft puffs; the comrade reacts; cut 10 frames after the flash.
24. N5: flashes at three depths with ground pools on the near and middle lines; they spread outward from the road by
    25.1; city lights can't be mistaken for flashes; lower-half mean luma 6-10% on the end frame; the post is
    readable in the first frame.
25. Nobody falls or is shown hit in any frame.

**Quality and motion bar, every shot**
26. A soft foreground layer in every shot; three depth layers; something alive in every shot.
27. All people stepped on twos; cameras eased with no dead stop (N6's near-stop excepted) and still moving at each cut.
28. No card edge-on, no visible flip, no pop between facings without a crossfade, consistent scale between a figure's
    cells.
29. Shot lengths match section 4 to within 2 frames; every beat lands on its word.
30. The builder's log lists every motion problem seen and not fixed.

## 11. Known risks
- **The knee-hand hold may read as "paper behind a knee".** That's why it is proof still A. The fallback is B2-min.
- **Derived hat variants may look pasted on** close to the lens. Keep the drawn originals on the three B2 heroes except
  C's boater; if C's boater fails the sheet, C keeps a bowler or a bare head.
- **Seated cells are small** (cut at 0.728): check a seated man's hat top is 1.40-1.50 m from the floor before
  trusting any height in this spec; framing rules are given by features (brims, knee hands) for that reason.
- **The Senate from the corner still shows a V of rail.** If 20% can't be met with the leaflet in frame, move the
  leaflet 0.5 m nearer the corner before lowering the camera.
- **N4's pc3 cell is a 70-degree view used at about 70-75 degrees:** fine. Don't move the N4 camera south of y 1.5 or
  the aim turns away from the road again.
- **N1's head lift** depends on two cells matching; skip it rather than pop.
- **The 1.4 s audio gap** is the edit's decision. If it's refused, the caption goes and N1's lantern must start
  flaring under the black at 10.50; build N1 so its first 34 frames can be trimmed.
- `_r2` Grayson and ph99_sol sheets aren't cut. Swap them in when they are; nothing here depends on them.

## Main-session note (Dec 1)
Round 3 in Flow is making the seated leaflet offer/receive sheets (`sprite_nyc_gent_sit_PP_r3`, `PP2_r3`,
`sprite_nyc_woman_sit_PP_r3`; see `TOPUPS_R3_LOG.md`). If they have been cut by the time B2 is built, stage the hand-off
with the real reach and grip cells: the paper is held by a drawn hand on every frame, the same rule as below. Fall back
to the knee-hand version only if they're missing or fail.
