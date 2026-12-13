# SET 1 status: USS Oregon in the Strait of Magellan

**Dec 7, 2026, 23:00 HST: r3 quality pass done (stills, four motion previews, animatic). Waiting on the lead / Ellis.**
Usage at stop: weekly all models 36 % (tonight's cap 38 %). r2 state (21:30): built through the animatic, 31 %.

## Done
- Scene `ep4/blender/set01_magellan.py` (four shots), strait `set01_strait.py`, ship from `vehicles_kit.oregon`.
- Stills r1 and r2, value check (all pass except s01_03 f024 P98 0.65), pre-flight, one fix round, motion, animatic.
- Log with decisions, colour numbers, pre-flight and weak points: `ep4/blender/NOTES_set01.md`.

## Outputs (C:/15minhistory_renders/ep4/previews/set01/)
`set01_contact_r1.jpg`, `set01_contact_r2.jpg`, `set01_s01_01.mp4` .. `set01_s01_04.mp4` (50 %, 24 samples),
`set01_animatic.mp4`, `set01_s01_04_outline.json` (shore outline in camera space on the last frame, for the map match).

## Waiting on Ellis (built to defaults)
1. Binocular lookout cell: none exists as a back view, so the lookout stands braced (no raise).
2. First shot three-quarter backlit (key from the west, azimuth 255).
3. Final rise 6,000 m (`RISE=<m>` to change; spec said 700 m).
Also: the lookout stands on the bridge wing, not in the fighting top; the ship is white and buff (the plate is grey).

## Resume
- Stills: `OUTD=tests/ep4_preview/set01/stills FORCE=1 FRAMES=30,103 sh ep4/tools/set01.sh s01_01 still 50`
  (set `LOCKHELD=1` only when the caller already holds `BLENDER.lock`). Moves: `sh ep4/tools/set01_moves.sh`.
  Animatic: `python ep4/blender/animatic_set01.py`.
- Next: Ellis's notes; then the weak points in NOTES ("Still weak / open"); then test the calm-weather strait for the
  Great White Fleet (`strait('summer')`, `storm_sky(calm=True)`, `Sea(state='calm')`: never run); then finals.

## r3 (Dec 7, 23:00 HST)
Outputs in `C:/15minhistory_renders/ep4/previews/set01/`: `set01_contact_r3.jpg` (frames from the motion render),
`set01_grey_r3.jpg` (grey-set lighting stills), `set01_s01_01_r3.mp4` .. `set01_s01_04_r3.mp4` (192 / 168 / 156 / 156 frames,
50 %, 24 samples), `set01_animatic_r3.mp4` (528 frames, 22 s), `set01_s01_04_outline_r3.json`.

Done: walls re-sculpted from hand-placed ridge lines with snow as a contour field; a finer storm sea with groups,
per-vertex whitecaps, wind streaks and spindrift; green water as a translucent sheet with falls off the bow; s01_04
flecks, flatter swell and the grade ease to the map palette; a fuller stokehold with the feet hidden; the lookout's
flutter, sleet and **the binocular raise at local frame 62** (Ellis, Dec 7: `c_ep4_lookout` re-cut with `pc1-pc3` from
`L_P3`, head 7.52, anchors rewritten). Details and the honest weak list: `ep4/blender/NOTES_set01.md`, "r3".

Value check: all pass except s01_02 f024 (doors shut, P98 0.52) and **s01_04 f024 (range 0.35, P98 0.54)**.
Still weak: s01_04's swell still reads as ranks and its opening is flat; even scallops along the shore from above; the
green water is small in s01_01 and the plunge itself is mostly spray; a pale foreground slab returns for ~15 frames.

Defaults now: binocular raise ON (Ellis); three-quarter backlit first shot and rise 6,000 m unchanged.

## Resume (r3)
- Stills: `OUTD=tests/ep4_preview/set01/stills FORCE=1 FRAMES=24,131 sh ep4/tools/set01.sh s01_04 still 50`; grey: add `GREY=1`.
- Motion: `sh ep4/tools/set01_moves.sh` writes `set01_<shot>.mp4` (r2 names): rename to `_r4` or copy the r3 pattern
  (`SUF=_r3 ANIM=set01_animatic_r3.mp4 python ep4/blender/animatic_set01.py`). A shot renders in 3-5 minutes.
- Next, in order: (1) s01_04: a short-crested wave field for the high view and a brighter opening; (2) re-space
  `BUTT_N / BUTT_S` by hand so the shore is not a row of teeth (then re-log the outline); (3) green water: a closer or
  longer lens moment, smooth the falls' lower edge; (4) a second rib scale on the near walls of s01_01; (5) the r2
  leftovers (TOP audit and 120 px silhouette re-run, calm-weather strait for the Great White Fleet).

## r4 (Dec 12, polish to the ch 4-5 bar) IN PROGRESS: plan (resume here if nothing below says done)
Review: s01_01 white foam slab at the bottom late (f150-190) remove; near cliffs flat planes -> second rib scale; green water
at the plunge f100-108 hardly reads. s01_04: foam in parallel ranks, coast = regular scallops, murky opening (range 0.35).
Plan (code not yet written at 01:20 UTC Dec 13):
1. strait: COAST_N/S broad capes and bays (side-aware half width `_hw(x, north)`), BUTT_N/S re-spaced by hand, sub-ribs
   in `_segs`; WAVES['storm_hi'] (3 trains at different headings, own phase warps) for s01_04, blended to 'storm' within
   200-650 m of the ship; `sea_foam(..., state=)`; hi shader: solid caps and crest glow near the lens (View Distance).
   Keep every signature (the Fleet's set06b_fleet.py execs this file in calm mode): only add keyword args.
2. magellan s01_01: foam mask between lens and ship (camera at (222,-86), slab is water 110-190 m from the lens), lower the
   near swell in that corridor + camera 2.5 m higher so the bow shows at f100-108; green sheet brighter/thicker, bow burst later.
3. outline: 120 points, write set01_s01_04_outline_r4.json and overwrite set01_s01_04_outline.json; tell main (map handoff).
4. stills r4 -> set01_contact_r4.jpg -> SendMessage main; moves `_r4`; animatic r4; ep4/tools/set01_final.sh; clips3d rows.
Also owed by this agent: SET 6 polish (not started), ep4/tools/set11_final.sh + set11 clips3d rows (not started).
SET 4/5 r5 is with subagent af3e5df253ce1e30a (see set04_STATUS.md).
- 03:50 UTC Dec 13: r4 CODE WRITTEN and tested on stills (set01_strait.py: COAST_R4 / RIBS2 flags, `_hw`, `_flute`, WAVES['storm_hi'],
  blob foam for the high view, Sea.fmask; set01_magellan.py: s01_01 foam mask + lower near swell + camera z 12.5, brighter green
  sheet, late bow burst, 151-point outline). r3 backups: scratchpad/pol/set01_*_r3.py.bak. Stills r4 running:
  `SAMPLES=32 ROUND=r4 CONTACT=.../set01_contact_r4.jpg sh ep4/tools/set01_stills.sh`. Done already: ep4/tools/set01_final.sh,
  set11_final.sh (+ set11_nframes.py), clips3d rows for s01_* and s11_*. SET 6 r2 and SET 4/5 r5 finished by subagents (their STATUS files).
- NEXT: look at contact r4, message main; `SUF`-less moves write set01_<shot>.mp4: run `sh ep4/tools/set01_moves.sh` with DST names
  renamed to _r4 afterwards (01, 03, 04 only; 02 unchanged = r3), strips, animatic `SUF=_r4 ANIM=set01_animatic_r4.mp4`,
  copy tests/.../set01_s01_04_outline.json to previews as set01_s01_04_outline.json and _r4.json, NOTES_set01.md r4 section.
- Dec 13 ~05:00 UTC: r4 DONE. Coordinator approved s01_01, s01_02, s01_03 and DROPPED s01_04 (out of set01_final.sh, clips3d.md, animatic).
  Previews: set01_contact_r4.jpg, set01_s01_01_r4.mp4 (192 f), set01_s01_03_r4.mp4 (156 f), set01_s01_02_r4.mp4 (= r3 copy, 168 f),
  set01_animatic_r4.mp4 (420 f). Frames deleted. Finals: `sh ep4/tools/set01_final.sh` (NOT run; waits for the cut's approval).
  Open: NOTES_set01.md "Still open after r4" (green sheet is brighter in s01_03 too: check it is not too neon at 100 %).
