# Ep 4 cut: status (the edit / music / sound agent)
**Resume line:** "Continue the Ep 4 edit: read ep4/build/CUT_STATUS.md and ep4/SOUND_EP4.md, look for new clips under C:\15minhistory_renders\ep4\previews, then run the four commands below for the next version number (v3) and do QA."

```
cd C:\15minhistorystyle\projects\American_Imperialism\ep4\tools
python -X utf8 draft_cut4.py v3                  picture + voices (add "plan" for timing only, "clean" to drop the work folder)
python -X utf8 sfx_bed4.py stem v3 --slates      ambience + hits (drop --slates once no slates are left)
python -X utf8 mix4.py v3                        music, clicks, duck, master, phone copy, report
python -X utf8 audio_qa4.py v3 ; python -X utf8 read_qa4.py v3
```

## How new 3D clips drop in
`C3D()` takes the newest file named `s07_01.mp4`, `set07_s07_01.mp4` or `..._r2.mp4` anywhere under `previews/` (not `cut/`, not an `/r3/` folder). No table edit needed.
Check after each: the "holds its last frame" notes in the shots csv (clip shorter than its slot), and the `SPOTS` times in sfx_bed4.py.
`s07_02` joins the cut by itself when it lands. `s08_02`, `s11_03b` and `s04_04` are not in the cut (trimmed).

## Rules built into the cut (v2)
- A held 2D card gives its last 0.3-1.2 s to the next narration line (`JCUT`): the voice returns while the card is still up. No text gets less than its reading time (`read_qa4.py`).
- Never trim: narration, testimony, ch 11, the answer, the last Declaration line, ex_route_vs_horn (7.4 s), the silence round the locks and after Dottin.

## Dec 12 changes to pieces built by others
- ex_maps_b4.py: cropped / covered sea names removed on ten maps; DAY counter gives way to 66 DAYS; city names inside the safe box; a few cards moved. Backup `build/ex_maps_b4_pre_dec12.py.bak`.
- ex_maps4.py: Haiti's outline no longer colours Cuba's eastern tip.
- desk_ep4.py: mosquito cards (covered / screened / emptied), Butler order layout, dark ink on coral cards, three presidents on the desk from frame 0. desk_kit4.py: handwriting on orange is dark ink (teal did not read); backup `build/desk_kit4_pre_dec12.py.bak`.
- terms_ep4.py: the term is up at frame 0 (it sat blank 0.6 s). ex_diag4.py: badges_return4 shows four empty places; customs house label leaves before the money strip.
- New: decl_ep4.py (8 Declaration pieces + ledger4), overlays_ep4.py, sub_button4.py.

## v2 (Dec 12): 16:51, QA pass 1 done
- `previews/cut/ep4_roughcut_v2.mp4`. Slates left: s02_01-03, s03_01-03, s6b_01-04, s09_01-04 (14). Landed and in: sets 1, 4, 5, 6, 7, 8 (01, 03), 10, 11.
- Not done: nobody has listened to it; 1080p; end-card layout against YouTube's elements; spot times on slate shots; s04_01 blast timing once its new render lands.

## v3 (Dec 12): 17:04, QA pass 2 done
- `previews/cut/ep4_roughcut_v3.mp4`. Only SET 9 is still slates (s09_01-04). SET 1 r4, SET 4 r5 (s05_02 r4), SET 6 r2 are in.
- Done in v3: holds the 3D agents asked for in clips3d.md, locks order 01-02-04-03 with a 7.5 s silent hold, storm 8 s, s06_07 lands on "Panama.".
- Fixed: the Ledger handwriting is now one dark-teal ink with no outline; desk_come_back uses the empty-chamber frame (the shut doors were nearly black); Butler's portrait is clear of the commander card.
- Effects re-timed: bow plunge, Culebra blasts (s04_01 + s04_03), salute guns (s6b_01, s6b_02), ship's bell on s03_03. There is no searchlight sound in the library (not generated). The flag rope is a continuous bed, so it is not timed.
- s04_05 (the worker and the train) stays under the Dottin line, not in the Culebra run: no other clip covers that line.

## Master v1 (Dec 13)
- v4 = v3 with SET 9 finals in place of the slates (s09 rows 11:33.59-11:45.12); s09_03 biplane_pass re-timed to 1.4 s.
- Built by: `draft_cut4.py v4 master`, `sfx_bed4.py stem v4 master`, `mix4.py v4 master`. Outputs renamed to C:\15minhistory_renders\ep4\master\ep4_master_v1*.
- ep4_master_v1.mp4: H.264 High, yuv420p, 1920x1080, 24 fps, 1024.0 s (17:04), AAC 320k. EDL end 17:03.94.
- QA (master_qa4.py): all 52 3D rows from finals/, none soft, none unlike the preview. Black only where intended (0:00, 12:51.67, 13:50.04, 14:56.71). Duplicate-frame flags are static holds (map pieces, set 11 still ends), not doubled frames.
- Loudness -14.2 LUFS, true peak -1.6 dBTP, LRA 5.9.

## Master v2 (Dec 13): the YouTube upload, sound fixes only
- Picture stream copied from master v1 (`draft_cut4.py v4 master voice` rebuilds the narration on the v1 picture), then `sfx_bed4.py stem v4 master`, `mix4.py v4 master nophone`; renamed to ep4_master_v2*.
- Gate Open head -8 dB (mix4 GAIN); The Question fades in over 1.2 s; mosquito_pass_spot on desk_mosquito (-34 LUFS, 0.3 s fades, 5:49.98-5:56.95);
  Peralte out of the room tone: air_floor_loop (synthesized pink noise, 120 Hz-1.2 kHz) at room tone -20 dB under desk/quote, the comic on its own bed, nothing on the black after it; a bed after a black starts on its cut.
- QA: same picture checks as v1; -14.2 LUFS, true peak -1.8 dBTP. Digital silence only in the comic's own bed gaps (14:36.78, 14:42.79 for 1.4 s) and 14:55.91-14:57.46.
