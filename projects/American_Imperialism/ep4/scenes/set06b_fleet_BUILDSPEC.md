# Ep 4 SET 6b "The Great White Fleet, Hampton Roads, Dec 16, 1907": build spec (scene code `set06b`)

Dec 4, 2026, planner (writing only: no Blender, no Flow, no git). Tier A hero. PLAN row 6b (30 s, 4 shots), script ch 6
"The Police" (end). Format: `set11_haiti_BUILDSPEC.md`. Build log to write: repo `ep4/blender/NOTES_set06b.md`.

**Inputs read:** `../PLAN_EP4.md`, `BUILD_PLAN_EP4.md` (every technique applies; not repeated here), `../script/SCRIPT.md`
ch 6, `../FACTS.md`, plates `flow/in/s_hampton_roads_1907.jpg`, `sv_connecticut_1907.jpg`, `s_oregon_storm_1898.jpg` (the
Magellan cliffs), sprite sheets `flow/in/sprites/ep4_sailor1907/`, `flow/FLOW_LOG.md`, `NOTES_set11.md`, `NOTES_set04.md`.

**Conventions:** as SET 11. 24 fps; 36 mm sensor; metres, +x east, +y north, z up, sea level z 0; 24-frame head and tail
handles; cards on twos, **walkers and anything riding a moving camera on ones**; alpha CLIP; cards anchored on the
head-and-torso centroid (`set11_anchors.py`); where coordinates and a framing target disagree, the framing target wins
(log the final numbers).

## 0. Facts that bind the picture (verified Dec 4; sources in section 13)

- **Dec 16, 1907**, Hampton Roads, Virginia. Sixteen battleships lay at anchor off Old Point Comfort. The presidential
  yacht ***Mayflower*** arrived from Washington at about 8:14 a.m. (each ship fired 21 guns), anchored among the fleet, and
  the admirals and captains went aboard. The fleet got under way at 10:00 a.m. "in exact column", the *Mayflower* leading.
  At about 11:50 a.m. the *Mayflower* **turned out to port and stopped, and the fleet passed in review, each ship firing a
  21-gun salute as it passed her. "The rail was manned."** (Midshipman Bemis's diary, quoted on the NHHC / ibiblio page.)
- **Weather: "bright and sunny", "a beautiful day, fairly warm".** **No snow.** The plate's snowy shore is wrong: bare
  winter trees and tan marsh grass instead.
- **The ships** (first leg; NHHC / Wikipedia), in division order, *Connecticut* leading:
  1st Division *Connecticut* (flag, Rear Adm. Robley D. Evans), *Kansas*, *Vermont*, *Louisiana*; 2nd *Georgia*, *New
  Jersey*, *Rhode Island*, *Virginia*; 3rd *Minnesota*, *Maine*, *Missouri*, *Ohio*; 4th *Alabama*, *Illinois*,
  *Kearsarge*, *Kentucky*. (One NHHC photo caption puts *Maine* next astern of *Connecticut* at some moment of the
  sortie; the picture doesn't depend on it. No ship names are lettered.)
- About 14,000 officers and men. **White hulls, buff (spar-colour) upperworks, funnels and masts, gilded scrollwork on the
  bows** with a red-white-blue shield banner. **Military (pole) masts with fighting tops: cage masts came after the cruise;
  none here.**
- **Strait of Magellan:** at Punta Arenas Feb 1-7, 1908; through the strait Feb 7-8 (NHHC painting title: "the morning of
  February 8, 1908"), escorted by the Chilean cruiser *Chacabuco*. Southern summer: long light, cold, snow only on the
  heights.
- Yokohama Oct 18-25, 1908. Home Feb 22, 1909 (Roosevelt reviewed it again; he left office March 4). About 43,000
  nautical miles, six continents.
- **Roosevelt is a real person: only ever from behind or in silhouette** (bearing 150-180 to the lens). No face, no
  pince-nez profile, no grin.

## 0b. What changes from the PLAN row and the script note

| PLAN / script | This spec | Why |
|---|---|---|
| "A salute fires from the presidential yacht" | **The salute comes from each battleship as it passes the *Mayflower*** (white puffs from the saluting guns on the superstructure, rippling ship by ship). Roosevelt, from behind on the yacht's deck, raises his hat to it | The diary: each ship fired 21 guns passing the yacht. It also reads better: the smoke marks the rhythm of the column |
| Snowy shore (plate) | No snow; bare trees, tan grass, Fort Monroe's low walls and the Chamberlin Hotel as far shapes | Sunny and fairly warm |
| One battleship instanced 16 times | **One hull, two silhouette variants:** three funnels in line (ships 1-12), and a two-funnel variant for the last four (*Alabama* / *Illinois* had two funnels side by side, *Kearsarge* / *Kentucky* two in line; one "two in line" variant covers them at that distance) | The last ships are the smallest on screen, so a funnel swap is cheap, and a navy-minded viewer sees the fleet wasn't sixteen clones |
| Sailors in whites (sprite set) | **Recolour to winter blues** (dark navy jumper and trousers, flat blue cap) with a tool like `worker_variants.py`: `c_ep4_sailor1907_blue` | December. Whites are for the tropics |

## 1. Intent

1. **Scale and order.** A line of white steel that doesn't end. The camera's rise is the reveal: we start below a bow and
   finish seeing the column run to the horizon.
2. **Pride, shown honestly.** It is beautiful and it is a threat; the picture shows the beauty, the narration ("big
   stick") carries the rest. Roosevelt is a small dark back and a raised hat against a wall of white ships.
3. **The echo.** The same column, tiny under the Magellan cliffs where the *Oregon* fought through in SET 1: still no
   canal.

## 2. Shots and timing

Timing rule: words / 178 x 60 / 1.10 (= words x 0.3064 s) + 0.6 s per [beat]; holds as marked.

| Line | Words | s |
|---|---|---|
| (script: "play with no narration for about 6 s") | - | 6.0 |
| L1 "Roosevelt's big stick was real, and in December of 1907 he showed it to the world." | 16 | 4.9 |
| L2 "Sixteen American battleships, painted white, left Virginia to sail around the globe, and newspapers called them the Great White Fleet." | 20 | 6.1 |
| L4 "On the way, it had to go all the way around South America, just like the *Oregon*. [beat] There was still no canal." | 22 | 7.3 |

(L3, "The fleet stopped on six continents, including Japan ...", 4.6 s, sits on the EXPL world route. The edit may put
it before or after s6b_04; see Q1.)

| Shot | Covers | Body | Frames (+48) |
|---|---|---|---|
| **s6b_01** the bow | no VO, band and guns | 6.5 s | 204 |
| **s6b_02** the yacht, the hat | L1 + 0.6 | 5.5 s | 180 |
| **s6b_03** the rise | L2 + 2.9 s of music | 9.0 s | 264 |
| **s6b_04** Magellan, 1908 | L4 + 0.7 | 8.0 s | 240 |

**Total 29.0 s body, 888 frames.** `set06b_edit.py` holds these; re-time from words.json after recording, keep the holds.

## 3. Geography

```
   north (+y)      Old Point Comfort: Fort Monroe (low stone walls, moat line), the Chamberlin Hotel (big, far), wharf crowd
                   ~ y +1900                                                       far shore haze, Cape Henry direction ->
        MAYFLOWER  (0, +330), stopped, bow east
   ---- column axis y = 0, heading EAST at 5.1 m/s (10 knots), ships every 366 m (400 yd), #1 CONNECTICUT leads ----->
        escort craft, tugs, excursion steamers, yachts with flags: y -250..-900 (south side) and astern
   south (-y)      open roadstead, Willoughby Spit as a low tan line ~ y -4500
```

- The column is 15 x 366 m = 5.5 km long. If s6b_03's frame wants it tighter, compress the interval to no less than
  300 m and log it.
- **Sun:** just past noon in mid-December at 37 N: **azimuth 185 (south), elevation 29**. From the south side the white
  hulls are fully lit; from the yacht (north side) they are edge-lit against a glitter path. Both are used.
- **Magellan (s6b_04):** a separate scene that **reuses SET 1's terrain** (`set01_magellan.py`: the hand-sculpted
  cliffs and channel). The column runs west along the channel centre. Calm water, clear cold light.

## 4. The ships (accuracy first: every one must read from silhouette alone)

Use `sv_connecticut_1907.jpg` for palette only; **geometry from the facts below** (the plate's masts are plain poles and
its wing turrets are drawn as casemates) and from NHHC photos of *Connecticut* in 1907.

### 4.1 Connecticut-class battleship (the hero model, `bb1907()`)

- 139 m long (456 ft), beam 23.4 m, freeboard forward about 6 m; ram-shaped bow with a slight forward rake below the
  water, **gilded scroll and a shield banner on the stem**; a straight sheer; a rounded stern with a stern walk
  (a small gallery).
- **Three tall thin funnels in line**, evenly spaced amidships, buff with black tops, each with 4 guy wires.
- **Two military masts**: steel poles, each with a round fighting top one third up and a searchlight platform; the
  foremast rises from the bridge structure; signal yards with halyards; a wireless gaff aft.
- **Turrets:** one twin 12-inch turret forward, one aft (white, barrels buff-grey); **four twin 8-inch turrets at the
  corners of the superstructure**, one deck higher (two per side; in profile they read as a smaller turret just inside
  each main turret); a row of 7-inch casemate guns along the hull side (gun ports with short barrels, 6 per side), and
  small 3-inch guns in ports above.
- Bridge with wings and a charthouse; boat cranes (two heavy goose-neck cranes amidships); 10 boats on skids and davits;
  ventilator cowls (buff, dark mouths) between the funnels; anchors on billboards at the bow; accommodation ladder
  triced up; awning stanchions; rail stanchions all round.
- **Flags:** the national ensign at the gaff, the union jack not flown under way; a rear admiral's two-star blue flag at
  *Connecticut*'s main only; signal hoists on 3-4 ships (plain coloured rectangles, no readable code). Flags stream **aft
  and to the north-east** (a light westerly plus 10 knots of way: "almost a following wind"). Check them against the lens
  so they aren't edge-on (the Ep 2 *Maine* lesson).
- **Texture pass** (per-object copies): plate seams and rivet rows on the hull; rust-water streaks from scuppers and
  hawse pipes (faint: the ships were freshly painted); the boot-topping (a dark red band at the waterline, visible when
  she lifts); soot on the funnel tops; canvas dodgers on the bridge; coal dust shadows at the coaling ports.
- **Variant B** (ships 13-16): the same hull scaled 0.82 (112-115 m), **two funnels**, one mast forward with a top and a
  pole aft.
- **Per-ship variation:** smoke amount and phase, wake phase, signal hoists, boat count, a few awnings, +-1.5 % length.
- **Level of detail:** ships 1-3 full detail; 4-8 without rivets and small fittings; 9-16 hull, funnels, masts, turrets,
  flags.

### 4.2 The *Mayflower* (`mayflower()`; from memory of NHHC photos, the builder checks them before modelling)

- A steel steam yacht of 1896: about 83 m long (273 ft), beam 11 m, **a clipper bow with a bowsprit and gilt trailboards**,
  a long counter stern, white hull with a gold cove line, **one tall raked buff funnel**, **two raked pole masts**, a long
  varnished-teak deckhouse with brass ports, a flying bridge, 6 boats on davits, small saluting guns forward, awning
  frames.
- The president's flag at the main (a dark blue field with a pale eagle device as a simple shape, no lettering), the
  ensign aft.
- Her deck for s6b_02: teak planking (caulk lines), a brass-railed bulwark with a varnished cap, a skylight, a deck
  chair, coiled lines, a signal locker.

### 4.3 Escort craft (life)

Two harbour tugs (tall thin stacks, black), a side-wheel excursion steamer crowded with dots of people, three steam
yachts dressed with flag lines, two oyster skipjacks under sail, a pilot schooner. All on the south side and astern, all
moving, none between the lens and the hero ship.

## 5. Water, smoke, sky (Ellis's water and smoke rules)

- **Water:** a large displaced plane (two layered moving noise scales, 0.25 m chop), grey-blue, darker toward the lens,
  **a glitter path toward the sun** (a specular band broken by the chop, on ones), a haze ramp so the horizon melts. Always
  seen at a grazing angle with air above it: **the lens is never closer than 25 m to any broken water**; no splashes, no
  sloshing foreground.
- **Wakes:** each ship draws a long V of pale lines (texture ribbons laid on the water, scrolling aft, fading over 600 m),
  a low white bow wave (a soft, thin crest: geometry no higher than 1.2 m) and a churned strip astern. The wakes of the
  column merge into one pale road down the roadstead: it is the leading line of s6b_03.
- **Funnel smoke:** soft volumetrics only. Each funnel feeds a **volume trail** (a long domain along the smoke path with
  noise-driven density, scrolling aft and thinning; brown-grey coal smoke lit warm on the sun side), the 48 trails
  joining into one haze band lying north-east of the column. **No faceted puff meshes.** `NOVOL=1` swaps in soft alpha
  cards (gaussian falloff) for tests.
- **Salute smoke:** a brilliant white burst (a small volume with a 2-frame emission flash and a point light), then a
  soft white cloud that drifts aft and thins over 4 s. One gun every 5 s per ship (the regulation interval), alternating
  sides; ships out of phase with each other.
- **Sky (designed):** a clear winter sky, pale cobalt at the top banding down to cream at the horizon, with a few long
  flat cream stratus bars low in the east (the column points at them) and one high mare's-tail. Different from SET 6's
  morning and SET 4's hot sky.
- **Shore:** hand-sculpted low land: Fort Monroe's walls and the water battery, the Chamberlin Hotel as a big pale block
  with a mansard and towers, the wharf with a crowd (dots and a few parasol colours), bare trees, the Old Point Comfort
  lighthouse (a short white tower). All in haze: two haze layers between it and the column.

## 6. Light and colour script

| Shot | Feel | Light | Grade |
|---|---|---|---|
| s6b_01 | Monumental, crisp | **Key:** the low winter sun at 185 / 29, colour (1.0, 0.95, 0.86), full on the port-bow plating; shadows blue-violet (0.42, 0.46, 0.70) under the flare of the bow and the turret overhangs. **Rim:** the look_v2 rim on cards. Water bounce: a soft cool up-light on the hull's lower strakes | High contrast, whites held just under clip (levels), cool shadows |
| s6b_02 | Against the light | From the yacht looking south-east: the ships **edge-lit, their shadow sides blue against a glitter path**, Roosevelt and the rail near-silhouette with a warm rim on hat and shoulders. A shaft of sun through the funnel-smoke band (a local volume box over the column, density 0.004) | Warm highlights, deep blue shade; `fgdark` |
| s6b_03 | Opening out | Sun behind the camera's right shoulder: every hull white, every funnel buff, the wake road bright. The haze thickens with distance so the last ships are pale blue ghosts | Bright, airy, the long view |
| s6b_04 | Cold, clear, small | Sun low in the north-east (southern hemisphere, morning): azimuth 55, elevation 18, colour (1.0, 0.93, 0.84); the cliffs' shadow sides slate-violet; a thin mist band on the water at the far bend (volume box, 0.006) | Cooler and lower-saturation than Hampton Roads; snow whites clean |

look_v2 `cardlight levels rim contact grade key`, mood `day`. Bloom at the ch 4-5 values so the salute flashes and the
glitter bloom slightly.

## 7. Every shot

### s6b_01: the bow (6.5 s, no narration)

- **Camera:** 28 mm, f/5.6. At water level on the south side, **1.4 m above the sea** (a launch's height), at (-30, -70),
  looking north-north-east and up 14 degrees at *Connecticut*'s port bow as she comes on at 5.1 m/s. **A slow crane up
  1.4 to 3.6 m and a 4-degree pan right** with her, eased, still moving at the cut. She fills the frame from x 0.25 to
  the right edge by the end; the gilt bow scroll crosses frame centre at about local 60.
- **Foreground:** the stern sheets of a pulling boat at the bottom-left corner, soft: a tiller, a furled flag on a
  staff, the back of one sailor (sailor1907 blue, T3 180) holding the gunwale. It bobs gently (0.15 m, 4 s period).
- **Subject:** the bow, the forward turret, the bridge, the foremast and first funnel in steep perspective; the wall of
  the hull sliding past; the ensign.
- **Background:** *Kansas* and *Vermont* astern in haze (frame left), the smoke band, the shore as a low line.
- **Cards:** the rail manned on *Connecticut*: sailors in blues at 1.2 m spacing along the forecastle and bridge-deck
  rails (`c_ep4_sailor1907_blue` T1 / T2 at the bearings the lens sees, about 60 visible), standing at attention:
  breathing only, no weight shifts (they're at attention), caps ribbons moving. Three officers on the bridge wing (dark
  shapes; see section 9). At this distance figures are 3-5 % of frame height at the nearest.
- **Action that reads:** the first salute gun fires from her forward superstructure at local 84 (flash, white cloud
  rolling aft over the manned rail), the second from *Kansas* at local 132.
- **Sound:** a Navy band on her quarterdeck (brass, faint, wind-carried), the hiss of the bow wave, the deep slow thump
  of triple-expansion engines, gulls; then the gun: a flat crack and its roll off the water.

### s6b_02: the yacht, the hat (5.5 s, L1)

- **Camera:** 40 mm, f/2.8. On the *Mayflower*'s boat deck at (-6, +331, 5.2), 4 m behind a man at the rail, looking
  **south-east** past him at the column sliding left to right (ships 2-5 in frame at 330-600 m). **A slow push of 0.6 m
  and a rise of 0.25 m**, eased. A slight roll with the yacht (0.4 degrees, 6 s period).
- **DOF:** on the man (4 m), the ships slightly soft but fully readable.
- **Foreground:** a davit and a boat's bow at the top-left corner, a brass rail stanchion at right, soft (`fgdark`).
- **Cards:**
  - **Roosevelt, from behind** (`ep4_tr_back`, Flow need F1): a stocky man in a dark overcoat and a silk top hat at the
    rail, bearing 165-180 to the lens, frame x 0.36, 45 % of frame height. **At local 40-64 he lifts his hat** (P1:
    three cells, 1-frame hard cuts on the twos, the arm's arc eased over 6 frames) and holds it high as a ship fires;
    he lowers it at local 110. Log the bearing per frame: under 150 is a fail.
  - Two naval aides a step behind and to the right, backs to the lens (T3 157.5 / 180), one raising a hand in salute
    (fallback: the sailor1907 blue T3 cells).
  - Four *Mayflower* sailors manning her rail further forward (blue, T3), small.
- **Action:** *Kansas* fires as she comes abeam (flash at local 36, the cloud drifting aft), then *Vermont* at local 96.
  The smoke crosses the glitter path. The president's flag snaps overhead (its shadow moves on the deck).
- **Sound:** the gun at 330 m (crack, then the echo from the fort), the yacht's flag and rigging, a cheer from an
  excursion steamer, the band further off.

### s6b_03: the rise (9.0 s, L2 then music)

- **Camera:** 35 mm, f/8. Starts at (-520, -210, 6), south-west of the column's head, looking east-north-east along the
  line. **Rises 6 m to 150 m over 264 frames** (slow in, long linear middle, slow out but never stopping) while pushing
  forward 60 m and tilting down 9 degrees, so the horizon holds at frame y 0.36 and **the column draws itself up the
  frame as a white dotted line until its last ship sits on the horizon haze**.
- **Start frame:** ships 1-3 stacked in perspective, low: masts cutting the sky, funnels smoking, the stern of *Louisiana*
  (ship 4) large at frame right with her stern walk and ensign.
- **End frame:** all sixteen in one receding line from lower right to the horizon at frame x 0.46; the wake road; the
  smoke band lying off to the north-east; the *Mayflower* small at upper left of the column with a puff of salute smoke
  beside ship 6; escort craft scattered south; the shore in haze at left; the designed sky's stratus bars over the
  vanishing point.
- **Foreground:** in the first 60 frames a signal-flag hoist and the truck of a tug's mast pass the lower-left corner
  (soft) as the camera lifts off; then gulls (6 cards, on ones) crossing below the camera, close and soft.
- **Cards:** manned rails on ships 1-4 as rows of tiny blue figures (instanced static cards, bearing by the lens); none
  beyond.
- **Action:** the salute ripples down the line (ships 6, 7, 8 firing as each comes abeam of the yacht, one puff each
  5 s); flags; smoke; the wakes.
- **Keep clear:** the upper 30 % of the frame (sky) for a possible 2D title "THE GREAT WHITE FLEET" from the edit. Not
  rendered in 3D.
- **Sound:** the band swells and thins as we rise, wind takes over, distant guns in a slow rhythm, gulls; music enters
  after L2.

### s6b_04: the Strait of Magellan, February 1908 (8.0 s, L4)

- **Arrives by:** a 20-frame dissolve from s6b_03's end frame. **Match the composition**: the column runs from lower
  right to a vanishing point at frame x 0.46, y 0.38, so white line dissolves onto white line and the open bay turns
  into cliffs.
- **Set:** SET 1's channel, calm: glassy dark-teal water with long slow swell (0.2 m), reflections of the snow streaks,
  a mist band at the far bend, kelp lines near the rocks. Cliffs as SET 1 with **less snow** (summer: streaks and caps
  above about 400 m only), beech scrub (dark green, wind-bent) on the lower slopes, a glacier tongue in one side valley.
- **Camera:** 50 mm, f/8. On a headland 90 m above the water, looking west down the channel. **A slow descent of 12 m
  and a push of 15 m**, eased, with a 1-degree tilt up, so the cliffs grow and the ships shrink in the frame.
- **Foreground:** a wind-bent southern beech and lichen-covered rock at lower left, soft; an albatross gliding across
  the middle distance below the camera (on ones).
- **Subject:** eight ships of the column in frame (the rest behind the bend), **small under the cliffs (each under 6 % of
  frame width)**, smoke rising nearly straight and shearing at ridge height; ahead of them the Chilean cruiser
  *Chacabuco* as a small grey two-funnel shape with a red-white-blue ensign shape (plain).
- **Cards:** none readable (the ships are too far). Rails as value only.
- **The beat:** on "[beat] There was still no canal." nothing happens: the ships keep sliding, the cliffs keep still.
- **Sound:** wind in the scrub, the far engines as a murmur, one distant steam whistle and its echo off the rock; no
  music until the EXPL.

## 8. Card staging rules (checked on every motion preview)

- Roosevelt: bearing 150-180 only, in every frame; the hat arc is 6 eased frames; never a profile; no reflection of a
  face in any glass.
- Sailors at the rail are at attention: no crowd sync problem by design, but **stagger cap-ribbon and breathing phases**,
  mix T1 / T2 bearings by each man's true angle to the lens, vary height 1.64-1.78 m, and mirror a third.
- Riders on a moving ship are `riding` cards (parented to the ship; the hook must not read them as walking). Feet on
  the deck plane at each deck's z, checked at 5 frames per shot (no sinking into planking as the ship pitches 0.3
  degrees).
- Nobody walks in this set except one signalman crossing *Connecticut*'s bridge wing in s6b_01 (profile, E1 if drawn;
  else leave him out).
- No lettering anywhere: no ship names, no hull numbers, no readable signal code.

## 9. Sprite needs against what exists

| Need | Have | Use / gap |
|---|---|---|
| Sailors at the rail, 1907 | `flow/in/sprites/ep4_sailor1907/` T1 (0/22.5/45), T2 (~65/90/~125), T3 (135/157.5/180), P1 at the rail, P2 cap wave. **Uncut**, in whites, 6.3 heads to the cap (~7.5 bare) | Cut with `cut_cards_ep4.py`; run head_fix (target 7-7.5; P2 is ~6.6: fix or don't use); anchors; **recolour to blues** -> `c_ep4_sailor1907_blue`. P2 (cap wave) only on the excursion boat sailor and one man aft: at attention nobody waves |
| Roosevelt from behind | none | **Flow F1** (below). Fallback: `c_ep4_lawmaker_c` T3 180 (frock coat, back) with a 3D top hat, standing still, no hat raise |
| Naval officers, 1907, from behind | none | **Flow F2** (should). Fallback: sailor blue T3 |
| *Mayflower* crew | sailor1907 | as above |
| People on the wharf and the excursion boats | - | dots and colour flecks only (no cards) |

## 10. Flow needs

- **F1 (must for s6b_02) `ep4_tr_back`:** one sheet, EXACTLY THREE figures on #00FF00: a stocky man of about 49 seen
  **from behind only** (157.5 / 180 / 180), dark double-breasted overcoat with a velvet collar, striped trousers, silk
  top hat; figure 1 standing, hat on; figure 2 right arm lifting the hat clear of the head; figure 3 hat held high at
  arm's length. "Realistic adult proportions, about 7.5 heads tall, a normal adult head size", "no face visible, the
  head turned fully away". One sheet, x1.
- **F2 (should) `ep4_navyofficer1907` T3:** a naval officer in the 1907 blue service coat and cap from behind (135 /
  157.5 / 180), one with the right hand raised in salute.
- **F3 (should) plate `sv_mayflower_1907`:** flat side view of the yacht per section 4.2, for proportions.
- No new scene plate is needed: `s_hampton_roads_1907` gives the palette, SET 1 gives Magellan.

## 11. Render plan

As SET 11 section 10: check `tasklist` for blender.exe (one Blender at a time); stills first (first and last body frame
of each shot at 50 %, 32 samples, contact sheet `set06b_contact_r1.jpg`, compared with the Ep 3 ch 4-5 hull and SET 11
r3; one detail round); then motion at 50 %, 24 fps, 24 samples (48 on the hat-swap frames), motion blur on; mp4s to
`C:\15minhistory_renders\ep4\previews\set06b\`, frames to `tests/ep4_preview/set06b/` (deleted after ffprobe); animatic
`set06b_animatic.mp4` with the 20-frame dissolve built in. Never D:, never git. Volumes: `volumetric_tile_size '4'`,
48 samples; expect the spec densities to need x2 in EEVEE (NOTES_set11). 888 frames; about 30-45 min.

Build order inside the set: ship model (still, side-on, checked against a 1907 photo) -> water, wake and smoke test
(a 48-frame motion test of one ship **before** the fleet is instanced) -> s6b_03 end frame -> the rest.

## 12. Acceptance checklist

- [ ] Sixteen ships counted in s6b_03's last frame; the line reaches the horizon haze.
- [ ] Every ship: white hull, buff upperworks; ships 1-12 three funnels, 13-16 two; pole masts with tops; **no cage
      masts**; gilt on the bows of ships 1-3.
- [ ] The *Connecticut* reads as a 1907 battleship from a black silhouette test (render one frame with all materials
      black against the sky and check funnels, masts, turrets, bow).
- [ ] No snow at Hampton Roads. Flags not edge-on. Sun from the south, low.
- [ ] Roosevelt never under 150 degrees; the hat lift reads in a real arc.
- [ ] Water: distant, moving, a glitter path, haze at the horizon; no splash near the lens; wakes scroll.
- [ ] Smoke and salutes are soft volumes or soft cards; no faceted balls anywhere.
- [ ] Three depth layers and a slow move in every shot; life in every shot (gulls, flags, smoke, escort craft, wakes).
- [ ] Sailors in blues, 7-7.5 heads, anchored, CLIP alpha, at attention, never identical neighbours.
- [ ] s6b_04 composition matches s6b_03's end for the dissolve; the ships are small under the cliffs; calm water.
- [ ] No lettering.

## 13. Sources

- NHHC, "The Great White Fleet" and the itinerary page:
  https://history.navy.mil/research/histories/ship-histories/the-great-white-fleet.html ;
  https://history.navy.mil/research/histories/ship-histories/the-great-white-fleet/itinerary-of-the-great-white-fleet.html
  (Punta Arenas Feb 1-7, 1908; search excerpts only: the site refused automated fetches).
- NHHC Online Library (ibiblio mirror), "Departure from Hampton Roads, 16 December 1907", with Midshipman Bemis's diary
  (times, the *Mayflower*, the salutes, "The rail was manned", the weather):
  https://www.ibiblio.org/hyperwar/OnlineLibrary/photos/events/ev-1900s/gwf07-09/gwf-1.htm (read in full Dec 4).
- NHHC painting KN-10857, "United States Fleet in the Straits of Magellan, the Morning of February 8, 1908":
  https://history.navy.mil/our-collections/photography/numerical-list-of-images/nara-series/kn-series/KN-10000/KN-10857.html
- Wikipedia, "Great White Fleet" (divisions and ship list, *Chacabuco*, Yokohama Oct 18-25, 43,000 nmi, paint scheme):
  https://en.wikipedia.org/wiki/Great_White_Fleet
- Saved: `research/sources/ep4_tr_autobiography_fleet.txt`.
- **Not verified from a source (from memory; check photos before modelling):** the *Mayflower*'s dimensions and rig; the
  funnel counts of the 3rd and 4th Division ships; the 400-yard interval and 10-knot speed; the 5-second salute interval.

## 14. Open questions for Ellis (neither blocks the build)

1. **Q1 The Magellan shot's place.** The script's picture note dissolves to Magellan before the Japan sentence, but the
   words about South America come after it. This spec times s6b_04 to "On the way ... still no canal" and leaves the
   Japan sentence on the world-route EXPL. Swap in the edit if you prefer.
2. **Q2 The salute.** Staged as the ships saluting the yacht (the record), not the yacht firing. Say if you want the
   yacht's own gun as well.
