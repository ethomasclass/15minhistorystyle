# Ep 3 cold open: sprite sheet plan (card people and birds)

Nov 29, 2026. Plan only: nothing generated yet. For the cold open (script ch 1) and the Balangiga return (ch 10), built
around the Flow plates in `FLOW_COLD_OPEN.md` and the set brief in the render repo (`ep3/blender/BRIEF_coldopen.md`).
Method: the Ep 2 sprite method (`../../ep2/flow/FLOW_EP2_SPRITES.md`, `../../PRODUCTION_PLAYBOOK.md` §4).

**Ellis's ask (Nov 29):** a full set of facings and movements for every sprite, so the camera can go anywhere; Flow
folders named.

---

## 1. The full kit (every character gets all of it)

The render kit picks a drawing by the card's bearing to the camera (facing v2: toward 0°, 3/4 front 45°, profile 90°,
3/4 back 135°, back 180°; mirrors fill the other side). A character with every bearing drawn, standing and walking, never
falls back to a bobbing still, so any camera angle works.

| Code | Image | What's in it | Cell names after cutting |
|---|---|---|---|
| **A1** | Turnaround, front half | front, 3/4 front right, profile right (standing, arms relaxed) | `ta1-3` |
| **A2** | Turnaround, back half | 3/4 back right, back, 3/4 front LEFT | `tb1-3` |
| **G1, G2** | Front walk (toward 0°) | frames 1-3, then 4-6 of one cycle | `ga1-6` |
| **W1, W2** | 3/4 front walk (45°) | frames 1-3, 4-6 | `wa1-6` |
| **E1, E2** | Strict profile walk (90°) | frames 1-3, 4-6 | `ea1-6` |
| **H1, H2** | 3/4 back walk (135°) | frames 1-3, 4-6 | `ha1-6` |
| **F1, F2** | Back walk (180°) | frames 1-3, 4-6 | `fa1-6` |
| **P1...** | Poses | three per image, each pose drawn at the bearings its shots need | `pa`, `pb`... |

That's **12 images** for the turnaround and walks, plus the pose sheets.

Rules carried over from Eps 1 and 2:
- **Walks are "SIX frames of ONE complete walk cycle"**, split across two images (frames 1-3, then 4-6, "continuing the
  same cycle so frame 6 leads back to frame 1"), so the legs alternate. Every walk heads image-right; `fa`/`ga` face away
  and toward. Check every frame's facing on the contact sheet (a 3/4 frame inside a profile walk gets dropped).
- **Three figures per image**, wide gaps, flat `#00FF00`, template `ep1/flow/refs/TEMPLATE_v3_three_figures.png`, plus the
  character's concept sheet as the second attachment (Flow keeps two). No ground line, no props drawn in unless asked.
- **Side panel, a fresh session per character, one image per message, x1.** Turnarounds A1 + A2 may go as one message;
  walks and poses singly.
- **Faces simplified, as the series cards are.** No likeness of any real person (the 2018 official is a generic officer,
  seen mostly from behind). Respectful, period-accurate (or present-day accurate) clothing, no caricature.

## 2. The cast

### 1901 (dawn breakfast, the bell; ch 10 return)

| id | Who | New or reused | Images |
|---|---|---|---|
| **us_c9** | A private of Company C, 9th U.S. Infantry, at breakfast, Sept 1901: dark blue flannel shirt, sleeves rolled, khaki trousers, canvas leggings, campaign hat, braces; **unarmed** (they were at breakfast, rifles in the barracks). | New concept + full kit | concept + 12 + 4 poses = **17** |
| **bal_man** | Balangiga townsman, 1901 | **Completes** `c_ph_man` (has `ta tb wa fa pa`; missing `ea ga ha` and the second half of each cycle) | E1 E2 G1 G2 H1 H2 + 2 poses = **8** |
| **bal_woman** | Balangiga townswoman, 1901 | Completes `c_ph_woman` (has `ta tb ea fa pa`; missing `ga wa ha`) | G1 G2 W1 W2 H1 H2 + 1 pose = **7** |
| **bal_child** | Child, 1901 | Completes `c_ph_child` (has `ta tb wa fa`; missing `ea ga ha` and poses) | E1 E2 G1 G2 H1 H2 + 1 pose = **7** |
| (reuse) | `c_us_inf` (Ep 2 regular with rifle): already a full kit (`ta tb ea wa ga ha fa pa`) | Reused as is for the sentry and distant patrols | **0** |

**us_c9 poses** (each pose at front, 3/4 back and back unless noted):
- **P1 seated at the mess table** (the bench not drawn): eating with a spoon; drinking from a tin cup; elbows on the table
  reading a letter (mail had arrived the night before, B3a). Front, profile, 3/4 back, back.
- **P2 the look-up (the shot 4 beat):** three drawings in one take: cup at the lips; cup lowered; head turned up toward
  the tower. Drawn at profile and 3/4 back (the camera is behind and to the side).
- **P3 standing at breakfast:** holding a tin cup; carrying a plate; stretching. 3/4 front, profile, 3/4 back.
- **P4 (ch 10) hauling on a rope** to lower a bell: leaning back with both hands on a rope (front, profile, back).

**bal_man / bal_woman / bal_child poses** (ch 10, "forced labor" and the square): man sweeping with a broom (3-frame loop),
man carrying a basket; men seated on the ground under guard, side and back; woman with a basket on her head; child sitting.

### 2018 (the covered court)

| id | Who | Images |
|---|---|---|
| **ph18_man** | Filipino man, 30s-50s: polo shirt or T-shirt, jeans, rubber sandals or sneakers, a cap on some | concept + 12 + 3 poses = **16** |
| **ph18_woman** | Filipino woman, 30s-50s: blouse and skirt or slacks, a folding fan; Sunday-best for a church day | concept + 12 + 3 poses = **16** |
| **ph18_kid** | A boy of about 9 (a girl as the mirror variant in the concept: two figures on one sheet) | concept + 12 + 2 poses = **15** |
| **ph18_lola** | An elderly woman with a fan and a rosary, and an elderly man with a cane (one concept, two characters) | concept + 12 + 12 + 2 poses = **27** |
| **priest18** | A Filipino Catholic priest in a white alb and a gold-trimmed stole | concept + 12 + 2 poses = **15** |
| **vet18** | An American veteran in his 70s: a veterans' cap, a windbreaker over a polo, slacks | concept + 12 + 1 pose = **14** |
| **officer18** | A Philippine military officer in a service uniform with a cap (generic, no likeness of anyone; seen mostly from behind) | concept + 12 + 2 poses = **15** |

**2018 poses** (each at front, 3/4 back and back, because the camera sits among the crowd):
- **ph18_man:** phone held up filming; applauding; seated in a plastic chair; a child on his shoulders (a paired card with
  ph18_kid's "on shoulders" pose); reaching out to touch the bell.
- **ph18_woman:** phone up; hand on the chest; applauding; seated; reaching to touch the bell.
- **ph18_kid:** on shoulders (pairs with ph18_man); waving; standing on a chair to see.
- **ph18_lola:** seated with fan; standing with cane; touching the bell.
- **priest18:** blessing with a raised hand; standing beside the bell with hands folded.
- **vet18:** standing with hands clasped; applauding.
- **officer18:** **pulling the bell rope** (3 drawings: reaching, pulling, letting go; profile and 3/4 back); standing at
  attention.

### Birds (both eras)

| id | What | Images |
|---|---|---|
| **pigeon** | A rock pigeon (grey with iridescent neck): flight cycle, six frames, side and from below; perched side, front and back; take-off, three frames | **4** (no concept needed; style reference only) |

## 3. Which shots use what

| Shot | Sprites | Bearings the camera sees |
|---|---|---|
| 1 2018 bell close | pigeon (take-off, flight), officer18 hands on the rope at frame edge | flight side/below; officer 3/4 back |
| 2 2018 crowd | ph18_man, ph18_woman, ph18_kid, ph18_lola, vet18, priest18; seated rows, standing behind, phones up | mostly back and 3/4 back; front for the far side of the court |
| 3 the slip / pull-back | pigeon (1901 roosting, then going up); us_c9 tiny in the square | perched, flight; seated back |
| 4 1901 breakfast | us_c9 seated (P1), the look-up (P2), standing (P3); c_us_inf sentry walking (Gamlin); bal_* far off at the edges | back, 3/4 back, profile; the sentry crosses in profile |
| 5 empty belfry | none | |
| ch 10 return | us_c9 (P1, P2 again in afternoon light; P4 lowering the bells), bal_man sweeping, men under guard, bal_woman, bal_child | all |

## 4. Flow organisation (named folders)

- **Project:** rename "Nov 29 - 14:33" (where the plates already are) to **`EP3 · Cold Open`**.
- **Library collections** (Flow's Library +), one per job:
  - `EP3 CO · 01 Plates` (the six plates already made)
  - `EP3 CO · 02 Concepts` (the eight concept sheets, for Ellis's approval)
  - `EP3 CO · 03 Sprites · us_c9`
  - `EP3 CO · 04 Sprites · bal_man bal_woman bal_child` (the completions)
  - `EP3 CO · 05 Sprites · ph18_man`, `· ph18_woman`, `· ph18_kid`, `· ph18_lola`
  - `EP3 CO · 06 Sprites · priest18 vet18 officer18`
  - `EP3 CO · 07 Sprites · pigeon`
- **Assistant sessions** named the same as the collection they feed (one session per character).
- **Asset titles = codes** (`us_c9_A1`, `us_c9_E2`, `ph18_man_P1`...), because Flow names downloads after the title and the
  asset search finds them by it. Downloads go to `ep3/flow/in/sprite_<id>_<code>.jpg`.

## 5. Order, approvals and cost

1. **Concept sheets first (8):** us_c9, ph18_man, ph18_woman, ph18_kid, ph18_lola, priest18, vet18, officer18. Ellis
   approves them before any sprite sheet (Ep 2 method; hero likeness and period dress get fixed here, not later).
2. **Phase 1 sprites, what the cold open stills need first (about 66 images):** us_c9, ph18_man, ph18_woman, officer18,
   pigeon.
3. **Phase 2 (about 71):** ph18_kid, ph18_lola, priest18, vet18.
4. **Phase 3, the 1901 completions for ch 10 and beyond (22):** bal_man, bal_woman, bal_child.

In all: **8 concepts and about 160 sprite images.** At about 40-60 s each in the side panel, that's roughly two and a half
to three hours of generation, spread over sessions, and it spends Ellis's Flow credits (x1 on every request).

## 5b. Progress

**Nov 29: Flow set up and concepts made.**
- Project renamed `EP3 · Cold Open`. All ten collections created as named in §4 (01 Plates through 07 pigeon). Images aren't
  sorted into them yet: Flow's per-image menu has no "add to collection"; try dragging tiles onto the collection in the
  sidebar next session.
- References uploaded to the project: the poster style strip, the Ep 2 concept sheets (us_inf, ph_man, ph_woman, ph_child)
  and **`TEMPLATE_v3_three_figures.png`** for every sprite sheet.
- **Eight concept sheets made** in session "Historical Documentary Character Concepts" (x1 each), downloaded at **2K**
  (2752x1536, Flow's "Download › 2K Upscaled"; 1K is the original 1376x768, 4K needs an upgrade) to
  `in/concept_<id>.jpg`: us_c9, ph18_man, ph18_woman, ph18_kid, ph18_lola (with lolo), priest18, vet18, officer18.
  - us_c9, priest18, vet18, officer18: the full five-panel layout on cream. ph18_man: right, but on a grey-white background.
    ph18_woman: five full figures in divided panels, no head-and-shoulders (usable for the look). ph18_kid and ph18_lola:
    two characters per sheet as asked, no head-and-shoulders.
  - **Waiting for Ellis's approval before any sprite sheet.**
- The six plates were re-downloaded at 2K too, except plate 3 (belfry with bells), which sits in a version stack and can
  only be reached as a preview: regenerate or download it by hand from the "Colonial Philippine Church Bells" session.

## 5c. Phase 1 sprites (Nov 29, evening)

Sheets in `in/sprites/sprite_<id>_<code>.jpg` (Flow originals, 1376x768, pulled from the page at full size via the image URL
with `=s0`; superseded takes in `in/sprites/_superseded/`).

| id | Done | Notes |
|---|---|---|
| us_c9 | A1 A2, W1k W2i, E1k E2i, H1k H2i, F1, G1k G2i, P1-P4 | Cup dropped from turnaround/walks (it kept vanishing between frames); the cup lives in the breakfast poses. Cut: `c_us_c9` (37 cells) |
| officer18 | A1 A2, W1k W2i, E1k E2i, H1k H2i, F1, G1, P1-P3 | Flow drew the template's box outlines and ground lines; the Ep 3 cutter strips them. Cut: `c_officer18` (35 cells) |
| ph18_man | A1 A2, W1k W2i, E1k E2i, H1k H2i, F1, G1, P1 P2 | Came back on GREY (followed the grey concept); fixed with one batch Flow edit "replace only the background with #00FF00" (all twelve in one message, figures unchanged). Not cut yet |
| ph18_woman | A A_2, E1pg, W1, H1, F1, G1 (one sheet per direction; leg_swap / mirroring make the other half) | Walks EMPTY-HANDED (the handbag doubled and darkened the figure). Every walk = concept + one pose guide attached (guide alone gave a younger off-model woman). Takes and targeted edits: W1 middle drifted to profile, F1 middle and G1 left drifted sideways, each fixed with one "redraw only the X figure" edit; far-leg darkening is weak on W1 frames 2-3 and H1 (leg_swap can seed from the feet). Poses P1 phone up / P2 applauding (each front, 3/4 back, back), P3 hand on chest, seated on a plastic chair (twice: one spare), reaching to touch (3/4 back): all first takes; no bag in poses either (it would pop in and out between walk and pose cards) |
| pigeon | PE (perched: side, front, back), FS (flight from the side, 6 frames), FB (flight from below, 6 frames), TO (take-off, 3 frames) | Made from the style reference alone, then PE attached as the design for FS/TO and FS for FB. FB frame 4 came out lopsided (one wing missing): one "redraw only frame 4" edit. All key into separate figures. Not cut yet (cut after ph18_man/ph18_woman so the spec isn't edited twice at once) |

**Lessons:**
- Flow follows the concept sheet's background: always say "flat #00FF00, NOT cream/grey" in the first message.
- Flow silently skipped one request (ph18_man W2) and labelled the next image by its own idea; match downloads to labels.
- **Walk legs:** even with explicit "far leg forward / near leg forward" keys, Flow mostly draws the same leg forward in
  profile and 3/4. The tester (`ep3/tools/sprite_tester.py`) showed: front and back walks alternate (with mirroring);
  profile walks don't alternate for either character; officer 3/4 front doesn't; both 3/4 back walks lack a near-leg
  contact. **Proposed fix: pose-guide templates** (mannequin silhouettes drawn in the exact contact/passing poses, near leg
  and far leg in two colours) attached instead of the plain box template, since Flow copies attached layouts closely.

**Pose-guide test (Nov 29, night):** the guides (`../../flow_templates/pose_guides/`, 13 PNGs + README, uploaded to the
Flow project) give clean, consistent contact/down/passing shapes at one angle, but Flow still drew the near (laced) leg
forward in both PG_profile_a and PG_profile_b (`in/sprites/_superseded/pgtest_us_c9_Ea/Eb.jpg`; Eb's middle frame became a
running leap and Flow wrote "E-b" in the corner). Conclusion: guides help poses and consistency (keep them for turnarounds,
seated poses and new characters); leg order in profile/3/4 is fixed in post by a deterministic **leg-swap** tool
(render repo `ep3/tools/leg_swap.py`, in progress), the same way mirroring fixes front/back walks.

**Flow page gotchas (ph18_woman session):**
- The side panel sometimes collapses after a result; a coordinate click then lands on a grid tile and opens the image
  editor (`/edit/...`). Click the prompt box and send button by page ref (`find` "What do you want to create",
  "Start generation"), not by coordinates.
- Pull the result as the LAST image in the side panel, not "any new image on the page": the grid re-renders with new
  URLs (one grab pulled 16 old images) and the attached guide in the user message also counts as new.
- A third edit on the same sheet tends to regress (W1 take 4 darkened both legs): stop at the best take.

## 6. After Flow (render repo)

- Cut with a copy of the Ep 2 cutter (`ep2/tools/cut_cards_ep2.py` → `ep3/tools/cut_cards_ep3.py` + `cards_spec_ep3.py`),
  `expect=` the figure count for toward-camera walks, into `tests/lookdev/assets/sprites/c_<id>/` with `"facing": 2`.
- The completions merge into the existing `c_ph_man`, `c_ph_woman`, `c_ph_child` sets (new `ea`/`ga`/`ha` cells and the
  second half of each cycle); re-check their `set.json` hand edits, which a re-cut overwrites.
- Wire an "Ep 3" block into `render/cards_hook.py` SPRITE_SETS; check facings with `ep2/blender/facing_test.py` before
  any motion render; contact sheets per set.
