# Ep 4 "America's Backyard": hand-off from the Ep 3 session

Written Dec 3, 2026, during Ep 3 ("The Road to China"). Ep 3 is at **rough cut v6** (17:59.75). The full-res final renders
and the last fixes are still to do (see "Ep 3 loose ends" at the bottom). Ep 4 is the series finale.

**Read first, in order:**
1. This file.
2. `../PRODUCTION_PLAYBOOK.md`: how the series is made (style, explainers, maps, sprites, Blender, sound, cues, edit).
3. `../SERIES.md` and `../CONTINUITY.md`: the series arc, recurring devices, and what earlier episodes promised Ep 4. Ep 3 ends on "in Cuba, the promise from the last episode was already being rewritten".
4. `../EP4_BACKYARD_OUTLINE.md`: the beat outline, draft 1, target about 10:00, 1,600-1,700 words.
5. `FACTS.md` (this folder): the fact-check of the outline. Its summary lists nine script changes; apply them before drafting.
6. `../LESSONS_EP1.md` (section 10 is the checklist), then `../ep3/HANDOFF_EP3.md` (Ep 2 lessons and tools).
7. The Ep 3 lessons below, which add to both.
8. `../HUMOR.md`: tone rules.

Already in this folder: `FACTS.md`, `flow/FLOW_PROMPT.md`, `img/archival/`.

## Where everything lives

| What | Where |
|---|---|
| Series docs, scripts, audio, 2D tools, Flow inputs, archival images | `C:\15minhistorystyle\projects\American_Imperialism\` (`ep1/`, `ep2/`, `ep3/`, `ep4/`) |
| Ep 3 project (copy its tools for Ep 4) | `../ep3/` (`tools/`, `script/`, `public/audio/`, `music/`, `sfx/`, `flow/in/`, `img/archival/`) |
| Blender sets, card-motion kit, sprite sets | render repo worktree `C:\Imperialism-Video\.claude\worktrees\american-imperialism-ep3-plan-068eb9\` (branch `claude/american-imperialism-ep3-plan-068eb9`): `ep3/blender/*.py` with a `NOTES_<set>.md` per set, `render/cards_hook.py`, `render/utf8.py`, `ep3/blender/look_v2.py` |
| Sprites (card people) | same worktree, `tests/lookdev/assets/sprites/c_*`, each with `set.json` + `cells.json`; cut by `ep3/tools/cut_cards_ep3.py` + `cards_spec_ep3.py` in the style repo; log in `ep3/tools/NOTES_sprites.md` |
| All renders, previews, cuts | `C:\15minhistory_renders\ep3\...` (renders/2d/v2, previews/<set>, previews/cut). **Ep 4 goes in `C:\15minhistory_renders\ep4\`.** Never D:, never git |
| Ep 3 cuts | `C:\15minhistory_renders\ep3\previews\cut\ep3_roughcut_v6.mp4` (+ `_phone.mp4`, `_shots.csv`, `_EDL.md`); log `../ep3/tools/NOTES_cut.md` |
| Thumbnails | `../thumbs/` (Ep 1), `../thumbs/ep2/`, `../thumbs/ep3/` (`thumb_ep3.py`, final `T_ally_final.jpg`) |
| Suno cue prompts (format to copy) | `../ep3/music/SUNO_CUES_EP3.md`; music files in `../ep3/music/imp3 music/` |
| Testimony voices | `../ep3/audio_testimony/takes_v1..v3/`, installed in `../ep3/public/audio/vNN_<name>.wav` + `.words.json` |
| ElevenLabs key | `../ep1/.env` (`ELEVENLABS_API_KEY`); never print or log it |
| Google Flow | Ellis's Flow in Chrome; Ep 3 used the project "EP3 · Cold Open". Make an "EP4" project |

**Commits:** neither repo has the Ep 3 work committed: the style repo has many changes, and the render worktree has the git
status of `ep3/`, the sprite sets and the `render/cards_hook.py` edit. Ask Ellis whether to commit Ep 3 before branching
for Ep 4. Never commit renders.

## Ep 3 tools to copy for Ep 4 (all in `../ep3/tools/`)

**Edit and mix:**
- `draft_cut3.py`: the whole edit (shot tables per chapter, 2D sync by cross-correlation, `HOLD_CAP` 0.4 s, deliberate breaths, v2-piece lookup from `v2_pieces.csv`, slates for missing shots, EDL, CSV, contact sheet).
- `sfx_bed3.py stem vN`: the ambience and hit stems.
- `mix3.py`: one music cue per chunk click to click, envelope duck about 6.5 dB, music EQ, phone check (voice 12-15 dB over music), -14 LUFS limiter (4x oversampled).

**Narration fixes:**
- `revoice_line.py`: re-voice one sentence and splice it at the breaths (the "Cixi" fix).
- `insert_lines.py`: insert new narrator sentences into a chapter and shift every later word timing (the O'Brien insert).
- `voice.py` and `record_all.sh`: the narrator, on `eleven_v4_turbo`, stability 0.75, style 0, pauses capped at 0.25 s.

**The v2 2D look:**
- `rollout_v2.py`: runs the whole v2 look.
- `pv2_grid.py`: grid paper per act.
- `pv2_cut.py`: halftone portrait cutouts with hand-traced silhouettes.
- `pv2_desk.py`: the desk.
- `qv2.py` / `qcard2.py`: kinetic quotes and testimony cards.
- `pv2_svg.py` / `pv2_pesos.py`: vector illustrations.
- `decl_v2.py`: documents redrawn as flat vector cards.
- `retime_v2.py`: re-time pieces to 1.0x.

**Comics:**
- `pv2_comic_watercure.py` + `pv2_comic_graves.py`: Flow panels, typed caption boxes synced to words.json, ambient motion, ambience beds.

**Other 2D:**
- `pv2_boxers.py`: Flow sprites animated in 2D on a field.
- `gavel2d.py`: a 2D sprite action composited on a Blender plate.

**Explainers and maps:** `ex_maps_a3.py`, `ex_*3.py`, `terms_ep3.py`.

**Brand and sound:**
- `brand_beats.py`: intro, logo clicks, end screen.
- `sub_button.py`: the mid-video subscribe graphic.
- `sfx_gen3.py`: the ElevenLabs SFX library; add entries, never regenerate all of it.

**Sprite hand helpers:** `porter_hands_r8.py`, `woman_touch_r8.py`, `leaflet_hands.py`. These cut new cells and write the drawn hand positions into `set.json` for prop handoffs.

## Ep 3 lessons (new, on top of Ep 1 and Ep 2)

**Look and 2D (Ellis's notes on Ep 3 rough cut v1; plan in `../ep3/FIXES_V2.md`):**
1. **Not too much wood desk.** Use grid paper, one colourway per act: Ep 3 was orange for ch 1-6, black for ch 7-13 and teal for ch 14-15. Keep the wood desk only for papers that are really on a desk.
2. **Every photo of a person becomes a cutout**, with the Ep 2 Hay treatment: halftone, cut along the figure, on grid paper, soft shadow, slow push.
3. **Archival photos always sit behind sprite figures**, never on top (memory: photos-behind-sprites).
4. **Documents** (declarations, treaties, acts) are **redrawn as flat vector cards** that look like the real page: the real layout, real type for the key lines, highlights. They are never shown as photo scans (memory: documents-as-vector-cards). Scans are layout reference only.
5. **Quotes use the kinetic style** (Crash Course-like): words appear one at a time on a colour field, synced to words.json, with key words in the accent colour and a small matched animation beside the text. No static paper quote cards.
6. **Vector illustrations** beat paper slips for money and objects (the pesos coin stack with an animated count).
7. **Violence and atrocity: comics, tasteful.** For torture, show shadows only (the water cure: shadows on a wall, never the victim's face). For mass death, show graves and aftermath, with the scale implied (rows of mounds, a long filled trench), never bodies. Every comic panel needs ambient motion: water, clouds, birds, smoke, mist. Ellis asked for this.

**Edit and sound:**
8. **Dead air is the top complaint.** A hold is at most 0.4 s unless it's a deliberate breath (about 8 per episode, 1.5-2.5 s). The picture speeds up to the voice, never the voice waiting for the picture. Ep 3 v1 was 19:24; the cuts brought it to 17:36.
9. **Never speed pieces up** (1.2-1.3x reads as fast-forward). Re-time them to fit at 1.0x.
10. **Opening and logo:** the opening sound is a real bell strike, not a bassy thud. The logo clicks must be audible at the intro and every chapter break.
11. **Music: one Suno cue per chunk, no more** (Ellis). He writes them in Suno from pasteable prompts (see `SUNO_CUES_EP3.md` for the format: style, mood, instruments, BPM, length, the "extend" plan for long cues). He picks the cues. Ask early, and make cues long enough. Lighter is often better (he had Stepping Stones made lighter, and with a regional feel).
12. **Water and ambience** are distant and moving, with air; never splashy or close ("bathtub"). No ambience under 2D, except a comic's own bed.

**Voices:**
13. **Testimony voices:**
    - Ellis picks each voice in ElevenLabs. Give him a list with descriptions and search keywords, then make a reel.
    - Over-acted reads are rejected ("movie intro voiceover guy"). Use flat multilingual_v2 (stability 0.85, style 0) or eleven_v3 with light tags, and offer a/b/c takes.
    - Install takes as `public/audio/vNN_name.wav` + words.json (Scribe), and let the qv2 card carry the take.
14. **Pronunciation:** check names with Ellis before recording. "Cixi" was redone as "SEE-shee". Spell names phonetically for the narrator and verify with Scribe on the cut-out word alone.

**Facts and sources:**
15. **Verify quotes against primary sources** before they go in. School packets (e.g. Stanford SHEG) edit and merge testimony. For each quote, record the page, the date and any rebuttal in the record (O'Brien → McDonald's denial).

**3D:**
16. **The ch 4-5 detail level is the bar for every 3D set.** Every set gets the same sprite, lighting (look v2) and texture passes. Thin builds get a polish round.
17. **Prop handoffs between card figures:**
    - Make Flow cells with **empty hands** shaped to the prop.
    - Record the drawn hand pixels in `set.json`.
    - Solve positions so the giver's grip lands on the receiver's.
    - Switch holder only inside a grip window; the prop is 3D.
    - Avoid ghosty crossfades: 1-frame swaps, and 48 samples on blend frames.
    - Check that feet never sink into decks or floors.
18. **Actions that must read** (a gavel strike, a blow) need a real arc over 4-6 eased frames, never a 1-frame teleport. A 2D sprite on a still Blender plate is a good fallback.
19. **Sprite proportions:** say "7.5 heads tall, small head, long legs, slim adult" in every Flow prompt (memory: sprite-proportions).

**Thumbnails:**
20. **Thumbnails are made in Flow:**
    - Generate a Flow background with an empty centre and the amber/teal split.
    - **Upload the real archival photo to Flow** and have it make a duotone (ink black and cream) cutout on flat green, "keep the face exactly as in the photo".
    - Key it, add the teal neon outline, and set the Abril title strips (black tab + coral bars).
    - Ellis picked a person-led thumbnail with a concise contrast title ("AMERICA'S ALLY / BECAME ITS ENEMY").
    - rembg is not installed; Flow does the cutouts.

## Google Flow mechanics (Chrome; screenshots time out, so drive it by JS and `find`)
- **Settings:** Flow is set to x1, one output per request, about 90 s apart.
- **Attach an ingredient:**
  - Real-click "Add ingredients" (`find` → "Add ingredients to the prompt box").
  - Set the asset search with the native value setter and an input event.
  - Click the option, then real-click "Add to prompt".
  - Count the images in the prompt box's ancestors to confirm the attachment.
- **Upload a local file:**
  - Patch `HTMLInputElement.prototype.click` to capture the file input when "Upload media" is clicked, and give it an aria-label.
  - `find` it and use `file_upload`.
  - Files must be inside the session's working folders; copy them into the worktree's `tests/thumb_src/` first.
- **Prompt and generate:** focus the contenteditable and use `execCommand('insertText')`. Then `find` "Start generation" and real-click it. It's done when the page tail says "I have generated…".
- **Download:** `window.__dl(name)` (defined on the Flow page in Ep 3: fetches the newest image at `=s0` and saves it via an `<a download>`), then move the file from `Downloads` into `ep4/flow/in/...`.

## Standing rules (also in memory)
- Renders go only to `C:\15minhistory_renders\`. Never D: (corrupted Nov 30), never git.
- Subagents run on **Opus, effort medium**, set explicitly. Brief them fully; check their contact sheets before telling Ellis something is done.
- One Blender process at a time; agents check `tasklist | grep -i blender` before running.
- Map terrain is sculpted by hand, never from real elevation data.
- Card-first staging: fixed-angle walk kits, lanes across or down the lens, gestures toward targets, no frozen cards.
- No AI likeness of real people in scenes; real people come from archival photos (cutouts). Anonymous figures are fine.
- Ellis picks the music cues, the thumbnails and the titles. He often works over Remote Control: send phone copies under 30 MB.
- Keep his email private; never print API keys.

## Ep 3 loose ends (finish these in the Ep 3 session or carry them over)
- **In flight on Dec 3:**
  - The CS2 coal-basket handoff cleanup (`ch45_cs2_r3`, `ch45_cs1_r2`).
  - The ch 15 opener round 3: the woman's palm-on-bell cells pt1/pt2 are cut and the staging is written in `balangiga_ch15.py`, but nothing is rendered yet. The commands are in that agent's notes; `NOTES_ch15.md` needs a Round 3 entry.
  - Then cut v7.
- **Full-res finals:** every 3D preview is 50 % at 24 samples. Render the finals, then do the final cut and master.
- **Ellis's listening pass on v6:**
  - the bark in the ch 15 ambience;
  - the Ally march landing 0.3 s off;
  - about 1 s at 3:44 where the music is level with the voice;
  - the "Panay" stress.
- **Small visuals:**
  - Senate: all the risers wear top hats, and the vote light is flat.
  - The water-cure dissolve turns the tank from shadow to wood.
  - The hearing card dropped the burned-village shot.
  - The Boxer marchers' half walk cycle.
  - ch 4-5: the porters are all men, and the CS1 hull is plain.
- **Facts to verify:**
  - the Senate's closed session (Executive Journal);
  - the Acta's exact Spanish ("Norte-Americana").
- **The YouTube description and title** (Ellis picks the title). The thumbnail is final.
