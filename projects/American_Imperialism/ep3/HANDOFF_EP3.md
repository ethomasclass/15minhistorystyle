# Ep 3 "The Road to China": hand-off from the Ep 2 session

Written Nov 29, 2026, when Ep 2 ("Outside the Gate") was finished. Ellis is uploading Ep 2 draft v2 at its current
resolution; no final full-res 3D renders were made.

**Read first, in order:** this file, `../PRODUCTION_PLAYBOOK.md` (how the series is made: style, explainers, maps, sprites, Blender, sound, cues, edit), `../EP3_ROAD_TO_CHINA_OUTLINE.md`, `FACTS.md`, `../LESSONS_EP1.md` (section 10 is
the checklist), then `../ep2/HANDOFF_EP2.md` for how Ep 2 was laid out. The Ep 2 lessons below add to Ep 1's.

## Where Ep 2 ended up (reuse all of this)

| What | Where |
|---|---|
| Ep 2 project (script, audio, tools, Flow inputs, archival images) | `../ep2/` |
| Final cut | `D:\15minhistory_renders\projects\American_Imperialism\ep2\renders\ep2_draft_v2.mp4` (copy in `C:\Users\ellis\Videos\15minhistory\`), EDL beside it |
| YouTube text and thumbnails | `../ep2/review/YouTube_description.md`, `../thumbs/ep2/` |
| Blender sets and the card-motion kit | render repo worktree `C:\Imperialism-Video\.claude\worktrees\american-imperialism-ep2-6731ee\ep2\blender\` (branch `claude/american-imperialism-ep2-6731ee`), with a `NOTES_<set>.md` per set |
| Sprites (card people) | same worktree, `tests/lookdev/assets/sprites/c_*`; `render/cards_hook.py` SPRITE_SETS |
| 3D motion clips | same worktree, `tests/ep2_preview/<set>/motion/` |

**Built for Ep 3 already:**
- **Philippine town set:** `ep2/blender/ph_town.py` plus NOTES_ph_town, with motion clips in `tests/ep2_preview/ph_town/`.
- **Filipino sprites:** `c_ph_man`, `c_ph_woman`, `c_ph_child`, with concepts in `../ep2/flow/in/concept_ph_*` and `ep3/flow/in/`.
- **Map kit:** the 3D map swings (`map_ep2*.py`, terrain sculpted by hand) and the 2D Pacific map kit (`../ep2/tools/ex_why_pacific.py`, ex_guam / ex_manila) already cover Manila, Guam and China.

**Ep 2 tools to copy and point at Ep 3** (all in `../ep2/tools/`):
- `draft_cut.py`: the whole edit. It has a shot table per chapter, 2D pieces synced to the narration by cross-correlation, holds, free inserts, overlays, the ambience, the studio mix with a phone check, the EDL and the phone copy.
- `desk_kit.py` / `desk_ep2.py`: real photos and papers on the desk, with the photo-paper treatment.
- `qcard.py`: halftone quote cards. `terms_ep2.py`: term cards. The explainer scripts.
- `sub_button.py`: the mid-video like/subscribe graphic. `bubble_roosevelt.py`: portrait bubble overlays.
- `brand_beats.py`: intro, logo snap and end screen. `sfx_gen.py` / `sfx_bed.py`: the ElevenLabs sound library. `voice.py`: narration.

**Not committed:** neither repo has the Ep 2 work committed (about 35 changes in the render worktree, about 39 in
`C:\15minhistorystyle`). Ask Ellis whether to commit before branching for Ep 3. Never commit renders.

## Ep 2 lessons (new, on top of LESSONS_EP1)

1. **Mix for the phone.** The v1 sidechain duck pushed music about 13 dB under the voice, so it disappeared on a phone.
   - v2: the music bed at -23.5 LUFS, an envelope duck of 6.5 dB, and EQ on the music (less low end, a lift around 2 kHz).
   - The voice gets de-essing, light 2.5:1 compression and presence EQ, then a -14 LUFS master with a limiter.
   - Aim for 12-15 dB voice-over-music on the 300 Hz-5 kHz band; draft_cut prints this "phone check".
2. **Ambience only under 3D shots, and cut exact.** `sfx_bed.render` (stream_loop + -ss) returned twice the length asked
   for, so beds bled into desk shots and the next scenes. draft_cut now loops the beds itself, in numpy.
   - Give transitions their own beds: the wire ride got a hum bed; water there was wrong.
3. **Never put a hold mid-sentence.** Silent holds go in a real breath (at least 0.15 s). Two v1/v2 blips came from holds cut on a
   word onset or between "had" and "seen".
4. **Don't let a quote card sit up before the narration reaches it**, and cap long holds (`maxhold`). Ellis notices 3-4 s
   of dead air.
5. **Let payoff shots breathe.** Ellis wants to linger on faces after big transitions (the newsboy after the mine);
   `min_len` holds the shot.
6. **Order picture to match the words.** The fever ward follows the disease numbers, not the Hay quote. Check every 3D
   insert against the line under it.
7. **Context for transitions.** A stylized transition (the wire ride) needs a short VO line saying what it is.
8. **Name a person with a face:** a portrait bubble the first time someone is named on a map.
9. **Say why.** Ellis asked why the US attacked places beyond Cuba; plan "why here?" lines for every new location.
10. **Real images first where they exist**, with the desk or photo-paper treatment. Ellis likes period newspaper drawings
    (Remington, the World's camp pages).
    - The Internet Archive scans of *Cuba in War Time* are layered files whose plates won't decode with pypdf; get images from the Library of Congress or Commons instead.
    - Ask Ellis before downloading anything.
11. **Music:** loop short cues with crossfades rather than leave gaps. All 13 Ep 2 cues were used, and Camps had to stand
    in three times, so ask for enough Suno cues (and longer ones) up front.

## Standing rules (also in memory)
- Renders go only to `C:\15minhistory_renders\...` (since Nov 30: the D: SSD is corrupted, don't write there); never in git.
- Subagents run on Opus, effort medium; they chain their renders and wake only when a batch is done.
- One Blender process at a time. Flow: one output per request (x1).
- Map terrain is sculpted by hand, never from real elevation data.
- Card-first staging: fixed-angle walk kits, full 6-frame strides, varied pace in crowds, no frozen cards.
- Ellis picks the music cues and runs the thumbnail A/B tests.
