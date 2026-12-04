# Shared brief for the Ep 3 Blender set builders

Dec 1, 2026. One builder per scene, run **one at a time** (one Blender process on the machine). Read this, then your
scene's shot plan `scenes/<scene>_SHOTS.md`, its log `scenes/<scene>_LOG.md`, its facts `research_v2/FACTS_<scene>.md`
and its plates `flow/in/<scene>/`.

## Where things are
- Project docs: `C:\15minhistorystyle\projects\American_Imperialism\ep3\` (script `script/SCRIPT.md`, transitions
  `TRANSITIONS.md`, cinematography rules `COLD_OPEN_SHOTS.md`, the facing standard `scenes/FACINGS_V3.md`).
- Render repo (work here): `C:\Imperialism-Video\.claude\worktrees\american-imperialism-ep3-plan-068eb9`, branch
  `claude/american-imperialism-ep3-plan-068eb9`. **Don't commit.**
- **Patterns to copy:**
  - `ep3/blender/balangiga.py` + `coldopen_edit.py` + `animatic_coldopen.py` + `pigeon3d.py`: rigs, DOF aim empties,
    master clock, soft ropes, light volumes.
  - `ep3/blender/kawit.py` + `kawit_edit.py` + `ep3/tools/kawit_flag.py`: VO-timed shots, crowds, a hi-res flag behind a
    card.
  - Their logs: `ep3/blender/NOTES_balangiga.md` and `NOTES_kawit.md`.
- **The Ep 2 town kit** `ep2/blender/ph_town.py`, plus `life.py`, `card_extras.py` and `render/cards_hook.py`. Don't edit
  shared Ep 1/Ep 2 kit files. Copy what you need into `ep3/blender/`.
- **Sprite card sets:** `tests/lookdev/assets/sprites/c_*`. Facing v3 sets (`'facing': 3` in set.json) turn smoothly with a
  crossfade. A cutting pass is running right now: if your characters aren't cut yet, build the environment, cameras and
  light first, and put the cards in when the sets appear. Check `ep3/tools/NOTES_sprites.md` for the cut log.

## The quality bar (Ellis, Dec 1)
Ellis on the ch 4-5 preview: "this last preview looks really good! I think we need that level of detail on all."
Watch `C:\15minhistory_renders\ep3\previews\ch45\ch45_animatic.mp4` and its contact sheet before you build. What makes
it work, and what every scene needs:
- **Close, readable subjects.** The porters on the hull fill the frame; the stoker is big against the boiler.
- **Built-up surfaces:** rivets, plate seams, stone courses, wood grain in flat facets, weathering, stains, coal dust.
- **Layered depth:** foreground props (rail, coal heap, gun barrels), the subject, then the background in haze.
- **Life in every shot:** smoke, sparks, gulls, water, a passing boat.
- **Strong light and colour.** No flat grey blocks filling the frame, and no thin bands of city on the horizon (the ch 3
  round 1 Manila shots were rejected for this).

## The motion bar (Ellis, Dec 1)
Ellis on the first-pass previews: "I see a lot of issues with the previews. Movements, handing paper around... lots of
issues." Detail in a still isn't enough: **watch your own motion previews frame by frame** and fix what a viewer would
see as wrong. Check each of these in every shot:
- **Hand-offs and props** (a leaflet passed along a row, a basket up a chain, a rope pulled, a flag raised):
  - The object travels a continuous path from hand to hand. It's held by a hand at every frame.
  - Both people's poses are timed to it: reach, grip, release.
  - No floating, no teleporting, no object passing through a body. No detached 3D forearms that read as fake.
  - If the sprites lack the poses, list the poses needed and stage the action so it reads without them (closer on the
    object, or a cut on the hand-off). Never fake it badly.
- **Walking:**
  - Feet don't slide: the step rate matches ground speed.
  - Use walk kits that alternate legs (check `SPRITES_EP3_STATUS.md`).
  - No gliding stills. No popping between facings.
  - Figures face where they're going.
- **Crowds:** not everyone moving in sync. Stagger the timing, vary the poses, and give a few figures individual actions.
- **Cards:** never edge-on to the lens. No visible flips. Scale stays consistent between a figure's cells.
- **Cameras:** eased, with no jerks at cuts. Nothing clips through the lens.
- **Report honestly:** list every motion problem you see that you couldn't fix.

## The look (v2, Dec 1)
The look-dev audit (`ep3/LOOKDEV_AUDIT.md`, A/B sheets in `C:\15minhistory_renders\ep3\previews\lookdev\`) is adopted:
load `ep3/blender/look_v2.py` **before** `render/cards_hook.py` with `LOOK_V2=all`. It sets these switches: `cardlight`
(the cards take the scene light), `grade`, `levels`, `rim` and `contact`. Don't add per-scene card `EMIT`/`SHADE` hacks.
Set `key` and `fgdark` per shot only, if a shot needs them. A dark interior figure may need a real lamp on it. Read
`ep3/blender/NOTES_lookdev.md`. Crowds cost about 2.5x per frame, so budget for it.

## How to build
1. **The set,** from the plates and the facts. Use the series look: soft-lit low-poly diorama, flat shading, the muted
   palette. Accuracy notes in the shot plan win over the plates (a plate may be wrong; the log says where).
2. **The cameras,** exactly per the shot plan, each move landing its beat on its VO line:
   - a rig plus a DOF aim empty, Bezier easing, no dead stops, motion blur;
   - a soft foreground layer in every shot; no near-lens blockers; no grey full-frame fills;
   - cut on motion;
   - write `ep3/blender/<scene>_edit.py` with the VO-timed shot lengths (178 wpm plus holds, 1 s handles).
3. **Life:** wind, smoke, birds and water as the plan says; people on twos (stepped to 12 fps).
4. **No violence on screen,** ever: aftermath and distance only, as the script says.

## Renders
- **Stills first:** the first and last frame of every shot at 50%, one contact sheet. Check it critically against the
  plates and the plan. Do one fix round.
- **Then motion previews** at 50%, 24 fps, plus a rough scene animatic in shot order.
- **Storage:**
  - Frames go to `tests/ep3_preview/<scene>/` (git-ignored, on C:). Keep them until the mp4s pass ffprobe.
  - mp4s go to `C:\15minhistory_renders\ep3\previews\<scene>\`.
  - **Never touch the D: drive.**
  - C: has about 65 GB free. Delete your frame folders once the mp4s are verified.
- Blender 4.1: `C:/Users/ellis/Downloads/blender-4.1.1-windows-x64/blender-4.1.1-windows-x64/blender.exe`, run like
  kawit.py. Before each run, check `tasklist | grep -i blender`. If one is running (the cutting pass's tester may use it),
  wait (sleep 30 and recheck). Background long renders and wait; don't poll in a tight loop.
- Keep a progress log in `ep3/blender/NOTES_<scene>.md` so a stop can be resumed. Keep your own context small.

## Report (under 300 words)
- What's built.
- The contact sheet, preview and animatic paths.
- Render times.
- Missing sprites.
- What still looks weak.
