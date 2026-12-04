# Ep 3 sound (ambience + sfx): progress log

Agent: sound pass (Dec 2). Plan: `../SOUND_EP3.md`. Library: `../sfx/` (+ `SFX_MANIFEST.md`), made by `sfx_gen3.py`.
Beds/spots/hits: `sfx_bed3.py`. Never D:. Nothing committed. The API key is read inside sfx_gen3.py and never printed.

## Log
- Read: PRODUCTION_PLAYBOOK section 6, ep2/tools/sfx_bed.py + sfx_gen.py + draft_cut.py build_audio (numpy bed loop,
  envelope duck, phone check), SCRIPT.md `>` notes, all *_SHOTS.md "Light, life, sound" columns, the render repo's
  NOTES_*.md and *_edit.py beat tables (clip-time beats), the cold-open master clock (coldopen_edit.py + r5 strikes.txt)
  and the ch 10 B4 strike solve (balangiga.py: first strike on render frame 232 + 24 handle).
- Ep 1 has no sfx library (checked ep1/); reuse comes from ep2/sfx only.
- The rough cut's shot list `ep3_roughcut_v1_shots.csv` already exists (out_in/out_out/source/src_in per row), so
  sfx_bed3.py keys everything off that CSV (no import of draft_cut3.py, which the cut agent owns).
- Coordinator note (Ellis, water): Ep 1/2 water sounded "too close and splashy ... a bathtub". Every Ep 3 water bed is
  regenerated (no Ep 2 water reused) and post-processed in sfx_gen3.py `water()`: 2 takes joined into a 52 s loop,
  low-pass 5.5 kHz, slow swell + filter LFOs, stereo drift, a short outdoor reflection.
- Generated 39 sounds (sfx_gen3.py LIB) + 3 water beds (2 takes each); copied 15 Ep 2 sounds (REUSE). Level/silence
  scan of every file: re-rolled belfry_wind (57 % near-silent, -64 LUFS), broom_sweep, senate_chamber, zone_dusk
  (one loud event over a -56 dB floor). Water takes re-rolled by spectral centroid + splash score: bay take 1 (a 134 Hz
  rumble), beach take 2 (a 103 Hz rumble, then a 2.2 kHz splashy take, score 31). Kept takes score 11-15 (Ep 2's
  harbor_night_loop scores 22.6, hills_surf 14.9 with 4.5 % >4 kHz: neither reused). Nobody has listened yet.
- sfx_bed3.py: rows from the CSV, beds per 3D row (merged runs, 0.4 s fades, a 3D mask), SPLIT (ch8_bv at the flash,
  kawit_k4 at find_bay), spots by clip time, DIPS (N3 crickets stop), HITS: cold-open bell on the master clock (49
  strikes incl. the cut to black, sides pitch-alternated, tails cut 1.2 s after the next strike), ch 10 B4 from mp4 frame
  256 carried through B5 to the black, the map strike, N4 rifle (1.80 s), SH1 coal throw (2.08 s), the opening sting.
- Mix rounds on ep3_roughcut_v1.mp4 (narration -18.1 LUFS): beds at voice-15 -> phone gap 24 dB (too faint): raised to
  voice-13 (-31.1 LUFS), duck 4 dB; loop spikes levelled (sfx/lev/); crowd beds -2/-3 (speech masks speech); the Kawit
  cheer +3 -> -5; the bell was 3 dB OVER the voice in the phone band -> close -30 / far -33 / ch 10 -34.5 LUFS, duck 3 dB
  (now ~5 dB under before the duck). Verified: no ambience on any non-3D row (0 leaks), mp4 video stream copied
  (1163.5 s h264), audio 1163.57 s AAC 192k.
- Outputs (C:\15minhistory_renders\ep3\previews\cut\): ep3_roughcut_v1_amb.mp4 (-18.4 LUFS), ep3_amb_stem_v1.wav (beds +
  spots, pre-duck, -32.0 LUFS gated), ep3_hits_stem_v1.wav (synced hits, pre-duck), ep3_amb_phonecheck_v1.txt.
  draft_cut3.py untouched. To re-run after a new cut: `python -X utf8 tools/sfx_bed3.py all v2` (reads the v2 CSV).
- Open: the Kawit march (music, Ellis); ch 15 opener has no shot; spot times for lower10's knock / ch12_lower's bump are
  placed by eye; ch 10 map strike placed on the cut into ex_samar_dive (a proposal).
