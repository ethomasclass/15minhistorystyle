# CH67 log: Ep 3 ch 6-7 (Faneuil Hall, the Senate vote, Santa Mesa)

Dec 1, 2026. Scene agent CH67. Brief: `AGENT_BRIEF.md`. Shot plan: `ch67_SHOTS.md`. Facts: `../research_v2/FACTS_ch67.md`.

## Done
- **Research:** `FACTS_ch67.md`. Faneuil Hall, June 15, 1898 confirmed. The hall interior is from the NPS. The Senate vote was in
  executive session, so the galleries were cleared (likely; VERIFY in the Executive Journal). Leaflet date conflict: the
  *Address* is dated Feb 10, 1899, after the vote. Grayson was on a 3-man patrol (with Pvt. Orville Miller and one other)
  and met 4 Filipino soldiers at about 8:30 p.m. No moon until after midnight (last quarter Feb 3). Rifle: .45-70 trapdoor
  Springfield, black powder. Filipino soldiers: rayadillo and straw hats.
- **Shot plan:** `ch67_SHOTS.md`, with 4 decisions for Ellis: empty galleries at the vote; a generic leaflet, not the 1899
  *Address*; one or two soft extra soldiers behind Grayson; no one shown hit.
- **Senate set notes** (Ep 1 `ep1/blender/senate.py` has no people): see "The Senate set: what to change" in the shot plan.
- **Flow:** 33 generations used of about 35. Collections `EP3 CH67 · 01 Plates`, `02 Concepts`, `03 Sprites · grayson99`,
  `04 Sprites · ph99_sol` exist, but Flow drops results in the main grid, not the collections (expected, per the
  coordinator). Uploaded as named Flow assets: `concept_grayson99.jpg`, `concept_ph99_sol.jpg`,
  `concept_nyc_gent_ch67.jpg`, `concept_nyc_woman_ch67.jpg` (the last two are the Ep 2 poster A1 sheets).

## Plates (`flow/in/ch67/`)
| File | Verdict |
|---|---|
| `ch67_1_faneuil_hall_from_back.jpg` | Strong. Galleries on Doric columns, the painting, bunting, rows of hats, small speaker. B1 hero |
| `ch67_2_faneuil_leaflet_row.jpg` | Good B2. The leaflet is passed hand to hand (benches here, not chairs: use chairs) |
| `ch67_3_senate_empty_gallery_leaflet.jpg` | Strong S3/S4. Empty galleries, the leaflet on the rail, skylight |
| `ch67_4_santa_mesa_post_night.jpg` | Good N1 layout. It has a cream border, and the shirt is drawn plaid (should be plain navy) |
| `ch67_5_santa_mesa_reverse_approach.jpg` | Strong N2. Over the shoulder, 4 small figures (their hats came out as salakots: use wide straw hats) |
| `ch67_6_santa_mesa_line_wide.jpg` | OK N5. The sky is slightly green, and a sentry box and campfire were added: ignore those |
| `ch67_7_detail_sheet.jpg` | Good. Bamboo fence, breastwork, lantern, blockhouse, water main, banana/bamboo, leaflet x6 (front/back/open/tumbling), Doric column and bunting, folding chair, globe lamp |

## Concepts (`flow/in/ch67/`)
- `concept_grayson99.jpg`: front, 3/4, profile, back, head. Measured about 7.2 heads (skull to neck; the campaign hat adds
  about 0.5 head). Plain navy flannel shirt, campaign hat, sky-blue trousers, leggings, looped belt, canteen, trapdoor rifle.
- `concept_ph99_sol.jpg`: same layout and scale. It has **dark outlines** (off-style), and every sheet copies them. Accepted
  because the figures are seen small at night. Re-do the concept if they are ever seen close.

## Sprite sheets (`flow/in/sprites/`), figures left to right with ACTUAL bearings
| Sheet | Figures (bearing estimates) | Notes |
|---|---|---|
| `sprite_grayson99_G1.jpg` | walk 0: f1, f2, f3 | Good, legs alternate. The far-limb shading flips sides in f3 (front view, mirrored anyway) |
| `sprite_grayson99_W1.jpg` | walk ~70 (not 45): f1, f2, f3 | Body nearly profile. f3 repeats f1 (no passing pose). Weak: re-roll candidate |
| `sprite_grayson99_E1.jpg` | walk 90: contact, down, passing | Good, far leg darker |
| `sprite_grayson99_H1.jpg` | walk ~140: f1, f2, f3 | OK. Far-leg shading weak. Rifle on the RIGHT shoulder here (it's on the LEFT in G1/W1/E1) |
| `sprite_grayson99_F1.jpg` | walk 180: f1, f2, f3 | Weak: f1 is nearly a standing pose. Re-roll candidate |
| `sprite_grayson99_T1.jpg` | **4 figures:** 0, ~25, ~35, ~55 | Good. Rifle slung on the left |
| `sprite_grayson99_T2.jpg` | **4 figures:** 0, ~40, 90, 180 (copied the concept layout) | Only the 90 is usable |
| `sprite_grayson99_T2b.jpg` | stray pair of boots, ~35, 90, 180 | Failed retry (concept crop). Only the 90 is usable. **67.5 and 112.5 still missing** |
| `sprite_grayson99_T3.jpg` | ~135, ~155, 180 | Good. Placed right of the template slots. Rifle on the right shoulder |
| `sprite_grayson99_P1.jpg` | rifle_rest / on guard: 0, ~40, 90 | Good (close to the concept's own figures) |
| `sprite_grayson99_P2.jpg` | rifle_rest: ~150, 180, ~35 | Good |
| `sprite_grayson99_P3.jpg` | calling out (halt palm, mouth open): 0, ~40, 90 | **f2 holds TWO rifles:** fix with "redraw only figure 2", or use f1/f3 only |
| `sprite_grayson99_P4.jpg` | rifle raised, aiming: ~30, ~50, ~70 | All aim right. No flash or target drawn (non-graphic). No 0/135 view |
| `sprite_ph99_sol_G1.jpg` | walk 0 | **Rejected:** far limbs drawn solid black-navy. Use G1b |
| `sprite_ph99_sol_G1b.jpg` | walk 0: f1, f2, f3 | Good (small strides) |
| `sprite_ph99_sol_W1.jpg` | walk: f1 ~45, f2 ~90 (no rifle), f3 ~45 (near leg grey) | Weak; f1 is the only clean frame. Re-roll candidate |
| `sprite_ph99_sol_E1.jpg` | **4 figures**, walk 90 | OK. The far leg is not darker, so leg_swap may need a hand mask |
| `sprite_ph99_sol_T1.jpg` | 0, ~35, ~40 | OK (no true 22.5) |
| `sprite_ph99_sol_T3.jpg` | **5 figures:** 180, faceless ~30 (reject), 90 (rifle at the trail), ~170, 180 (no rifle) | Usable: 1, 3, 4, 5. **No 135** |
| `sprite_nyc_gent_P1sit.jpg` | seated on a folding chair: ~135, 90, 180 | Very good: the B1 audience from behind |
| `sprite_nyc_woman_P1sit.jpg` | seated: ~135, 90, 180 | Good (light outlines) |

Scale: every figure on a sheet is drawn at about the same height, and none was drawn small. grayson99 and ph99_sol were
drawn at the same adult scale.

## Left to do (needs a new budget)
- grayson99: T2 at 67.5/112.5 (twice failed: Flow copies the concept; try with the concept cropped to ONE front figure);
  re-roll W1 and F1; fix P3 figure 2; P4 at 0 and 135; a turn sheet (PG_TURN_a) if N3 has him turn.
- ph99_sol: H1 and F1 walks (not made); re-roll W1; T2; T3's 135.
- Audience: T3 top-ups are not needed (the Ep 2 A1 sheets already have 3/4-back and back views). Still to make: an
  applauding seated pose, and a "passing a paper" seated pose for B2.
- Speaker (reuse `c_businessman`): a speaking pose sheet.
- Leaflet: a #00FF00 prop sheet. The detail sheet's cream leaflets may be enough to cut.
- Senate floor senators: reuse the existing sets. No new sheets.

## Problems and notes
- **Possible overlap:** the CH8 agent has `us_vol99` (an 1899 US volunteer, collection `EP3 CH8 · 03 Sprites · us_vol99`).
  grayson99 may be redundant with it, or the two can share. The coordinator should pick one and note it.
- My Flow tab's asset list was cached from before the v3 guides were uploaded, so a reload was needed. After the reload,
  the side panel opened on another agent's session: reopen your own from history.
- JS `click()` on "Start generation" does nothing. A real click at the send arrow works. `document.execCommand('insertText')`
  fills the prompt box reliably.
- One grab saved the guide image instead of the result (fixed: filter the panel images to `.image-thumbnail`).

## Main-session review of build round 1 (Dec 1)
Strong: Faneuil Hall (columns, bunting, painting, about 770 seated, the leaflet passed along the row), the empty-gallery vote,
the leaflet's fall over the chamber, and Santa Mesa by lantern and starlight (the sentry, the flash and smoke, no one hit).
Polish list:
- **Accuracy:** S1 shows PACKED galleries "for the January debate". The treaty was debated AND voted in closed executive
  session (see the corrected ch 6 SET note in SCRIPT.md), so S1's galleries must be empty too. Keep the senators. VERIFY in
  the Senate Executive Journal.
- S4 mid-fall: the rail corner fills about half the frame. Re-aim so the leaflet falls over the chamber.
- B1: all top hats. Mix in straw boaters for June; vary the crowd (a few women's hats are already there).
- N5: the plain is very dark; lift the far flashes and skyline glow so the line of flashes reads.
- Swap in the `_r2` Grayson and ph99_sol sheets once cut.

## Ellis's note (Dec 1): TOP PRIORITY for the ch 6-7 motion pass
"The hand passing the paper in Faneuil Hall looks bad.. disembodied." The leaflet rides on detached 3D forearms because no
sprite has a passing pose. Fix: **no 3D forearms, ever.** Use drawn poses (Flow sheets `sprite_nyc_gent_sit_PP_r2` /
`sprite_nyc_woman_sit_PP_r2` when they exist: seated from behind, holding a leaflet, passing it to the right, receiving
from the left) so the paper is always in a drawn hand, the giver's and taker's poses timed reach / grip / release, the
paper card parented to the hand point of each cell. Until the poses exist, restage: the leaflets already in hands along
the row (held, being read), one person turning to offer theirs, the camera close enough that it reads; cut on the offer.
