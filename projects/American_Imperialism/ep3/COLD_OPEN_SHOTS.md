# Ep 3 cold open: shot plan and cinematography (the bells of Balangiga)

Nov 29, 2026. For script ch 1 (`script/SCRIPT.md`). Ellis: "that set needs to be impactful." Builds on the round 1 sets in the
render repo (`ep3/blender/balangiga.py`, `bell.py`, notes `NOTES_balangiga.md`). About 45-50 s, **no music: the bell is the
score.** Present tense in the scenes.

## Cinematography rules for this sequence (brief research, Nov 29)

- **One continuous camera, no dead stops.** The magnates look is a camera that never fully stops between beats: ease in
  and out on every move (Bezier, no linear keys), and let one move hand to the next. A tiny handheld drift sells it; a
  perfectly smooth camera reads robotic. In Blender: a **Noise F-curve modifier** on the camera rig's rotation (small
  strength, a different phase per axis) only in the crowd shot; rail/crane moves elsewhere stay clean.
- **Rig:** camera parented to a rig empty (the dolly/crane), aimed by a Track To at an aim empty; the aim empty is also the
  **depth-of-field focus object**. Animate the rig and the aim, not the camera. Motion blur on.
- **Lens = feeling.** Long lens (85-100 mm) for the bell close-ups: compresses, isolates, shallow focus, the bell feels
  heavy. Wide (20-28 mm) for the belfry and the empty belfry: space, emptiness. 35 mm for the crowd: you're standing in it.
  50 mm for breakfast: plain witness, no drama in the lens.
- **Low angles give weight.** The bell is shot from below, looking up at it: it towers over us.
- **Layer the frame: foreground / subject / background.** Soft foreground shapes (a shoulder, a raised phone, a beam, a
  pigeon crossing the lens) make the flat cards and low-poly sets feel deep. Every shot gets a foreground layer.
- **Rack focus as a reveal:** start on something soft and unreadable, pull focus to the thing that matters (the phone
  screen showing the bell, then the real bell behind it).
- **Graphic match for the time slip:** the bell's own swing is the wipe (the same object, same size, same position in frame
  in both eras), the classic graphic match (2001's bone to satellite; Titanic's wreck to ship). Pair it with the sound: the
  crowd drains away while the ring keeps its rhythm.
- **Hard cut to black on a ring** is the sting; let it ring out 1.5 s. Nothing violent is ever shown.
- **Light tells the time.** 2018 = hard late-morning sun, deep shade under the roof, saturated plastic colours. 1901 dawn =
  low gold sun from the sea side, long shadows, cooking smoke and haze, **light shafts through the belfry arches with dust
  in them**. Empty belfry = flat grey, cold, smoke beyond: the colour has gone out of the place.

## The shots

Timings are estimates from the script at 178 wpm plus holds; the move lengths carry 1 s of handle at each end.

| # | Beat / VO | Shot | Camera and rig | Light, life, sound |
|---|---|---|---|---|
| 0 | (black) | Black | - | One deep bell strike, a long ring (2 s) |
| 1 | "A church bell is ringing in a small town in the Philippines for the first time in a hundred and seventeen years." | **bell2018**: the smallest bell, low in its hardwood frame under the court roof, from below. A hand-pulled rope jerks; the bell swings toward lens and away. On the first ring, **pigeons burst off the roof trusses** and cross the frame soft in the foreground | 85 mm, low (0.6 m), looking up; slow push in on the rail (about 0.5 m over 6 s) with the aim on the bell's waist; f/2-ish so the court behind is soft | Hard midday sun outside the roof edge; the bell in shade with a rim of sun on the lip. Strikes on the logged frames. Crowd murmur under |
| 2 | "It's December 15th, 2018, in Balangiga, and the whole town has come to hear it." | **crowd2018**: reverse, low among the crowd. Foreground: a raised phone (ph18 phone pose) **soft, its screen showing the bell; rack focus** past it to the bell and the officer pulling the rope. Packed: people standing between and behind the chairs, phones up, a child on shoulders (when ph18_kid exists), veterans' caps (when vet18 exists) | 35 mm at 1.2 m; a slow lateral truck right (1 m over 6 s) with **subtle handheld noise**; rack focus phone (0.5 m) to bell (6 m) over 1.5 s | The rebuilt church beyond the open side in bright sun. Crowd density is the impact: 60-100 cards, nobody looking at camera |
| 3 | (hold) then "The last time it rang here was a Saturday morning in September of 1901." | **slip**: close on the bell (2018), it swings toward the lens and **its dark mouth fills the frame** (the wipe); it swings back and it's the **same bell in the 1901 belfry at dawn**. The camera then pulls back in one move: past the beam and lever, out through the arch, past roosting pigeons that lift, rising into a high 3/4 of the square (co2) | 85 mm at the close, the focal length easing to 28 mm as it crane-pulls (a dolly-zoom out is too showy; ease the lens only during the exit); rig on a crane path; same path in both eras for the first 2 s (already built) | Crowd noise drains away across the wipe; the ring keeps its rhythm; dawn birds and sea come up. Light shafts through the arches; cooking smoke from the huts; mist at the forest edge |
| 4 | "American soldiers are eating breakfast in the square, under their own flag. [beat] The bell is a signal." | **breakfast**: eye level across the square, soldiers (us_c9) at the mess tables under the two nipa huts, seen mostly from behind; **foreground: a soldier's shoulder and hat, soft**. On "The bell is a signal" one soldier **lowers his cup and looks up** at the tower (us_c9 cup pose). The birds go quiet | 50 mm, 1.5 m; a very slow push toward the tower (0.4 m over 6 s); focus on the tower side of the square, the foreground soldier soft | Low gold light from the sea; flag lifting; smoke. **Hard cut to black on the next ring**, 1.5 s of ring-out in black |
| 5 | "Within three weeks, American soldiers had taken all three of the church's bells away as trophies. So how did the United States end up at war with the people who'd fought beside it against Spain, and carrying off their church bells?" | **belfry_empty**: fade up on the same belfry, empty: bare beams with the iron straps hanging, **cut ropes swaying a little**, soot streaks above the openings, ash on the floor, a cold grey shaft of light with dust drifting in it. Then a **slow push into one empty arch until the sky fills the frame** | 24 mm locked off for 3 s, then the push (about 3 m over 7 s, ease in) with the aim on the arch; deep focus | Grey overcast, smoke rising from the town below. Wind only. **Logo click** on the white sky |

## What the sets need for this (round 2)

- **Belfry 1901:** warm stone blocks with courses and wear (not pale flat plaster), thick hemp ropes with a lever arm,
  pigeons on the beams (pigeon cards), **volumetric light shafts with dust** through the sea-side arches, the view through
  the arches = the town's thatched roofs, palms and sea under a gold sky (not the hillside), as plate co3.
- **Empty belfry:** soot as **vertical streaks rising from the arch tops and beam ends** (not blotches), charred beam ends,
  frayed cut rope ends, the iron straps hanging open, ash drifts in the corners, grey sky, smoke plumes from the town.
- **2018 court:** a **dense crowd** (ph18_man, ph18_woman with flips; officer18 on the rope; poses: phones up, applauding,
  hand on chest, seated) packed between and behind the chair rows; the **rebuilt church** (1927: a different, taller
  facade, concrete, not the 1901 model); pigeons on the trusses that burst on the first ring; the rope reads soft
  (a curve, not a rod).
- **1901 square:** us_c9 soldiers at the tables (cup in the poses), smoke, haze, the flag moving.
- **Missing sprites (log, don't block):** ph18_kid (on shoulders), vet18 (caps), ph18_lola, priest18. Phase 2.

## Render plan

Stills of every shot's first and last frame at 50% first (one contact sheet), then low-res motion previews (50%, 24 fps
camera, life on twos as the kit does) into `C:\15minhistory_renders\ep3\previews\coldopen\` (C: since Nov 30; D: is corrupted); never in git.
