# Ep 4 SET 4/5 "The Culebra Cut, about 1912" + "The pay car and the two towns": build spec (scene code `set04`)

Dec 4, 2026. PLAN rows 4 and 5 (35 s + 25 s, 8 shots, tier A hero), script ch 5 "The Ditch". Pattern: SET 11
(`set11_haiti_BUILDSPEC.md`, `ep4/blender/NOTES_set11.md`). Build log: `ep4/blender/NOTES_set04.md`. Status /
resume: `set04_STATUS.md`.

Code: `ep4/blender/set04_culebra.py` (all three spaces, `CAM` picks the shot; execs `set11_kit.py`), `set04_edit.py`
(timings), `animatic_set04.py`; runners `ep4/tools/set04.sh`, `set04_stills.sh`, `set04_moves.sh`, `set04_contact.py`.

## 1. Intent

The ditch and who dug it. SET 4: the scale of the Cut (a canyon cut in steps, machines and trains, men tiny against
it), then three actions that must read: a steam shovel loading a dirt car, a distant dynamite blast, a slide of red
earth. SET 5: the money and the towns, the two payrolls side by side: a short line at GOLD, a long line at SILVER, then
crowded silver-roll barracks against gold-roll bungalows with screened porches.

## 2. Shots and timing (24 fps, 24-frame handles; re-time from words.json after recording)

Narration under SET 4 (about 7.5 s at 178 wpm): "Digging the canal took ten years, and the hardest part was the
Culebra Cut, a channel blasted through about nine miles of mountains." The PLAN gives SET 4 35 s: the rest covers the
music bed, the DESK Roosevelt-at-the-shovel insert and the breathing room; the mosquito DESK and the islands EXPL sit
between SET 4 and SET 5. Narration under SET 5 (about 12.5 s): "The canal had two payrolls ... separate, more crowded
towns."

| Shot | s | What | Camera | Light |
|---|---|---|---|---|
| s04_01 | 9.0 | Hero wide: the Cut from the west rim, terraces down to the floor, three shovels, two dirt trains, drill crews, haze down the canyon; a train crawls along a berm | 35 mm, rim height 60 m above the floor, slow push and tilt down | hot red haze, sun high-left |
| s04_02 | 6.0 | The shovel loads a dirt car: the dipper digs into the bank, lifts, swings, the door drops, earth falls into the car; crew walk past the tracks in the foreground | 40 mm, low on the floor, 22 m off | same, dust puffs |
| s04_03 | 6.0 | Drill crew in the foreground (pick, shovel, a man stepping back), the dynamite blast far down the Cut at local ~2.5 s: a flash, then a dust plume that rises and leans downwind | 50 mm on the second berm | same |
| s04_04 | 6.0 | The slide face: a wedge of red earth slumps across the lower berm and a track (a slow, heavy move), two workers look up and back away | 32 mm, across the Cut | same, dust |
| s04_05 | 5.0 | A loaded dirt train pulls out along a berm, smoke; two workers walk the tracks beside it (E1 side walk) | 45 mm, side-on to the berm, slow pan | same |
| s05_01 | 8.0 | The pay car on its siding: GOLD window left, SILVER window right; a short line (3 gold-roll men) and a long line (12+ West Indian workers) that runs out of frame | 35 mm, slow truck along the line toward the car | late-day sidelight, warm from frame left |
| s05_02 | 6.0 | Close on the two windows: the clerk counts coins inside (K P1), a worker at SILVER holds his hat (P3) and takes his pay; a foreman (F) at GOLD | 50 mm push-in | sidelight, the car's shadow side |
| s05_03 | 10.0 | The two towns: from crowded silver-roll barracks (laundry, people, close-packed, tin roofs) the camera pans across a road to the gold-roll bungalows (screened porches, lawns, palms, one man on a porch) | 35 mm, slow pan left to right | late-day sidelight |

Total 56 s body (SET 4 32 s, SET 5 24 s).

## 3. Facts (FACTS.md item 9, the script)

- About 1912; the Cut about 9 miles (14 km) through the Continental Divide (Gold Hill and Contractors Hill flank it).
- Steam shovels (Bucyrus / Marion, about 95 tons): a cab on rail trucks, a coal boiler and stack, a boom of about 12 m,
  a dipper (bucket) with a drop door on a dipper stick, swung by the boom. They loaded dirt trains standing on tracks
  laid along each step (berm) of the Cut; the tracks were moved as the work went down.
- Dirt trains: small locomotives pulling flat cars or side-dump cars (Lidgerwood flats with one high side), loaded red
  and grey earth, spoil taken out to dumps.
- Drill crews (tripod well drills and hand drills) bored holes for dynamite; blasts were set off daily; dust plumes.
- Slides (Cucaracha, Culebra) repeatedly sent whole hillsides into the Cut, burying track and shovels.
- Gold roll: mostly white U.S. citizens, paid in U.S. gold dollars. Silver roll: mostly Black Caribbean workers (Barbados,
  Jamaica, Martinique, Guadeloupe), paid less, in Panamanian silver. Separate housing, windows, commissaries.
- Pay was handed out from a pay car (a railroad car with pay windows) moving along the line. The two-window layout is
  a dramatic simplification the script asks for; the signs GOLD / SILVER stay plain.
- About 5,600 deaths (5,609) 1904-1914; about 4,500 Black workers, about 350 white Americans (not in this set's picture;
  the EXPL numbers piece carries it).
- Silver-roll housing: crowded two-storey wooden barracks, tin roofs, laundry lines. Gold-roll: painted bungalows on
  posts, screened porches (anti-mosquito), lawns.

Decisions made without asking (noted in the log): workers wear the canal-worker sprite's hat and work clothes; no
real person appears (no Roosevelt at the shovel here: that is a DESK photo); the GOLD / SILVER signs are painted
boards; the blast is a small distant event (the period footage), not a close explosion.

## 4. Sprite needs

| Need | Have | Use |
|---|---|---|
| West Indian worker standing T1-T3 | `ep4_canal_worker` T1 (5 figures: 0 / 22 / 45 / 90 / 180), T3 (135 / 157 / 180) | lines, towns, watchers |
| Worker side walk | E1 (3 drawn) + leg_guide 3 = 6-frame | s04_02, s04_05 |
| Digging with a shovel | P1 (3: foot on blade, scoop, throw) | drill crews (a 3-cell loop, never in sync) |
| Pick swing | P2 (3: raised, swing, down; the pick itself is not drawn: a 3D pick shaft is added in the hands? no: see Q2) | drill crews |
| Hat in hands (at the pay window) | P3 (0 / 45 / 90, bare head) | the SILVER line, the man at the window |
| Gesture / talk | P4 (open hand 0 / 45 / 90) | the line, the towns |
| Gold-roll clerk (straw boater, vest, arm bands) | `ep4_goldroll` K T1-T3, K P1 counting coins | inside the pay car, the gold line |
| Gold-roll foreman (pith helmet, khaki) | F T1-T3, F P2 pointing | the gold line, the Cut (a foreman points at the shovel) |
| More than one face in the long line | only one worker drawn | tint variants (shirt / skin unchanged: shirt hue shifted per card), mirrored cells, staggered poses; see Q1 |

Heads: the contact note says clerk 6.7 heads to the hat top, foreman 6.3 to the helmet top (bare about 8, slightly
small heads: fine, no fix). The canal worker is measured at the cut (target 7-7.5).

## 5. Light

- **Cut:** sun high (elev 58, from the south-west), warm `#ffd9a8`; the world a hot red-ochre haze; three local volume
  boxes (the Cut's floor dust band, the blast plume, the slide dust), `NOVOL=1` skips them. Shadow sides of the
  terraces go violet-brown (the plate). Sky: banded warm cream to pale rose with big flat cream cloud shapes.
- **Pay car / towns:** sun low (elev 16, from the west), long shadows across the line; sky pale green-blue over cream
  clouds (the plate), the hills layered green with haze.
- look_v2 `cardlight levels rim contact grade key`, mood `day`; `fgdark` on s04_03 (a dark foreground bank).

## 6. Staging rules (checked on the motion previews)

- Walkers on side lanes (across the frame) or down the lens only; on ones when the camera moves; no breathing on walkers.
- The dig loops are staggered (phase and cell length per man, two men never on the same cell at the same frame).
- Shovels, cars and the pay car face the right way: the dipper faces the bank it digs, the car under the dipper's
  swing; the pay windows face the line; the worker at SILVER faces the window (back three-quarter to the lens).

## 7. Open questions for Ellis (none block the first build)

1. **Q1 Faces in the long line:** one worker drawing for 12+ men in the SILVER line. First build: shirt-colour variants
   and mirrors, but the faces repeat. A second worker sheet (different build, shirt, hat) would fix it.
2. **Q2 Pick swing (P2):** the drawn hands are empty (no pick). First build adds a 3D pick handle following the hands
   only where it reads at a distance, otherwise P2 is used only for far drill-crew men.
3. **Q3 Run time:** PLAN says SET 4 = 35 s for a 7.5 s line. First build is 32 s of 3D; the edit decides how much the DESK
   insert and music take.
