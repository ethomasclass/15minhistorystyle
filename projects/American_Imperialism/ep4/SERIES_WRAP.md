# American Imperialism: series wrap (Dec 13, 2026)

The four-part series is done with Ep 4, "America's Backyard". This page is for the next series: a new topic in the same
style (soft-lit low-poly 3D sets, flat travel-poster card people, flat vector 2D on grid paper, one narrator).

- P = `C:\15minhistorystyle\projects\American_Imperialism` (project docs, scripts, 2D tools; git repo `15minhistorystyle`).
- R = `C:\Imperialism-Video\.claude\worktrees\episode-4-imperialism-efb156` (Blender code; repo `Imperialism-Video`).
- Renders = `C:\15minhistory_renders\` (never in git; never D:).

## Read first
**`P\PRODUCTION_PLAYBOOK.md`.** It is the one guide to how the series is made, with the Ep 4 additions marked "(Ep 4)".
Then `P\ep4\LESSONS_EP4.md` (the pre-flight checklist and lighting recipes are in its Part 2) and
`P\ep4\FINISH_BRIEF_DEC12.md` (the template for briefing many agents at once).

## What to reuse

**3D (in R)**
| Kit | Path | What it gives |
|---|---|---|
| Card hook | `render/cards_hook.py` | Swaps people for flat card sprites that face the camera, walk and cast shadows. Load before the scene |
| Look | `ep3/blender/look_v2.py` | The series grade: cardlight, levels, rim, contact, grade, key, fgdark. Load after `render/utf8.py` |
| Landing kit | `ep4/blender/landing_kit.py` (+ `landing_build.py`, `landing_people.py`) | Designed sky and cel-shaded cumulus, sea and foam, soft smoke, camera bake; land, palms, houses, boats, warships; Marines as cards. Cloud and smoke cards: `ep4/tools/landing_textures.py` |
| Card and scene helpers | `ep4/blender/set11_kit.py` | Static, swapping and walking cards from cut sprite sets, fcurve baking, the `surf` texture shader |
| Vehicles and ships | `ep4/blender/vehicles_kit.py` | 12 period machines (ships, locomotive, steam shovel, mules, truck, biplane) with rigs; turntable and 120 px silhouette sheet by `ep4/tools/vehicles_turntable.sh`; log `ep4/blender/NOTES_vehicles.md` |
| Pre-flight | `ep4/blender/preflight_cam.py`, `ep4/tools/set01_values.py` | Camera clearance ray-cast; value check (P2, median, P98, range) |
| Runner with the lock | `ep4/tools/set06.sh`, `ep4/tools/landing.sh` | One Blender at a time through `BLENDER.lock`, held per shot |
| Finals | `ep4/tools/set06_final.sh`, `ep4/tools/finals_all.sh` | Resumable 1080p finals, frames deleted after ffprobe, disk stop |
| Shot timing | `ep4/blender/set06_edit.py` (any `set*_edit.py`) | Shot lengths from `words.json`, 24-frame handles |

**Sprites (Flow to card)**
- Prompts: `P\ep4\flow\FLOW_PROMPT_V2.md` (style, palette, the proportion line, the face line); log and method notes:
  `P\ep4\flow\FLOW_LOG.md`.
- Templates: `P\ep1\flow\refs\TEMPLATE_v3_three_figures.png`, pose guides in `P\flow_templates\pose_guides\`.
- Cutting: `R\ep4\tools\cut_cards_ep4.py` (wraps `R\ep3\tools\cut_cards_ep3.py`) with `cards_spec_ep4.py` and
  `leg_guide_jobs_ep4.py`; legs by `R\ep3\tools\leg_swap.py` / `leg_guide.py`.
- Checks: `R\ep3\tools\head_fix.py` (heads 7.0-7.8), `R\ep3\tools\sprite_tester.py`, `R\ep4\tools\set11_anchors.py`
  (centroid anchors), `R\ep4\tools\set11_strip.py` (walk strips).
- Variants: `R\ep4\tools\worker_variants.py` (recolours as separate sets). Cut sets live in
  `R\tests\lookdev\assets\sprites\c_<id>\`.

**2D (in P)**
| Kit | Path |
|---|---|
| Shared style and timing | `ep4/tools/ex_style4.py` (palette, `Words4`, `read_time()`, `hold_until()`) |
| Maps | `ep4/tools/ex_maps4.py`, `ex_maps_b4.py` (on Ep 2's `ex_maps`); hand-sculpted 3D map terrain only |
| Diagrams | `ep4/tools/ex_diag4.py` |
| Desk and grid paper | `ep4/tools/desk_kit4.py`, `desk_ep4.py` |
| Documents as vector cards | `ep4/tools/docs_ep4.py`, `decl_ep4.py` (the "He has / We have" Declaration) |
| Kinetic quote cards | `ep4/tools/qcard4.py`, `qv4.py` (from Ep 3's `ep3/tools/qcard2.py`) |
| Term cards | `ep4/tools/terms_ep4.py` |
| Halftone portraits | `ep4/tools/pv4_cut.py` (Ep 3's `pv2_cut.py` method on real photos) |
| Comics | `ep4/tools/pv4_comic_peralte.py` (Flow panels, captions on the words) |
| Overlays, brand, subscribe | `ep4/tools/overlays_ep4.py`, `brand_ep4.py`, `sub_button4.py` |

**Voice, edit, mix and master (in P)**
| Step | Path |
|---|---|
| Narration and testimony | `ep4/tools/voice.py`, `record_all.sh`, `record_testimony.sh`, `level_voice.py`, `trim_tail.py`; checks `check_takes.py`, `pron_check.py`; auditions `ep4/voice_auditions/README.md` |
| Slot plan | `ep4/tools/plan_slots4.py` |
| Draft cut and master picture | `ep4/tools/draft_cut4.py` (`v<N>`, `plan`, `master`) |
| Sound library and beds | `ep4/tools/sfx_gen4.py`, `sfx_bed4.py` (on `ep3/tools/sfx_bed3_v7.py`) |
| Music, duck, master mix | `ep4/tools/mix4.py` (on `ep3/tools/mix3_v7.py`) |
| QA | `ep4/tools/audio_qa4.py`, `read_qa4.py`, `master_qa4.py` |
| Cut status and commands | `ep4/build/CUT_STATUS.md`, `ep4/SOUND_EP4.md` |

## How to start a new series with them
1. Copy the Ep 4 tools into the new project's first episode folder and rename the suffix; import the Ep 3 helpers rather
   than editing them (the Ep 4 files show the pattern).
2. New look rules first: palette and colour code, the bar frame, the brand beats. Then the episode plan, script, voice.
3. Brief agents with the playbook, a builder brief like `ep4/scenes/BUILD_BRIEF_EP4_v2.md`, and a finish brief like
   `FINISH_BRIEF_DEC12.md` once the work splits.
4. Keep a human on listening and on the 1080p watch: agents cannot do either.
