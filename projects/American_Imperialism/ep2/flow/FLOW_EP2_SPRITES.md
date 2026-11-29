# Google Flow, Ep 2: sprite sets (step 2, after the approved concept sheets)

Project: "Nov 27 - 16:48" in Ellis's Flow (the same project as the concept sheets and plates). Started Nov 27 evening.

## How it is being run (Nov 27)

- Flow's prompt box ("Hey Ellis, what do you want to create?", Nano Banana 2.1) **keeps only two attachments**: adding a third
  replaces the second, and clicking an attached thumbnail removes it. So each set attaches **(1) the template
  `TEMPLATE_v3_three_figures.png`, (2) the character's `concept_<id>.png`**, and the scene plate is dropped (Ep 1 rule R4.10:
  keep the character reference, drop the plate). The prompt names them in that order.
- Uploads from disk: patch `HTMLInputElement.prototype.click` so a file input is kept in the DOM instead of opening the
  dialog, click "Upload media", then the extension's file upload on that input.
- Prompts are typed as one paragraph (a newline would send early); `|` separates the left, middle and right boxes.
- Image codes per `tests/lookdev/cut_sets.py`: A1/A2 turnaround, E1 strict profile walk, F1 back walk, G1 front walk,
  P1/P2 poses. Save results as `flow/in/poster_<id>_<code>.png`.

## Order and images per character

| id | Images | Notes |
|---|---|---|
| garcia | A1 A2 E1 F1 P1 P2 | P1 has the cold open's profile (hat to chest) and the ch 10 letter-writing pose. **Sent Nov 27** |
| mambi | A1 A2 E1 F1 P1 | P1: waiting in the column, resting, kneeling on the ridge |
| mambi2 | A1 A2 E1 P1 | flag bearer |
| us_inf | A1 A2 E1 P1 | P1: port arms, the glance at the other sentry, back view on guard |
| roosevelt | A1 A2 E1 F1 P1 | F1 is a back climb |
| rider | A1 A2 E1 F1 | F1 back climb; **bolt-action Krag carbine, no lever** (concept sheet slip) |
| buffalo | A1 A2 E1 F1 P1 | F1 back climb; **bolt-action Krag carbine, no lever** |
| spanish | A1 A2 P1 | |
| newsboy | A1 E1 P1 | E1 is a run; **no ground line** (concept sheet slip) |
| pressman | A1 P1 | |
| proctor | A1 P1 P2 | |
| farm_w, farm_m | A2 F1 | seen from behind |
| port_off | P1 | |
| extras | one image each | Martí writing seen from behind; an orderly and cots; a child |

## What worked (Nov 27 evening)

- **The one long six-image prompt failed** twice in the bottom prompt box ("Something went wrong", Try again failed too).
- **What works: the Flow assistant side panel, a fresh session, one image per message.** First message: attach the concept
  sheet and the template, then a short prompt for A1. Every later image goes in the same session as a short follow-up
  ("same concept sheet and green template, match A1 and A2 exactly ..."), sent with Enter. Flow attaches the earlier results
  itself as ingredients. Nano Banana 2.1, about 40-60 s. **One output per request** (Ellis, Nov 27): the project's Agent settings → Image defaults set to x1 (it was 2x for García).
- Flow ignores "exactly three figures" for turnarounds and walks: it draws **five figures** in the concept-sheet layout. They
  come out on clean flat green and cut fine (cut by figure, not by box). Pose images did come back as three.
- **Walk frames:** asking for "five frames, every figure at EXACTLY the same angle as the side view in A1" gave one take with a
  3/4 frame and one take all in true profile. Check every walk frame's facing before wiring (lesson R4.15).
- **Typing safety:** Flow has single-key shortcuts. Typing when the prompt box isn't focused toggles filters and switches the
  box to video mode. Check `document.activeElement` is the "What's next?" box before typing.

## García: done in Flow (Nov 27), not yet downloaded

| Code | Takes | Pick |
|---|---|---|
| A1 | 1 | 5 figures: front, 3/4, side, side with hat to chest, side. On model, scar visible |
| A2 | 2 | both good: 3/4 back, back, back, side, 3/4 front left |
| E1 | 2 | **take 2** (all frames in profile); take 1 has a 3/4 frame. Frames sit close: check the cut |
| F1 | 2 | both good, consistent back views |
| P1 | 2 | profile hat-to-chest, 3/4 looking left, seated writing at the camp table |
| P2 | skipped | optional; not needed by any planned shot yet |




## mambí: done in Flow (Nov 27), one output each, not yet downloaded

| Code | Result |
|---|---|
| A1 | 5 figures, on model (cockade, patches, hammock roll, barefoot) |
| A2 | 4 figures: back-ish 3/4, back, side, 3/4 front left |
| E1 | 5 frames; **frame 2 turned 3/4, skip it** (frames 1, 3, 4, 5 in true profile) |
| F1 | 5 clean back-walk frames |
| P1 | 3 poses: waiting in the column (3/4 back), sitting resting, kneeling watching from the ridge |

## mambi2 (flag bearer): done in Flow (Nov 27), downloaded

**Multi-image test** (Ellis: "try multiple images at one time again"): one side-panel message asking for "FOUR separate
images, one output each, labelled A1, A2, E1 and P1" **worked**: Flow made four separate images in parallel, about 90 s in all.
But it followed the prompt less well: A1 good, A2 usable (one walking figure), **E1 was mostly standing figures and P1 repeated
the turnaround.** Both were redone singly in the same session and came out right. Rule going forward: **batch the
turnarounds (A1 + A2) together; send walks and pose sheets one at a time.**

| Code | File | Result |
|---|---|---|
| A1 | `poster_mambi2_A1.jpg` | batched; good |
| A2 | `poster_mambi2_A2.jpg` | batched; usable (left figure is walking) |
| E1 | `poster_mambi2_E1.jpg` | single redo; five true-profile walk frames with the flag. The batched miss is `_E1_bad` |
| P1 | `poster_mambi2_P1.jpg` | single redo; profile with flag streaming, 3/4 back to the city, at ease. The batched miss is `_P1_bad` |

All Flow downloads are 1376x768 JPEG (Flow's Download button). The page tiles are lower-quality WebP previews of the same size.

## The other 11 characters: done in Flow (Nov 27 night), downloaded to `flow/in/`

Method: a fresh side-panel session per character; attach `concept_<id>` + template through the asset picker's search box;
batch A1 + A2 in one message, then walks and pose sheets one message each; download each result with Flow's Download button
right after it finishes. Contact sheet of every kept image: `flow/in/_sprites_contact_ep2.jpg`.

| id | Files | Notes |
|---|---|---|
| us_inf | A1 A2 E1 P1 | E1 is one consistent **three-quarter** angle, not true profile (use as a 3/4 walk) |
| roosevelt | A1 A2 E1 F1 P1 | F1 back climb with revolver raised; frames tight, last frame near the right edge |
| rider | A1 A2 E1 F1 | **Carbines fixed by an edit** ("change ONLY the gun ... plain trigger guard, NO lever loop, bolt handle"); pre-edit files kept as `_lever`. E1: frames 1-2 turned 3/4, frames 3-5 true profile |
| buffalo | A1 A2 E1 F1 P1 | Same carbine edit (`_lever` kept). E1 consistent 3/4 angle. F1 frame 2 turns to show the face: skip it. P1 right figure near the edge |
| spanish | A1 A2 P1 | P1: tower sentry profile, bayonet advance, leaning on rifle |
| port_off | P1 | at attention, cap-to-chest apology, seated in the boat |
| newsboy | A1 E1 P1 | no ground line (fixed by asking for none); E1 is a clean profile run; P1 has the open front page facing us (bars, no letters) |
| pressman | A1 P1 | P1 sheet shows a stray "NO" lettering; the lever pose came with a piece of machine (cuts as a separate blob) |
| proctor | A1 P1 | P1 first try hung >2 min, stopped and resent shorter. P2 skipped (P1 covers reading, speaking and the back view) |
| farm_w | A2 F1 | back views and a clean back walk |
| farm_m | A2 F1 | back views and a clean back walk |

Not made yet: the single-image extras (Martí writing seen from behind, an orderly with cots, a child for the farm woman).
Flow lesson: concept sheets override text on hardware (the lever-action carbines came back every time from text alone); an
edit pass on the finished image fixed it on the first try.

## Extras (Nov 27 night), downloaded and cut

| File | What | Cards |
|---|---|---|
| `poster_marti_P1.jpg` | Martí seated at the crate desk by candle, 3/4 back and full back; standing at the tent flap (came with tent cloth, not used) | c_marti pa1, pa2 |
| `poster_orderly_P1.jpg` | Hospital Corps orderly (red-cross armband): carrying a basin, offering a cup, 3/4 back with a blanket | c_orderly pa1-3 |
| `poster_cots_D1.jpg` | props: empty cot, cot with a sleeping soldier, stool with basin and bottles | c_cots da1-3 |
| `poster_child_A2.jpg` | the farm woman's daughter, about 7: back views and a back walk reaching up for her mother's hand | c_child tb1-2, fa1-3 |
| `poster_garcia1874_P1.jpg` | García in 1874 (aged 35): dark hair and beard, no scar, hat on; back, 3/4 back, profile | c_garcia1874 tb1-2, ta3 |

Martí's own face appears only as a photograph on the desk (script rule); his sprite is used from behind.

## Philippines, 1901 (Nov 28): the ph_town set, reused in Ep 3

Concept plate `in/concept_ph_town_1901.jpg` (also in `ep3/flow/in/`), made from the countryside set still as a style reference.
Villager concept sheets `in/concept_ph_man.jpg`, `concept_ph_woman.jpg`, `concept_ph_child.jpg` (style from `concept_farm_m`),
then sprite sheets with the green template, one message per sheet in one session per character:

| id | Files | Notes |
|---|---|---|
| ph_man | A1 E1 F1 P1 | salakot, camisa, bolo. E1: frames 1,2,4,5 a consistent 3/4 walk (frame 3 profile, skipped). P1: hoeing, rice sack, squatting |
| ph_woman | A1 E1 F1 P1 | baro't saya, bilao basket. E1: frames 3-5 profile (1-2 turned toward us). P1: winnowing, holding a child's hand, hand at chest |
| ph_child | A1 E1 F1 | boy about 8, hat on his back. E1 is a consistent 3/4 run |

Cut by `ep2/tools/cut_cards_ep2.py cut ph_man ph_woman ph_child` (spec in `cards_spec_ep2.py`).
Quote card halftones (Nov 28): `qc_<name>_halftone.jpg` for Hay, García, Hearst, de Lôme, Proctor, Martí: the archival photo
plus the Hay halftone attached as the style reference.

## Facing-audit walks and the Park Row street cast (Nov 28)

From the facing audit's list (`ep2/blender/NOTES_facings.md`): us_inf E2 (profile march) and F1 (back, frames 3-5 turn 3/4 =
ha), spanish E1 (frame 4 skipped) and F1, farm_w W1 (3/4) and A1 (front stand; her E1 never came out in profile, unused),
farm_m W1, E1 and A1, child A1 and E1 (reference: `poster_child_A2` uploaded as `ref_farm_child`).
Park Row: `ref_gentleman`, `ref_clerk` and `ref_newsboy` (sheets made from the Ep 1 / Ep 2 card cells) uploaded as
references for gentleman and clerk E1/F1 and the newsboy's F1 back run; new concept sheets `concept_teamster.jpg` and
`concept_nyc_woman.jpg`, each then A1, E1, F1. New ids nyc_gent and nyc_clerk keep the Ep 1 stands through an A1 sheet built
from the Ep 1 cells. Flow names each download after the asset's title, which is also what the asset search box finds.
