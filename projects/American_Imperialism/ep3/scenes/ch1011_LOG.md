# CH1011 log (Ep 3 ch 10-11: Balangiga Sept 1901, Batangas Dec 1901)

Scene agent CH1011, Dec 1, 2026. Plan: `ch1011_SHOTS.md`. Facts: `../research_v2/FACTS_ch1011.md`.

## Done
- Research: FACTS_ch1011.md (S1-S5 Balangiga, Z1-Z4 Batangas). Key new facts: the cleanup was ordered for an
  inspector-general's visit; bolos confiscated (so sweepers carry brooms, not bolos); a Brill photo (Cornell) of a family
  with a house, goods, pig and chickens on a carabao cart returning from a zone; Lipa zones at Bolbok and Tanguay.
  Unresolved: how zone limits were marked (posts = staging), how the bells were lowered (ropes = staging).
- Shot plan: ch1011_SHOTS.md (B1-B7 + B7b, Z1-Z3).
- Checked "EP3 CO · 04 Sprites · bal_man bal_woman bal_child": **empty** (no earlier work); nothing for bal_* in flow/in.
- Flow collections made: EP3 CH1011 · 01 Plates, 02 Concepts, 03 Sprites · ba_man, 04 Sprites · ba_woman ba_child.
- `flow_templates/pose_guides/GUIDES_READY.md`: not present at start; **ready by the sprite stage** (all sheets below made with concept + v3 guide). The guides were invisible in my tab's asset search until a page reload.

## Decisions
- bal_woman / bal_child: not needed in ch 10's shots (men detained; women and children left before the 28th). Skipped.
- Carabao and carts: 3D (Ep 2 ph_town.py carabao(); a new cart model), not cards.
- us_c9 already has the rope-pull pose (P4: 0/90/180). Needs v3 T1-T3, rifle guard/sentry poses, rope pull 45/135, pass check.

## Flow takes
(Generations used: see the table.)

| # | File | Prompt / attachments | Result |
|---|---|---|---|
| 1 | flow/in/ch1011/ch1011_p1_tents_afternoon.jpg | style block + item 1; att. 1_style_reference + "Balangiga town square" (co2) | Good: two white conical tents, ~40 men seated packed, two guards rifles at rest, tribunal, flag, church + tower. Conifers in the forest belt (not Samar: ignore). The tents have short walls (true Sibley is a pure cone) |
| 2 | ch1011_p2_sweeping.jpg | item 2 (session, no att.) | Very good: street of nipa houses, five sweepers/basket carriers, fg soldier rifle slung 3/4 back, second leaning on a post, tower at the end. Also the bal_man look reference |
| 3 | ch1011_p3_square_after.jpg | item 3 | Very good: soot-streaked church and tower, roof fallen in, burned huts smoking, flattened tents, flag limp, charred fg post. Raised view rather than eye level. Bells still in the tower (right for Sept 29) |
| 4 | ch1011_p4_bell_lowered.jpg | item 4 | Good: low angle up the tower, bell centred on a rope from the arch, two soldiers in the arch, guide line to a fg soldier lower right. Bell a little big (reads waist-high); arch flat. Crack-half composition works |
| 5 | ch1011_p5_batangas_line.jpg | item 5 | Good look (sentry + farmer with pass, carabao cart loaded, woman + child, nipa houses, church tower, smoke beyond hills) but **the posts line the road instead of crossing it**: in Blender run them across. Sentry shirt drawn checked |
| 6 | ch1011_p6_batangas_dusk.jpg | item 6 | Mood good (packed lean-tos, fires, smoke haze, carts, carabao, sentry at the posts, fg woman with the sick child). **Background drifted to Balangiga's church/tribunal and sea**: use for the crowd and shelters only; posts again along the road |
| 7 | ch1011_p7_details.jpg | item 7 detail sheet on cream | Good: tent (walled bell-tent form), white posts, loaded cart, carabao, lean-to, broom + bilao, three-stone fire |
| 8 | concept_bal_man.jpg | concept, att. style ref + p2 | Head too big by the brief's measure (~6.0-6.4 to the neck): rejected |
| 9 | concept_bal_man_v2.jpg | "redraw, smaller head" | Flow returned the same picture: rejected |
| 10 | **concept_bal_man_v3.jpg** | fresh redraw, "head 1/8 of height" | **Accepted**: 7.5 heads to the chin (~6.4 to the narrowest neck); front, 3/4, profile, seated knees-up, head, swatches. Flow title "Man drawing poses swatches" |
| 11 | **concept_ba_man.jpg** | att. bal_man v3 + p5 | **Accepted**: salakot, white camisa, waist bundle, rolled trousers; front, 3/4, profile, 3/4 holding a pass. ~7.9 heads to the skull under the hat. Flow title "Farmer character concept sheet l..." |
| 12 | **concept_ba_woman_child.jpg** | att. ba_man concept + p5 | **Accepted with a flag**: woman 7.0 heads to the chin (~6.0 to the neck), a little short beside ba_man; front, 3/4 with bundle on head, profile carrying a sick child; girl front + profile. Regenerate if Ellis wants her taller. Flow title "Character concept sheet of woman..." |
| 13-31 | sprite sheets | concept + v3 guide each | see the sprite table |

Generations used: **31** of ~35 (7 plates, 5 concepts, 19 sprite sheets).

## Sprite sheets (figures left to right)

All in `flow/in/sprites/`. Flow collections: 03 Sprites · ba_man, 04 Sprites · ba_woman ba_child, 05 Sprites · us_c9 bal_man
(05 was created inside 04 by accident: it shows as a sub-collection).

| Sheet | Guide | Figures L-R (bearing) | Notes |
|---|---|---|---|
| sprite_ba_man_T1.jpg | PG_T1 | **4 figures**: 0, ~35, ~60, 90 | Flow copied the concept layout; record the drawn bearings (no true 22.5) |
| sprite_ba_man_T2.jpg | PG_T2 | 4 figures: 0, ~30, 90, ~315 (3/4 front LEFT) | **Reject** (copied the concept); keep only the 90 if needed |
| sprite_ba_man_T2b.jpg | PG_T2, guide first, bearings described in words | 4 figures: 0, ~35, 90, ~120 | Fig 4 = 112.5 (the needed in-between). Figs 1-3 duplicate T1 |
| sprite_ba_man_T3.jpg | PG_T3 | 135, ~155, 180 | Good. Waist bundle flips side in the back views (minor) |
| sprite_ba_man_E1.jpg | PG_profile_a | walk 90, frames 1-3 | Good, far leg darker |
| sprite_ba_man_W1.jpg | PG_q_front_a | walk 45, frames 1-3 | Good |
| sprite_ba_man_P1.jpg | PG_P_read_a | **4 figures**: 0 reading pass, ~40 holding pass, 90 offering, 90 offering (dup) | Pass pose for Z2; same scale |
| sprite_ba_woman_T3.jpg | PG_T3 | ~145, ~150, 180 | Figs 1-2 nearly the same; 135 a little under-turned |
| sprite_ba_woman_E1c.jpg | PG_profile_a | walk 90 carrying the sick child, frames 1-3 | For Z3 (the child is in grey clothes, not wrapped); frames 2-3 similar |
| sprite_ba_woman_W1b.jpg | PG_q_front_a | **4 figures**: walk 45 with bundle on head | For Z2 |
| sprite_us_c9_P5.jpg | PG_P_rifle_rest_a | **5 figures**: 0, 45, 90, 90 (dup), 90 facing LEFT | Guard, rifle at order arms; use 1-3 |
| sprite_us_c9_P6.jpg | PG_P_rifle_rest_b | ~140, 180, ~15 | Guard, rifle at order arms. Good; all same scale |
| sprite_us_c9_P7.jpg | PG_P_rope_pull_b | ~140, 180, ~35 | Rope pull overhead (completes the old P4 at 0/90/180); a slightly drawn-outline look |
| sprite_us_c9_P8.jpg | PG_P_read_a | **4 figures**: 0, 45, 90, 90 facing LEFT | Sentry checking a pass, rifle slung. Use 1-3 |
| sprite_bal_man_P2.jpg | PG_P_shovel_a | 0, 45, 90 | Sweeping with a midrib broom. Good |
| sprite_bal_man_P1b.jpg | PG_T3 (described as seated) | 135, ~160, 180 | Seated on the ground, knees up, from behind (B2 camera). Drawn large: scale by metres |
| sprite_bal_man_P1a.jpg | PG_T1 (described as seated) | 0 head down, ~20 head up, ~45 chin on arms | Seated front views. Drawn large (seated figure ~ the height of a standing one on other sheets): scale by metres |
| sprite_bal_man_R1.jpg | PG_W22_a (described as running) | run frames 1-3 at **~75** (not 22.5) | Empty hands. Usable for far runners crossing; a toward-camera run is still missing |
| sprite_ba_child_E1.jpg | PG_profile_a | child walk 90, frames 1-3 | **Far arm and leg drawn in the mannequin's dark grey** (not skin shadow): recolour to a dark skin tone when cutting, or redo. Drawn at adult figure height (child proportions OK): scale by metres |

Scale: all standing figures on each sheet are drawn at one scale unless noted; seated and child sheets are drawn large
(scale those cells by metres). Bearings above are the DRAWN estimates (coordinator note: Flow rarely draws a true 22.5).
Sheets also land in the main grid; not refiled.

## Lessons (Flow, this session)
- With concept + T-guide, Flow tends to **redraw the concept's own layout** (front / 3/4 / profile) instead of the guide's
  in-between bearings. What worked: guide described in words per figure ("turned past profile, part of the back
  visible") and back-view sheets. Ask for in-betweens explicitly and expect 4 figures.
- Clicking an asset row in the picker sometimes opens a "Report content" tab: closed each time.
- New sessions show suggestion chips; a click that misses the picker sends one ("Edit an image", "How do I get started?",
  "Turn a concept into prompts"): harmless text replies.
- The JS `click()` on "Start generation" did nothing in this tab; a real click on its coordinates works. The panel-image
  grabber can catch the ingredient preview: grab from the collection grid instead.

## Left to do
- **ba_man:** G1, H1, F1 walks; leading a carabao (90/135); seated by a fire (dusk).
- **ba_woman:** T1 (or use the concept's front/3/4/profile), T2 in-betweens, G1, H1, F1, plain E1 (no load), seated by a fire.
- **ba_child:** T1-T3, W1; holding the woman's skirt.
- **us_c9:** v3 in-betweens 22.5 / 67.5 / 112.5 / 157.5 standing (P6 has a ~22.5 with rifle); rifle slung / arms crossed
  watching pose at 135 (the B3 over-shoulder; P8 fig 1-3 can stand in); rope pull at 45.
- **bal_man:** T1-T3 standing (B3 sweepers walk a little), basket carry (PG_P_carry_a), a run toward camera (0-22.5),
  seated 67.5-112.5.
- **Plates:** a Batangas line plate with the posts **across** the road and the right (non-Balangiga) town at dusk, if the
  set builder wants it; Sibley tent as a true cone (no wall).
- Blender: set work queued in ch1011_SHOTS.md ("Set work for the Blender queue"). Nothing cut, no render-repo edits.

## After round 2 (Dec 2), for the final polish pass
- crackR: A's fists sit at 94% of frame height and his hat touches the top edge. Reframe within the mirror contract.
  B's fall is about 4° off crackL.
- The hauler cell swaps are hard cuts (cross-fades ghosted). Try a 2-frame cut on motion.
- The forest still reads as a band of trees. Z3's zone looks thin. B2 lost its flag: put it back.
