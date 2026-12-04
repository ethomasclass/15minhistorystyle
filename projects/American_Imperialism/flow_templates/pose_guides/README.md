# Pose guides for Google Flow sprite sheets

These are reusable, character-neutral layout images. Each one is 1376x768 on flat #00FF00 green and shows a plain
grey mannequin in three poses. The three figures sit at the same box centres and on the same ground line as
`ep1/flow/refs/TEMPLATE_v3_three_figures.png`. Flow copies an attached layout very closely, so it draws the
character in exactly these poses. That fixes the old problem of the same leg being forward in every frame of a
walk.

The script that renders them is `ep3/tools/pose_guides.py` in the render repo (Blender 4.1). To change a pose,
edit the joint-angle table `WALK` and run the script again.

## Colour code (the same in every file)

| Part | Tone |
|---|---|
| Body, head | mid grey |
| Character's **RIGHT** arm and leg | **dark grey** (and a black toe cap on the right foot) |
| Character's **LEFT** arm and leg | **light grey** |
| Face | two small dark eyes and a nose bump show which way the head faces (hidden in back views) |

## Walk files (6-frame cycle)

`_a` = frames 1, 2, 3 (left to right) and `_b` = frames 4, 5, 6.

| Frame | Pose |
|---|---|
| 1 | contact, LEFT (light) leg forward: heel down in front, right (dark) leg back on its toe; dark arm forward |
| 2 | down onto the left leg: knees bent, lowest head |
| 3 | passing on the left leg: left leg straight under the body, right leg bent and swinging forward past it; highest head |
| 4 | contact, RIGHT (dark) leg forward (the mirror of 1) |
| 5 | down onto the right leg |
| 6 | passing on the right leg |

| File | View |
|---|---|
| `PG_front_a/b.png` | front: walking straight toward the camera |
| `PG_q_front_a/b.png` | three-quarter front, walking toward image-right |
| `PG_profile_a/b.png` | strict profile, facing image-right |
| `PG_q_back_a/b.png` | three-quarter back, walking away toward image-right (face hidden) |
| `PG_back_a/b.png` | back: walking straight away |

For figures walking toward image-LEFT, mirror the finished cells in the cutter. Don't ask Flow to flip the guide.

The front, three-quarter and back guides look down slightly (10 degrees, still flat and orthographic). That way the
forward foot sits a little lower in the image than the back foot, which you can't read in a dead-level front view.
Each figure stands with the ground under its hips on the template's ground line. The foot nearer the camera is up to
about 25 px below the line and the far foot is a little above it. The profile is dead level, with both feet on the line.

## Other files

| File | Content (left, middle, right) |
|---|---|
| `PG_TURN_a.png` | standing: front, 3/4 front facing right, profile facing right |
| `PG_TURN_b.png` | standing: 3/4 back facing right, back, 3/4 front facing left |
| `PG_SIT_a.png` | seated (no chair drawn): 3/4 back facing right, profile facing right, back |
| `_contact.jpg` | every guide on one sheet with its file name (the only file with text on it; never attach it) |

## Paste-ready Flow prompt block

Attach two images: the character's concept sheet and ONE pose guide. Then add this to the sheet prompt:

```
Two images are attached: the CHARACTER concept sheet and a POSE GUIDE. Draw the character three times, in exactly
the pose of each grey mannequin in the pose guide, at the same three positions and the same size, standing on the
same ground line. Match every limb: the same leg forward as the mannequin and the same arm forward. The darker
grey leg and arm are the character's RIGHT leg and arm; the lighter grey ones are the LEFT. Keep the mannequin's
facing direction for the body and the head. Draw nothing of the mannequin itself: no grey figure, no grey limbs,
no toe caps. Everything else (costume, colours, proportions, face, style) comes from the concept sheet. Flat pure
#00FF00 green background. No boxes, no lines, no ground line, no text, no labels.
```

Check each result before cutting it. In frame 1 the character's LEFT leg must be forward, and in frame 4 the RIGHT
leg. Flow sometimes keeps a little of the grey mannequin on a hand or a shoe. Re-roll those sheets.

---

# v3 guide library (facing v3, Dec 1, 2026)

For the facing-v3 kit (`ep3/scenes/FACINGS_V3.md`): standing turnarounds at 22.5-degree steps, a pose library and
in-between walks. Same template layout (1376x768, three slots on `TEMPLATE_v3_three_figures.png`'s box centres and
ground line, flat exact #00FF00). Rendered by `ep3/tools/pose_guides.py` (`blender -b --factory-startup -P
ep3/tools/pose_guides.py -- v3`); the v2 files above are untouched.

**Bearing** = the angle between where the figure faces and the line to the camera: **0 faces the camera, 90 is a
strict profile facing image-RIGHT, 180 is the back.** Mirror the cut cells for image-left.

**Proportions:** the v3 mannequin is a realistic adult, **about 7.5 heads tall** (7.76 crown-to-chin, 7.1 to the
narrowest point of the neck), with a smaller head than the v2 guides. It is drawn a little smaller in the box (73 %
instead of 80 %) so raised arms and props fit. Every figure stands on the ground line. All views look down 10 degrees
(ortho) so the feet read, except the strict profile (bearing 90), which is level.

## Colour and prop code

| Part | Tone |
|---|---|
| Body, head | mid grey (140) |
| Character's **RIGHT** arm and leg | **dark grey** (70), black toe cap on the right foot |
| Character's **LEFT** arm and leg | **light grey** (210) |
| Face | two dark eyes and a nose bump (hidden from behind) |
| **Props** | **cool slate blue-grey** (105,120,150): hat disc, sheet, box, sack, rope, rifle, box seat, shovel, sign. They only show where the object and the hands go; Flow should draw the real object in the concept's style |

## Files

| File | Bearings (left, middle, right) | Content |
|---|---|---|
| `PG_T1.png` | 0, 22.5, 45 | standing, arms relaxed |
| `PG_T2.png` | 67.5, 90, 112.5 | standing, arms relaxed |
| `PG_T3.png` | 135, 157.5, 180 | standing, arms relaxed |
| `PG_P_<pose>_a.png` | 0, 45, 90 | the pose |
| `PG_P_<pose>_b.png` | 135, 180, **22.5** | the pose (note the third slot is 22.5) |
| `PG_W22_a.png` | 22.5 x3 | walk frames 1-3 (as `PG_front_a`: left contact, down, passing) |
| `PG_W67_a.png` | 67.5 x3 | walk frames 1-3 |
| `PG_W112_a.png` | 112.5 x3 | walk frames 1-3 |
| `PG_W157_a.png` | 157.5 x3 | walk frames 1-3 |
| `_contact_v3.jpg` | | every v3 guide with its name (has text; never attach it) |

Poses (`<pose>`), all with the RIGHT hand doing the one-handed actions:

| Pose | What the mannequin does | Prop |
|---|---|---|
| `point` | right arm pointing forward and out, a little above shoulder height | |
| `wave` | right hand raised beside the head, open, elbow out | |
| `hat_raised` | right arm straight up holding a hat | hat |
| `applaud` | both hands together at the chest | |
| `hand_heart` | right hand flat on the left chest | |
| `hold_up` | both arms raised, holding a flat rectangle overhead (flag, sign, banner) | sign |
| `read` | both hands holding an open sheet at chest height, head bowed | sheet |
| `carry` | a box held at the chest with both arms | box |
| `shoulder_load` | a sack on the right shoulder, right hand steadying it | sack |
| `rope_pull` | both hands on a rope above head height, leaning back, rope tail hanging | rope |
| `rifle_rest` | rifle upright at the right side, butt on the ground, right hand on the barrel | rifle |
| `rifle_shoulder` | rifle on the right shoulder, right hand on the butt (marching carry) | rifle |
| `look_up` | head tilted up, hands at the sides | |
| `kneel` | on the right knee, left forearm on the left knee | |
| `sit_chair` | seated on a box seat, hands on the knees | box seat |
| `arms_crossed` | arms folded across the chest | |
| `hands_behind` | at ease, hands clasped behind the back | |
| `salute` | right hand to the brow | |
| `shovel` | shovel held low in both hands, bent forward mid-swing | shovel |

## Paste-ready Flow prompts (v3)

Always attach TWO images: the character **concept** and ONE guide.

**Turnaround (T1, T2, T3):**
```
Two images are attached: the CHARACTER concept sheet and a POSE GUIDE. Draw the attached character three times, in exactly the pose and direction of each grey mannequin in the attached guide, at the same three positions and the same size, standing on the same ground line. Realistic adult proportions, about 7.5 heads tall, a normal adult head size (not big-headed, not chibi or cartoon-cute), long legs. Each mannequin faces a different direction: keep each body, head and foot direction exactly. The darker grey arm and leg are the character's RIGHT, the lighter grey ones the LEFT; the black toe cap marks the right foot. Draw nothing of the mannequin itself: no grey figure, no grey limbs, no toe caps. Costume, colours, face and style come only from the concept sheet. Flat pure #00FF00 green background, NOT cream or grey. No boxes, no lines, no ground line, no shadows, no text, no labels.
```

**Pose (PG_P_<pose>_a / _b):**
```
Two images are attached: the CHARACTER concept sheet and a POSE GUIDE. Draw the attached character three times, in exactly the pose and direction of each grey mannequin in the attached guide, at the same three positions and the same size, on the same ground line. Realistic adult proportions, about 7.5 heads tall, a normal adult head size (not big-headed, not chibi or cartoon-cute), long legs. Match every limb: where each hand is, which way each arm, leg, foot and the head point. The darker grey arm and leg are the character's RIGHT, the lighter grey ones the LEFT. The blue-grey shapes are props: draw them as a real <hat / sheet of paper / wooden box / sack / rope / rifle / wooden box seat / shovel / sign> in the concept's style, held exactly where the mannequin holds it. Draw nothing of the mannequin itself: no grey figure, no grey limbs, no toe caps. Costume, colours, face and style come only from the concept sheet. Flat pure #00FF00 green background, NOT cream or grey. No boxes, no lines, no ground line, no shadows, no text, no labels.
```

**Walk in-betweens (PG_W22_a, PG_W67_a, PG_W112_a, PG_W157_a):**
```
Two images are attached: the CHARACTER concept sheet and a POSE GUIDE. Draw the attached character three times, walking, in exactly the pose and direction of each grey mannequin in the attached guide, at the same three positions and the same size, on the same ground line. Realistic adult proportions, about 7.5 heads tall, a normal adult head size (not big-headed, not chibi or cartoon-cute), long legs. Match every limb: the same leg forward as the mannequin and the same arm forward. The darker grey arm and leg are the character's RIGHT, the lighter grey ones the LEFT; draw the far leg and far arm in a slightly darker shadow tone of the costume. Draw nothing of the mannequin itself: no grey figure, no grey limbs, no toe caps. Costume, colours, face and style come only from the concept sheet. Flat pure #00FF00 green background, NOT cream or grey. No boxes, no lines, no ground line, no shadows, no text, no labels.
```
Check each result: every figure at the guide's bearing, the right hand doing the action, no grey left on hands or
shoes. Frame 1 of a walk has the LEFT leg forward.
