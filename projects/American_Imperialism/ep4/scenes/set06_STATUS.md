# SET 6 status (Miraflores Locks, 1914 and 1999)

Dec 4, 2026, stopped at the 22:00 UTC hard stop. Spec: `set06_locks_BUILDSPEC.md`. Log: repo `ep4/blender/NOTES_set06.md`.

| Step | State |
|---|---|
| 1. Spec | done. Facts checked; the coordinator's fact check applied (Panama's flag up at noon Dec 31, 1999; the U.S. flag down Dec 30). Open: Q1 (rise or fall in 1914), Q2 (locks or the Administration Building for 1999) |
| 2. Sprites | done: `c_ep4_official1999` (T1-T3, 9 cells, head_fix 7.6 heads), `c_ep4_sailor1999` (P1, cut, unused after the fact check), `c_ep4_panama1999` (P2); anchors + halyard fists + stand=pa2 by `ep4/tools/set06_anchors.py`. The P-only sets have no head_fix number (no front stand cell): check by eye on the first still. 1914 crews reuse canal_worker (+ v1-v7) and goldroll k / f |
| 3. Set build | code written, **never run** (the other agent's Blender ran all session): `ep4/blender/set06_locks.py` (all 7 shots), `set06_edit.py`; textures done (`ep4/tools/set06_textures.py` -> `ep4/blender/assets/set06/`) |
| 4. Stills | not started |
| 5. Motion | not started |

## Exact resume point
1. The first test still (expect a few Python errors on the first run; the log is the guide):
   `OUTD=tests/ep4_preview/set06/test FRAMES=60 SAMPLES=8 sh ep4/tools/set06.sh s06_01 still 25`
   then `grep -E "SET06|Error|Traceback" tests/ep4_preview/set06/test/logs/s06_01_still.log`.
   The runner takes `C:/15minhistory_renders/ep4/BLENDER.lock` atomically (noclobber), also waits for any running
   blender.exe, and removes the lock on exit. If a killed run leaves a stale lock containing `set06`, delete it.
2. Fix, then one still of every shot (s06_02 ... s06_07; s06_06 / 07 are the 1999 noon shots).
3. Pre-flight (BUILD_BRIEF_EP4_v2 section 6: orientation, silhouettes of the Ancon / GE mule / Mitsubishi mule /
   container ship / gates, value range >= 0.55, lit side, camera clearance, heads) into NOTES_set06.md.
4. `SAMPLES=32 sh ep4/tools/set06_stills.sh` -> `C:\15minhistory_renders\ep4\previews\set06\set06_contact_r1.jpg`;
   compare with `set11_contact_r3.jpg`; one fix round; coordinator review; then `sh ep4/tools/set06_moves.sh` and
   `python ep4/blender/animatic_set06.py`; delete the `tests/ep4_preview/set06/` frames once the mp4s pass ffprobe.

## Known risks in the untested code (check first)
- Smoke is built from volume blobs. The brief prefers soft camera-facing cards (`smat` / `softpuff` in `set04_r4.py`):
  swap to cards if the blobs read as balls or fog.
- The heights of the ridges and hills against the cameras in s06_05 / s06_06 (the cameras sit at ground_h + an offset).
- The container material has a stray unused ObjectInfo / SeparateXYZ pair (harmless).

## Flow needs
None blocking (nice to have: 1914 passengers at a rail, a line-handler casting, a folded-flag cell).

Weekly usage: 77 % at 21:05 UTC (it resets at 22:00 UTC).

## First test still (21:48 UTC, 25 %, 8 samples): `tests/ep4_preview/set06/test/set06_s06_01_f060.png`
The script runs clean (192 frames, 12 cards, 928 objects, no errors). The frame is wrong: the camera at (-47.5, -146) sits
11 m behind the forward GE mule on the west track, so the mule fills the frame and hides the Ancon; the bull-wheel pit
fills the foreground. Fix first: move the s06_01 camera off the track (e.g. x -51, z 2.5) or put the forward mules
further ahead (mule_lead), then re-check. The mule reads as a boxy grey block (it needs a stronger silhouette: hood
slopes, cab overhang, darker paint). Sky, haze, ridges, palms, dress flags and lamp posts render.

## Dec 7 session (first stills, fix round)
- Fixed the test still: s06_01 camera moved off the track to the coping edge (-43.75, -141.5), forward mules 8 m ahead
  of the bow, bull wheels moved clear of the towing tracks; the 1914 GE mule rebuilt (two end cabs with arched roofs,
  low machinery deck with the windlass, red buffer beams, slate-blue paint); the 1999 mule rebuilt (raked cabs, low
  deck, yellow rails and buffers). Haze boxes widened (their edges showed as a band in the sky); cloud z-fight fixed.
- New cameras: s06_02 up-chamber (clear of the wheel), s06_03 from upstream on the centre wall over the bull wheel,
  s06_04 on the centre approach wall (old one was inside the bank), s06_05 over the west wall, s06_06 from the centre
  approach wall (bow three-quarter, mule close), s06_07 out of the control-house plinth, tilt from the puller to the truck.
- Test contacts: `C:\15minhistory_renders\ep4\previews\set06\set06_contact_r0.jpg`, `r0b`, `r0c`.
- RESUME: `SAMPLES=32 ROUND=r1 sh ep4/tools/set06_stills.sh` -> `set06_contact_r1.jpg`; values
  `python ep4/tools/set04_values.py tests/ep4_preview/set06/stills`; pre-flight into NOTES_set06.md; then
  `sh ep4/tools/set06_moves.sh`, `python ep4/blender/animatic_set06.py`.
- Defaults built, Ellis has NOT answered: DIR=down (the Ancon lowered); Panama's flag raised at the locks' centre wall
  at noon (not Balboa); one 1999 raising shot only (no Dec 30 lowering shot).
- Dec 7, later: stills r1 done (`set06_contact_r1.jpg`), pre-flight in NOTES_set06.md, values 0.62-0.82. Motion running:
  `sh ep4/tools/set06_moves.sh` then `ANIM=set06_animatic_r1.mp4 python ep4/blender/animatic_set06.py`
  (log `tests/ep4_preview/set06/moves_r1.log`). RESUME: if mp4s are missing in `previews\set06\`, rerun
  `SHOTS="<missing>" sh ep4/tools/set06_moves.sh` (it skips frames already rendered), then the animatic.
- Dec 7 ~21:30: Ellis's cap for tonight is 38 % weekly (all models), not 78 %. At 32 % now. Motion chains are running detached (they use no usage); at 38 % let the running render finish, check BLENDER.lock is released, report.
- Dec 7 22:30: SET 6 motion r1 DONE (7 mp4s + set06_animatic_r1.mp4, frames deleted). Next: Ellis's answers (Q1, Q2, two-shot 1999), then a polish round from NOTES_set06 'Still open' and 'Weak in motion'.

## Dec 12: r2 (agent set06 r2)
- Loco research done. GE 1914 unit = a box-sided riveted hull 9.8 x 2.44 x 3.05 m, underside rising at both ends, plain flat-roofed cabs at the extreme ends (2 square windows per face, light frames), rounded hoods beside them, a horizontal (vertical-axis) round windlass drum at top centre, 4 wheels nearly hidden, dark paint, "U.S. / 6xx" lettering. Sources: commons FMIB_38372 (Hallen 1913), hmdb.org m=132905 (no. 662), canalmuseum.com/100years/20.jpg, czbrats.com/Builders/towingloc.htm.
- The 1999 mule was ALSO wrong: commons File:Panama_Canal_mule.jpg (photographed Jan 2, 2000) = ONE raised cab at the CENTRE, long low louvred hoods each side, grey-olive body, blue-grey truck frame, red boxes, yellow buffers.
- Next: ep4/blender/set06_r2.py (exec'd by set06_locks.py).
- r2 code written: set06_r2.py (execs set06_kit.py, set06_mules.py, set06_shots2.py), BODY re-timed in set06_edit.py. Test stills: OUTD=tests/ep4_preview/set06/t2 SAMPLES=8 sh ep4/tools/set06_batch.sh 35 s06_01 ...
- t2 test stills OK (medians 0.31-0.46). Running stills r2: OUTD=tests/ep4_preview/set06/stills_r2 SAMPLES=32 ROUND=r2 CONTACT=C:/15minhistory_renders/ep4/previews/set06/set06_contact_r2.jpg sh ep4/tools/set06_stills.sh
- stills r2 pass 1 looked at: fixes (07 ship further south + lens 35->42, 03 Ancon out of frame, coping lighter for 02's range, far ridges less pale/striped). Re-running stills r2.
- stills r2 done + sent to main. Motion r2 running: SUF=_r2 sh ep4/tools/set06_moves.sh (log tests/ep4_preview/set06/moves_r2.log); then SUF=_r2 ANIM=set06_animatic_r2.mp4 python ep4/blender/animatic_set06.py
- coordinator fixes (sky/clouds clip_end, container hull dress, far ridges green) in set06_r2.py r2b section; 07 re-aimed north with a cloud behind the flag. Re-running stills r2.
- r2b fixes done, stills r2 final (contact set06_contact_r2.jpg). Motion r2 running all 7: SUF=_r2 sh ep4/tools/set06_moves.sh (log tests/ep4_preview/set06/moves_r2.log)
- NOTES r2 + clips3d rows appended; waiting on motion r2
- DONE r2: motion r2 all 7 (counts match), animatic_r2 43.0 s, NOTES r2, clips3d rows, set06_final.sh (not run). Next: final render via set06_final.sh when the coordinator says.
