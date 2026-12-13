# Ep 4 finishing brief (Dec 12, 2026)

Goal: a finished, QA'd Ep 4. Every agent reads this page first. P = `C:\15minhistorystyle\projects\American_Imperialism`.
Repo = `C:\Imperialism-Video\.claude\worktrees\episode-4-imperialism-efb156`.

## 1. Decisions (settled; do not re-ask)
- Locks: the *Ancon* is LOWERED at Miraflores (the fact). Panama's flag goes up at the locks in ONE 1999 shot, at noon. No U.S. lowering shot.
- SET 10: pink dusk at Bizoton's jetty. SET 3: keep the searchlight. SET 8: afternoon wave, smoke honest.
- SET 6b: the battleships fire the salute as they pass the *Mayflower*; Magellan shot on "still no canal". Sailors in winter blues. No snow.
- SET 9: include the 10th Cavalry trooper if the sprite is clean (one rider on that sheet is oversized: rescale or skip it). JN-3 rudder plain (no star). The flier sprite came out in the wrong style: recolour/simplify, or show the pilot as a small dark silhouette.
- SET 1: *Oregon* white and buff; backlit first shot; high final rise; binocular raise stays.
- `ex_route_vs_horn` (silent 7.4 s) stays after "sixty-six days."
- 2D colours as built. Veracruz counters as an overlay on SET 8's empty waterfront. Locks cross-section insert stays if the pace allows.
- Cold open staging as in script draft 2 (nobody is pushed out; hand-over, doors shut).
- Music: only cues we already own (P\ep2\music, P\ep3\music\imp3 music, and any Ep 1 cues on disk). No music under Dottin or Peralte.

## 2. Standing rules
- Builder rules: `scenes/BUILD_BRIEF_EP4_v2.md`. The bar is ch 4-5 of Ep 3 (`C:\15minhistory_renders\ep3\previews\ch45\ch45_contact.jpg`).
- One Blender at a time through `C:\15minhistory_renders\ep4\BLENDER.lock` (atomic create; copy `ep4/tools/set06.sh`). Four builders share it: hold it per shot or per stills batch, not for a whole set; release it on every exit path; write your set name and PID in it. Never delete another agent's lock unless its PID is dead and no blender.exe runs. Check Blender through PowerShell Get-CimInstance, never tasklist. Never edit a .sh while an instance of it is running.
- Run long renders in the background and wait for the notification. No polling loops.
- DISK: only ~20 GB free on C:. Frames for one clip at a time; delete them as soon as ffprobe confirms the mp4. Stop and report under 8 GB free. Delete only files you made.
- Never D:, no git commands, no commits. Never print keys. Do not edit shared kits (`render/cards_hook.py`, `look_v2.py`, `set11_kit.py`, `vehicles_kit.py`): override in your own file.
- Usage: check get_usage at each milestone. Stop at 70 % weekly (all models), state saved. If the 5-hour window passes 90 %, save state and end your turn with the resume line.
- Resume line in `scenes/<set>_STATUS.md` after every step; decisions and "Still open" in the repo's `ep4/blender/NOTES_<set>.md`.

## 3. Review and finals
- When a set's stills are through your own fix round, SendMessage to "main" with the contact sheet path and carry on (motion, then the next set's code). Fix anything main sends back.
- Motion previews: 50 %, 24 fps. Look at the mp4 itself on consecutive-frame strips, not only sampled frames.
- Each set ships `ep4/tools/<set>_final.sh` that renders every shot at 1920x1080 to `C:\15minhistory_renders\ep4\finals\<clip>_1080.mp4` (H.264 crf 15, yuv420p, 24 fps), resumable, one clip's frames at a time. Do not run it: finals start only after main approves the cut.
- Clip handles: 1 s each side of the spec's body timing. Record clip name, body in/out and the chapter time it covers in `P\ep4\build\clips3d.md` (append your own set's rows only).
