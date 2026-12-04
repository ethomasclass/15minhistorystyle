# Brief for the scene planners (Opus; was Fable until Dec 2)

Dec 1, 2026. You write the **build spec** for one Ep 3 scene. An Opus agent will build and render it in Blender from your
spec, and a reviewer will check the result against it. You do **not** run Blender or edit render code. Your value
is judgement: staging, cinematography, what will read and what will look fake.

## Read
- `BUILD_BRIEF.md` (this folder): how builders work, **the quality bar** and **the motion bar**. Look at the approved
  reference `C:\15minhistory_renders\ep3\previews\ch45\ch45_contact.jpg` (and frames from `ch45_animatic.mp4`).
- Your scene's `<scene>_SHOTS.md`, `<scene>_LOG.md` (incl. any "Main-session review" / "Ellis's note" sections),
  `..\research_v2\FACTS_<scene>.md`, the plates in `..\flow\in\<scene>\`, the script chapter in `..\script\SCRIPT.md`,
  `..\TRANSITIONS.md` if a transition lands in your scene.
- The narration timings: `..\public\audio\chNN_*.words.json` (word-level times of the recorded narration) and
  `..\script\VOICE_SLOTS.md` (testimony gaps). Time shots to the real recorded lines, not the 178 wpm estimate.
- Sprites: render repo `C:\Imperialism-Video\.claude\worktrees\american-imperialism-ep3-plan-068eb9\ep3\tools\SPRITES_EP3_STATUS.md`
  (cells, drawn bearings, walks that alternate, poses) and the coverage sheets in
  `tests\ep3_preview\sprite_test\c_<set>_coverage.jpg`. **Look at the coverage sheets**: you can only stage what's drawn.
  New pose sheets may be listed in `TOPUPS_R2_LOG.md` / `TOPUPS_R3_LOG.md` (not cut yet).
- Existing code to build on: `ep3/blender/` in the render repo (`ch45.py` is the best example; `kawit.py`,
  `balangiga.py`, `ch67.py`), and what's already built for your scene, if anything, with its previews in
  `C:\15minhistory_renders\ep3\previews\<scene>\`.

## Write `<scene>_BUILDSPEC.md` (this folder)
1. **Intent:** what the viewer must feel and understand in this scene, in three lines.
2. **The set,** piece by piece: dimensions in metres, materials and surface treatment (what makes each surface rich:
   courses, planks, rivets, wear), the layers from foreground to horizon, light (direction, colour, shadow colour, time),
   atmosphere, life (what moves and how).
3. **Each shot:** the VO line with its start/end time from words.json, duration with handles, camera position, lens, move
   (start and end framing described so a builder can't misread it), focus pulls, the soft foreground element, what
   crosses frame. A small top-down ASCII sketch where blocking is complex.
4. **Staging every action precisely** (this is where first passes failed): for each hand-off, walk, pose change or prop
   action give the frame-by-frame beat (who, which sprite cell at which frame, where the prop is attached, how it moves
   between hands), and how the camera hides what the sprites can't do. **No detached 3D limbs. No object floating between
   hands.** If a needed pose doesn't exist, say so and give (a) the staging that works today and (b) the Flow pose sheet to
   request (figures, bearings, hands).
5. **Crowds:** density, mix, which cells, timing offsets, the few figures with individual actions.
6. **Accuracy rules** from the facts that the builder must not break, and what from the plates to ignore.
7. **Acceptance checklist** (numbered, testable in stills or frames): the reviewer will tick these. Include every item
   of the quality bar and motion bar as it applies to this scene.
8. **Known risks** and the order to build in (stills that prove the hard parts first).

Be concrete enough that a competent builder could not build the wrong thing. Don't pad. Don't commit anything. Never
touch the D: drive.

## Report (under 200 words)
The spec's path, the three hardest staging problems and how you solved them, and the new sprite poses to request.
