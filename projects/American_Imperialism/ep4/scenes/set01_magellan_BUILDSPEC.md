# Ep 4 SET 1 "USS *Oregon* in the Strait of Magellan, April 1898": build spec (scene code `set01`)

Dec 4, 2026, planner (writing only: no Blender, no Flow, no git). Tier A. PLAN row 1 (35 s, trimmed to about 20 s on
Dec 3; 5 shots), script ch 4 "Big Stick". Format: `set11_haiti_BUILDSPEC.md`. Log to write: repo `ep4/blender/NOTES_set01.md`.
**SET 6b's last shot reuses this set's terrain: build the strait as a module (`strait()`) both scenes can call.**

**Inputs read:** PLAN, BUILD_PLAN, SCRIPT ch 4, FACTS item 1, plates `flow/in/s_oregon_storm_1898.jpg` and
`sv_oregon_1898.jpg`, archival `img/archival/ch01_uss_oregon_new_york_1898.jpg` (**the geometry reference**), sprites
`flow/in/sprites/ep4_sailor98/`, the repo's `ep3/blender/ch45.py` + `NOTES_ch45.md` (the stokehold SH1 and the ship kit),
`tests/lookdev/assets/sprites/c_stoker98`, FLOW_LOG, NOTES_set11 / set04.

**Conventions:** as SET 11 (24 fps, 36 mm sensor, metres, +x east, +y north, sea level z 0, 24-frame handles, cards on
twos, CLIP alpha, torso anchors, framing targets win).

## 0. Facts that bind the picture (sources in section 13)

- The *Oregon* (Battleship No. 3, Indiana class, Capt. Charles E. Clark) left San Francisco **March 19, 1898**; Callao
  April 4-7; **reached the western entrance of the Strait of Magellan on April 16**, in a gale and fog, and anchored at
  dusk (a crewman's diary: "the Wind Blowed so hard I expected to be lifted off my feet"); **Sandy Point (Punta Arenas)
  April 17**, where the gunboat *Marietta* joined her; Rio April 30; Bahia May 8; Barbados May 18; **Jupiter Inlet,
  Florida, May 24: 66 days**, about 14,000 miles (FACTS 1).
- **Paint: she was still in peacetime white and buff in the strait.** The same diary: "Put on War paint to day" at Bahia,
  May 9. **The plates show her grey: the facts win. White hull, buff funnels, mast and upperworks**, dirty with coal dust
  and salt.
- **The ship** (Indiana class): 107 m long (351 ft), beam 21 m, **very low freeboard** (about 3.5 m at the bow: a
  notoriously wet ship, which is why green water over the bow is honest); **two funnels in line, close together**;
  **one military mast, forward**, with two fighting tops (the plates' second mast aft is wrong); **two big round twin
  13-inch turrets**, fore and aft, low on the deck; **four twin 8-inch turrets high at the corners of the
  superstructure**; 6-inch guns in casemates amidships; a small bridge and conning tower ahead of the mast; boat cranes,
  boats on skids, big ventilator cowls; a ram bow with a gilt scroll.
- She ran dark at sea ("We travel at nights with all lights out") and men stood lookout in the fighting tops.
- Stokehold: coal-fired Scotch boilers, firemen working in shifts in great heat (the Ep 3 SH1 set is the same technology).
- Southern autumn at 53 S: low grey light, squalls, snow on the heights, glaciers "that sparkled like diamonds" on the
  17th.
- Captain Clark is a real person: not shown. The lookout and stokers are generic.

## 1. Intent

1. **Why a canal:** a steel battleship made small and slow by the bottom of the world. One ship, a wall of rock, a wall
   of weather.
2. **Men inside the machine:** the cut below (heat, coal, orange) against the deck (cold, slate, white).
3. **A doorway to the map:** the last shot rises until the strait reads as a line on a chart, and the EXPL route draws
   out of it.

## 2. Shots and timing

Timing rule: words x 0.3064 s.

| Line | Words | s |
|---|---|---|
| (before) "... and the *Oregon* was in San Francisco." on the DESK card | - | - |
| L1 "With no shortcut between the oceans, the *Oregon* sailed all the way around South America, and the trip took sixty-six days." | 22 | 6.7 |

The line ends on "sixty-six days", which belongs to the EXPL counter. So **the storm plays mostly without narration**
(sound-led, like the cold open), and L1 starts over the last shot.

| Shot | Covers | Body | Frames (+48) |
|---|---|---|---|
| **s01_01** the bow goes under | no VO: wind, sea, a hull groan | 6.0 s | 192 |
| **s01_02** the stokehold | no VO: shovels, fire doors | 5.0 s | 168 |
| **s01_03** the lookout | no VO: wind in the rigging | 4.5 s | 156 |
| **s01_04** the rise to the chart | L1's first 4.5 s ("... around South America"); "and the trip took sixty-six days" lands on the EXPL | 4.5 s | 156 |

**Total 20.0 s body, 672 frames.** Trim option: drop s01_03 (15.5 s). The PLAN's fifth shot (a second deck view) is
merged into s01_01.

## 3. Geography (`strait()`; hand-sculpted, never elevation data)

```
 west (Pacific) <--- the channel runs roughly WEST-EAST, 2.2-3.5 km wide, with one dog-leg bend at x +2500 --->  east
   north wall: cliffs and buttresses 300-900 m, three side valleys, a glacier tongue in the second (x +900)
   south wall: lower, broken: islets and skerries at x -600..+300, kelp, a waterfall
   the ship steams EAST along y 0 at 5-6 m/s (10-12 knots, eased down in the worst gust)
```

- **Rock:** dark slate-grey with violet-brown lower faces, cut by hand into buttresses, gullies and ledges at three
  scales; wet, with thin white water streaks; **snow streaks and caps** from 250 m up (storm variant) or 400 m up (SET 6b
  summer variant, a switch `SNOW=storm|summer`); scrub beech (dark, wind-flagged) on ledges up to 200 m; scree fans into
  the water; a glacier tongue (pale blue-white, crevassed) reaching low in one valley.
- **Texture pass:** strata joints, lichen blotches (ochre, pale green), wet-dark bands at the tide line, kelp wrack,
  snow drift in gullies, spindrift blowing off the ridges (soft cards).
- **Sky (designed, storm):** layered slate cloud in three decks moving at different speeds; a torn gap in the east with
  cold lemon-grey light (the direction she's going); **curtains of sleet** as soft volume slabs hanging from the cloud
  base, drifting across the cliffs and hiding them by turns.

## 4. The sea (Ellis's water rule: distant, moving, with air; never splashy, never a bathtub)

- **Long, heavy swells, seen from far enough to have air over them.** A displaced ocean surface: primary swell 4.5 m
  crest to trough, 110 m wavelength, **a head sea: the gale funnels down the channel from the east and she drives into
  it** (a staging choice: the diary gives the wind's force, not its direction); a secondary cross-swell 1.2 m; wind chop
  0.3 m. Faceting is fine (the plate), but the facets **move** on ones.
- **Whitecaps:** streaks of foam lying along the wind (texture on the surface driven by crest height), spume lines, **no
  popcorn splashes**. Wind-blown **spray is a volume**: a thin layer over the surface (0-6 m, density by wave crest
  mask) streaming downwind, plus soft alpha sheets torn from the crests.
- **The lens never comes closer than 60 m to breaking water** in the exterior shots, and it's always above the crests
  (minimum 6 m). The sea reads as weight and distance, not as wet close-ups.
- **The bow going under** (s01_01): the forecastle drives into a crest; a **smooth translucent sheet** of green water
  (a deforming mesh with a glass-green shader, thickness shading, white only at its edges) rides up over the stem,
  spreads across the deck around the forward turret and pours off both sides as she lifts, with a spray volume blown
  aft over the bridge. 5 s cycle with the pitch. No droplets, no particle confetti.
- **Wake:** short and torn in this sea; a pale churned strip astern that the swells swallow.
- **Ship motion:** pitch +-4.5 degrees on the 8 s encounter period, heave 2.5 m, roll +-6 degrees on 11 s, never in
  phase; the ensign and the smoke flatten aft.

## 5. The ship and what the Ep 3 kit gives

- **Reuse from `ep3/blender/ch45.py`:** the `cruiser()` approach and parts: hull plating patch with strakes, rivets,
  seams, streaks and portholes; funnels with guys; ventilator cowls; boats, davits and cranes; rails and stanchions;
  twin turrets (the Olympia / Baltimore variants); ensign and smoke helpers. **Not reusable as is: the hull.** The
  *Oregon* needs a new hull (short, beamy, very low, ram bow), her big 13-inch turrets and the corner 8-inch turrets, and
  her single military mast with two tops. Build `oregon()` in `set01_magellan.py`, importing the parts by exec as SET 4
  did with `set11_kit.py`.
- **Reuse for the stokehold:** the whole **SH1 set** (boiler fronts with fire doors, the ember field asset
  `ep3/blender/assets/ch45_ember_field.png`, coal bunker door, coal heap, floor plates, the dimmed-card setting
  emission 0.07) and the cut sprite set **`c_stoker98`** (walks ea / fa / ga / ha, pa1-3, and the pb1-3 dig-to-throw
  cells SH1 used). New in Ep 4: `ep4_sailor98` S_P1a / S_P1b (the stroke with a **drawn** coal shovel, 45 and profile,
  ~7.2 heads): use these for the two nearest stokers and `c_stoker98` pb cells (with SH1's 3D shovel) for the third, so
  three men are three drawings.
- **Finish:** white hull streaked grey-brown with coal dust below every coaling port and scupper, salt-crusted, rust
  weeps at the hawse pipes; buff funnels with soot-black tops; deck planking wet and dark; canvas dodgers lashed on the
  bridge; boats griped in and covered; turret hoods glistening. Ensign: the **45-star flag** read only as stripes and a
  blue canton at this size.
- **Silhouette test:** a black-material frame of her port side must show two close funnels, one mast forward with two
  tops, the low bow, and the stepped turrets.

## 6. Light and colour script (storm slate against firebox orange)

| Shot | Feel | Light | Grade |
|---|---|---|---|
| s01_01 | Cold weight | **Key:** the torn gap in the east, low (elevation 12), cold lemon-grey (0.86, 0.90, 0.84), raking down the channel **toward** the lens: the ship three-quarter backlit, white hull reading pale grey-blue with a hard rim along the bow flare, turret tops and funnel edges; the green water sheet glows where the key passes through it. Fill: slate-blue sky (0.30, 0.36, 0.46). Sleet curtains as volume slabs (0.01) crossing the cliffs | Desaturated slate and bone white, one colour accent: the green of the water over the bow and the dull red boot-topping when she lifts |
| s01_02 | Heat, labour | **Practicals only:** three open fire doors as orange area lights (2200 K), flaring 30 % brighter when a door opens; a caged bulkhead lamp, dim; deep red-brown shadows; coal dust haze in a local volume box (0.02) so each door throws a shaft. Camera rolls with the ship | Orange and black; the only warm shot of the set |
| s01_03 | Exposure | Back to the cold key, now from frame right; the lookout a dark shape with a rim on cap, collar and shoulder; spray volume drifting through | As 01, a touch darker |
| s01_04 | Release | The gap widens: the channel ahead of the ship turns pale silver; the cliffs flatten toward chart colours as the camera rises (the grade eases 20 % toward the EXPL map's palette in the last 40 frames) | Slate to map-teal |

look_v2 `cardlight levels rim contact grade key`; mood `overcast` for 01 / 03 / 04 (set `LOOK_V2_MOOD` by hand: the
auto-guess may say `day`), `interior` for 02. `fgdark` on 03.

## 7. Every shot

### s01_01: the bow goes under (6.0 s)

- **Camera:** 85 mm, f/5.6, **9 m above the mean sea level**, 190 m off her port bow, looking west-north-west at her as
  she comes on, slightly up-channel so the north cliffs fill the top half. **A slow truck left of 8 m and a 1.5 m rise**
  (as if from another ship's bridge), eased; the horizon rolls +-1 degree with our own platform.
- **Foreground:** a swell crest rising and falling across the bottom fifth of the frame, 60-90 m off, soft with
  spindrift; one giant petrel banking through, close (on ones).
- **Subject:** the *Oregon* climbing a swell, her ram and red boot-topping lifting clear (local 20-50), then **plunging:
  the bow buried to the turret at local 96-110**, the green sheet over the forecastle, pouring off as she rises again
  by local 150. Smoke torn flat from both funnels. The ensign rigid.
- **Background:** the north wall with snow streaks, a sleet curtain sliding across it (hiding the top half by the end),
  the glacier valley as a pale gap.
- **Cards:** two small figures on the bridge wing in oilskin-dark coats (lookout T2 / T3 cells darkened), braced; no
  one on the forecastle.
- **Sound:** wind (a low roar with a whistle in the rigging), the hollow boom of the bow, water sluicing, a steel groan,
  the engines' slow beat under it.

### s01_02: the stokehold (5.0 s)

- **Set:** SH1's stokehold, widened to show **three boiler fronts**; add the tilt: the whole room is parented to an
  empty that rolls +-5 degrees and pitches +-3 degrees with s01_01's periods.
- **Camera:** 28 mm, f/2.8, 1.2 m high at the bunker door, looking down the firing aisle; **a slow push of 0.5 m**; the
  camera rolls with the room at 60 % (so the horizon tips and we feel it).
- **Foreground:** the bunker door frame and a hanging slice bar at the left edge, soft; coal lumps sliding across the
  floor plates toward the low side and back (8 lumps, on ones).
- **Cards (three stokers, never in sync):**
  - Stoker A (near, 45 to the lens): S_P1a scoop -> load -> pitch into the left door; a 1.9 s cycle.
  - Stoker B (middle, profile): S_P1b, a 2.3 s cycle, offset 0.7 s.
  - Stoker C (far, at the right door, back three-quarter): `c_stoker98` pb1-pb3 with the 3D shovel; **he staggers one
    step downhill as the deck rolls** (a 1-step ea walk and back), then throws.
  - A fourth man, the water tender, stands at the gauge glass with a lamp (c_stoker98 standing cell), small, far end.
- **Action that reads:** door A swings open at local 30 (the light jumps), coal goes in (12 lumps on arcs), the door
  clangs at local 58; door C opens at local 74.
- **Light check:** cards dimmed as SH1 (emission 0.07) and lit by the doors (cardlight); sweat is not drawn; coal dust
  haze shows three orange shafts.
- **Sound:** shovels biting coal, the fire's roar opening and closing with the doors, the hull's boom transmitted
  through the plates, a shouted word lost in it.

### s01_03: the lookout (4.5 s)

- **Place:** the lower fighting top on the military mast (a round steel tub with a rail, 18 m above the water) or, if
  the top's tub hides the body, the bridge wing: choose the one where he reads waist-up.
- **Camera:** 50 mm, f/2.8, behind and to the left of him, 1.6 m away, looking forward past him over the bow, which
  rises and falls against the cliffs. **A slow push of 0.3 m**; the frame pitches with the ship.
- **Foreground:** a shroud and a signal halyard thrumming at the right edge, soft; spray volume drifting through.
- **Cards:** the **lookout** (`ep4_sailor98` L, pea coat and flat cap) from behind, bearing 150-160: **L_T3** standing
  braced, then **L_P2** (binoculars up; the hands are drawn empty and curled: add 3D binoculars at the recorded grip) at
  local 30, holds 2 s, lowers at local 84. His collar and cap ribbon whip in the wind (a small corner-flutter deform on
  the card's coat hem). His face is never toward the lens.
- **Subject beyond him:** the forward turret streaming water, the bow lifting into grey; ahead, the dog-leg in the
  channel and the pale gap.
- **Sound:** wind tearing at the top, halyards slapping the mast, a bell struck twice below.

### s01_04: the rise to the chart (4.5 s, L1 begins)

- **Camera:** 35 mm, f/8. Starts 60 m above and 250 m astern of the ship, looking east down the channel; **rises to
  700 m and tilts down to 78 degrees** over the shot (fast-out, slow-in), ending **nearly plan view**, north up, with the
  ship a white dash on its pale wake in the middle of the channel and the two walls as dark masses either side. The move
  is still creeping at the cut.
- **The doorway:** the last 12 frames' framing is logged (camera height, the channel's screen-space outline as a list of
  points) in `NOTES_set01.md` so the EXPL map can start on the same outline: the strait becomes the teal route line's
  first bend. Keep the top-left 35 % of the last frame calm (dark land) for the 66 DAYS counter if the edit wants it
  early.
- **Foreground:** cloud wisps passing under the camera in the first half (soft volumes), a sleet curtain parting.
- **Life:** the wake, smoke, whitecap streaks all moving; two albatross far below.
- **Sound:** the wind drops away as we rise; the music's first notes; narration.

## 8. Card staging rules

- Nobody walks on deck (weather). The only step is stoker C's stagger: distance-driven, planted foot holds.
- Stokers: three different drawings, cycles 1.9 / 2.3 / 2.6 s, phases offset; the throw is a real arc over 5 eased
  frames; shovel blades meet the coal heap and the door mouth (check the 3D shovel on C against his drawn fists: offset
  under 4 mm, print it).
- The new S_P1 stokers are **barefoot in the drawing** (FLOW_LOG): hide the feet behind the coal heap and the floor
  plate lip, or paint in boots when cutting.
- The lookout: bearing 150-180 only; 3D binoculars sit in the drawn curled hands (grip recorded in set.json).
- Feet on tilting decks: cards are children of the ship or room empty, so they tilt with it; contact shadows on.
- Heads: stoker 7.2-7.5 bare (fine); lookout 6.5-6.7 to the cap top (about 7.5 bare): run head_fix and log.

## 9. Sprite needs against what exists

| Need | Have | Use / gap |
|---|---|---|
| Stokers shovelling | `ep4_sailor98` S_P1a (45, shovel drawn), S_P1b (profile), uncut; `c_stoker98` (cut, Ep 3: walks, pa, pb) | s01_02. Cut the two new sheets; anchors |
| Lookout | `ep4_sailor98` L_T1, L_T2, L_T3, L_P2 (binoculars, 0 / 45 / 90), uncut | s01_01 (tiny), s01_03. **L_P2 has no back view**: use L_T3 for the back and stage the binoculars as a raised-arms silhouette with the 3D glasses, or get Flow F1 |
| Water tender / second lookout | c_stoker98, lookout T cells | fine |

## 10. Flow needs

- **F1 (should) `ep4_sailor98` L_P3:** the lookout **from behind** (135 / 157.5 / 180), binoculars raised in both hands
  (elbows out), braced against wind, pea coat collar up; hands drawn **empty and curled** for the 3D binoculars.
- **F2 (nice) L_P4:** the lookout from behind, one hand on a rail (empty grip), leaning into the wind, coat blown.
- No plate needed. (The storm plate stays as palette reference; ignore its grey hull, its second mast and its close
  splashy sea.)

## 11. Render plan

As SET 11 section 10. Stills at 50 % / 32 samples -> `set01_contact_r1.jpg` (against the ch 4-5 hull, which is the bar
for exactly this kind of ship); one detail round; motion at 50 %, 24 samples; mp4s to
`C:\15minhistory_renders\ep4\previews\set01\`; frames in `tests/ep4_preview/set01/` (deleted after ffprobe);
`set01_animatic.mp4` with a 2 s slug after s01_04 for the EXPL. 672 frames. **A 96-frame sea-and-bow motion test at
25 % comes first** (one pitch cycle from the s01_01 lens): the green-water sheet and the spray must pass the water rule
before anything else is polished. Volumes: tile 4, 48 samples; expect densities x2 in EEVEE.

## 12. Acceptance checklist

- [ ] The *Oregon* is **white and buff**, two close funnels, **one** mast forward with two tops, low bow, big end
      turrets and four corner turrets; passes the black-silhouette test against the archival photo.
- [ ] The sea is distant, heavy and moving, with air above it; foam lies in streaks; spray is volume; no splashes near
      the lens; the bow's green sheet reads as water, not as a mesh.
- [ ] Cliffs hand-sculpted, three scales of form, snow streaks, sleet curtains in local volumes; designed storm sky with
      a gap of light.
- [ ] The stokehold is orange against black with three shafts; three stokers, three drawings, never in sync; the room
      tilts.
- [ ] The lookout is seen from behind only; binoculars sit in his hands.
- [ ] Every shot moves; three depth layers; life (birds, smoke, flags, spindrift, sliding coal).
- [ ] s01_04 ends near plan view with the outline logged for the EXPL.
- [ ] `strait()` is callable by SET 6b with `SNOW=summer` and calm water.

## 13. Sources

- NHHC H-Gram 016-5, "USS *Oregon*'s Dash to Glory":
  https://history.navy.mil/about-us/leadership/director/directors-corner/h-grams/h-gram-016/h-016-5.html (April 16 at the
  western entrance; gales; 14,000 miles, 66 days; search excerpts only, the site refused automated fetches).
- NHHC DANFS "Oregon II": https://history.navy.mil/research/histories/ship-histories/danfs/o/oregon-ii.html
- R. Cross (a crewman's diary), *The Voyage of the Oregon from San Francisco to Santiago in 1898*, Project Gutenberg
  25723: https://gutenberg.org/files/25723/25723-h/25723-h.htm (read Dec 4: Callao April 4-7; anchored at the entrance at
  dusk April 16 in a gale and fog; Sandy Point April 17; the *Marietta*; Rio April 30; **"Put on War paint" at Bahia,
  May 9**; lights out at night; lookouts in the fighting top).
- Capt. Clark's reports to Secretary Long (NHHC documentary history):
  https://history.navy.mil/research/publications/documentary-histories/united-states-navy-s/mobilization/captain-charles-e-cl-2.html
- Wikipedia, "USS Oregon (BB-3)": https://en.wikipedia.org/wiki/USS_Oregon_(BB-3)
- **From memory, not re-checked:** the Indiana class's exact dimensions and freeboard; the height of the fighting tops.
  **Open detail:** the paint rests on one diary line; if a dated photo shows her grey before Bahia, change the material
  (one switch, `PAINT=white|grey`).

## 14. Open questions for Ellis

None block the build. One choice was made and can be reversed with a switch: **the ship is white and buff, not the grey
of the plates** (the crew's diary dates the war paint to May 9, three weeks after the strait).
