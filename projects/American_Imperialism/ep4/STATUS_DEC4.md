# Ep 4 status at the Dec 4, 2026 stop (5 pm, the weekly reset)

All agents stopped. Nothing is running and nothing is committed. Resume from these files.

## Script and voice
- Working script: `script/SCRIPT.md` (draft 2, adopted). Draft 1 is `SCRIPT_DRAFT1.md`. The changes are in `DRAFT2_CHANGES.md`.
- Narration: recorded, 13 chapters plus sub_mid, 12:43 after the 1.10 stretch (`public/audio/`).
  - The log is `script/NARRATION_LOG.md`. Pronunciations are in `script/PRONUNCIATION.md` (respellings live in `tools/voice.py` PRONOUNCE).
  - **Ellis to listen:** Péralte, Bunau-Varilla (ch04 at 1:40), Ancon, Mobile (mp3s in `review/pron/`).
- Testimony: 9 slots and 11 lines in `script/VOICE_SLOTS.md`, not recorded.

## 3D
| Set | State | Resume |
|---|---|---|
| 11 Haiti chamber | **Approved** (r3) | `scenes/set11_STATUS.md` |
| 4/5 Culebra and pay car | r4 stills made; the audit relight and the new workers are in code, not rendered | `scenes/set04_STATUS.md` |
| 6 Miraflores Locks | spec, sprites and full code; one test still (a mule blocks the ship) | `scenes/set06_STATUS.md` |
| 1 Magellan | modules written, untested; scene file not written | `scenes/set01_STATUS.md` |
| 6b, 9, 2, 3, 7, 8, 10 | specs written | `scenes/SPECS_SUMMARY.md` |
| Vehicle kit (12 models) | code written, never run | repo `ep4/blender/NOTES_vehicles.md` |

- Builder brief v2 and the pre-flight: `scenes/BUILD_BRIEF_EP4_v2.md`. Lessons: `LESSONS_EP4.md`.
- Blender lock: `C:\15minhistory_renders\ep4\BLENDER.lock` (atomic create; one Blender at a time).

## 2D
- Master plan: `EXPLAINERS_EP4.md` (88 pieces). **Its slot times are draft 1.** Re-point the anchors to draft 2 (§6 resume).
- Quote cards: 11 built (`tools/qv4.py`). Only 3 re-timed to the real voice; the others need the CARDS `lead=` phrases and the two Péralte texts updated to draft 2, then `--refresh`.
- Desk, terms, docs, brand, Péralte comic: `build/B_STATUS.md`. 17 pieces need re-keying to draft 2.
- Maps and diagrams: 28 designed, 3 rendered. 19 need anchor phrases re-pointed (`EXPLAINERS_EP4.md` §6).
- Portraits: 9 of 14 done (`img/portraits/`, 1K: re-download at 2K when Flow's upscale works). Zelaya, Villa, Monroe, Dartiguenave and Hay still to make (refs uploaded to Flow).

## Flow
- Sprite needs for the remaining sets: prompts prepared in `flow/sets_r1_prep/`, not started.
- Flow's 2K upscale was failing on Dec 4.

## Decided
- Dec 12: `ex_route_vs_horn` (silent 7.4 s insert) stays in the cut, after "sixty-six days."
- Dec 7: SET 1 lookout raises binoculars (done in r3).
- Dec 12 (Ellis): finish everything in the video; use music cues we already own that suit the scenes; locks and flag staging delegated to the coordinator; Panama's flag goes up in 1999.
- Dec 12 (coordinator's calls under that go-ahead): see `FINISH_BRIEF_DEC12.md` section 1. Ellis can still overrule any of them at the review.

## Coordinator state, Dec 13 ~03:45 UTC (finish push; weekly 41 %, 5-hour 57 %)
Agents (resume by SendMessage to these ids):
- abe99a4947d37ab01 (Fable): SET 6b DONE through motion + animatic (set06b_s6b_0*.mp4). SET 9 r6 stills sent back for a look round (low backlit sun, fuller frames, readable column from the air, plane silhouette), then motion.
- ada7f3085bc728244 (Fable, polish; it delegated SET 6 to abc2e0864f0ee5d39): SET 1 r4 approved 01-03, s01_04 DROPPED; SET 4/5 r5 approved (s05_03 ends on bungalows); SET 6 r2 approved for motion with three fixes (designed sky/clouds, container hull detail, far ridges as forest). Final scripts set01/04/06/11_final.sh written, not run.
- Done and reported: SETs 2, 3 (ae0b06aa6317ca851), 7, 8, 10 (a0112dfb73aebcf39). Final scripts written, not run.
- Edit agent aec3a2a36bd95f0c1: cut v2 = 16:51 (ep4_roughcut_v2*.mp4). Next: v3 with all new 3D clips + fixes: ledger handwriting legibility (16:00), dark Haiti-doors photo (1:40), label crowding Butler portrait (13:20); open the narration holds the 3D agents list in clips3d.md (s02_02 +1.66 s, s03_02 +2.4 s, s08_01 SIX MONTHS hold, s6b_01 ~5 s air, s07_01 exits at body 2.88 s); QA pass 2.
Then: Ellis watches v3 -> run all *_final.sh one at a time (disk ~19 GB: frames per clip, deleted after ffprobe) -> 1080p master with the same EDL -> final QA -> send.
- Dec 13 ~04:10 UTC: cut v3 = 17:04 (ep4_roughcut_v3*.mp4), only SET 9 on slates. Finals chain started: `sh ep4/tools/finals_all.sh` (log C:\15minhistory_renders\ep4\finals\finals_all.log; resumable, re-run it if it stops). SET 9 finals after its approval: `sh ep4/tools/set09_final.sh`. Then the edit agent builds the 1080p master from the v3 EDL with *_1080.mp4 clips.
- Dec 13 ~06:25 UTC: SET 9 r10 finals DONE (4 clips in finals/, by abe99a4947d37ab01; agent finished). finals_all chain: set11, set01, set02 done; set03 running; set04, 06, 06b, 07, 08, 10 to follow. Disk 18 GB free. Next after chain: edit agent aec3a2a36bd95f0c1 builds v4 (SET 9 in) + 1080p master from *_1080.mp4.
- Dec 13 ~10:25 UTC: finals_all ALL DONE (54 clips, 17 GB free). Edit agent aec3a2a36bd95f0c1 resumed: v4 (SET 9 in) + 1080p master at C:\15minhistory_renders\ep4\master\ep4_master_v1.mp4 + final QA.
- Dec 13 ~11:10 UTC: MASTER v1 DONE: C:\15minhistory_renders\ep4\master\ep4_master_v1.mp4 (17:04, 1080p24, -14.2 LUFS, TP -1.6; QA passed, see CUT_STATUS.md). Waiting on Ellis: listen/approve, title, thumbnail. Known gaps: no searchlight SFX, flag rope not synced.
- Dec 13: MASTER v2 = YouTube upload (ep4_master_v2.mp4, 17:04; three sound fixes). Chapters: master\ep4_youtube_chapters.txt. Open: Péralte comic silence gaps (Ellis to judge), image-credits block, title, thumbnail (in progress, thumbs\ep4).
