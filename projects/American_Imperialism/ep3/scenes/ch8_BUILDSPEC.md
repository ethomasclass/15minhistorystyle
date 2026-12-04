# Ep 3 ch 8 "The War Nobody Named": build spec (scene code `ch8`)

Dec 1, 2026, Fable planner. For the Opus builder and the Fable reviewer. Inputs read: `PLAN_BRIEF.md`, `BUILD_BRIEF.md`,
`ch8_SHOTS.md`, `ch8_LOG.md`, `FACTS_ch8.md`, `VOICE_SLOTS.md`, `SCRIPT.md` ch 8, `ch08_the_war_nobody_named.words.json`,
the seven ch8 plates, `ch12_LOG.md` (what ch 12 needs), `SPRITES_EP3_STATUS.md`, the coverage sheets of `c_us_vol99`,
`c_us_c9`, `c_ph_flee_man`, the cells of `c_ph_woman` / `c_ph_child`, `ep2/blender/ph_town.py`, `render/cards_hook.py`.

Where this spec differs from `ch8_SHOTS.md`, **this spec wins**. The changes and why are listed in section 0.

Conventions: 24 fps. Lens on a 36 mm wide sensor (50 mm = 39.6 deg wide, 85 mm = 23.9 deg). Bearings are compass
(0 = +y = north, 90 = +x = east). "Frame x 0.30" = 30 % in from the left edge; "frame y 0.20" = 20 % down from the top.
Every shot is rendered with a 24-frame head handle and a 24-frame tail handle; "local frame" counts from the first rendered
frame, so the cut-in is local frame 24. Chapter times are seconds in `ch08_the_war_nobody_named.wav` (the edit opens the
voice gaps after them). **Where coordinates and a framing target disagree, the framing target wins:** nudge the camera,
then log the final numbers in `NOTES_ch8.md`.

## 0. What changed from the shot plan

| Shot plan | This spec | Why |
|---|---|---|
| A2 walkers cross left to right in profile | They walk **away and to the right** along the curving parapet, 3/4 back (H kit) | Looking along a curving trench, the parapet never runs across the lens. This is what plate CH8-2 shows. One kit for the whole shot, so no facing pop |
| A2 hat at 1 m on the trench floor | Hero hat on the **firing step, 3.2 m** from the lens | At 85 mm the floor is out of frame nearer than 6.6 m, and a hat at 1 m would fill 70 % of the frame |
| A3 (empty parapet under "The trenches are full of them") | **Dropped** | An empty trench under those words reads as the picture contradicting the witness. The second sentence goes on the letter (DESK) |
| B1 camera "from the paddy, family on the causeway" | Locked camera south-west of the town; a **hero cluster of four houses** placed for this lens; the family on a lane **past** the houses, walking straight away | `ph_flee_man` has only a walk-away kit. The kit's own huts are 12-15 m apart round a plaza and are too far and too scattered for an eye-level 50 mm |
| B1 on "The American answer" (1.7 s of VO before "burn") | B1 needs **4 s on screen**: the edit opens a 2.5 s breath before "The American answer" | 1.7 s is too short to see a home before it is gone |
| B3 optional | **Required**, under "A senator asked him about the women and children." | A cooking pot and a rice mortar are the only honest picture for that line |
| C1 the whole convent, church and tower in one wide | Closer: five arcade bays, the tank, the church front cut by the frame edge | At the plate's width the sentries are 60 px and the walls have no surface. The building is the subject and must be big |
| C2 sentry's legs at the frame edge | No figure in C2 | A card that near the lens is a blown-up 670 px drawing; and "figures far off" is the rule of the chapter |
| C3 optional | **Required** (3 s) | It is the chapter's last picture and costs one LOOK switch |
| LOOK=night alternative | Not built | The script was corrected to the blue hour before dawn |

## 1. Intent

1. The witnesses carry the horror; the picture **never illustrates and never competes**. We are shown places just after,
   and a place where we are kept on the far side of a road.
2. The viewer should feel **absence**: hats with nobody under them, a village that was warm one frame ago, a lit window
   and a water tank that look ordinary.
3. The viewer must understand three facts: the first battles left the Filipino lines empty; the American answer to
   guerrilla war was to burn villages; soldiers tortured prisoners, and their own officers confirmed it under oath.

Grammar for all three sets: long lenses, moves that are a breath, low contrast, one warm accent per set (a straw hat; the
morning thatch; a lantern). No music. **No bodies, no blood, no weapons on the ground, no figure lying down, no shape on
the ground between 1.2 m and 2.2 m long that is rounded or cloth-like, no crows or vultures, no flies.**

## 2. Which picture sits under each voiced line

Voice lengths are estimates (Ellis records them); every shot under or next to a slot is **rendered long** so the edit can
slide the cut.

| Slot | Line | Picture | Cut rule |
|---|---|---|---|
| 1 | Conley: "They are lying everywhere." | **A2 continues** (rack already landed on the far walkers; the hats lie along the trench) | Hold A2 through the first sentence. The hats are what is "lying everywhere" on screen; nothing else |
| 1 | Conley: "The trenches are full of them." | **DESK**: the letter, this sentence lifting | Cut to the page in the breath between the two sentences. Never over a set |
| 2-5 | Rawlins / Hughes, four lines | **DESK**: the hearing page building line by line | B3 holds 12 frames into the gap in silence, then the page. Two speakers need the page to show who is talking |
| (after 5) | (silence) | Optional **B2r**: 2.5 s of B2's tail frames (the burned village, smoke only) before C1 | No new render: B2 is rendered 4 s long for this. Use it only if the hearing page feels abrupt going to Igbaras |
| 6 | Riley: "This was done by throwing him on his back beneath a tank of water" | **C2** (the tank, locked) | C1 holds 0.6 s into the gap; cut to C2 on "This was done" |
| 6 | Riley: "and running a stream into his mouth." | **DESK**: Riley's letter as printed in 1901, this clause lifting | The most graphic clause lands on the printed page, not on the tap. If Ellis wants the whole line on C2, the render is long enough |
| 7 | McDonald: "I did; yes, sir." | **DESK**: the hearing page | Then cut to **C3**, 3 s, no voice, then the logo click |

## 3. Shot list and timing (from words.json)

| Shot | VO | Chapter time in / out | Body | Render (frames) |
|---|---|---|---|---|
| A1 | "The Filipino army lost the first battles badly. ... General Elwell Otis, cabled Washington:" (13.12-21.74) | 12.95 / 21.86 | 8.9 s | 262 |
| (DESK cable) | "Have buried some 500 of their dead." (21.98-24.48) | 21.86 / 24.62 | | |
| A2 | "A soldier from Kansas, Theodore Conley, wrote home about the trenches." (24.76-28.56) + slot 1 sentence 1 (from 28.70) | 24.62 / about 31.1 (edit time) | about 6.5 s, rendered 10.5 s | 300 |
| (EXPL) | "By the end of 1899 ... guerrilla warfare." (29.44-43.12) | | | |
| B1 | (2.5 s breath) + "The American answer was to" (43.42-44.90) | 43.25 / 44.94 (+2.5 s breath) | 4.2 s | BV frames 0-216 |
| B2 | "burn the villages. In 1902 ... burned every house." (44.94-54.70) | 44.94 / 54.85 | 9.9 s, rendered 14.5 s | BV frames 180-540 |
| B3 | "A senator asked him about the women and children." (55.04-57.12) | 54.85 / 57.75 | 2.9 s, rendered 4 s | 144 |
| C1 | "Some soldiers also used torture ... on the island of Panay." (57.98-70.06) | 57.80 / 70.78 | 13.0 s | 403 |
| C2 | slot 6, first clause | (gap) | about 5.5 s, rendered 11 s | 312 |
| C3 | after slot 7 | (gap, after 82.46) | 3 s, rendered 4 s | 144 |

B1 and B2 share one clock ("BV"): the nominal cut is **BV frame 192**. `ch8_edit.py` holds these numbers and the cut
frame; if the edit has no breath, B1 is BV 150-192.

---

## 4. Set A: the line outside Manila (`ep3/blender/ch8_trench.py`, new)

Feb 5-6, 1899, grey morning, dry season. A generic line: **no place name, no blockhouse number on screen.**

### 4.1 Layout (metres; +y north)

```
                 N
   blockhouse    ^            far church tower (haze, 600 m, bearing 22 from A1 cam)
   (4.5, 38.5)   |
        [B]              . - ~ ~ - .    trench centreline: circle, centre (26, 0), radius 26,
                      .'  bamboo     `.  built from theta -50 to +100 deg
     dry paddies    /    thicket      \  P(theta) = (26 - 26 cos theta, 26 sin theta)
     (cracked,     |  (inside the arc) |
      stubble)     |        x (26,0)     outer (west) side: firing step, parapet, berm
            (0,0) (|                     inner (east) side: low parados, bamboo roots
                    \                 
   A1 cam  o         `.   <- A2 cam in the trench at theta -12, looking north along it
  (-9,-20)   dike      ` - . _
```

### 4.2 Pieces

- **Trench.** Floor 0.9 m wide at z -1.3; top 1.7 m wide. Walls of faceted earth in three tones (slate-brown `#5b5348`,
  ochre `#7a6a52`, a dark damp base `#3f3a34`), cut in irregular vertical slabs 0.4-0.9 m wide so the spade work reads.
  - **Outer wall:** a firing step 0.4 m high and 0.4 m deep; above it a revetment of split-bamboo wattle between stakes
    every 0.8 m on two stretches (theta -20 to 5, and 25 to 50), bare earth elsewhere.
  - **Inner wall:** bare earth, bamboo roots breaking through (plate CH8-2), a low parados 0.25 m.
  - **Floor:** trodden mud-dust, boot and bare-foot print facets, a drainage runnel, 30 brass cartridge cases (8 mm
    cylinders, `#b8923a`) in three loose scatters at 7-10 m from the A2 camera.
- **Parapet and berm (outer side).** 0.9 m above the paddy, 1.8 m wide, of spoil clods with a sandbag-free crest (they
  had none): clod facets, three loophole notches per 10 m, bamboo stakes showing. Outer slope 35 deg into the paddy.
- **Bamboo thicket** inside the arc, from 2.5 m behind the trench: 60+ culms 8-12 m tall in clumps (reuse the ph_town
  bamboo and its wind), leaves in two greens greyed 30 %, three culms snapped and hanging (shellfire, the only damage).
- **Paddies (west and south).** Dry: a cracked-mud polygon pattern (cells 0.3-0.6 m, crack lines as dark inset facets)
  and rows of pale rice stubble (0.12 m tufts, 0.25 m apart). Dikes 0.4 m high, 1.2 m wide, every 25-35 m.
- **Blockhouse** at (4.5, 38.5): a Spanish timber blockhouse, 5 x 5 m. Stone footing 1.0 m (coursed, two greys); a plank
  lower storey 2.6 m; an **upper storey overhanging 0.4 m on all sides**; horizontal loophole slits (no windows, no
  porch, no door on the camera side: the plate's reads as a house, don't copy it); a hipped roof of weathered planks.
  Plank seams, nail rows, grey-silver weathering, one corner post split. No flag, no number.
- **Far.** A church tower (Santa Ana, generic) at 600 m, bearing 22 from the A1 camera, haze-pale, 2 % of frame width.
  Two lines of palms at 200 and 350 m. Low grey ranges. **No volcano.**
- **Left-behind things** (all on the ground or the step; nothing leaning like a person):
  - **Straw hats, 9:** brimmed, 0.42 m across, crown 0.10 m, built from 16 radial segments in 3 rings alternating two
    straw tones (`#d2bd88`, `#b89a5a`), a nick in the brim; three have a rayadillo-blue band (`#5d7391`). Two are conical
    salakots. Positions in 4.4 and 4.5.
  - One split-bamboo water tube (0.9 m, green-yellow, a cord), on the floor 9.5 m from the A2 camera.
  - One broken bamboo ladder (3 rungs) against the inner wall at theta 20.
  - **Not built:** rifles, bolos, sacks, blankets, cloth of any kind.
- **Light.** Overcast. Sun bearing 100, elevation 15 deg, strength low (a soft key, shadows barely there), colour
  `#e9e4d8`; sky `#9aa4a6` at the top to `#d9d5c8` at the horizon; shadow colour slate `#5d6470`. Haze from 40 m, heavy
  by 300 m.
- **Atmosphere and life.**
  - Smoke: 7 low soft sheets (the kit's `soft_mat` / `bank`), 0.5-3 m above the paddies, 20-60 m long, drifting **west to
    east at 0.35 m/s**, alpha 0.25-0.45, each a different speed (plus or minus 20 %). One thicker bank behind the parapet
    at theta 40-70 (the bright backdrop for the A2 walkers).
  - Bamboo: the kit wind, gusting once at about 5 s.
  - Stubble: a 2-degree shiver on the gust.
  - One far bird (a kite, gliding straight, never circling) in A1 only, crossing the sky right to left from local frame 120.

### 4.3 Shot A1: the line, wide

- **Camera.** 50 mm, f/4, 1.4 m high. Start (-9.0, -20.0, 1.4), end (-6.84, -21.05, 1.4): a **2.4 m track to the right**
  (bearing 116) over all 262 frames, Bezier eased, still moving at both cuts (never below 0.15 m/s inside the body). Look
  bearing 26, pitch +1 deg. Focus 22 m (the nearest crest of the bulge), no pull.
- **Framing targets (start frame).**
  - The parapet enters at the **bottom right** (12-15 m away, 15 % or more of the frame height, two hats on its crest at
    frame x 0.80-0.90), swings left to frame x 0.28 at 21-36 m, then curves back right into the smoke to x 0.9.
  - The bamboo rises behind it from x 0.35 to the right edge, to the top of the frame.
  - The blockhouse at x 0.18, about 25 % of the frame height.
  - The far tower at x 0.40.
  - The left 30 % above the paddy is open grey sky and smoke.
- **Soft foreground.** The near paddy dike 1.5 m in front of the lens with dry stubble tufts across the bottom 12 % of
  the frame, out of focus, sliding left as the camera tracks.
- **Hats in A1:** five on the berm crest at theta -22, -14, -3, 12, 31 (the two nearest are the readable ones).
- **Nobody in this shot.** The walkers of A2 are not yet on the parapet.
- **Sound note for the edit:** wind in bamboo, one far church bell at about 4 s. No shots.

### 4.4 Shot A2: down in the trench

- **Camera.** 85 mm, f/2.0. On the trench centreline at theta -12: (0.57, -5.4), 0.5 m above the floor (z -0.8). Look
  bearing 14, pitch +2.5 deg. **Push 0.4 m** forward along the look bearing over all 300 frames, eased, never stopping.
- **Focus.** Local frames 0-94 on the hero hat (3.2 m). **Rack to the walkers (27 m) over local frames 94-118**, landing
  on the word "trenches" (28.04-28.56 = local 106-118). Hold on the walkers to the end.

```
 looking north-north-east along the trench (not to scale)

      smoke bank (bright)            W1  W2 ->  walkers on the berm, 3/4 back, going away and right
   ~~~~~~~~~~~~~~~~~~~~~~~~~      o   o             (crest hides their boots)
   ____outer berm crest_________/‾‾‾‾‾‾‾‾‾\____          bamboo, roots
  |  wattle   |   earth    hat5     \  trench bends right  /
  |  firing step ===[HAT 1]====       \  hat3   tube     /   inner wall
  |                                    \   hat2  cases  /
  |________________floor (in frame from 6.6 m)_________/
   frame-left                                     frame-right
```

- **The hats.**
  - **Hat 1 (hero):** on the firing step of the outer wall, 3.2 m from the lens, tipped against the wall crown-out, at
    frame x 0.22-0.52, y 0.62-0.92. It is the warm accent: straw tones 15 % more saturated than the others, a blue band.
  - Hat 2 on the floor at 8 m, hat 3 (salakot) on the floor at 11.5 m, hat 4 on the firing step at 14 m, hat 5 on the
    berm crest at 19 m.
  - Nothing else on the floor but the tube and the cases.
- **The walkers (c_us_vol99, two men).** See 4.5.
- **Soft foreground:** before the rack, the outer wall's wattle 1.2 m from the lens at the left edge (soft); after the
  rack, hat 1 itself goes soft and becomes the foreground.
- **Light in this shot:** the smoke bank behind the walkers is the brightest thing in frame; the trench interior is 1.5
  stops darker; the bank thins slowly (alpha -20 % over the shot) so the grey brightens.

### 4.5 Staging the walkers (A2)

What the set can do: `c_us_vol99` has walk kits at 0 / 45 / 90 / 135 / 180, six cells each, legs alternating, rifle slung.
The hook shows one cell for 5 frames (`HOLD = 5`), so a six-cell cycle is 30 frames = two steps in 1.25 s. **The speed that
does not slide is therefore fixed: 2 x 0.62 m / 1.25 s = 1.0 m/s.**

- **Path.** Along the outer berm, radius 28.4 m from (26, 0), from theta 35 deg (2.74, 16.3) to theta 66 deg
  (14.45, 25.9): 15.4 m. Key the root along the arc (three or more straight pieces is fine) with the facing following the
  tangent. Walker 1 starts at theta 35 at local frame 0. Walker 2 follows 2.2 m behind and 0.3 m further from the trench.
- **Speed:** walker 1 at 1.00 m/s, walker 2 at 0.96 m/s (the gap opens a little). `walk_phase` 0 and 3 (out of step).
- **What the lens sees.** Seen bearing 141-150 deg the whole way: the **H kit (ha1-ha6) only**. If the hook picks the F kit
  at any frame, shorten the path's far end until it doesn't. Frame x from about 0.18 to 0.75 inside the body; they never
  leave frame. Height about 24-27 % of the frame at the start, shrinking.
- **Feet.** Put their ground line 0.5 m behind the crest and 0.3 m below it (the berm's back slope), so **the crest cuts
  them at mid-shin**. No foot is visible, so no slide can be seen; the step bob still must match (check 5 frames per cell).
- **Look.** Cards tinted toward a slate silhouette: multiply 0.45, plus 10 % of the smoke colour. Rifles slung; no pose
  change; **they do not look down, stop or turn.** On twos (12 fps) like all people.
- **H1 was drawn about 6 % small with thin outlines** (`ch8_LOG.md`): confirm the cutter normalised it (the hat top of
  ha1 level with s135's). At this size and tint the outlines won't read.
- No new sprite is needed for A2.

---

## 5. Set B: the village, before and after (`ep3/blender/ph_town3.py`, an ep3 copy of `ep2/blender/ph_town.py`)

Copy the Ep 2 file; do not edit it. Run with `WAR=0`. New switches in the copy:

| Switch | Does |
|---|---|
| `CH8V=1` | the hero cluster, the lane, the fence, the foreground bananas, the pot and mortar; removes kit hut 0 at (-16.5, 8.5), the plaza market people, the well sweep and the boys |
| `BURNED=1` | the burned treatment (5.3), for every hut in the scene |
| `FLEE=1` | the family on the lane (5.5) |
| `VOLCANO=0` | hides the volcano mesh (keep the low ranges). **Off for ch 8 and for ch 12** (Hughes's district and Samar have no such cone) |
| `LOOK=ash` | the flat burned light (5.3) |
| `VEIL=1`, `EMBER=1` | for ch 12 only (5.6) |
| `CAM=ch8v`, `ch8step`, `samar` | the locked view, the B3 insert, ch 12's ground-level push |

**The match rule.** B1 and B2 are two runs of the same file. Everything that survives (ground, church, palm trunks, fence
post positions, the camera) must be **pixel-identical in position** between them. So: every `BURNED` and `CH8V` addition
draws from its **own** `random.Random(seed)`; nothing may consume the shared `rr` / `rl` streams differently in the two
runs. Test: difference a B1 and a B2 still; the church walls and the horizon must not move.

### 5.1 Layout of the locked view (kit coordinates)

```
                         N ^
     church (facade y 40, x 5-19)   [tower 19-24.5]
                 ________
                |  nave  |[T]                      . lane on to L4 (44,54), trees
                |________|                      .
        far kit hut (-5,54)                  L3 (28,36)
                                           .
     HD (-13.8, 23.7)      HC (-8.0, 17.1)
                                        L2 (8,16)      plaza (emptied)
          HB (-17.6, 10.0)          F .   <- the family starts at (0, 8)
                                   L1 (-6, 2)
     HA (-24.9, 3.4)   fence ====+
     ===========================+  (fence along y -3, then up the lane's left side)
   ---------------- platform edge y -6 ----------------   L0 (-16,-10)
      paddy water, rice shoots, a dike
   [bananas]
        o  K = (-34, -22, 1.6)   look bearing 33
```

- **Camera K (locked):** (-34, -22, 1.6), 50 mm, f/5.6, look bearing 33, pitch +3 deg. The only move is a dolly along the
  look bearing: 0.03 m/s from BV frame 0, easing up to 0.05 m/s over BV 264-336, back to 0.03 m/s, never stopping (about
  0.75 m by BV 540). Focus 36 m.
- **Framing targets (BV frame 192):**
  - HA at frame x 0.17 (27 m; about 45 % of the frame height), HB at x 0.35 (36 m), HD at x 0.27 behind them (50 m), HC
    at x 0.50 (47 m).
  - The church facade at x 0.50-0.66, the tower at x 0.70, **clear of any hut above 7 m**; the tower top at y 0.12 or lower.
  - The lane from the bottom-right corner to a vanishing strip at x 0.85-0.90.
  - The family at x 0.88, about 9 % of the frame height.
  - Sky above the lane clear.
- **Hero houses** (the kit's `hut_mesh`, variants t0, t2, t3, t1; fronts toward the lane, bearings 110, 120, 150, 130).
  Give each a **stone step block** (two steps, 1.2 m wide, coral stone) under its ladder: these survive the fire.
- **Lane** (3 m wide, packed dust, two ruts, a grass shoulder): L0 (-16, -10) to L1 (-6, 2) to L2 (8, 16) to L3 (28, 36) to
  L4 (44, 54) to (70, 90). Add it to `road_d` so the ground rises under it south of the platform.
- **Fence:** split bamboo, 1.3 m, posts every 2 m, from (-30, -3) east to (-10, -3), then along the lane's left edge to
  (2, 14). A gate gap at (-14, -3).
- **Foreground (soft):** a banana clump 2.2 m in front of the lens at the left (three blades crossing frame x 0-0.22, y
  0-0.75) and one blade tip low at the right edge; the paddy with rice shoots and a dike across the bottom 15 %. The
  blades stir (the kit's `_ban_w` wind).
- **The pot and the mortar** (by HA's stone step, at about (-23.2, 1.2)):
  - A hardwood rice mortar (lusong), 0.5 m high and 0.45 m across, with its pestle leaning in it.
  - A round clay cooking pot (0.3 m) on a three-stone hearth 1 m away.
  - They are in **B1 and B2 at the same spot** (B2: the mortar tipped on its side, the pestle gone, the pot blackened and
    off its stones).

### 5.2 Shot B1: the village, morning (`LOOK=morning`, `BURNED=0`, `FLEE=1`)

- **Light.** The kit's morning look, with the sun moved to bearing 100, elevation 14 deg (front-right of this camera):
  the thatch rim-lit gold, long shadows falling toward the lower left, warm dust in the lane. This is the last warm frame
  of the chapter: push the thatch warmth (`#e0b85a` lit side).
- **Life** (all small, none in sync):
  - two cooking-smoke threads (behind HB and HD), rising nearly straight;
  - three hens by HA's step (the kit's), pecking;
  - the kit carabao in the paddy at frame x 0.6, lower third, ear and tail only;
  - the banana blades and palm fronds on the wind;
  - laundry on a line between HB and a post (two cloths, swaying): this is the home detail that is gone after the cut;
  - the family (5.5).
- **No other people.** Remove every kit villager for this view.

### 5.3 Shot B2 and the `BURNED` treatment (`LOOK=ash`, `BURNED=1`, `FLEE=0`)

Applied to every hut in the scene (hero and kit), from each hut's own position, size and post grid:

- **Ash bed.** A rectangle the hut's footprint plus 0.3 m all round, a lumpy mound 0.12-0.35 m high. Faceted in pale ash
  `#b9b6ae`, white ash `#d8d6cf` (10 %) and charcoal flecks `#3a3633` (15 %). A scorched-earth ring 2 m beyond it
  (`#5a5148`, blended out by vertex colour, no hard edge).
- **Posts.** The hut's own posts (4-9), charred `#1e1b1a` with a few `#3a2c22` facets and a cracked "alligator" face on
  the two nearest huts. Heights 0.5-2.6 m; 30 % snapped below 0.8 m; 25 % leaning 5-14 deg; every top a jagged two- or
  three-facet break.
- **Fallen timber.** One or two charred beams per site: square section 0.12 m, 2-3 m long, lying **across** the ash at
  odd angles, one end propped on a post stub. Never two side by side, never rounded.
- **Stone steps** stay, soot-stained on the house side.
- **Fence:** a charred stub (0.15-0.6 m) at every post; one panel in five still half up, black and leaning.
- **Bananas:** every plant within 15 m of a hut browned (`#6b5a45`, `#4f4338`), blades drooped 40-70 deg and tattered.
  The foreground clump: same stems, blades drooped 25 deg, browned, one blade in three missing.
- **Palms:** trunks unchanged in position, the lower 3 m darkened; within 20 m of a hut the crown is cut to 5-7 brown
  drooping fronds (`#7a5f3e`). Beyond 60 m palms keep their fronds (greyed by the haze).
- **Church:**
  - Walls whole. A soot tongue above **every** opening (door, windows, belfry): a tapering dark patch 1.5-3 times the
    opening's height in three tones (`#2b2826` at the lintel out to the wall colour), and a soot band under the eaves.
  - The nave roof: the southern two-fifths still tiled but blackened; the rest open, with 7 charred rafter pairs, 3 of
    them broken and hanging, the ridge beam snapped.
  - The door: an empty dark opening.
  - **The tower whole,** cap and bells in place. The convento roof down to its rafters.
- **Ground:** the lane and yards greyed 40 %; ash drifts against the fence stubs and the steps.
- **Smoke:** four thin threads from the ash beds of HA, HB, HC and one far kit hut. `Plume` with n=10, r0 0.08, r1 0.9,
  rise 11 m, drift (2.5, 0.6, 0): nearly straight up, alpha 0.35, each with its own seed and period.
- **Gone:** laundry, hens, carabao, cooking fires, every person. One far bird glides straight across the sky once, from
  BV frame 360.
- **`LOOK=ash`:** sun strength 30 % of the day look, colour `#efe9dc`; sky `#cfcac2` to `#e2ddd3`; haze from 25 m, heavy
  by 150 m (colour `#d6d1c6`); shadows nearly absent, shadow colour `#6f6a68`. No warm accent anywhere in this shot: no
  ember glow.
- **The cut.** Hard cut at BV 192 on "burn" (44.94), with a 4-frame flash-dissolve made in the edit (so render B1 to BV
  216 and B2 from BV 180). The dolly runs through the cut at the same speed: the church must sit at the same pixels on
  both sides. After the cut the huts that hid the church's lower left are gone and the church stands down to its steps.

### 5.4 Shot B3: the step and the pot (`CAM=ch8step`, `BURNED=1`, `LOOK=ash`)

- 85 mm, f/2.8, 0.4 m high, 3.2 m from HA's stone step, looking bearing about 20 (so the church is **not** behind: only
  ash, two posts soft, and haze). Locked, with a 1 % push over 144 frames. Focus on the pot.
- **Frame:** the stone step at the left third (two courses, soot on the upper one); the blackened clay pot upright on the
  ground at the centre, 30 % of the frame height; the mortar on its side at the right third, its hollow toward the lens;
  ash everywhere; a soft charred post base crossing the left edge as foreground.
- **Life:** one thread of smoke rising behind the step; ash flecks (6-8 pale specks) drifting through the frame.
- **Rule:** nothing else in frame. No toy, no cloth, no sandal, no bowl of food. The pot and the mortar are enough.

### 5.5 Staging the family (B1)

What exists: `c_ph_flee_man` has **only a walk-away kit** (fa1-fa6, pole with two bundles); no stands, no other bearing.
`ph_flee_woman` is not drawn. `c_ph_woman` (Ep 2) walks away in fa1-fa5 carrying a flat winnowing basket at her side;
`c_ph_child` walks away in fa1-fa5 (a hat on the back).

- **Path:** all three walk the lane from about (0, 8) toward L2 and on, heading bearing 45. From K they are seen at bearing
  176-180: the back-view kit, dead on. They start **already walking** at BV frame 0 and are still walking at BV 216: no
  start, no stop, no turn (the set has no stand cell, so they can never be shown standing).
- **Positions across the lane:** the man in front on the left rut; the woman 1.6 m behind him and 0.9 m to his right; the
  child 0.45 m to her left and 0.3 m behind her (close enough that their arms overlap at this size; **do not claim a
  hand-hold**, see the request below).
- **Speed 0.88 m/s for all three.** Man: 6 cells x 5 frames = 1.25 s per two steps of 0.55 m. Woman and child: 5 cells = 25
  frames. `walk_phase` 0, 2, 4. Heights 1.70 / 1.60 / 1.15 m.
- **Size:** about 100 px tall at 1080. The man's pole and bundles are what says "leaving with what they can carry".
- **Why it reads as leaving:** the houses are to their left and behind them, the lane ahead of them runs past the church
  to open trees, and they are the only people in a village with fires still lit.
- **(b) The Flow sheet to request** (see section 8): `ph_flee_pair`, the woman with a cloth bundle on her head leading the
  child by the hand, drawn as **one figure group**, walking away. Swap it in for the two Ep 2 cards when it is cut.

### 5.6 What ch 12 gets from this file (its S1, "Samar burned town")

Per `ch12_LOG.md`: `WAR=0 BURNED=1 VOLCANO=0 LOOK=ash EMBER=1 VEIL=1 FLEE=0 CAM=samar`, no figures.
- `CAM=samar`: ground level, 35 mm, 1.5 m high, a 2 m push over 6 s. The ch 12 planner sets the position; the hero cluster
  (`CH8V=1`) gives it close ash beds and posts.
- `VEIL=1`: one soft smoke sheet 6 x 4 m, 1.5 m in front of the start position, alpha 0.9, that the push passes through
  (alpha to 0 over the first 2 s), so the parchment dissolve lands in smoke.
- `EMBER=1`: one ember glow in the nearest ash bed (emission `#ff7a2a`, a slow 20 % flicker). Off in ch 8.
- The roofless church shell and the frondless palms are the same treatment.

---

## 6. Set C: the convent at Igbaras (`ep3/blender/ch8_igbaras.py`, new)

Panay, Nov 27, 1900, the blue hour before dawn. **The convent (convento), not a town hall.**

### 6.1 Layout (metres; x east along the road, y north away from the camera; arcade front plane at y 0)

```
   y
   ^      CONVENTO  x -25.2 ... +4.0 (7 bays, pitch 4.0)                 CHURCH FRONT
   |   [0][1][2][3][4][5][6]|                                    x 11 ........ 27, facade at y -3
   0   ------------------------  arcade front         (T)          |==========|   [tower 27-33]
          lit window over bay 3        L1 in bay 5   tank (6.6,-1.2)    
          bench+seated (-8.6,-0.8)   standing (-4.6,-0.9)   L2 on the end pier (4.0,-0.3)
  -3   - - - step / forecourt - - - - - - - - - - - - - - -   rail + 2 horses (11.5..14, -6)
  -9   ================== road, 7 m, mist ===========================
  -16  ==================
  -44  ####### low stone wall #######   (cart wheel at x -6..-4.5)
  -47        o C1 cam (-1, -47.2 -> -46.0)        o C2 cam (0, -28)  [on the road side: see 6.4]
```

Bay i (0-6): pier from x = -25.2 + 4i to -24.0 + 4i; opening from -24.0 + 4i to -21.2 + 4i; a last pier at 2.8 to 4.0.

### 6.2 Pieces

- **Ground floor.** Limestone, 4.2 m high, 0.9 m thick, whitewashed.
  - Surface: coursed blocks showing through where the lime wash has fallen off (patches of bare stone `#a39a88` on
    `#d9d6cc`), a grey damp band 0.6 m high along the base, rain streaks under the sill line, green-grey algae at two
    downpipe lines.
  - Arcade: round arches springing at 2.6 m, crown at 3.9 m; a moulded impost block on each pier; the pier bases chipped.
  - Corridor behind: 2.6 m deep, a stone-flag floor, the inner wall with two plank doors (bays 2 and 5) and one barred
    window. The corridor is dark except where a lantern lights it.
  - One stone step (0.18 m) along the whole front.
- **Upper storey.** Timber, 3.4 m, overhanging 0.5 m. Dark hardwood posts on the bay lines; a pair of sliding **capiz
  windows** per bay (each 1.6 x 1.5 m, a lattice of 8 x 10 small panes, shell-white `#d8d2c0`); turned-baluster
  ventanillas below the sills; plank walls with visible boards.
- **Roof.** Hipped, clay tile (`#8a4a3a`, two darker tones mixed, a few slipped tiles), pitch 30 deg, eaves 0.9 m, a
  wooden gutter along the front eave. A split-bamboo spout from the gutter's east end down into the tank.
- **The tank.**
  - A cask of 14 flat staves in two wood tones, 0.8 m across and 0.9 m high (about 100 gallons), three iron hoops, a
    plank lid.
  - Stand: four 0.12 m posts, 2.0 m high, splayed from 1.1 m at the top to 1.5 m at the ground, an X-brace on each side,
    a plank platform.
  - A short iron pipe and a brass tap at 2.0 m on the south-east side.
  - Under the tap: a dark wet stain on the packed earth, **roughly round, 1.4 x 0.9 m**, with a 0.35 m puddle that takes
    a highlight from L2. (Ignore the plate's long 3 m stain.)
  - Nothing else at the tank: no bucket, rope, cloth, bench or boot print trail.
- **Church front** (right edge of C1 only): coral stone, pink-grey with lime patches, pilasters and a string course, an
  arched door; facade 16 m wide, plane at y -3. Its top is out of frame in C1; the tower exists as a simple mass for
  shadow and for C3's sky line only.
- **Forecourt and road.** Packed earth with wheel ruts and hoof prints, grass at the wall foot, a road of two ruts 7 m
  wide. Along the near roadside (y -44) a coral-block wall 0.7 m high with a missing block, and a two-wheeled cart parked
  against it: one spoked wheel (1.3 m) and a shaft.
- **Horses.** Two, saddled, at a 3 m hitching rail in front of the church corner. Copy `horse()` from
  `ep2/blender/parkrow.py` (line 1461) into the ep3 file; strip the carriage harness; add a tan McClellan saddle, a dark
  blanket, a bridle, reins looped on the rail. One bay, one dark brown. Split the tail and the head as child objects.
- **Behind:** banana and palm masses dark against the sky, low ranges. **No mountains like the plate's peaks.**
- **Light, `LOOK=dawn`.**
  - Sky: deep blue `#1f2f4a` overhead to grey `#8f9aa3` at the horizon, a faint warm grey `#b9a89a` low in the east (frame
    right). No sun, no moon, 12 faint stars in the top fifth only.
  - Ambient cool `#5d7391`; shadows `#1b2536`.
  - **L1:** an oil lantern hung at 2.5 m in bay 5 (x -2.6). Point light `#ffb060`, lighting the arch soffit, the two pier
    faces, a 4 m pool on the forecourt and both sentries.
  - **L2:** a smaller lantern on a hook on the east end pier (4.0, -0.3), 2.4 m up, 60 % of L1: a warm rim on the tank's
    west side and stand, and the puddle's highlight.
  - **The window over bay 3:** lit from inside (`#f3c98a` through the capiz lattice), a soft spill on its sill.
  - The lanterns and the window are the set's only warm colour.
- **Atmosphere and life.**
  - Ground mist on the road and forecourt: 5 soft sheets 0.3-0.8 m high, drifting west to east at 0.15 m/s.
  - Both lantern flames flicker (plus or minus 8 % strength, irregular, 6-10 Hz stepped on twos).
  - Horses: a tail swish every 3-5 s (not together), one ear flick each, the bay shifts a hind hoof once at about 6 s.
  - The lit window: nothing moves in it. (No shadow play: we are kept outside.)
  - Three palm fronds stir.

### 6.3 Shot C1: the convent across the road

- **Camera.** 50 mm, f/2.8, 1.5 m high. (-1, -47.2) to (-1, -46.0): a **1.2 m push** over all 403 frames, eased, never
  stopping. Aim (-1, 0, 5.2). Focus 46 m (the arcade), no pull.
- **Framing targets (cut-in frame):**
  - Five full bays (2-6) and the convento's east end, the roof ridge at frame y 0.20.
  - The lit window at frame x 0.21 (upper storey); the seated sentry at x 0.27; the standing sentry at x 0.39; L1 at
    x 0.45; L2 at x 0.65; **the tank at x 0.70**, its top against the pale horizon gap between convento and church.
  - The church front from x 0.86 to the right edge; the horses at x 0.87-0.94, in front of it.
  - Deep blue sky across the top 20 %.
- **Soft foreground.** The roadside wall across the bottom-left (to frame x 0.45, no higher than y 0.86) and the cart
  wheel at the left (x 0.02-0.16, y 0.62-1.0), 2.5 m from the lens, out of focus. Together under 18 % of the frame. Mist
  crosses the road behind them.
- **Beats:** nothing happens. The push, the flicker, the horses, the mist. The sentries only breathe (6.5).

### 6.4 Shot C2: the tank

- **Camera.** 85 mm, f/2.0, 1.5 m high, at (0, -28), locked with a 1 % push (0.25 m over 312 frames). Aim at the tank
  (6.6, -1.2, 2.3); focus on the tap.
- **Framing targets:**
  - The tank and stand at frame x 0.60, 43 % of the frame height.
  - The cask's top half against the grey horizon gap; the stand against the dark trees and the convento's end wall.
  - L2 at x 0.37, in focus enough to read as a lantern; bay 6's arch soft at x 0.12-0.30.
  - The wet stain and puddle under the tap, in the lower third.
  - **No figure and no horse in frame** (the standing sentry is 23 deg left of the tank from here: check he is out).
- **Soft foreground:** the cart shaft, moved for this camera only to cross the bottom-left corner 2 m from the lens, and
  mist at the ground.
- **The drip.** One drop from the tap every 2.0 s (first at local frame 30): a 2 cm drop falling 2.0 m in 15 frames, then
  a ring on the puddle growing to 0.3 m and fading over 12 frames. Nothing else moves but L2's flicker and the mist.
- **Rule:** the tank is an object in a yard. Don't light it like a stage, don't push in on the tap, don't add a second
  drip or a stream.

### 6.5 Staging the sentries (C1 only; `c_us_c9`, a facing v2 set)

Checked on the coverage sheet: stands at 5 bearings; **pe1-pe6 standing with the rifle butt grounded** (0, 15, 45, 90, 140,
180); **pa1-pa3 seated** (pa1 eating from a plate, pa2 drinking from a cup, pa3 from behind reading), all drawn in right
profile **with no seat drawn**; pb1-pb3 seated lower, looking up (not used).

- **Standing sentry** at (-4.6, -0.9), in front of the pier between bays 4 and 5, facing the road (bearing 180: toward the
  camera). Cell **pe1** for the whole shot. Life: the breath only (the kit's `life(breath=...)`). No cell change: pe2 is a
  different drawing 15 deg round and the rifle butt would jump.
- **Seated sentry** at (-8.6, -0.8) on a **modelled plank bench** (1.4 x 0.35 m, seat at 0.45 m, two trestle legs) against
  the pier between bays 3 and 4. He faces **west (image-left)**, away from the tank: cell **pa2** mirrored.
  - **No pose change today.** Lowering the cup would need a matching drawing, and there is none: pa1 is a different
    action (a plate) and pb1-pb3 sit at a different height, so either swap would jump. **Staging that works today:** hold
    pa2 for the whole shot with the breath only; the horses carry the shot's small movements. The cup-lowering is a
    requested pose sheet (section 8).
  - **Scale check (a known risk):** pa1/pa2 are 653-660 px tall against a 674 px standing figure, so through the hook the
    seated man would be about 1.65 m tall sitting. **Scale the seated card so his hat brim is the same width as the
    standing sentry's and the top of his hat is 1.28-1.32 m above the ground**; his seat must rest on the bench top and
    both boots on the ground.
- Both are about 9 % of the frame height (100 px at 1080), lit warm from L1 against the pale piers.
- **C3:** neither is there. The bench stays.

### 6.6 Shot C3: later (`LOOK=grey`)

- C1's end position (-1, -46.0, 1.5), same aim, locked with a 1 % push, 144 frames.
- **Changed:** both lanterns dark (glass grey, no light); the window dark; no sentries; no horses (the rail empty, fresh
  droppings are not needed); mist thinner (2 sheets).
- **Unchanged:** the tank, the stain (20 % smaller, no highlight), the bench, the wall and wheel.
- **Light:** first grey daylight, no sun: sky `#aab2b8` flat, ambient `#9aa3a8`, soft shadowless; the whitewash reads
  white for the first time.
- **Life:** two hens (the ph_town kit's) pecking on the forecourt near the step; the fronds. That is all: the place
  looks ordinary.

---

## 7. Crowds

There are none, by design. Figures in the whole chapter: two walkers (A2), a family of three (B1), two sentries (C1).
None is closer than 24 m. No extra soldiers, villagers or animals may be added to "fill" a frame: fill it with surface,
smoke and light instead.

## 8. Sprite poses to request from Flow (none blocks the first build)

| # | Sheet | Figures and bearings | Hands and notes |
|---|---|---|---|
| 1 | `sprite_ph_flee_pair_F1` | The woman (baro, plaid saya, a cloth bundle on her head) **leading the child by the hand, drawn as one group**, walking straight away (180), 3 frames: contact, down, passing | Her right hand steadies the bundle; her left holds the child's right hand. Reference: `ch8_concept_ph_flee_woman.jpg` (upload it) + PG_back_a. Far leg and far arm darker. Replaces the two Ep 2 cards in B1 |
| 2 | `sprite_us_c9_P_sit_cup` | The seated soldier in **left profile and at 3/4 front**, in three states each: cup at the mouth, cup halfway, cup resting on the knee. Same sitting height in all six | Right hand holds the tin cup throughout; left hand on the thigh. Reference: a crop of `c_us_c9/pa2.png`. Gives C1 its one human movement (a 3-cell change with crossfades) |
| 3 | (already listed in `ch8_LOG.md`, low priority) | us_c9 v3 T1-T3 | Only if a later shot turns him. Not needed here |

No new us_vol99 sheet is needed.

## 9. Accuracy rules the builder must not break

1. **No bodies, no blood, no weapons on the ground, no cloth bundles, no figure lying or kneeling, no grave.** The
   content note before the chapter covers words, not pictures.
2. The trench line is **generic**: no "Santa Ana", "Caloocan" or blockhouse number on screen. The trench **curves** (the
   Signal Corps caption: "the trench was circular").
3. February is the dry season: paddies at the trench are **dry and cracked**, not flooded.
4. Left-behind things are straw hats (some with a blue rayadillo band), a bamboo water tube, cartridge cases, a ladder.
5. 1899 volunteers: blue flannel shirt, campaign hat, leggings, blanket roll, the long trapdoor Springfield **slung**.
   Use `c_us_vol99`, not `c_us_c9`, at the trench.
6. Igbaras is **the convent**, a long two-storey convento beside the church: stone arcade below, timber and capiz above.
   The tank is about 100 gallons on a timber stand **outside, at the arcade's end**.
7. Igbaras guards are `c_us_c9` (blue shirt, khaki trousers, 1900). Saddled horses (the 18th Infantry detachment rode).
8. Igbaras is the **blue hour before dawn**, not night: the sky must be visibly lightening at the horizon.
9. Nobody stands at the tank. Nobody is led anywhere. Nothing is shown through the lit window.
10. What burns: nipa, bamboo, thatch, fences. What stands: hardwood posts (charred), stone steps, the stone church walls
    and tower. The church roof may fall; its walls may not.
11. **Ignore in the plates:** the volcano and the sharp peaks (all four village and convent plates); the plate's
    house-like blockhouse; the conical hats lined up evenly on the berm (scatter them); the long wet stain; the sun disc
    over the burned church; the near sentry's legs in the tank plate; the tower in the C1 plate (out of frame here).

## 10. Acceptance checklist (the reviewer ticks these on stills and frames)

**Every shot**
1. A soft out-of-focus foreground layer is present and covers less than 20 % of the frame; nothing clips the lens.
2. No flat grey block fills more than a quarter of the frame without surface detail (courses, clods, planks, cracks).
3. Three depth layers read: foreground, subject, background in haze. No thin band of buildings on the horizon.
4. Something moves in every shot (smoke, mist, flame, leaves, a drip), and no two moving things are in sync.
5. The camera never stops dead inside the body; first and last body frames are still moving; no jerk at a cut.
6. No body, blood, weapon on the ground, cloth bundle, lying figure, crow or vulture anywhere. No ground shape 1.2-2.2 m
   long that could be read as a person.
7. People are stepped on twos; no card is edge-on; no visible flip; a figure's size is the same in all its cells.

**A1**
8. The parapet enters at the bottom right at 15 % or more of the frame height with two readable hats, and curves away.
9. The blockhouse has an overhanging upper storey and loophole slits and does not read as a house.
10. The paddy is dry and cracked. No people. Smoke drifts left to right while the camera tracks right.
11. The track is 2.4 m over the whole shot and lands inside 12.95-21.86.

**A2**
12. At the cut-in, hat 1 is sharp on the firing step at frame x 0.22-0.52 and the walkers are soft.
13. The rack runs local frames 94-118 and is finished by the end of "trenches" (28.56).
14. Both walkers use only ha1-ha6 for the whole shot; no kit change, no fade to a stand cell.
15. Their legs alternate; cells change every 5 frames; they cover 1.0 m (walker 2: 0.96 m) per second; they are out of step.
16. The crest hides their boots in every frame; no foot is seen sliding.
17. They never look down, stop or turn; rifles stay slung; they stay inside the frame.
18. Only hats, the tube, the ladder and cartridge cases are in the trench.

**B1 / B2**
19. Differencing BV 192 of B1 and of B2: the church walls, the tower, the horizon and the palm trunks do not move.
20. B1: four hero houses at the target positions, HA about 45 % of the frame height; warm rim light; laundry, hens, two
    cooking smokes.
21. B1: the family walks straight away along the lane in back view for the whole shot, never standing, feet not sliding
    (5-frame cells at 0.88 m/s), out of step, heights 1.70 / 1.60 / 1.15 m. No other person in frame.
22. B1 has at least 4.0 s on screen in the animatic (the 2.5 s breath) before the cut.
23. The cut is on "burn" (44.94) with a 4-frame flash-dissolve; the dolly speed is the same on both sides.
24. B2: every house is an ash bed with 4-9 charred posts of different heights, some leaning; stone steps remain.
25. B2: fence stubs; brown drooped bananas (foreground too); singed palms near the houses.
26. B2: soot above every church opening; the nave roof half open with rafters; the tower and all walls whole.
27. B2: four smoke threads, not in sync. No people, no animals, no laundry, no warm colour. No volcano in either shot.
28. The pot and the mortar are at the same spot in B1 and B2.

**B3**
29. Only the step, the pot, the mortar, ash, a post and smoke are in frame. The church is not behind them.

**C1 / C2 / C3**
30. C1: the convento reads as stone arcade below and timber with capiz windows above; whitewash patched with bare
    stone; tile roof. It is not a town hall and has no flag or sign.
31. C1: the tank is at frame x about 0.70 with its top against the pale horizon; one window lit; two lanterns lit.
32. C1: the sky is deep blue overhead and visibly paler at the horizon. It is not night.
33. C1: the standing sentry (pe1) and the seated sentry (pa2, mirrored, on a modelled bench) are the same scale (equal
    hat-brim width); the seated man's hat top is 1.28-1.32 m up; he sits on the bench, not in the air.
34. C1: horses' tails and ears move, not together. Lantern flames flicker. Mist drifts.
35. C1: the push is 1.2 m over the whole shot; the body covers 57.80-70.78.
36. C2: the tank is 40-45 % of the frame height; one drip every 2.0 s with a ring on the puddle; no figure, no horse,
    no bucket, rope or cloth; the stain is roughly round and under 1.5 m.
37. C3: same framing as C1's end; lanterns and window dark; no sentries, no horses; grey daylight; two hens.
38. Nobody is at or near the tank in any shot.

**Edit**
39. `ch8_edit.py` holds the times in section 3; the animatic lays the shots against the chapter WAV with slugs for the
    DESK pages and gaps for the voices, and no set picture sits under a voiced line except as in section 2.

## 11. Known risks, and the order to build in

**Risks**
- **The match cut.** Any shared random stream consumed differently by `BURNED` shifts palms and ground between B1 and
  B2. Prove it first with the difference still.
- **The hero cluster hiding the church.** At 1.6 m, anything nearer than 45 m in front of the church hides its base. Keep
  HC and HD where given; if the tower is covered above 7 m, move the house, not the camera.
- **The seated sentry's scale** (pa cells are drawn large). If he cannot be made to match, replace him with a second
  standing sentry (pe3, at the next pier, facing east-south-east) and log it.
- **A2 kit choice.** The walkers sit 7-16 deg from the H/F boundary; print the kit the hook picks per frame.
- **The walkers' size.** At 24-27 % of the frame they are larger than "far off" suggests; that is intended (a readable
  subject in silhouette). If they pull the eye off the hats before the rack, darken them, don't shrink them.
- **`c_ph_woman` and `c_ph_child` are v2 sets** with 5-cell walks: at 100 px in back view this is fine; don't bring them
  closer.
- **The horse** from `parkrow.py` is a carriage horse and may be one mesh: budget time to split the tail and head.
- **Dawn exposure.** EEVEE blue-hour scenes go muddy: keep the whitewash at mid-grey-blue, not black, and let the
  lantern pools clip slightly warm. Check a 50 % still on a phone-bright screen.
- **Voice lengths are unknown.** All gap-side shots are rendered long; don't trim the renders to the estimates.

**Order** (one Blender at a time; stills at 50 % before any motion)
1. `ph_town3.py`: copy, `CH8V`, `CAM=ch8v`, `VOLCANO=0`. Still of B1 at BV 192. Fix the framing targets.
2. `BURNED=1`, `LOOK=ash`. Still of B2 at BV 192, and **the difference still** (checklist 19). Then the B3 still.
3. `ch8_trench.py`: A2 stills at local frames 24 and 118 (hat sharp; walkers sharp), with the walkers in and the hook's
   kit printed. Then the A1 first and last frames.
4. `ch8_igbaras.py`: C1 first and last frames, the C2 still, the C3 still. Check the two sentries' scale at 200 % zoom.
5. One contact sheet of all the stills against the plates and this checklist. One fix round.
6. Motion previews at 50 %: A2 (walk and rack), BV (the cut), C1, then the rest. Watch each frame by frame.
7. `ch8_edit.py`, `animatic_ch8.py`: the animatic against the chapter WAV, with the breath before B1 and marked gaps for
   the seven voice lines. mp4s to `C:\15minhistory_renders\ep3\previews\ch8\`. Log in `ep3/blender/NOTES_ch8.md`.
8. Tell the ch 12 planner the `ph_town3.py` switches are ready (section 5.6).
