# Ep 4 3D build plan: techniques and pipeline (for Ellis to confirm)

Dec 3, 2026. Built from Ep 3's build notes:
- `ep3/scenes/BUILD_BRIEF.md`, `FACINGS_V3.md`, `ep3/LOOKDEV_AUDIT.md`;
- the render worktree's `ep3/blender/NOTES_*.md` and `ep3/tools/NOTES_*`;
- the Ep 4 hand-off's lessons 1-20.

The scene list is in `../PLAN_EP4.md` (12 sets, about 5:45 of 3D), and the script is `../script/SCRIPT.md`.

Nothing gets built until Ellis confirms this page.

---

## 1. Set building (the Ep 3 ch 4-5 bar)

| Technique | What it means on screen | Where it comes from |
|---|---|---|
| **Plate first, facts win** | Each set is modelled from a Flow plate (layout, proportions, palette), but the fact notes override the plate where it's wrong | Ep 2-3 method |
| **Close, readable subjects** | Figures fill the frame (the ch 4-5 porters on the hull), not specks on a horizon | Ellis, Dec 1 |
| **Built-up surfaces (the texture pass)** | Rivets and plate seams on steel; stone courses; plaster blotches with water streaks and a grimed base; wood grain in flat facets; concrete scuffs; dust and stains. Per-object material copies so shared sets stay untouched | ch 4-5, ch 15 round 2 |
| **Three depth layers in every shot** | A soft foreground prop (rail, desk edge, rope), the subject, then the background in haze | BUILD_BRIEF |
| **No big flat fills** | Every large wall is broken into panels, courses, shutters or windows; no grey blocks; no thin band of city on the horizon | Look-dev finding 10; the ch 3 round 1 rejection |
| **Life in every shot** | Wind in palms and flags, smoke, gulls, dust motes, water, a passing boat | life.py pass |
| **Polish round for thin builds** | Each set is compared side by side with the ch 4-5 hull before it goes to Ellis; anything plainer gets a second detail pass | Lesson 16 |
| **Map terrain by hand** | Any map or terrain is sculpted by hand, never from elevation data | Standing rule |

## 2. Lighting and look ("look v2", adopted in Ep 3)

| Technique | What it does |
|---|---|
| **look_v2 with `LOOK_V2=all`** | Loaded before the card hook. **cardlight**: the cards take the scene's light (warm in the sun, the shade colour in a doorway). **levels + grade**: a print stage, so nothing clips to pure white or pure black. **rim**: a thin cream edge so dark figures don't merge. **contact**: a soft shadow under each card's feet |
| **A colour script per set (`key`)** | Coloured shadows (blue-violet on cream, as in the plates) tuned per set. The Ep 4 scripts: Haiti chamber, shafts of morning light; Culebra, hot red haze; the locks, clean morning, then sunset (1999); the fleet, crisp winter sun on white hulls; the desert, heat shimmer; Magellan, storm slate; Colón, night with one moving searchlight |
| **Local volume boxes** | Haze only where it should be (light shafts through the Haiti shutters, dust in the Cut, smoke over Veracruz), not a fog over the whole frame. Each has a `NOVOL=1` switch for fast tests |
| **Practical lights** | Lamps that are visible in frame carry real light (the ch 15 pendants); bloom at ch 4-5's values |
| **Designed skies (new for Ep 4)** | The look-dev audit's "do next": flat banded skies with big cream cloud shapes, varied per set, instead of the same sky everywhere |

## 3. Sprites (card people)

| Technique | What it means |
|---|---|
| **Flow concepts first, Ellis approves** | One concept sheet per character. The prompt always says "realistic adult proportions, about 7.5 heads tall, a normal adult head size, long legs". The concept is measured (7-7.5 heads) before any sheets are made |
| **Facing v3 kit for anyone who moves** | 9 drawn standing bearings (T1-T3, every 22.5 degrees), mirrored to 16 directions; walks at 5 bearings (G1/W1/E1/H1/F1); the hook cross-fades between facings over 2-3 frames (no 45-degree pops) |
| **Background figures** | Crowds, seated lawmakers and guards get T1-T3 plus poses only, with no walks |
| **The walk method** | Every walk sheet is drawn over a pose guide (PG_*), with the concept attached and the far leg and arm in a darker shadow tone. Frames 4-6 are made in post (leg_swap or leg_guide, or mirroring for front and back walks), giving 6-frame cycles where the legs alternate. Checked in `sprite_tester.py` before any scene uses them |
| **One adult scale** | Men 1.70 m, women 1.60 m, every group; a head-scale fix (`head_fix.py`) if a set comes out big-headed |
| **Prop hand-offs** | Flow cells with **empty hands shaped to the prop**. The drawn hand pixels are recorded in set.json. Positions are solved so the giver's grip lands on the receiver's, and the holder switches only inside a grip window. The prop itself is 3D and rides one continuous eased path. Swaps are 1-frame cuts on the twos, never ghosty crossfades, with 48 samples on blend frames |
| **Rope cells** | The drawn rope is erased above the fists, and a 3D rope ends at the recorded fist point. Used for the Havana flag halyards and the locks' ropes |
| **Actions that must read** | A real arc over 4-6 eased frames (the gavel lesson). The fallback is a 2D sprite action on a still Blender plate |
| **Feet** | Feet never sink into decks or floors; leans are tilts about the feet; stepping is driven by distance (the planted foot holds) |
| **Real people** | Never modelled. Butler, Roosevelt and Wilson are seen only from behind or in silhouette. Faces come only from archival cutouts in 2D |

## 4. Cameras and motion

- **Camera moves:** a camera rig with a depth-of-field aim empty; Bezier easing; no dead stops; motion blur; cut on motion. Nothing clips through the lens.
- **Staging:** card-first (fixed-angle walk kits). Paths run straight across the frame or straight down the lens; columns are seen from behind; every gesture has a target to point at.
- **Crowds:** never in sync. Pace, phase and pose are staggered, and a few figures get their own actions.
- **Holds and timing:** cards about 6 s or less; shots timed to the script's lines (178 wpm plus holds, 1 s handles), each with a `<set>_edit.py`.
- **Check the motion, not just the stills.** Every motion preview is watched frame by frame for floating props, sliding feet, pops and edge-on cards, and every problem that couldn't be fixed is reported.

## 5. New for Ep 4 (not done in Ep 3)

| Need | Approach |
|---|---|
| **Film-style cold open (Haiti)** | Close **insert cards**: the officer's hand with the folded paper, a pen stopping on a page, the latch dropping. Made as large Flow cells (like Ep 1's hand cards) so they hold up close. A corridor follow-shot from behind, a reverse wide, the doors shut from inside, an exterior with the flag |
| **Sixteen battleships** | One detailed 1907 battleship (Connecticut class), from a Flow side-view plate, instanced 16 times with small variations (flags, smoke, wake phase) |
| **Open water and storm sea** | Following the water lesson: distant, moving, with air (never splashy or close). The Magellan storm is big faceted swells with spray cards; the bay at Hampton Roads is calm with long wakes |
| **The desert column** | Dust trails as volume puffs on the truck and horse paths, heat shimmer through a compositor displacement on the far plane, and the JN-3 biplane from a side-view plate |
| **The 1999 reprise of the locks** | The same set, relit for sunset, with a modern ship model and both flags on rope cells |

## 6. Pipeline and order

1. **Flow prompts rewritten** for the 12-set list (the current `flow/FLOW_PROMPT.md` predates it):
   - scene plates and side views (the *Oregon*, a 1907 battleship, the SS *Ancon*, the JN-3, a 1999 ship);
   - insert cells;
   - character concept sheets.
2. **Flow generation** (x1, one output per request, in the "EP4" project), then the **concept sheets go to Ellis for approval**.
3. **Sprite sheets:** T1-T3, plus walks for the movers, plus poses (including empty-hand prop cells). Then cut, leg-swap, head check, tester. The sets:

   | Set | Who |
   |---|---|
   | ep4_haiti_lawmaker | Haitian lawmakers, 1917 |
   | ep4_gendarme | Haitian gendarmes, 1917 |
   | ep4_officer | The Marine officer, from behind only |
   | ep4_canal_worker | West Indian canal workers |
   | ep4_goldroll | Gold-roll Americans |
   | ep4_sailor98 | Stokers and lookout (the Ep 3 stokers can be reused) |
   | ep4_cuban_crowd | The Havana crowd, 1902 |
   | ep4_colombian_soldier | Colombian soldiers, 1903 |
   | ep4_marine1912 | Marines and sailors, 1912-17 |
   | ep4_cavalry1916 | Cavalry and truck crews, 1916 |
   | ep4_sailor1907 | Sailors on the fleet's rails, in whites |
   | ep4_official1999 | Canal officials, 1999 |

4. **A build spec per set** (`ep4/scenes/<set>_BUILDSPEC.md`): shots, lines and timings from the script, facts, plates, sprite needs.
5. **Set builds, one at a time:**
   - first and last frame stills at 50%, a contact sheet, one fix round;
   - motion previews at 50%, 24 fps, 24-48 samples;
   - a rough animatic per set.
   - Ellis reviews each set before the next.
6. **Build order:** the hero sets first, so the bar is set early:
   - **SET 11 Haiti chamber** (the cold open and the climax);
   - SET 4/5 Culebra Cut and pay car;
   - SET 6 the locks (1914 and 1999);
   - SET 6b the fleet;
   - SET 9 the desert;
   - SET 1 Magellan;
   - then SET 2 Havana, SET 3 Colón, SET 7 Corinto, SET 8 Veracruz, SET 10 Port-au-Prince.
7. **Storage:**
   - Renders go to `C:\15minhistory_renders\ep4\previews\<set>\`.
   - Frames go to `tests/ep4_preview/<set>/` (git-ignored), deleted after the mp4s pass ffprobe.
   - Never D:, never git.

## 7. Agents and limits

- **Subagents:** Opus, effort medium, set explicitly. Each gets a full brief (this page, plus its build spec, plus the Ep 3 patterns to copy). Their contact sheets are checked before anything is reported to Ellis.
- **One Blender process at a time on the machine.** The Ep 3 session is rendering now. Ep 4 builders check `tasklist` before every run and wait their turn, so 3D renders interleave with Ep 3's finals.
- **Flow in Chrome:** one agent drives it at a time (by JS and `find`, as in Ep 3).

## 8. Before any 3D can run: the kit

This Ep 4 branch is cut from `main`, which has neither the Ep 2 nor the Ep 3 kit. The kit includes:
- `render/cards_hook.py` with facing v3;
- `look_v2.py`, `life.py`, `card_extras.py`;
- the sprite tools and sprite sets.

The Ep 2 kit is committed on the Ep 3 branch. All the Ep 3 work (63 files) is still uncommitted, because the Ep 3 session is still changing it. The plan was for the Ep 3 session to commit first, then merge it into this branch. The Flow work (steps 1-3) and the build specs (step 4) don't need the kit, so they can start now.
