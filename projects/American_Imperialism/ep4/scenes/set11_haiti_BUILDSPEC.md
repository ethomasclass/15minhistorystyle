# Ep 4 SET 11 "Haiti's legislative chamber, June 19, 1917": build spec (scene code `set11`)

Dec 3, 2026, planner (writing only: no Blender, no Flow, no git). For the Opus builder and the reviewer.

**Inputs read:** `BUILD_PLAN_EP4.md` (every technique there applies, and this page doesn't repeat what it already says);
`../PLAN_EP4.md` SET 11 row; `../script/SCRIPT.md` ch 1 "The Order", ch 2 (the "come back to this room" line) and ch 10
"He Has, We Have"; `../FACTS.md` item 21; `research/sources/ep4_crs_haiti_occupation_1915_1934.txt`; plates
`flow/in/h_chamber_1917.jpg`, `h_corridor_1917.jpg`, `h_exterior_1917.jpg`, `h_inserts_1917.jpg` (the newest take, 21:39,
with the letter-folded sheet; `_v1` is the envelope take); the uncut sheets in `flow/in/sprites/ep4_officer`,
`ep4_haiti_lawmaker` and `ep4_gendarme`, plus `flow/FLOW_LOG.md`; and the Ep 3 patterns: `ep3/blender/NOTES_ch67.md`,
`balangiga_ch15.py` (haze box), `NOTES_ch45.md` (hand-offs), `look_v2.py` (switches and parameters), all in the render
worktree.

**Where this spec and the PLAN row disagree, this spec wins.** The row predates the Dec 3 cold-open rewrite: the "push
through the parchment" now opens the **ch 10** return, not ch 1. The cold open now opens on black and the corridor.

**Conventions** (as in Ep 3):
- 24 fps; lenses on a 36 mm wide sensor.
- Coordinates in metres: +x east, +y north, z up, floor z 0. Bearings are compass, 0 = north.
- "Frame x 0.30" means 30 % in from the left edge.
- Every shot renders with a 24-frame head handle and a 24-frame tail handle, so the cut-in is local frame 24.
- People are cards on twos.
- **Where coordinates and a framing target disagree, the framing target wins.** Nudge the camera and log the final numbers in
  `NOTES_set11.md`.

**Facts that bind the picture** (FACTS 21, CRS 94-459):
- June 19, 1917: Smedley Butler, the U.S. Marine officer commanding Haiti's U.S.-run gendarmerie, entered the assembly and
  read a dissolution decree that President Dartiguenave had been pressured to sign.
- The gendarmes then cleared the chamber. The legislature didn't meet again until 1929.
- **Open point, staged as the script has it:** the sources don't say whether the chamber was in session when Butler entered.
  The script stages it as sitting and debating, and so does this spec. If Ellis wants the safer reading, the fallback is
  written into shots 03-04: the members talking in groups, nobody at the tribune.
- Butler is a real person. He is **only ever seen from behind**: never a front or 3/4-front cell, never his face, not even
  as a reflection. The plates and the gendarmes are generic.

---

## 0. What changed from the PLAN row and the script notes

| PLAN row / script note | This spec | Why |
|---|---|---|
| About 30 s of 3D (table), about 45 s across both chapters (text) | **About 63 s rendered across 15 shots, plus a 2.8 s reuse in ch 10.** Ch 1 is 55 s of it | The Dec 3 cold open lists 12 picture beats. At honest lengths (actions that read, 3-4 s minimum per beat) they come to about 55 s. The trim menu is in section 9 |
| "A figure in the doorway reads the decree" | He walks the aisle and reads **at the foot of the dais**, facing the presiding officer, his back to us | That's the script's Dec 3 staging. Facing the dais keeps him back-to-camera for free |
| The latch "drops", from inside | The doors are pulled shut from the corridor (they open inward). **The latch is an iron drop bar on the corridor side**, seen in its own insert (shot 11) | Nobody is left inside to drop an inside latch. Ellis can reverse this (Q3) |
| Insert (a): the officer's hand holds the paper up, presenting it | **A new Flow insert cell:** the hand hanging at his side mid-stride, with an empty pinch grip. **The paper is a 3D prop**, so the seal can show through it when a light bar passes behind | The script asks for "a seal shows through it"; the newest take dropped the seal; and the prop rule (a 3D prop in drawn empty hands) |
| Insert (b): the pen hand in a **khaki** sleeve | **A retake in a lawmaker's sleeve:** black frock coat, white cuff, deep brown hand | The pen that stops belongs to a lawmaker taking notes on the debate, not to the officer |
| Insert (c): the latch drawn as a modern barrel bolt plus hasp | **Modelled in 3D**: a 1910s wrought-iron drop bar, with the plate used only for its colours | It has to move in a real arc (the gavel lesson), and the drawn hardware reads modern |
| The paper isn't mentioned after the reading | **The decree is planted on the president's bench** in shot 12, in a shaft of light, and it's the payoff in ch 10 (shot 16) | The ch 10 note asks for "a single paper left on the dais". It has to be there in ch 1 too, or it's a continuity jump |

---

## 1. Intent

1. **A film scene, not a lesson.** Four lines of narration in ch 1. Sound and staging carry everything else: boots on tile,
   a French debate behind a door, the debate dying, chairs scraping, the latch.
2. **The room is the main character.** Full of voices, then emptied, then held in silence with dust in the light. The
   ch 10 return is the same room after the meaning has landed.
3. **The officer is an absence of face.** Boots, back, a hand, a paper. Power is shown by what he makes other people do.
4. **Dignity for the lawmakers.** They rise, gather their papers and walk out upright. Nobody is shoved and nobody cowers.
   One man looks back at the room. The force is in the gendarmes' presence and the shut doors, not in a struggle (the Ep 3
   rule: aftermath, not violence).

---

## 2. The set

The files to write (on the Ep 4 branch, once the kit has been merged, per BUILD_PLAN section 8):
- `ep4/blender/set11_haiti.py`: all four spaces; `CAM` picks the shot.
- `ep4/blender/set11_edit.py`: the timings in section 4.
- `ep4/blender/animatic_set11.py`
- `ep4/blender/NOTES_set11.md`

Switches: `CAM=s11_01 … s11_16`, `NOVOL=1`, `LOOK_V2=all` (+ `key` per shot), `CARDS=1`, `LIFE=0` (fast tests),
`DECREE=0/1` (the paper on the bench).

### 2.1 Geography (one building, so the shots cut together)

```
  north
    ^        CORRIDOR  x -1.8..+1.8, y 11.4..39.0, ceiling 4.6 (beams)
    |        east side (+x): shuttered arcade, sun comes in   |   west side (-x): pilasters, panelled doors, fire bucket
    |        the officer walks SOUTH (toward the chamber)
    |                     ||
    |   ==================[]================== y 11.0  north wall, the main double doors (open INWARD into the chamber)
    |   |  public bar rail y 3.0, two benches   |
    |   |   ( arcs of desks around the dais )   |   CHAMBER x -8..+8, y -11..+11, z 0..8.5
    |   |  W windows x3     aisle     E windows x3 (sun)
    |   |        \  \  \   |  |   /  /  /       |
    |   |  side door   [  DAIS + BENCH  ]   side door
    |   ======================================== y -11.0  south wall
```

- **Sun from the east** (morning). Looking at the dais (south), the east wall is on the **left**, which matches the plate's
  shafts. In the corridor, looking south toward the door, the shuttered east side is on the **left**, which matches that
  plate too.
- **The exterior** is a separate scene: the building's front across a square (section 2.6). It isn't joined to the interior
  geometry; nothing in any shot looks from one into the other.

### 2.2 The chamber (plate `h_chamber_1917`, facts win)

**Shell:**
- 16 m (E-W) by 22 m (N-S) by 8.5 m high.
- Walls in the plate's deep green. Cream pilasters 0.6 m wide with Corinthian-style capitals (flat-faceted, low-poly), one
  between each pair of windows and at the corners.
- An entablature band at 6.4-7.2 m with dentils. A flat ceiling with a cove and two shallow coffered panels.

**Windows:**
- Three per side wall, at y -6.5, 0, +6.5. Arched, 1.8 m wide, 4.4 m tall to the crown, sill at 1.0 m. The fanlight is
  glazed (radial muntins); the lower part is open, with wooden casements.
- Each has a pair of **louvred shutters** (0.9 m leaves, 22 real slats per leaf: the light has to come through the slats as
  stripes).
- East wall: the north window's shutters are wide open, the middle one's are half closed (slats striping the floor), and
  the south one's are open at about 60 degrees. The west windows are in shade, their shutters half closed, with a bright
  sky glow and a pale wall beyond.

**Doors:**
- **Main double doors** on the north wall, centred: 2.4 m wide by 4.2 m, plus a 1.0 m fanlight. Heavy mahogany, six panels
  per leaf, brass lever handles.
- They open inward (hinges at x ±1.2) to about 95 degrees. Each leaf is a separate object, pivoting on its hinge line.
- **Two side doors** flanking the dais, at x ±4.6 on the south wall: arched cream surrounds as in the plate, 1.6 by 3.2 m,
  opening inward.

**The dais** (south):
- A platform 9 m wide, 3.2 m deep, 0.6 m high, with three steps the full width of the aisle.
- On it, the **president's bench**: 5 m wide, 1.15 m high, with carved panels. Behind it, a backboard 4 m wide and 4.5 m
  tall, carved, with a cartouche at the top.
- **Replace the plate's gold shield with a simplified Haitian palm emblem**: a flat carved palm with two crossed flags, no
  lettering. A tall chair with a blue seat, two secretaries' desks either side, and a brass hand bell on the bench.

**The desks:**
- Four curved rows (the plate shows three to four), centred on the dais front (0, -7.8), at radii 4.6, 5.9, 7.2 and 8.5 m.
- Each row stops 1.4 m short of the side walls, leaving straight **side gangways** along x ±6.6..8.
- The **centre aisle** runs straight from the doors to the dais steps: 1.6 m wide (x ±0.8), dark planks between two pale
  stone strips 0.35 m wide, as in the plate.
- Desks: continuous curved writing benches, 0.75 m high and 0.55 m deep, with a 3 cm lip, a modesty panel, and lift-lid
  seams every 1.5 m.
- Chairs: turned-spindle wooden chairs at 0.75 m spacing (about 44 seats), each turned a few degrees differently, two or
  three pushed back.

**The public area:**
- At y 3-10, between the back row and the doors. A low wooden bar rail across the room at y 3.0 (gap at the aisle), with
  two plain benches behind it on each side.
- This is the soft foreground layer for the reverse wide (shot 03) and the empty-room holds.

**Fixtures:**
- A **two-blade brass ceiling fan** at the room's centre, 6.5 m up. It's **still** in every shot (power off in the morning,
  and a still fan adds to the silence).
- Four unlit brass wall sconces on the pilasters.
- A wall clock over the main doors, seen only in shots 10, 14 and 16.
- A Haitian flag on a staff at the dais's west corner: blue over red, with the palm arms panel. 1917 style, no lettering.

### 2.3 The corridor (plate `h_corridor_1917`)

**Shell:**
- 3.6 m wide by 27.6 m long, with a ceiling of dark beams at 4.6 m (beams every 1.2 m, a plank deck above).
- **East side:** an arcade of 7 arched openings (bays 3.6 m apart), each with a pair of tall green louvred shutters
  (casement leaves on pintles, half open, slats real).
- Over the openings, semicircular fanlights in the wall face. Beyond them, a bright courtyard wall (cream with a faded
  pink band) and the sky.
- **West side:** a cream plaster wall with brown dado and pilasters every 3.6 m, and four panelled doors (two of them at
  y 19.0 and y 30.0 matter: the gendarmes step out of the y 19.0 door).
- **The south end:** the main double doors seen from the corridor side (the same objects as the chamber's), the fanlight
  above, and a red fire bucket on a hook on the west wall beside the door.

**Floor:** encaustic cement tiles, the plate's green / cream / grey pattern: a 7-tile repeat, a 0.45 m border band along
both walls, and two tiles cracked near the door.

**The iron drop bar** (for shot 11): on the corridor face of the doors, at 1.15 m.
- A wrought-iron bar, 0.9 m by 4 cm by 1.5 cm, pivoting on a pin on the east leaf.
- A U-keeper on the west leaf. A small catch plate, and a hammered texture.

### 2.4 Materials and the texture pass (per object, per-object copies; the ch 4-5 bar)

| Surface | Base | Built-up detail |
|---|---|---|
| Chamber walls | the plate's deep green paint | Blotches at 3 scales, water streaks under each window sill (0.6-1.2 m long), a grimed base band 0.3 m, a paler patch behind each sconce, hairline cracks from two window corners |
| Pilasters, entablature | cream paint | Chipped edges at 1.0-1.5 m height, dust on the tops of capitals and dentils (lighter top faces), joint lines every 1.2 m |
| Chamber floor | dark brown planks 0.18 m wide | Faceted grain, staggered butt joints, **a paler worn path** down the aisle and between the doors and the bar, scuffs at the chair legs |
| Aisle strips | cream stone | Slab joints every 0.9 m, edge wear, one cracked slab |
| Desks, bench, backboard | mahogany | Flat-faceted grain, worn pale edges on the lips, ink stains and scratches on the tops, brass lid hinges, carved panels as bevelled insets |
| Chairs | lighter oak brown | Grain, polished seat centres, two with a missing spindle |
| Shutters | the plate's green | Paint worn back to grey wood on slat ends and leaf edges, rust bloom under the pintles |
| Window frames | dark brown | Glazing putty lines, a dusty fanlight (glass slightly milky) |
| Doors | mahogany | Panel bevels, a darker hand-worn area around the handles, brass handles with a polished highlight |
| Corridor walls | cream / blue-grey in shade | Plaster blotches, a scuffed dado, a damp stain at the floor near the bucket |
| Corridor tiles | the pattern texture | Per-tile value jitter (±4 %), dirt in the grout lines, the two cracks, a sun-faded band where the bars fall |
| Beams | dark wood | Grain, dust on the upper faces, two cobwebs in bay corners (thin planes) |
| Decree | cream rag paper | The fold creases as geometry, a typed text block (abstract lines, **no readable words**), a **red wax seal** at the lower right. Translucency on, so the seal and text show through when backlit |

### 2.5 Dressing

**Desks (dress all four rows; denser near the camera paths):**
- Loose sheets: some flat, some fanned; 6-8 sheets near the east windows get the breeze rig.
- Bound journals, brass inkwells with dip pens, blotters.
- Two hats on desks: a dark homburg and a straw boater.
- A cane hooked on a chair back, a water glass, a folded newspaper (no masthead).

**On the dais:** the hand bell, a carafe and a glass, the president's portfolio, the secretaries' ledgers, and a pen tray.

**After the clearing** (shots 12, 14, 16):
- Chairs pushed back at varied angles, three of them turned sideways.
- Papers left on about a third of the desks, one sheet on the floor in the aisle, a journal left open.
- **The decree** lies on the president's bench, letter-fold half open, in the east-middle window's shaft (`DECREE=1`).
- Nothing knocked over. It was orderly, and that's the point.

**Corridor:**
- A wooden bench against the west wall at y 24.
- A potted palm in a glazed pot by the y 30 door.
- The fire bucket.
- A notice frame on the wall (blank paper, no lettering).

### 2.6 The exterior (plate `h_exterior_1917`)

**The building:**
- Two storeys, cream, 34 m wide. A central portico (four columns over four) with a pediment that has a faded pink tympanum
  band.
- Side wings with green-shuttered windows in two rows, balustrades at both floors and at the roof line, a small belvedere at
  the centre, and the flagpole above it.
- Build it 3D (front facade plus 6 m depth, so the portico casts real shade).
- **The plate is drawn straight on; give the camera a 12-degree 3/4 so the portico has depth.**
- Don't add a dome. The National Palace was being rebuilt in 1917, and nothing here should read as it. The building is
  generic.

**The square:**
- Packed earth, 60 by 40 m, with cart ruts and footprint scuffs, and pale stone paths at the edges (as in the plate).
- Royal palms at both sides: 5 left, 4 right, varied heights and lean.
- **Hand-sculpted** faceted green mountains behind (never elevation data), with a distance-haze ramp on the far ridges.
- **A designed sky:** pale teal, banded, with big cream cumulus shapes as flat layered cards (the plate's clouds), different
  from the other sets' skies.

**Texture pass:** facade streaks under the cornices and balustrade drips, a grimy plinth, worn steps, sun-bleached shutters,
dust on the square with darker damp under the palms.

### 2.7 Life (the `life.py` pass plus set-specific rigs; a `LIFE=0` switch)

| Life | Where | Recipe |
|---|---|---|
| **Dust motes** | Inside each light shaft only (corridor bars, chamber shafts, door wedge in shots 03 and 10) | Particle instances (2-4 mm quads, cream, emission gated by a shaft-volume mask so only lit motes show), about 2500 per shaft group, drifting 2-5 cm/s upward and sideways with slow curl noise. A few larger motes near the lens in the holds (shots 12 and 16) at 6-8 mm, defocused |
| **Shutters breathing** | Every half-open leaf (corridor and chamber) | Hinge rotation ±2.5 degrees on smooth noise, periods 4-7 s, each leaf a different phase. One chamber leaf ticks against its stop once in shot 12 (with a 1-frame 0.3-degree bounce and a soft wood tap in the sound) |
| **Birds outside** | Beyond the windows and arcade (shots 01, 03, 12, 16); on the roof and in the square in shot 13 | Small dark bird cards crossing a bright opening every 3-6 s, never two at once; their shadows flick across a shaft once in shot 12. Shot 13: pigeons on the balustrade (Ep 3 `pigeon3d.py`), two taking off, and a pair crossing the sky |
| **A breeze on papers** | The 6-8 sheets nearest the east windows; the decree in shot 16 | A corner-lift deform (1-2.5 cm, noise, gusting every 5-8 s, matched to the shutter breathing so the breeze reads as one wind). The decree's free fold-panel lifts 4 degrees and settles once in shot 16 |
| **Exterior** | Shot 13 | The flag (cloth sim or a travelling-wave displacement, full wind), palm fronds (`life.py`), faint dust drifting across the square low to the ground, heat shimmer off the far square (compositor displacement, very light) |
| **People life** | Every card | Breathing scale on twos (0.6 %), never frozen; standing cards get a weight-shift cell change every 3-5 s where the set has one |

---

## 3. Light ("look v2", one idea: shafts of morning light through shutters)

### 3.1 The colour script

| Shots | Feel | Light | Grade |
|---|---|---|---|
| 01-02 corridor | Purposeful, warm, the bars of light he walks through | Sun through the arcade, crisp bars across the tiles and up the west wall; the corridor shade is the plate's blue-lavender | Warm highlights, cool shade, medium contrast |
| 03-06 the chamber, full | Busy, human, warm wood | Three east shafts across the room; the open doors throw a wedge of corridor light down the aisle in 03 | As the corridor |
| 07-09 clearing | The same light, the room draining | Unchanged sun; the grade cools by about 150 K across 07 to 12 and the shade gets 5 % bluer | `grade` mid-shift, keyed per shot |
| 10-11 doors shut | The bright square of the door is the brightest thing on screen, then gone | The door wedge narrows to a line and out; the latch insert lit by corridor bars | Contrast up a notch |
| 12, 14 empty chamber | Silence made visible | The shafts are the subject: haze density up 25 % so they read as solid beams; the decree in the middle shaft | Coolest of the set; shadows deep blue-violet |
| 13 exterior | Ordinary daylight, the world indifferent | Full sun, high key, crisp blue-violet portico shadow, flag colours against the sky | Brightest; the plate's palette (tone the flag's blue and red down 10 %: FLOW_LOG says the plate's flag is too bright) |
| 16 ch 10 return | The same room, after the meaning | As 12, the sun 6 degrees further round (time has passed), the haze settled 15 % thinner near the floor | As 12, a touch warmer on the decree only (an area light 0.3 m over it, cream, very low) |

### 3.2 Lights

**Interior sun:** one sun, named `sun` (look_v2 reads it by that name).
- Elevation 34 degrees, azimuth 92 (from the east, slightly south). Angle 0.4 degrees for crisp slat stripes.
- Colour (1.0, 0.88, 0.70). Energy tuned so the lit floor in a shaft sits about 1.5 stops over the room.
- Shots 12, 14 and 16 rotate the azimuth to 98.

**Interior fill:**
- World ambient lavender-blue (0.38, 0.40, 0.56), at a strength that keeps the shade side of the room readable (not black).
- A broad warm bounce: an area light facing up from the floor where each shaft lands, low, colour (1.0, 0.8, 0.6).
- A weak cool area light behind the west windows as a sky fill.

**Corridor:**
- The same sun object, re-aimed per space (separate scenes, so no conflict): elevation 30, through the arcade, so bars land
  across the floor and climb the west wall.
- A cool fill from the courtyard (area lights in each opening, pale blue).

**Exterior:**
- Sun elevation 52 degrees, from camera-left-behind (about 40 degrees left of the camera's back), colour (1.0, 0.93, 0.80).
- Sky light from the designed sky's world colour. No volume except the mountain haze ramp.

**Practicals:** none lit (morning, sconces off). Bloom at the ch 4-5 values (threshold 0.9, intensity 0.06, radius 5), so
the door square and the shafts' floor hits bloom slightly.

### 3.3 Local volume boxes (the ch 15 pattern; `NOVOL=1` skips all)

| Box | Bounds | Density | Notes |
|---|---|---|---|
| `chamber_haze` | x -7.9..7.9, y -10.9..10.9, z 0..8.4 | 0.012 (shots 12, 14, 16: 0.015; 16 has a second, thinner box below z 1.0 at 0.010) | Principled Volume, anisotropy 0.5, colour (1.0, 0.92, 0.80); `visible_shadow = False` on the box; sun `volume_factor` 1.0 |
| `corridor_haze` | the corridor interior | 0.008 | anisotropy 0.45 |
| `door_wedge` (shots 03 and 10) | 3 m box just inside the doors | 0.018 | So the corridor light coming through the doorway reads as a wedge |

EEVEE: `volumetric_tile_size '4'`, `volumetric_samples 48`, `volumetric_end 40`. The haze must not grey the dark wood: if
the shade side lifts more than 5 % in luminance with volume on, lower the density before touching the sun.

### 3.4 look_v2

- **Interior shots:** `LOOK_V2=all` + `key`. Mood `interior` (set `LOOK_V2_MOOD=interior`: the sun is visible through the
  windows, so the auto-guess may say `day`).
- Shots 03, 04 and 07 add `fgdark`, for the soft foreground desk and chair edges.
- `paper` stays off (it fights the motes).
- **Exterior (shot 13):** `LOOK_V2=all` + `key`, mood `day`.
- **Cardlight check:** a lawmaker card sitting in a shaft must go to the lit tone, and one beside it in shade to the shade
  tone. That's the room's chiaroscuro. Verify on the shot 03 still before motion.

---

## 4. Shot list and timing

**Timing rule:** words / 178 wpm x 60, then divided by 1.10 (the voice speed-up), plus 0.6 s per [beat]. The edit adds
1 s handles (the 24-frame head and tail).

| Line | Words | Seconds |
|---|---|---|
| L1 "An American officer is walking toward a room full of elected lawmakers." | 12 | 3.68 |
| L2 "In his hand is one sheet of paper." | 8 | 2.45 |
| L3 "It's an order to shut down Haiti's congress and send every lawmaker home." | 13 | 3.98 |
| L4 "Haiti, a country in the Caribbean, … for two years." | 24 | 7.35 |
| ch 10 "The room at the start of this story was Haiti's legislature." | 11 | 3.37 |

| Shot | Covers | Body | Render frames (body + 2 s) |
|---|---|---|---|
| **s11_01** corridor follow | 1.2 s of footsteps under picture (after about 2.5 s of black in the edit, which isn't rendered), then L1, then 0.6 s | 5.5 s | 180 |
| **s11_02** hand insert | L2 + 0.55 s | 3.0 s | 120 |
| **s11_03** doors open, reverse wide | no VO: the debate swells, then heads turn | 3.5 s | 132 |
| **s11_04** the aisle | no VO: the debate trails off, one voice goes on, then stops | 4.5 s | 156 |
| **s11_05** the dais, the paper unfolds | no VO | 3.0 s | 120 |
| **s11_06** pen insert | **the marked hold: no narration, about 4 s**; the reading is a murmur | 4.0 s | 144 |
| **s11_07** gendarmes clear, lawmakers rise | 0.5 s, then L3, then 1.0 s of chairs scraping | 5.5 s | 180 |
| **s11_08** filing out past camera | no VO | 3.5 s | 132 |
| **s11_09** one man looks back | no VO | 3.0 s | 120 |
| **s11_10** doors shut, from inside | no VO | 2.5 s | 108 |
| **s11_11** the latch insert | no VO, the hero sound | 1.5 s | 84 |
| **s11_12** empty chamber hold | "Hold." No VO | 4.0 s | 144 |
| **s11_13** exterior, flag, place card | 0.8 s, then L4, then 0.85 s | 9.0 s | 264 |
| *(2D, edit)* | Black, the Wilson kinetic quote, the music's first note | — | — |
| **s11_14** the closed doors after Wilson | the 1.5 s silence, then the logo click | 2.5 s | 108 |
| *(ch 10)* **s11_15** aisle beat | the opening of the ch 10 line, before the DESK card: **a re-cut of s11_04's frames, no render** | 2.8 s | (reuse) |
| *(ch 10)* **s11_16** the return | no narration: the push through the parchment, then the slow push to the decree, then a hard cut to the circled line | 8.0 s | 240 |

**Totals:**
- **16 shots**: 15 renders plus 1 reuse.
- **Rendered body 63.0 s** (ch 1: 55.0 s; ch 10: 8.0 s), **2232 frames** with handles.
- On screen across both chapters: **65.8 s**.

`set11_edit.py` holds these numbers. When words.json exists after recording, re-time from it and keep the holds.

---

## 5. Every shot

**General camera rules:**
- A camera rig (dolly empty, then camera) with a DOF aim empty.
- Bezier easing, never a dead stop: every shot is still moving at both cuts.
- Motion blur on (shutter 0.5).
- Nothing clips the lens: the near clip is 0.05, and no geometry passes within 0.15 m of it.
- Every shot has the three depth layers.

### s11_01: corridor follow from behind (L1)

- **Camera:** 35 mm, f/2.8.
  - Starts at (0.15, 27.2, 0.55): low and close behind the boots, looking south, pitched up 6 degrees.
  - Tracks south at the officer's speed, 2.4 m behind him.
  - **Booms up 0.55 to 1.25 m over local frames 96-156**, eased, so the door at the end rises into frame over his
    shoulder as L1 ends.
  - A slight handheld drift (noise, 4 mm and 0.15 degrees, slow) to keep it alive.
- **DOF:** on the officer's calves, 2.4 m, the whole shot. The door goes soft at first and sharpens as he nears it.
- **Foreground:** the arcade shutter leaves pass the left edge as the camera tracks (soft, 0.6-0.9 m from the lens), and
  the light bars sweep over the lens area. The dust motes in the bars nearest the lens are big and soft.
- **Cards:**
  - **Officer** (`ep4_officer`): walks straight down the lens, bearing 180, so the camera sees his back (the **F1g** cell
    set, section 7). He starts at y 24.8 at local 0 and walks south.
    - Speed is fixed by the cycle: v = 2 x stride / (6 x HOLD / 24). With a 0.66 m stride and HOLD 4: 1.32 m/s, a brisk
      military pace. Log the actual value.
    - He passes y 18.4 at local 120 and ends about y 15.3 at local 179. He's still walking at the cut.
  - **The decree:** 3D, in his right hand's drawn grip (section 6). It swings with the arm cycle, small.
  - **Two gendarmes** (`ep4_gendarme`):
    - Standing just inside the open y 19.0 doorway on the west wall, seen from the side.
    - As the officer passes (local 70), they step out, turn (T2, then T3 over the 2-3-frame facing cross-fade) and fall in
      behind him, walking south (F1). One at x -0.9, one at x +0.6, 1.6 m behind him. The camera keeps its 2.4 m to the
      officer, so the gendarmes come into frame from the sides at frame x 0.15 and 0.85, from the waist down, and flank
      him.
    - Their pace is 2 % slower than his (the gap opens a little). Walk phase offsets 2 and 4 (out of step with him and
      with each other).
- **Light:** he walks through 4 bars of sun; each lights his legs and his hand's paper in turn (cardlight).
- **Sound it's built for:** boots on tile (hard heels, leather), close; the gendarmes' hobnails join at local 70; the
  muffled French debate behind the door grows with distance (one raised voice); birds outside, faint.

### s11_02: the hand insert (L2)

- **Set:** a corridor slice in the same scene: the arcade wall and two bays, with the bars of light.
- **Camera:** 85 mm, f/2.0, at 0.85 m.
  - On the west side of his path, looking east at his right hand (which is on the west side as he walks south).
  - Tracks south (frame right) at his speed, plus a 3 % push-in over the shot.
  - The shuttered arcade behind is soft and bright.
- **DOF:** on the paper, 0.75 m.
- **Card:** the **insert hand** cell (new Flow cell `h_insert_hand_walk`, section 8), keyed, as a large card 0.34 m tall,
  life size.
  - Fixed to the camera rig at 0.75 m, so it holds frame x 0.40-0.62.
  - It rides the walk rhythm: a pendulum of ±2.5 degrees about the cuff at the top edge, a 1.2 cm vertical bob,
    1.32 m/s = 1 step / 0.5 s, eased, on ones (the insert is smooth, not on twos).
- **Prop:** the 3D decree in the drawn pinch grip (section 6), letter-folded, the seal side away from the lens.
  - **As each light bar slides behind it, the backlit paper shows the red seal and text block through it.** The seal reads
    on the L2 words "one sheet of paper" (about local 50-70): place a bar there.
- **Foreground:** a shutter leaf's edge wipes across the right third at local 30-46 (soft, very close). It's the wipe that
  makes the insert feel shot, not composited.
- **Sound:** a paper whisper in rhythm with the steps, the boots, the debate closer.

### s11_03: the doors open, reverse wide

- **Camera:** 24 mm, f/4.
  - In the chamber's north-east corner behind the bar rail: (5.4, 9.6, 2.6), looking south-west at the dais, pitched down
    8 degrees.
  - A slow push of 0.5 m along the look line plus a 1.5-degree pan left, following the officer.
- **DOF:** the officer from local 40 on (aim empty eased onto him, 4-7 m). Before that, the middle rows.
- **Foreground:**
  - The bar rail and a bench end, lower right, soft (`fgdark`).
  - **The east door leaf**: it swings open toward the lens at local 24-40 (eased, 0 to 85 degrees about its hinge, with a
    2-degree overshoot and settle), its edge sweeping through frame right.
- **The light:** the opened doorway throws the bright wedge (`door_wedge` box) down the aisle, and the officer's long
  shadow lies in it.
- **Cards:**
  - **Officer:** enters from the bottom edge of frame at local 34 (from the doorway, which is below and right of frame),
    walking down the aisle away from the camera. The camera sees him at 150-160 degrees (**H1g**, the 3/4-back walk cell
    set, mirrored as needed). He ends about y 5.5.
  - **The two gendarmes:** step in behind him at local 50-70 and **stop at either side of the doorway** (T3, then T2, then
    standing), at frame right, in the wedge's edge. They stay at the doors.
  - **Lawmakers** (about 30 cards, `ep4_haiti_lawmaker` A and B, plus C if it exists, mirrored and tint-varied ±6 %):
    - Seated at the four rows. Near rows seen from behind or 3/4 behind (**P6**); the far arms of the arcs seen 45-90 (P1
      writing, A_T standing).
    - **The speaker:** a lawmaker on his feet in the second row, west arm (frame centre-right of the dais, about frame x
      0.62, y 0.45), seen 3/4 front, mid-gesture (**A_P8**: right hand raised).
    - **Heads turn**, staggered: starting at local 46 (when the light and the footsteps land), front-row-near first,
      rippling outward over 30 frames. About 12 cards swap to the head-turned cell (**P7** for the back views, A_P2 for the
      side and front views). Each swap is a 2-frame cross-fade at a random 0-8 frame offset. Six cards don't turn (they're
      writing, P1).
  - **Fallback for the open point** (only if Ellis picks it): the speaker becomes two standing men talking (A_T1 + B_T2)
    and the room murmurs instead of a speech.
- **Sound:** the door latch click, a heavy door swing; **the debate opens up loud and clear**, French, one man speaking over
  the others; then the boots on wood.

### s11_04: the walk down the aisle

- **Camera:** 40 mm, f/2.8. On the aisle at (0, 6.6, 1.5), looking south, pitched down 2 degrees.
  - Follows the officer at his speed for local 0-72, then decelerates (Bezier) to about 30 % speed by the end, so he walks
    away and shrinks: 3.2 m behind him at the start, 6.5 m at the end.
- **DOF:** on the officer, all the way.
- **Foreground:** the bar rail's gap posts pass the frame edges in the first 24 frames, then the near desk ends left and
  right, soft (`fgdark`).
- **Cards:**
  - **Officer:** F1g, bearing 180, straight down the lens, from y 3.4 to y -3.3 at 1.32 m/s. This shot's middle 2.8 s is
    the ch 10 re-cut (s11_15), so keep it clean of anything ch 1-specific.
  - **Lawmakers either side:** heads turn to follow him as he passes each row. The trigger is distance: when he's within
    1.6 m of a lawmaker's row point, that card swaps P6 to P7 (head toward the aisle; mirrored for the east side). Two
    cards turn their whole body (P6, then P2, then a T bearing). Nobody stands.
  - **The speaker:** visible beyond him, frame right. **He keeps going after the others have gone quiet, then stops**: arm
    down at local 70 (A_P8 to A_T1, a 3-frame cross-fade), and he stays standing.
- **Sound:** the debate trails off row by row; one voice goes on (the speaker) and stops mid-sentence at local 70; then just
  the boots on wood and the room.

### s11_05: the dais, and the paper unfolds

- **Camera:** 50 mm, f/2.2. At (-1.1, -3.6, 1.15), behind and left of the officer, looking south-south-east at the dais.
  - A slow drift right of 0.25 m and a push of 0.2 m, eased.
- **DOF:** on the decree in his hands (2.0-2.3 m). The president at the bench is soft.
- **Foreground:** a soft front-row desk end at the left edge, with an inkwell on it, 0.7 m from the lens.
- **Cards:**
  - **Officer:**
    - Walks into his mark (F1g) at local 0-30 and stops at (0, -5.9), 0.4 m before the steps. Stepping is driven by
      distance, the last step is shorter, and the planted foot holds.
    - Then T3 at 180, then **P1** (paper at his side; local 36), then **P2** (both hands at the belt, unfolding; local
      48-80), then **P3** (sheet open at chest height, reading; local 84 on).
    - The 3D decree unfolds on its two hinges during the P2 window (section 6). He's at frame x 0.30-0.52, back to the
      lens, waist up.
  - **The president of the assembly:** seated behind the bench in the centre (A_P1 at 0, front), soft.
    - **He rises slowly** (A_P3 at 0, local 30-54, then A_T1 at 0), and stands with his hands on the bench (a 2-cell
      change).
    - He's the only lawmaker seen front-on in this shot. He is not a real person (a generic member, no likeness).
  - **Gendarmes enter through the side doors:** both side doors (x ±4.6) open inward at local 40-60. Two gendarmes come
    through each and walk across the dais front in profile (**E1**, bearings 90 and 270), toward the aisle, stopping at the
    steps' ends (T2, then T1).
    - Straight paths across the frame. They reach their marks by local 110 and hold (breathing, one weight shift).
  - **Secretaries:** the two secretaries' desks have two seated lawmakers (B_P1 or A_P1 at 45), frozen in place except for
    a head turn (P2).
- **Sound:** the paper unfolding (three distinct folds, crisp), the side doors' latches, boots on the dais boards; then the
  murmur of his reading starts (a man's voice in English, low, **no words intelligible**).

### s11_06: the pen insert (the 4 s hold)

- **Set:** a desk-top slice in the same scene: a front-row desk in an east shaft, with the blotter, an inkwell, and a 3D
  sheet of notes (the handwriting as a texture with an alpha wipe, so the last line can grow).
- **Camera:** 65 mm, f/2.4. At 0.55 m above and in front of the desk, pitched down 58 degrees. A slow 4 cm push, eased,
  never stopping.
- **DOF:** on the nib, 0.6 m.
- **Card:** the **pen hand** (new Flow cell `h_insert_pen_lawmaker`, section 8: black frock-coat sleeve, white cuff, deep
  brown hand, steel dip pen), keyed, as a large card 0.26 m long.
  - It lies on the page at about 8 degrees (a card tilted off the paper plane so the cast shadow reads, as in the plate).
  - **Writing:** local 24-44, the hand translates 3 cm along the line in 4 small eased strokes on twos. The ink line grows
    with it (the alpha wipe).
  - **Then it stops, mid-word**, at local 44. It holds still from local 44 to the end, 4 s: only breathing (a 0.3 mm
    drift) and a single tiny lift of the nib, 2 mm, at local 90.
  - **The ink blot:** from local 50, a small blot spreads from the resting nib, 1 to 3.5 mm radius over 2 s (a texture
    disc growing, the slow ink). It's the shot's clock.
- **Light:** the shaft covers the page; the hand's shadow is soft.
- **Sound:** the nib scratching for 0.8 s, then nothing but the room tone and the officer's murmur, a little louder. A
  chair creaks somewhere.

### s11_07: the gendarmes clear the room, the lawmakers rise (L3)

- **Camera:** 40 mm, f/3.2. In the east side gangway at (7.1, -0.4, 1.3), looking west across the rows, level.
  - A slow truck north (frame right) of 0.6 m, eased, plus a 1-degree pan.
- **DOF:** on the middle (second) row, 4.5 m.
- **Foreground:** the back row's desk end and a chair back, lower left, soft (`fgdark`), with a breeze-lifted sheet on it.
- **Composition:** the rows run across the frame. **North (the doors) is frame right; south (the dais) is frame left.** The
  officer is out of frame left, never seen.
- **Cards:**
  - **Gendarmes (3 in frame):** walk in from frame right along the centre aisle and the near gangway's edge, heading south
    (frame left), in profile (**E1**). Straight paths across the frame, staggered 0.7 s apart.
    - Each stops at a row end (stepping driven by distance), turns to face the rows (E1, then T2, then T1 over 2-3
      frames), and holds.
    - **One gestures toward the doors** (**P1**: arm out, palm open, toward frame right) at local 70, holds it 1 s, then
      lowers it.
  - **Lawmakers** (about 12 in frame, rows 1-3 seen in profile from the east; bearing 90 / mirrored 270):
    - The sequence, staggered: seated (P1 writing, or A_T profile seated variants), then a **head turn** toward the dais or
      the gendarme (P2), then **rising** (P3), then **standing, gathering papers** (P4).
    - The rise is staggered over local 40-150, each man 8-24 frames apart, never two in sync. Three men rise early on
      their own. The front-row man near the camera rises last and slowest, a hand on the desk.
    - At least two pick up papers from the desk: the papers are 3D sheets moved into the P4 cell's arms at the swap frame,
      hard cut on the twos.
  - **Fill:** the far rows (4, west arm) are soft background cards doing the same at lower density.
- **Sound:** L3 over chairs scraping (staggered, 6-8 distinct scrapes, wood on wood), the gendarmes' boots, papers
  gathered, a low murmur among the members, no shouting.

### s11_08: filing out past camera

- **Camera:** 35 mm, f/2.8. Just inside the main doors, off-axis: (-1.4, 9.8, 1.1), looking south-south-east down the
  aisle, pitched up 3 degrees.
  - A slow push of 0.3 m and a creep left, eased.
- **DOF:** a moving target on the lead walker (aim empty keyed to his path), from 8 m to 2.5 m.
- **Foreground:** the open west door leaf at the left edge, dark and soft, 0.4 m away.
- **Cards:**
  - **Lawmakers walking toward the camera up the aisle, straight down the lens** (bearing 0 = G1; those slightly off the
    aisle line take W1): 7 men.
    - They enter the aisle from the rows (from frame left and right, with a short profile step, then turn: E1/T, then G1)
      and walk north.
    - **They pass the camera on its right side**, leaving frame right at a size of about 70 % of frame height: the
      doorway is behind the camera.
    - Stagger 0.6-1.1 s, speeds 1.05-1.25 m/s (each HOLD solved from its speed, no foot slide), phases all different.
      Two walk side by side for a moment. One holds his papers to his chest (A_P4 → the walk, with the papers as a 3D
      prop riding his arm).
  - **Gendarmes:** 3 standing at row ends along the aisle (T1 / T2, weight shifts), one at the dais steps. Seen soft
    beyond.
  - **Background:** the president standing at the bench, then stepping down behind the bench (out of frame), soft.
- **Sound:** many footsteps on wood moving past the lens left to right in the stereo field (they exit frame right), papers,
  a cough, a low word in French (unintelligible).

### s11_09: one lawmaker looks back

- **Camera:** 50 mm, f/2.4. At (2.3, 6.9, 1.5), looking north-north-west at the doors, pitched up 2 degrees. A slow push of
  0.2 m, eased.
- **DOF:** on him (3.2-4.0 m). The corridor beyond the doors is bright and soft.
- **Foreground:** a chair back and a desk corner, lower right, soft.
- **Cards:**
  - **Man B:** walks away from the camera toward the doors, 3/4 back (**B_H1**, about 150 degrees), from (1.1, 7.6) to the
    threshold (0.3, 10.8).
    - He stops just inside it (distance-driven stepping, the last step shorter) at local 60.
    - **B_P5** (back view, looking back over his shoulder, papers in hand) from local 66 to 108: he looks back **at the
      room, toward the dais**. His eyeline passes frame left of the lens, not at the camera. Bearing check: we see his
      cheek line and nose tip past the ear (the 157.5 cell), never his full face.
    - Then he turns back (P5, then T3, 2 frames) and steps out (**B_F1**) at local 112, into the corridor's light, and the
      cut comes on motion.
  - **Two other lawmakers** pass through the door ahead of him (F1/H1 back walks; B_F1 tinted, or A_F1).
  - **A gendarme** stands at the door's outer side, frame left, in the corridor light (T2, profile).
- **Sound:** his steps stop; the others' steps fade into the corridor; birds come in through the open door; a moment of
  room tone.

### s11_10: the doors shut, from inside

- **Camera:** 50 mm, f/4. Centred on the doors from inside: (0, 4.2, 1.25), looking north, level. A very slow push of
  0.15 m.
- **DOF:** on the doors (6.8 m).
- **Foreground:** the bar rail's gap posts at left and right, soft, and the aisle's stone strips leading in.
- **The action:** both door leaves start open at 95 degrees (into the room) and **swing shut toward the corridor**: they're
  pulled from outside.
  - East leaf: local 24-50. West leaf: local 30-56. Eased with weight: a slow start, accelerating, and a 1.5-degree bounce
    on contact.
  - The bright square of the corridor narrows to a vertical line of light and goes out at local 56.
  - The door wedge on the floor narrows with it, and its motes vanish.
- **Cards:** two **gendarmes in silhouette in the corridor**, pulling the leaves by their outer handles (gendarme T1 front
  at about 0 degrees, shaded to the shade tone, backlit by the corridor sun). Their arms are hidden by the leaf edges as
  they close; a door-pull cell (gendarme P2) is optional. Gone when the doors meet.
- **Sound:** the door swing, two heavy closes 0.25 s apart, a deep wood boom; then the latch is heard (and seen in s11_11),
  slightly muffled from the corridor side.

### s11_11: the latch insert

- **Set:** the corridor side of the doors at 1.15 m: the iron drop bar, the keeper, and a slice of the corridor with bars
  of sun.
- **Camera:** 85 mm, f/2.8. At 0.45 m from the door face, slightly below the bar, looking at the keeper. Pushes in 3 cm.
- **DOF:** on the keeper.
- **The action** (3D, no hand):
  - The bar's free end **enters frame from the top** as it pivots down (local 24-30: 6 frames, eased-in like a falling
    weight, a real arc).
  - It **drops into the keeper** at local 30, bounces 2 degrees (2 frames) and settles at local 34.
  - A puff of dust motes shaken from the door's top rail drifts through the light bar after it.
  - **A shadow of a hand withdrawing** crosses the door face at local 31-36 (a soft shadow card only; no hand drawn). It
    says a person did it, without a face or a sleeve.
- **Light:** one bar of sun across the keeper; the iron's highlight catches.
- **Sound:** **the hero sound of the scene**: an iron clack, heavy and final, with a short wood resonance. Then silence in
  the room.

### s11_12: the empty chamber, hold

- **Camera:** 35 mm, f/3.2. At the back: (0.4, 9.2, 1.4), looking south down the aisle to the dais, pitched down 1 degree.
  A slow push of 0.35 m over the shot, eased in, still moving at the cut.
- **DOF:** on the dais bench and the decree (17 m). The near desks are soft.
- **Foreground:** the bar rail, low and soft across the bottom; a chair pushed back into the aisle at the right edge.
- **Dressing:** the after-clearing state (section 2.5), with `DECREE=1`: the paper on the bench in the middle east shaft, a
  small cream glint.
- **Life:** the shafts at their strongest (haze 0.015) with motes; two shutter leaves breathing; one leaf ticks on its stop
  at local 70; a bird's shadow flicks across the middle shaft at local 100; papers lift at corners on two desks.
- **Cards:** none.
- **Sound:** room tone only: big and still, distant birds and street outside, a shutter creak, the wood tick. **No music.**

### s11_13: the exterior, the flag and the place card (L4)

- **Camera:** 50 mm, f/5.6. Across the square: (14, -62, 1.6) relative to the portico's centre, which is at the origin,
  facing the camera.
  - Turned 12 degrees off-axis for the 3/4. Looking at the portico, pitched up 4 degrees.
  - **A slow crane up of 0.6 m and a push of 1.0 m** over 264 frames, eased, so the flag rises a little in frame.
- **DOF:** on the portico (62 m). The palms in the foreground are soft.
- **Foreground:** a royal palm trunk and its frond shadow on the near ground, frame left, soft, 6 m from the lens; the edge
  of a stone path at the bottom.
- **Cards:**
  - **Gendarmes at the doors:** 2 at the portico steps, either side of the main door (T1 front and T2, mirrored), plus 1 on
    the upper balustrade's centre (T1). Small: 8-10 % of frame height.
  - Breathing, weight-shift cell changes every 3-5 s, staggered. One adjusts his rifle sling (a T2 cell change; a P cell if
    one exists).
  - **A sentry** walks across the portico front in profile (**E1**), turns at the end (2-3 frames) and walks back, crossing
    once in the shot. Straight path across the frame.
  - **Fallback if E1 isn't drawn:** no sentry, and a fourth standing gendarme.
- **Life:** the **Haitian flag moving in the wind** over the roof (full-sun colours, toned 10 %), palms swaying, pigeons on
  the balustrade (two take off at local 150), dust drifting low across the square, a slight heat shimmer on the far ground.
- **The place card:** **PORT-AU-PRINCE, HAITI · JUNE 1917**, a 2D overlay added in the edit (the series card style; it
  fades up over 12 frames at L4's start, in the lower-left corner). **Not rendered in 3D.** Keep the lower-left 30 % x 18 %
  of the frame calm (ground, soft palm shadow) for it.
- **Sound:** outdoor air: wind, the flag's flutter, palm rustle, the distant city (a cart, a far voice), birds; then L4. **No
  music** (the music's first note is under Wilson's last word).

### s11_14: the closed doors after Wilson (the logo-click shot)

- **Camera:** the s11_10 camera at its end position. A very slow push of 0.08 m, eased; it never stops.
- **What's on screen:** the shut doors, the closed line of light under them (a faint warm sliver at the floor), the dust in
  the near shaft edge at frame left, the clock over the door.
- **Cards:** none.
- **Sound:** **1.5 s of silence** (the cut from the music), then the logo click on the cut out. The render runs 2.5 s plus
  handles, so the edit can place the click.

### s11_15 (ch 10): the aisle beat (re-cut, no render)

- **Source:** s11_04's frames, local 48-115 (2.8 s): the officer from behind in the aisle, heads turning.
- **Edit:** the same grade as ch 1 (it's a memory, not a new scene), cut on his step. Then the DESK card.
- If the Declaration parchment needs a match into it, the edit does it, not the render.

### s11_16 (ch 10): the return

- **Arrives from:** the parchment push in the edit ("He has" struck, "We have" written, then the push through the
  parchment).
- **The first frame must already be moving forward** at the parchment push's speed: **ease out only**, no ease in.
- **Camera:** 28 mm to start (wider than s11_12, so it reads as a new view, not a repeat), f/2.8.
  - Starts at (0, 9.6, 1.5) just inside the shut doors, looking south.
  - **A slow push of 3.4 m down the aisle** over 240 frames. The speed curve: fast to slow across the first 30 %, then a
    near-constant slow creep to the end.
  - Tilts down 2 degrees in the last 60 frames, so the decree on the bench settles into frame centre.
- **DOF:** the room at first (f/2.8 at 12 m). **Racks to the decree over local 150-200** (the aim empty slides onto it, 14
  m), so the near desks soften as the paper comes into focus.
- **Foreground:** the bar rail and its gap posts pass the frame edges in the first 2 s (soft, never clipping), then the
  empty front-row desks left and right.
- **Dressing:** the after-clearing state, `DECREE=1`. The paper is half open on the bench, lit by the middle east shaft with
  the warm area light over it (section 3.1), its loose panel lifting once in the breeze at local 170 and settling.
- **Light:** as s11_12 but the sun 6 degrees further round, so the shafts fall in slightly different places (time has
  passed) and the haze is thinner near the floor.
- **Life:** motes, shutters, one bird shadow, the fan still. **No cards.**
- **Sound:** room tone, then the hard cut to the circled line, with 2 s of silence (the edit's). **The music carries into
  ch 11 after the dip to black, not under this shot.**

---

## 6. Card staging rules for this set (checked on every motion preview)

- **Paths:**
  - Every walker goes straight across the frame (profile E1) or straight down the lens (F1/G1 away from or toward the camera;
    H1/W1 at 3/4).
  - No diagonal wanderers. Turns happen only at stops, through the facing v3 cross-fade (2-3 frames, never a 45-degree pop).
  - The aisle and gangways are straight, so every path is straight.
- **The officer:**
  - Only ever seen from behind: bearings 135-180 relative to the lens, preferring 157.5-180.
  - Shot 05's camera is set so the hook never picks the 135 cell (it shows an ear and cheek edge: FLOW_LOG).
  - Log the bearing the hook used on every frame; any frame under 140 degrees is a fail.
  - He's never in shots 07 or 08 (he's out of frame at the dais), and the camera never shows the side of his face.
- **The crowd:**
  - Never in sync: every swap is offset 0-24 frames, speeds vary ±10 %, walk phases are all different, tints ±6 %, scale
    1.66-1.76 m for the men.
  - A few men get their own action: the speaker; the slow riser; the man with the papers to his chest; the look-back man.
- **No frozen cards:**
  - Breathing scale on twos on every card.
  - A standing card gets a weight-shift cell (or a 1-frame tilt about the feet) every 3-5 s.
  - Nobody holds a single cell longer than 6 s.
- **Feet planted:**
  - Contact shadows on (look_v2).
  - Feet on the floor plane (the dais at z 0.6, the steps at their tread heights).
  - Stepping is driven by distance: the walk cycle's speed matches the root speed (no slide); stops end on a planted foot.
  - Leans are tilts about the feet. Check 5 frames per cell on every walker.
- **Seated cards:**
  - The chair is 3D, and the card stands in the chair's footprint with its hips at the seat height (0.46 m). The seat is
    drawn in front of the card where the card's drawing has no seat (P1 floats: FLOW_LOG).
  - The desk lip hides the card's lap line.
- **The decree, a 3D prop in drawn empty hands:**
  - **The prop:** 21 x 27 cm cream sheet, letter-folded in thirds (two hinges, 9 cm panels), 0.3 mm thick, translucent,
    seal at the lower right.
  - **Hand points:** every officer cell that holds it (F1g, H1g, P1e, P2e, P3e and the insert hand) has its drawn grip
    pixels recorded in set.json (`hand` for one hand; `hand_l` / `hand_r` for P2e and P3e). Do this the ch 45 round 8 way.
  - **The path:** the decree rides **one continuous eased path** in world space, solved per frame so it sits on the camera
    ray through the drawn grip, just behind the card plane, so the drawn fingers are in front of it.
  - **Swaps:** officer cell swaps happen only inside a **grip window**: frames where the paper's position is within 1 cm of
    both cells' grip points. Windows are 0.25-0.35 s. Swaps are 1-frame hard cuts on the twos, never cross-fades; 48
    samples on swap frames.
  - **The unfold** (shot 05, inside P2e's window): the two hinges open over local 50-78, eased, outer panel first (0 to 170
    degrees), then the middle (0 to 175). The paper's centre stays on the two-hand line.
  - **At P3e:** the open sheet sits between both drawn hands at chest height. From behind we see only its top edge and
    corners past his shoulders, as the P3 drawing does.
  - **Walking:** the paper swings with the drawn arm cycle. Its offset from the hand must never exceed 4 mm, measured on
    every frame (print the max like ch 15's touch check).
- **Insert cards:** they're life-size cards close to the lens. Their resolution must hold at 1080p: the insert cells come
  from 2K Flow sheets; cut them at native resolution, no downscale.

---

## 7. Sprite needs vs what exists

Existing sheets are uncut 2K jpgs in `flow/in/sprites/<set>/`, on #00FF00. Cutting, leg-swap (frames 4-6), the head check
and `sprite_tester.py` all still have to be done. Bearings follow facing v3 (T1 0/22.5/45, T2 67.5/90/112.5, T3
135/157.5/180).

| Set | Cell | Exists? | Used in | Note |
|---|---|---|---|---|
| ep4_officer | T3 (135/157.5/180) | **yes** | 05 (standing), facing cross-fades | Boots inconsistent: riding boots at 135, laced at 157.5/180. Use 157.5/180 only, so it doesn't show |
| ep4_officer | H1 3/4-back walk | **yes** (hands empty, swinging) | fallback for 03 | Open swinging hands: not shaped for the paper |
| ep4_officer | F1 back walk | **yes** (hands empty) | fallback for 01, 04 | As above |
| ep4_officer | P1 paper at the side | **yes** (paper drawn) | 05 | **Post: paint the drawn paper out → P1e**, and record the grip |
| ep4_officer | P2 unfolding at the belt | **yes** (paper drawn) | 05 | **Post: paint out → P2e** (both hands' grips recorded) |
| ep4_officer | P3 open sheet at the chest | **yes** (paper drawn) | 05 | **Post: paint out → P3e** (the sheet's top edge is replaced by the 3D sheet) |
| ep4_officer | **F1g** | **MISSING** | 01, 04, 05 | Back walk (180), 3 frames (contact / down / passing), **right hand in an empty pinch grip at the hip, as if holding a thin folded sheet by its edge, arm swing reduced**; left arm swings normally. Laced leggings. Attach F1 as the character reference and PG_back_a. Far leg and arm a darker costume colour |
| ep4_officer | **H1g** | **MISSING** | 03 | The same grip, 3/4-back walk (about 150), 3 frames. Attach H1 and the PG 3/4-back guide |
| ep4_gendarme | T1, T2 | **yes** | 05, 07, 08, 09, 13 | Front / 3/4 / profile, rifle slung |
| ep4_gendarme | **T3** | **MISSING** | 01, 03, facing cross-fades | 135 / 157.5 / 180, rifle slung on the right shoulder, puttees, cap from behind |
| ep4_gendarme | **F1** | **MISSING** | 01, 03 | Back walk (180), 3 frames, rifle slung, arms swinging a little |
| ep4_gendarme | **E1** | **MISSING** | 05, 07, 13 | Profile walk (90), 3 frames, rifle slung (mirrored for 270) |
| ep4_gendarme | **P1** | **MISSING** | 07 | Standing, **left arm extended to the side, open palm, directing toward a door**, at 45 / 67.5 / 90; the right hand on the sling |
| ep4_gendarme | P2 (optional) | missing | 10 | Front (0 / 22.5), right hand forward at waist height, empty grip around a door handle. Fallback: T1 silhouettes |
| ep4_gendarme | H1 (optional) | missing | 01 cross-fades | 3/4-back walk |
| ep4_haiti_lawmaker | A_T1-T3, A_W1, A_G1 | **yes** | 03, 05, 08 | |
| ep4_haiti_lawmaker | A_P1 seated writing (0/45/90) | **yes** | 03, 05, 07 | A tiny pen appears at 45: paint it out |
| ep4_haiti_lawmaker | A_P2 seated, head turned | **yes** | 03, 05, 07 | **Verify its bearings when cutting** (FLOW_LOG doesn't list them) |
| ep4_haiti_lawmaker | A_P3 rising, A_P4 standing with papers | **yes** (0/45/90) | 05, 07, 08 | |
| ep4_haiti_lawmaker | B_T1-T3 | **yes** | 03, 07, 09 | |
| ep4_haiti_lawmaker | B_P5 back, looking over the shoulder, papers | **yes** | 09 | The look-back cell |
| ep4_haiti_lawmaker | **A_P6** | **MISSING** | 03, 04 | **Seated, seen from behind** (135 / 157.5 / 180), hands on the desk, frock-coat tails over the chair. "Seat not drawn" as before |
| ep4_haiti_lawmaker | **A_P7** | **MISSING** | 03, 04 | The same seated back views with the **head turned to his left over the shoulder** (we see cheek and moustache line; mirrored for the other side of the aisle) |
| ep4_haiti_lawmaker | **A_P8** | **MISSING** | 03, 04 | **Standing, speaking**: right forearm raised, palm open, mouth open, at 22.5 / 45 / 67.5 |
| ep4_haiti_lawmaker | **B_H1** | **MISSING** | 09 | 3/4-back walk (about 150), 3 frames, papers in the right hand (drawn: he's a background prop holder, so no hand-off) |
| ep4_haiti_lawmaker | **B_F1** | **MISSING** | 09 | Back walk (180), 3 frames, papers in hand |
| ep4_haiti_lawmaker | **B_G1, B_W1** | **MISSING** | 08 | Front and 3/4-front walks, 3 frames each, papers in hand (crowd variety; man A alone makes 7 walkers look cloned) |
| ep4_haiti_lawmaker | **B_P1, B_P3, B_P4** | **MISSING** | 03, 05, 07 | B seated writing / rising / standing with papers, at 0/45/90 (crowd variety) |
| ep4_haiti_lawmaker | man C (should) | missing | 03-08 | The concept's watch-chain three-piece man: T1-T3, P1, P3, P4, P6, G1. With only A and B, ~30 lawmakers are 2 faces mirrored. **Not the grey-haired man** (an actor likeness, rejected) |

**Minimum to build ch 1** (everything else has a fallback):
- officer F1g, H1g;
- gendarme T3, F1, E1, P1;
- lawmaker A_P6, A_P7, A_P8, B_H1, B_F1, B_G1;
- the two insert cells in section 8;
- the paint-outs P1e, P2e, P3e.

Every prompt says "realistic adult proportions, about 7.5 heads tall, a normal adult head size, long legs", "EXACTLY THREE
figures", "#00FF00, NOT cream or grey, no boxes or lines". Attach the character's own approved T sheet as the reference, not
the multi-figure concept (the FLOW_LOG lesson).

---

## 8. Inserts (Flow drawings used as large cards in 3D)

| Insert | Source | Use | Status |
|---|---|---|---|
| **The hand and the paper** (02) | **New Flow cell `h_insert_hand_walk`:** a close side view of a walking man's right hand hanging at his hip, the khaki tunic cuff with a brass button entering from the top edge, the fingers in an **empty pinch grip** (thumb over the fingertips, as if holding a thin folded sheet by its edge), no paper drawn, #00FF00. Attach `h_inserts_1917.jpg` (style and cuff) | A life-size card on the camera rig in a 3D corridor slice; the 3D decree in the grip; the light bars pass behind | **Missing.** Fallback: `h_inserts_1917.jpg` panel (a) with the sheet painted out and the card rotated about 160 degrees, so the cuff is at the top. Thumb orientation may read wrong: test it on one still |
| **The pen stops** (06) | **New Flow cell `h_insert_pen_lawmaker`:** a right hand holding a steel dip pen, writing, a **black frock-coat sleeve and a white shirt cuff, deep brown skin**, no page drawn, #00FF00. Attach panel (b) for the pose | A card lying on a 3D sheet on a 3D desk; the handwriting is a texture with an alpha wipe; the ink blot is a growing disc | **Missing.** The existing panel (b) has the officer's khaki sleeve: wrong man |
| **The latch** (11) | Panel (c), for its iron colour and wood only | Modelled in 3D: the drop bar falls in a real arc into a keeper. No hand; just a passing shadow | Plate fine as reference |

All three inserts are 3D shots: the cards sit in lit, defocused 3D slices with real motes and light bars, so they cut with
the set. The **2D overlay route** (the card composited over a blurred still) is only the fallback if a 3D insert can't hit
its timing.

---

## 9. Trim menu (if the cold open must come down from 55 s toward the PLAN's 45 s)

1. Shots 08 and 09 merge: the filing-out shot ends with man B stopping at the door in the background. Saves 3.0 s.
2. Shot 03 is cut to 2.5 s: heads turn, then cut on his first step. Saves 1.0 s.
3. Shot 05 loses the walk-in: it opens on him stopped, P1. Saves 0.8 s.
4. Shot 14 is replaced by holding s11_10's last frame alive (a render tail of 2.5 s). Saves a render, not screen time.
5. Shot 11 becomes 1.0 s. Saves 0.5 s.

Taking all five: about 49.7 s in ch 1. Below that, cut beats, not frames: the script's picture notes would have to change.

---

## 10. Render plan

**Before running:** check `tasklist` for blender.exe. **One Blender on the machine at a time**: the Ep 3 session is
rendering, so wait your turn and interleave. The kit has to be merged first (BUILD_PLAN section 8).

**Round 1: stills.**
- The first and last body frames of every shot (local 24 and the last body frame) at **50 %** (960 x 540), 32 samples,
  `LOOK_V2=all` (+ key).
- About 30 stills. Make a contact sheet `set11_contact_r1.jpg`.
- Compare it side by side with the Ep 3 ch 4-5 hull still (the quality bar, lesson 16), and do **one detail round** for
  anything plainer.
- Then reviewer check, then Ellis.

**Round 2: motion.**
- Every shot at **50 %, 24 fps, 24 samples** (**48 on prop-swap and cross-fade frames**), motion blur on, with handles.
- The `NOVOL=1` and `LIFE=0` switches are for tests only, never for review renders.

**Paths:**
- Frames: `tests/ep4_preview/set11/<shot>/` (git-ignored).
- mp4s: `C:\15minhistory_renders\ep4\previews\set11\set11_<shot>.mp4`.
- The animatic: `set11_animatic.mp4`, with handles trimmed. It includes a 2.5 s black slug before s11_01, a 4 s slug for the
  Wilson quote before s11_14, and a 3 s slug for the ch 10 DESK and parchment before s11_16. Plus the contact sheet.
- ffprobe-check every mp4, then delete the frame folders. **Never D:, never git.**

**Watch the motion frame by frame:**
- floating props (the decree offset print);
- sliding feet;
- facing pops;
- edge-on cards;
- officer bearing under 140 degrees;
- the door leaves passing through cards;
- motes outside the shafts.

Report every problem that couldn't be fixed in `NOTES_set11.md`.

**Time budget:** about 2230 frames at 50 %. At the Ep 3 ch 67 rates (about 0.5-1.3 s a frame with volumes at 16 samples),
expect about 45-80 min of render for round 2.

---

## 11. Ep 3 patterns to copy

All of these are in `C:\Imperialism-Video\.claude\worktrees\american-imperialism-ep3-plan-068eb9`.

| Pattern | Where | Use here |
|---|---|---|
| **The Senate interior** | `ep3/blender/senate_set.py`, `ch67.py`, `NOTES_ch67.md` | The room-build structure (room, dais, desks as one module), and **static crowd cards (`scard`, `scard_seq`)**: the drawing picked per card from each set's bearing table for the shot's camera, life by card swaps on cue (heads turning, men rising), breathing scale on twos. Use the hook only for the walkers and pose-takers. Desk-top dressing (papers, journals, inkstands). Galleries and light shafts with dust |
| **The haze box** | `ep3/blender/balangiga_ch15.py` lines 432-460 | The local Principled Volume box under a `NOVOL` switch, `visible_shadow = False`, tile 4, 48 volumetric samples, `sun.data.volume_factor`; bloom 0.9 / 0.06 / 5.0 |
| **Prop hand-offs** | `ep3/blender/ch45.py` (`CHAIN2`), `NOTES_ch45.md` round 2, the ch67 B2 leaflet | Drawn grip pixels in set.json; the prop on the camera ray through the grip, just behind the card plane; holder switches only inside a grip window; hard cuts on the twos; 48 samples on swap frames; the per-frame offset print. Also the leaflet's folding two-half prop (ch67 B2), which is the model for the decree's hinged unfold |
| **look_v2** | `ep3/blender/look_v2.py` | Switches `cardlight levels rim contact grade` (+ `key`, `fgdark` per shot); the `interior` mood parameters (thr_interior, shade_value 0.55, rim_strength 0.6) |
| **Edit and animatic scripts** | `ch67_edit.py`, `animatic_ch67.py`, `tests/ep3_preview/ch67/still.sh` and `run_moves.sh` | The same structure for `set11_edit.py`, `animatic_set11.py` and `tests/ep4_preview/set11/` |
| **Pigeons** | `ep3/blender/pigeon3d.py` | The birds on the exterior balustrade and in the square (shot 13) |

---

## 12. Acceptance checklist (the reviewer ticks these on stills, then on frames)

- [ ] The officer is never seen at a bearing under 140 degrees. No face, no cheek past the ear, in any frame.
- [ ] The decree never floats: offset 4 mm or less on every frame. Swaps are only inside grip windows. The seal shows
      through it in shot 02.
- [ ] Every walker's path is straight across the frame or down the lens. No foot slides. Stops end on a planted foot.
- [ ] No two crowd cards swap on the same frame. No card holds one cell longer than 6 s.
- [ ] Shafts are striped by real louvres. The haze stays inside its boxes. The dark wood is not greyed.
- [ ] Three depth layers in every shot. No big flat fills (walls are broken by pilasters, windows and panels).
- [ ] Life is visible in every shot: motes, shutters, papers, birds, the flag.
- [ ] The doors close with weight. The latch falls in a real arc (4-6 eased frames). The bright line goes out.
- [ ] The decree is on the bench in 12 and 16. The fan is still everywhere. The post-clearing dressing matches between 12, 14
      and 16.
- [ ] No lettering anywhere except the 2D place card (no readable words on the decree, the notice or the clock).
- [ ] The flag is blue over red with the palm arms panel, its colours toned 10 %.
- [ ] Insert cards are sharp at 1080p (cut at native resolution).

---

## 13. Open questions for Ellis

1. **Length:** the script's cold open comes to about 55 s of 3D (65.8 s with ch 10) against the PLAN's 45 s. Keep it, or
   use the section 9 trim (about 50 s)?
2. **In session or not:** stage it sitting, with a speaker mid-sentence (as the script does), or use the safer reading, with
   members talking in groups and no speech? The sources don't say.
3. **The latch:** on the corridor side, the doors pulled shut and barred from outside (this spec's reading), or an inside
   latch, which means someone stays inside the empty room?
4. **The decree left on the dais** (planted in shot 12 for the ch 10 payoff): fine, even though in reality it was likely
   handed to the assembly's officers?
5. **Ch 2's "We'll come back to this room."** It sits over a map right now. Reuse 2.5 s of s11_12 (the empty room) under
   it instead?
6. **The new Flow cells:** approve the two insert retakes (the walking hand with an empty grip, and the pen in a lawmaker's
   sleeve) and the missing sprite cells in section 7, including the optional man C?

---

## 14. Ellis's answers (Dec 4, 2026): these override anything above

1. **Length:** trim toward about 50 s, using section 9 items **1, 3, 4 and 5 only**. **Skip item 2**: shot 03 keeps its
   full length, because the doors opening is the interruption (see 2).
2. **In session, and the officer interrupts it** (Ellis: "I want the soldier walking in and interrupting"). The room is
   sitting and a speaker is mid-speech when the doors open. The interruption must read on screen, not just in the sound:
   - s11_03: the speaker is clearly mid-gesture (A_P8) and stays in frame **while** the door swings and the officer enters.
     The head-turn ripple starts on the door.
   - s11_04: the speaker keeps talking for a beat, then stops mid-sentence and lowers his arm (local 70, as specced) as the
     officer passes the front rows. Keep him readable at frame right, not lost in the crowd.
   - Sound: the speech is loud and clear before the door, cut off mid-word at local 70.
   - The source question stays on the verify list (Schmidt p. 97).
3. **The latch:** the corridor side; the doors are pulled shut and barred from outside.
4. **The decree on the dais** in the empty room (s11_12): yes. It pays off in ch 10.
5. **Ch 2's "We'll come back to this room":** reuse 2.5 s of s11_12 under it (no extra render; a re-cut).
6. **New Flow cells:** approved as generated (see `ep4/flow/in/sprites/haiti_contact.jpg`). Known faults to fix when the
   sprites are cut: the gendarme door-pull cell (P3) is three-quarter instead of profile, so mirror or rotate the bearing
   in the hook, or stage it so three-quarter reads. Man C and lawmaker B P1/P3/P4 weren't made, so use A/B mirrored and
   tint-varied.
