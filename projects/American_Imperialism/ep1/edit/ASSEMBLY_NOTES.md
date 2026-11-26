# Ep 1 first assembly (Nov 24): what's in it, what isn't

The cut is `renders/ep1_assembly_720p.mp4`, 11:55 at 720p, mixed to -14 LUFS. To rebuild it, run
`python tools/assemble.py` from `ep1/`; add `--list` to print the timeline, or `--full` for 1080p. It's built from
`edit/EDL.json`, and the music is placeholder (see `MUSIC.md`). All 38 Blender shots are the full-quality renders
from your PC. Most of the desk, card and map pieces are still the cloud test renders, many of them 720p or 540p.

## Shown as a placeholder or a stand-in
- **ch 4, 0:35 to 0:45, and ch 9 opening:** the question card. It reuses the ch 2 balance, which is labelled on screen.
- **ch 6, "The planters told it differently":** a slate, because no scene is planned for it yet.
- **ch 6, "Grover Cleveland":** a slate, for his portrait and the Blount Report title before his quote card.
- **ch 6, join 17 (the cutter wipe to the march):** `harbor_wipe` plays without its matte, so the cut is hard. It needs `comp17.py`.
- **ch 8, the first 6.6 s:** the old rough cut, for the 1895 rising. It's labelled.

## Planned but left out of this cut
- **Vocab cards:** TARIFF, because it collides with the tariff gate on the same line. SOCIAL DARWINISM has no card yet.
- **ch 6, the Stevens lower third:** it's an overlay that isn't composited yet.
- **ch 8:** the book title page before "Oh, honest Americans".
- **Sound:** room tones, the George III signature sound, the ship's bell and the bugles. Music cuts out for every
  Declaration line, the humor holds and "I yield". Each music cue sits at a fixed level, with no ducking under the voice.

## Known rough spots (from the clip maps)
- **ch 2:** the cold-open tails rendered on your PC grade slightly differently from `coldopen_blender.mp4`, so the splices may show.
- **ch 6:** the tariff gate starts just after the Blender sugar sack. Its own opening, the vector harbor sack, is skipped, so the hand-off may jump.
- **Duplicate renders:** `pineapple_run`, `gov_flagrun`, `sugar_fields` and `sugar_rise` repeat other shots. They're unused.
- **`senate.mp4`:** frames 195 to 299 are lit for ch 6 and aren't used; ch 8 uses `senate_reveal`.
- **Fixed:** `harbor_sack` failed with an IndexError in sack mode. Fixed in `harbor.py` (all three copies) and re-rendered.
