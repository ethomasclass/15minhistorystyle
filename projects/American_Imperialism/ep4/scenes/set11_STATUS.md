# SET 11 (Haiti chamber) build status

Repo: `C:\Imperialism-Video\.claude\worktrees\episode-4-imperialism-efb156` (nothing committed).

## Step 1: sprites (DONE Dec 4)
- Cutter: `ep4/tools/cut_cards_ep4.py` (wraps the Ep 3 cutter unchanged) + `ep4/tools/cards_spec_ep4.py` +
  `ep4/tools/leg_guide_jobs_ep4.py`. `python ep4/tools/cut_cards_ep4.py cut` re-cuts all four sets.
- Sets in `tests/lookdev/assets/sprites/`: `c_ep4_officer` (back views only), `c_ep4_gendarme`, `c_ep4_lawmaker_a`,
  `c_ep4_lawmaker_b` (the lawmaker folder split into man A and man B), `c_ep4_inserts` (hand_walk, pen;
  `ep4/tools/cut_inserts_set11.py`, native res). Heights normalised to 960 px.
- Officer grip points: `ep4/tools/officer_grips.py` -> set.json `hand` (check sheet `ep4/cards_scan/officer_grips.jpg`).
- 6-frame walks by leg_guide: gendarme ea/wa, lawmaker A wa, lawmaker B wa. Rejected (blotchy): officer ha, lawmaker B
  ha -> 1-2-3-2 cycles. Back walks with one-sided props (officer F1g, gendarme F1, B F1) are 1-2-3-2, not mirrored.
- sprite_tester (cycles, coverage): `tests/ep3_preview/sprite_test/c_ep4_*`.
- Heads: gendarme 7.2, officer ~7.0 (with hat), lawmakers 7.5-8.0 (measure noisy; left as drawn).

## Step 2: set build (DONE, round 2)
- `ep4/blender/set11_haiti.py` + `set11_kit.py` + `set11_edit.py`; decisions log `ep4/blender/NOTES_set11.md`.

## Step 3: stills (DONE: r1 + one fix round r2)
- `C:/15minhistory_renders/ep4/previews/set11/set11_contact_r1.jpg`, `set11_contact_r2.jpg`.

## Step 4: motion (DONE round 1 + fixes to 01 / 03 / 10)
- `sh ep4/tools/set11_moves.sh` (SHOTS="..." to redo some); log `tests/ep4_preview/set11/logs/moves_r1.txt`.
  Resumable: frames already rendered are skipped; finished shots are encoded to the previews folder and their frames
  deleted. Then `python ep4/blender/animatic_set11.py`.

## Trim (Ellis, sec 14): renders 01 02 03 04 05 06 07 08 10 11 12 13 16; 09 merged into 08; 14 = 10's held tail; 05
  opens on him stopped; 11 is 1.0 s.

## Outputs (C:/15minhistory_renders/ep4/previews/set11/)
- set11_s11_01 .. s11_16 .mp4 (13 shots), set11_animatic.mp4 (69.2 s), set11_contact_r1.jpg, set11_contact_r2.jpg.
- Working frames deleted. Open problems listed in ep4/blender/NOTES_set11.md ("Open problems").

## Next (if resumed)
- Reviewer / Ellis pass on the mp4s. Candidate fixes: an insert of the door leaf opening for s11_03; man B at the door
  for 08; the unbuilt life items; exterior three-quarter and mountains.

## Polish round r3 (Dec 4, DONE)
Done in code (no new art needed): walk flicker (torso anchors `ep4/tools/set11_anchors.py`, officer cycle fa3/fa2/fa3m/
fa2m with laced boots, roots on ones for walks along the lens, alpha CLIP instead of HASHED, no breathing on walkers);
chairs now face the dais (they faced away); fanlight rays clipped to the half disc; exterior rebuilt (street, railings,
gate piers, galleried neighbours, garden walls, mango trees, layered ridges, banded sky, cart, people, pigeons, heat
shimmer, 3/4 from the street corner); s11_03 tightened on the speaker + new insert s11_03b (door leaf opening, light
flooding in, silhouettes); latch close-up dressing (straps, rivets, nails, curled bar, U-staple keeper, finer grain) and a
raking angle; decree tipped toward the room with a warm kick light; 04 camera ends 6.5 m behind him; 05 wider with the
gendarmes stopping in frame; 08 no door light on the bench; life: bird shadow, shutter tick (12), paper corners, weight
shifts on standing gendarmes. Crowd assignment code for five men ready (`assign_men`), waiting on the art.
Art integrated: hand_decree insert, pen insert (page / hand / ink layers), lawmakers C / D / E and B's seated cells
(cut with the Ep 3 cutter; heads matched to A); five men assigned across the house (no equal neighbours).
Outputs: set11_contact_r3.jpg, all 14 shot mp4s (03b new), set11_animatic_r3.mp4 (71.2 s). Working frames deleted.
Open items: ep4/blender/NOTES_set11.md "Still open after r3".
