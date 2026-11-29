# Ep 2 "Outside the Gate": hand-off for the next session

Written Nov 27, 2026, when the previous session hit its usage limit mid-production. Start a new session by asking it to
read this file, then `ASSETS.md`, then `../LESSONS_EP1.md` section 10.

**Model note from Ellis:** use a different model for subagent (set-building) work next session. The four set agents ran
on the session's model and all stopped at the usage limit together.

## Where everything is

| What | Where |
|---|---|
| Script, draft 4 (2,343 words, about 14:45 finished, with end screen) | `script/SCRIPT.md`; `script/count_words.py` checks length and voice rules; drafts 2 and 3 kept beside it |
| Asset list and 46-shot status table | `ASSETS.md` |
| Flow prompts (concepts and plates) | `flow/FLOW_EP2_CONCEPTS_AND_PLATES.md` |
| Flow results: 14 concept sheets (approved by Ellis Nov 27) and 12 scene plates | `flow/in/` (`concept_<id>.png`, `plate_S1`...`S12_*.png`) and a copy in the render repo at `tests/ep2_preview/flow_in/` with contact sheets |
| Flow project | "Nov 27 - 16:48" in Ellis's Google Flow |
| Blender set scripts (render repo, uncommitted) | `C:\Imperialism-Video\.claude\worktrees\american-imperialism-ep2-6731ee\ep2\blender\` (branch `claude/american-imperialism-ep2-6731ee`, fast-forwarded to the Ep 1 kit; copied from the `imperialism-local-sessions-56f1eb` worktree on Nov 27 evening, originals left there). Progress log per set: `NOTES_<set>.md` beside each script |
| Test renders | same worktree, `tests/ep2_preview/<set>/` |

Nothing for Ep 2 is committed yet, in either repo.

## Set builds: state when the session stopped

| Set | Script | Renders on disk | State |
|---|---|---|---|
| Santiago road and gate | `santiago.py` | gate, high, flag, profile stills; the 20 s opening move at 480x270 and a contact sheet | Stopped mid-pass. Had been sent plates S1, S2 and the Batch A sheets to match |
| Cuban countryside (farm, burning farm, guarded town, Martí's tent) | `countryside.py` | farm wide, burning road, town high, tent desk | Stopped mid-pass. Had been sent S3, S4, S12 and the Spanish soldier sheet |
| Newspaper Row and press room | `parkrow.py` | several stills (bulletin, bundles, cable and more) plus logs | Stopped mid-pass. Had been sent S5, S6, newsboy and pressman sheets |
| The coast and the hills | `hills.py` (not written) | none | Barely started. Needs S7, S8, S9 and the Batch B sheets |

**Nov 27 evening:** the four set agents were restarted on Opus (Ellis: "USE OPUS AGENTS FOR 3D WORK"): santiago, countryside and parkrow resumed; hills.py being written.

Each agent's brief (in the previous session) said: copy Ep 1's method (people kit, `look.py`, `render/cards_hook.py`,
env-driven cameras, Blender 4.1 at `C:/Users/ellis/Downloads/blender-4.1.1-windows-x64/`) but improve on Ep 1's results:
real foreground/mid/background depth, richer surfaces, deliberate lighting, background life in every shot, calm varied
cameras staged for flat cards, one hero shot per set, clean sky for on-screen words. Don't edit shared kit files.

**Next steps for sets:** look at the stills on disk first, then resume each set with a fresh agent pointed at its script,
its plates and this brief; then write `hills.py`. Report to Ellis with contact sheets.

## Flow: what's next

1. **Sprite sets** (step 2 of the Ep 1 method) for the 14 approved characters: three sprites per 16:9 image on flat
   `#00FF00`, template `ep1/flow/refs/TEMPLATE_v3_three_figures.png`, attach the character's concept sheet, codes A1 A2
   (turnaround), E1/F1/G1 (profile, back, front walks) and P1 (poses). Format and wording: the sprite section of
   `tests/lookdev/FLOW_CAST_PROMPTS.md` in the render repo. Cut with `tests/lookdev/cut_sets.py`; add costume mappings to
   `render/cards_hook.py`.
2. Fix at the sprite stage: the Rough Rider and 10th Cavalry carbines came out lever-action (they carried bolt-action
   Krags); the newsboy sheet has a ground line.
3. Driving Flow from Chrome: uploads work by patching the page's file-input click (so no file dialog opens) and using the
   extension's file upload; downloads work by fetching the tile images in the page, stacking them on a canvas and saving
   one PNG, which is then split with ffmpeg (Pillow isn't installed). Flow sometimes answers "Something went wrong";
   Try again has worked every time.

## Script: open items

- 17 fact checks listed at the end of `script/SCRIPT.md`, including the jingo song origin and Proctor's line about the
  children (check a clean copy of the speech).
- Thumbnail and YouTube title not done (Ep 1's checklist puts packaging first).
- "The gate" is a staging choice: Santiago had wire, trenches and blockhouses, not a city gate. Noted in `ASSETS.md`.
- The last shot (U.S.-run camps in the Philippines) needs Ep 3's research before it is drawn.

## Housekeeping from the same session

- The purged copy of `15minhistorystyle` (no videos, no LFS) is at `C:\15minhistory_purge_work` with
  `PURGE_STEPS.md` and `push_in_chunks.sh`; replacing the GitHub repo is Ellis's step. Commit Ep 2 files before that swap,
  or carry `ep2/` over by hand, because the purged copy was built before they existed.
- The USB SSD (D:) showed file-system damage; Ellis was advised to run `chkdsk D: /f`. Ep 1 finals have a second copy in
  `C:\Users\ellis\Videos\Chunk Production\American_Imperialism_Ep1_finals`.

## Nov 27 night: sprites, cards, narration, music

- **Narration recorded** (Ep 1 settings, `tools/record_all.sh`): `public/audio/ch01..ch12` WAV + words.json, preview
  `ep2_narration_preview.mp3` (13:35). Transcript check: `public/audio/takes_check.md`.
- **Sprites:** all 14 characters made in Flow (one output per request), 51 kept images in `flow/in/poster_<id>_<code>.jpg`;
  method and per-image notes in `flow/FLOW_EP2_SPRITES.md`. Extras (Martí from behind, orderly, child) not made.
- **Cards:** cut by `ep2/tools/cut_cards_ep2.py` + `cards_spec_ep2.py` (render worktree) into
  `tests/lookdev/assets/sprites/c_<id>/` (179 cells), wired into `render/cards_hook.py` SPRITE_SETS (Ep 2 block). Santiago
  gate test with cards: `tests/ep2_preview/cards_test/santiago_gate_noon.png`. `us_officer98` still a placeholder.
- **Music:** `music/SUNO_CUES_EP2.md` (17 prompts) with exact lengths from `tools/cue_times.py` / `music/cue_times.json`.
- **Sets:** the four Opus set agents were stopped about 20:32 after editing santiago/countryside/parkrow (no new renders);
  `hills.py` not written. Their plans are in `ep2/blender/NOTES_santiago.md` and `NOTES_hills.md`.
