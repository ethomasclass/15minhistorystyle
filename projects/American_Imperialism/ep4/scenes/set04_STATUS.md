# SET 4/5 status (Culebra Cut + pay car + the two towns)

Dec 4, 2026. Spec: `set04_culebra_BUILDSPEC.md`. Log: repo `ep4/blender/NOTES_set04.md`.

| Step | State |
|---|---|
| 1. Spec | done |
| 2. Sprites | done: `c_ep4_canal_worker` (22 cells + ea4-6 leg_guide, head_fix 6.73 -> 7.3 heads), `c_ep4_goldroll_k` (11), `c_ep4_goldroll_f` (11, head_fix 6.69 -> 7.31); anchors written; tester run |
| 3. Set build | done (first build + one fix round), `ep4/blender/set04_culebra.py` |
| 4. Stills | r1, r2, r3 (polish) contact sheets in `C:\15minhistory_renders\ep4\previews\set04\` |
minhistory_renders\ep4\previews\set04\` |
minhistory_renders\ep4\previews\set04\` |
| 5. Motion | done: 8 polish-round mp4s (ffprobe frame counts match) + `set04_animatic.mp4` (67 s); frames deleted. Waiting for Ellis / the coordinator |

## Round 4 state (stopped at 21:35 UTC Dec 4 for the 22:00 hard stop)
- Done: r4 code (`ep4/blender/set04_r4.py`: rebuilt 4-4-0 engine + tender, flats, shovel platforms, soft dust cards,
  new cameras, slide event, blast, pay-car gold light and window spill, dusk towns); stills r4 contact
  `C:\15minhistory_renders\ep4\previews\set04\set04_contact_r4.jpg`; s04_02 camera taken out of the flat car (checked
  on a still); runner `ep4/tools/set04.sh` takes `C:\15minhistory_renders\ep4\BLENDER.lock` (noclobber) and removes it.
- Done after the look audit, NOT yet rendered: the Cut sun moved to 195 / 30 degrees with a cool fill and a rim
  (`setup_cut`, `fill_rim`); s04_05 keeps the 288 / 19 sun; dusk towns lifted (sun 6 degrees, brighter sky, fill).
- Done, NOT yet rendered: canal round 2 art cut: `c_ep4_canal_worker_b` (14 cells, envelope), `c_ep4_canal_worker_c`
  (14 cells, head_fix 6.65 -> 7.27, leaning on a shovel, coins), pick cells `pe1-3` in `c_ep4_canal_worker` and all
  seven variants; anchors written; `stander` mixes B / C into every standing crowd (envelopes in the pay line),
  `worker_loop` uses the pick cells.
- The r3 mp4s are in `previews\set04\r3\`; there are NO r4 mp4s yet.

## Resume (exact)
1. `cd C:\Imperialism-Video\.claude\worktrees\episode-4-imperialism-efb156`
2. Stills r4b: `SAMPLES=32 ROUND=r4b CONTACT=C:/15minhistory_renders/ep4/previews/set04/set04_contact_r4b.jpg sh ep4/tools/set04_stills.sh`
3. Values: `python ep4/tools/set04_values.py tests/ep4_preview/set04/stills` (target range >= 0.55; r4 Cut shots were
   0.27-0.44, s04_05 0.55-0.60, s05_01 0.57-0.59, towns 0.30-0.46). Look at the contact (new art heads, B / C in the
   line, the pick in the Cut), one fix round if needed.
4. Motion: `SAMPLES=24 sh ep4/tools/set04_moves.sh`, then `ANIM=set04_animatic_r4.mp4 python ep4/blender/animatic_set04.py`.
5. Delete `tests/ep4_preview/set04/stills/*.png` after.

## Dec 7 session (r4b -> r4d fix round)
- r4b stills rendered (`set04_contact_r4b.jpg`): Cut shots hazy and flat (range 0.37-0.47, shade at 0.30), shovel a red box.
- Fix round in `set04_r4.py` (end of file, "r4c fix round"): Cut haze 0.0055 -> 0.0022, floor dust 0.008 -> 0.0045, fill
  0.9 -> 0.22, sun 5.8 -> 7.4, sky strength 0.75 -> 0.52; shovel rebuilt for silhouette (dark green boarded house,
  battens, cream fascia and window frames, arched roof, taller capped stack, fish-belly boom truss); s04_03 camera 5 m
  closer (diggers over 1/3 of frame). Camera clearance check added (`ep4/blender/preflight_cam.py`, prints `SET04 CLEAR`).
- Contacts: `set04_contact_r4c.jpg`, `set04_contact_r4d.jpg` (the final stills round).
- RESUME: if r4d values pass, motion: `SAMPLES=24 sh ep4/tools/set04_moves.sh`, then
  `ANIM=set04_animatic_r4.mp4 python ep4/blender/animatic_set04.py`; delete `tests/ep4_preview/set04/stills/*.png`.
- Dec 7, later: r4d stills final (`set04_contact_r4d.jpg`), notes and pre-flight in NOTES_set04.md. Motion running:
  `sh ep4/tools/set04_moves.sh` then the animatic (log `tests/ep4_preview/set04/moves_r4.log`). RESUME: rerun
  `SHOTS="<missing>" SAMPLES=24 sh ep4/tools/set04_moves.sh` for any mp4 missing in `previews\set04\`, then
  `ANIM=set04_animatic_r4.mp4 python ep4/blender/animatic_set04.py`.
- Dec 7 ~21:30: Ellis's cap for tonight is 38 % weekly (all models), not 78 %. At 32 % now. Motion chains are running detached (they use no usage); at 38 % let the running render finish, check BLENDER.lock is released, report.
- Dec 7 23:xx: SET 4/5 motion r4 DONE (8 mp4s + set04_animatic_r4.mp4, frames deleted). Weekly usage 35-36 % (cap tonight 38 %). Next: Ellis's review; open items in NOTES_set04 'Still open after r4d'.

## Round 5 (Dec 12; resume here)
- Code: `ep4/blender/set04_r5.py` (exec'd after r4), re-timed `set04_edit.py`, `tools/set04_moves.sh` (SUF=_r5), `tools/set04_final.sh` (do not run), animatic with the ch 5 voice.
- RESUME: stills `ROUND=r5 CONTACT=C:/15minhistory_renders/ep4/previews/set04/set04_contact_r5.jpg sh ep4/tools/set04_stills.sh`, look, fix, then `SHOTS="..." SUF=_r5 sh ep4/tools/set04_moves.sh` for any `set04_<shot>_r5.mp4` missing.
- r5 stills through two fix rounds (all ranges >= 0.55, contact r5). Motion r5 running, log tests/ep4_preview/set04/moves_r5.log.
- Dec 12: merge_static() in set04_r5.py cut a frame from ~10 s to ~2 s; partial cards now hide outside their frames. Motion r5 running.
- Dec 12, 20:15: STOPPED, 5-hour window at 100 % (weekly 33 %). r5 mp4s made: s04_03, s04_04, s04_05, s05_03. s04_03 and s04_04 strips looked at; s04_05 (new version) and s05_03 NOT looked at.
  NOT made: s05_01, s04_02, s04_01, animatic r5. Stills contact r5 is OLDER than the last code (blast, digger in 05, damp patches, card hiding, merge).
- RESUME: `cd R; SHOTS="s05_01 s04_02 s04_01" sh ep4/tools/set04_moves.sh > tests/ep4_preview/set04/moves_r5.log 2>&1`; strips of 05, s05_03, s05_01, 02, 01; new first/last stills, set04_values.py, contact r5;
  `python ep4/blender/animatic_set04.py`; add value numbers and "Still open" to NOTES_set04.md round 5; delete stills pngs.
- Dec 12 21:20: resumed; s05_03 ends on the bungalows (camera at 4.6 s body, real porch stairs). Motion run: s05_03 s05_01 s04_02 s04_01.
- Dec 12 21:50: r5 DONE. All 7 r5 mp4s (s05_02 keeps r4), animatic r5 58.6 s, contact r5 from the final code, values in NOTES_set04.md. Finals (set04_final.sh) wait for main's approval of the cut.
