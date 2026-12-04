# Ep 3 ch 12 "He Has, We Have": the 3D shots (Allentown 1777, the crack's left half, Samar burned)

Dec 1, 2026, ch 12 scene agent (code **CH12**). Facts: `../research_v2/FACTS_ch12.md` (and `FACTS_bells_kawit.md` B8-B9).
Cinematography rules as in `../COLD_OPEN_SHOTS.md`: eased moves with no dead stops, a soft foreground layer in every shot,
lens = feeling, focus as a reveal, light tells the time. Transition plan: `../TRANSITIONS.md` #5.

## What the scene has to do (the director's read)

Ch 12 is the episode's moral hinge, and it works by **rhyme**. The viewer must feel, without being told, that the 1777
picture and the 1901 picture are **the same picture with the roles reversed**. So:

- **Allentown has to feel tender and conspiratorial, not heroic.** A few farmers at night, a lantern, a precious thing
  being put to bed in straw. Hushed, careful, warm. The sympathy we give these men is the sympathy the next shot takes
  back.
- **The rhyme is mechanical:** the same rope geometry, the same downward movement, the same frame position in Allentown
  and in the Balangiga belfry. Warm lantern from the outer edge on the left, cold daylight from the outer edge on the
  right. When the crack splits the frame, the two halves should look like a mirror held to the screen.
- **The burned town is silence.** After "Americans did it to their allies" and "We have" written on the parchment, the
  picture does the talking: no figures, no music swell, smoke only. It must be the coldest image in the chapter.
- **Respect the line about the crack:** in 1777 the bell is whole. The crack belongs to the modern photograph (desk).

## Accuracy

- **Zion Reformed Church, 1773-74, fieldstone** (Roberts 1914; Wikipedia's "brick" is unsourced). A plain near-square
  meeting-house church, floor **38 x 44 ft**, wide pine boards on heavy joists, whitewashed walls, small-paned windows,
  a raised pulpit with a sounding board. **Not** today's 1880s brownstone Gothic church: no pointed windows, no spire.
  Keep the roofline/cupola off-camera (unconfirmed; check the 1773 drawing in Roberts vol. 1 p. 496).
- **Night, late September 1777** (inventoried Sept 28): cool, lantern light only, a moon-blue fill through windows.
- **The bell:** bronze, about 3 ft tall and 3 ft 11 in across the lip, 2,080 lb, **no crack**, a faint unreadable band
  where the inscription is; **no yoke** (unbolted in Philadelphia), ropes through the crown loops. Two or three smaller
  bells already in the straw under the floor ("the city's bells": 18 of them).
- **Wagon:** a Conestoga-type freight wagon (boat-shaped blue bed, red running gear, white cover rolled back), **four-horse
  team**, straw in the bed. The driver at the near wheel horse with the jerk line.
- **People:** Pennsylvania German farmers in shirtsleeves, waistcoats, breeches, stockings, buckled shoes, **round black
  hats** (not tricorns); an older man in a dark coat with the lantern (the pastor, generic); the driver in a linen hunting
  shirt (militia). Realistic adult proportions (7.5 heads). No likeness of anyone. Nothing threatening: a musket can lean
  on the wagon, no one holds one.
- **Samar:** burned nipa-and-bamboo houses (posts and stilts standing), ash mounds, a scorched roofless stone wall or
  church shell, palms with fronds burned off, thin smoke. **No people, no bodies, nothing implying them.**

## Lowering rig (shared with the Balangiga shot, so the halves rhyme)

The bell hangs by a rope through its crown loops; the rope rises to **a wooden pulley block above the bell**, then runs
**down and outward at about 35 degrees** to two men leaning back on it, paying it out hand over hand. A second man at the
opening steadies the bell's lip with his hands. In Allentown the block hangs from **shear legs** (two squared timbers
lashed at the top, straddling the opening; the church has a plastered ceiling, no exposed beam). In Balangiga the block
hangs from the belfry's **headstock beam**, and the bell goes down through the belfry floor's opening (the set already has
floor holes for the ropes, `balangiga.py`).

## The shots (VO under each; timings at 178 wpm plus holds)

| # | VO line | Shot | Camera, lens, rig | Light, life, sound |
|---|---|---|---|---|
| **A1** | "In 1777, with a British army closing in on Philadelphia," (3.2 s) | **The door, outside, night.** The church's gable end, the plank door open, lantern light spilling across the threshold and the straw. The wagon stands by the door, the four-horse team in profile, breath steaming; the driver at the near wheel horse; a farmer walks from the wagon into the doorway carrying an armful of straw (walk W1/E1 + P carry). | 35 mm, 1.4 m, a slow truck right along the team (1.2 m over 4 s, ease in/out), aim on the doorway; **foreground: the near leader's head and harness soft**, passing out of frame as the doorway opens up. Focus on the door. | Moon-blue night, stars faint; the doorway the warmest thing in the frame (amber), a lantern on the wagon. Horses snort and shift, harness creak, crickets. **Cut on motion:** the farmer crossing into the light |
| **A2** | "...Americans hid the city's bells under a church floor in Allentown so the British couldn't take them." (5.5 s) | **The lowering (hero).** Inside, low by the opening in the floor: planks pried up and stacked, straw on the boards, the dark gap between the joists. The big bell **descends into the gap**; two farmers lean back on the rope at frame left; the carpenter kneels at the edge steadying the lip; the older man holds the lantern low over the opening. In the gap below, two small bells lie on their sides in straw. | 50 mm, 0.9 m (kneeling height), a slow **tilt down with the bell** as the rig cranes down 0.5 m over 5 s, so we follow the bell into the floor. **Foreground: a bench end with a hat hung on it, soft**, frame right. Focus rides the bell's lip (aim empty parented to the bell). | **Single warm lantern key** from frame left, low (big soft shadows of the men and the shear legs on the whitewashed wall: the shadows are half the shot), cool moon fill from a window frame right. Straw dust in the lantern beam. Rope creak through the block, a grunt, straw rustle, the bell's soft bump on the joists. No ring |
| (desk) | "One was the State House bell, which says, 'Proclaim LIBERTY...' ... named it the Liberty Bell." | DESK: the close photograph of the bell's lip, the inscription legible | (desk) | (desk) |
| **A3 = crack L** | "That was what a king did to America." (2.4 s) then the hold | **The crack's left half** (TRANSITIONS #5): the A2 moment re-framed for a half-frame window: the bell descending into the floor, the haulers at the **outer (left) edge**, the bell near the **inner (right) third**, the rope rising to the block and running down-left to the hands. | Render a **portrait half-frame**: 1056 x 1080 (960 + 10% bleed for the jagged matte), sensor fit vertical, 35 mm-equivalent (vertical FOV as a 1920x1080 frame at 35 mm). Camera 1.7 m above the church floor, looking **15 degrees down** onto the opening; locked off with a 2% slow push (no handheld). The bell's lip starts at **55% of frame height** and descends to **30%** over 4 s (eased), continuing slowly through the 2 s hold. | Lantern key from the **outer edge** (frame left), cool fill from the inner side. Ropes creak (shared with the right half). Silence for the hold |
| **S1** | (no narration; after "We have" is written on the parchment) | **Samar, a burned town.** The camera pushes through the parchment: its fibres open into drifting grey smoke that fills the frame, then thins to show a burned town at ground level: rows of charred house posts like stubble, ash mounds where thatch was, a scorched palm with its fronds gone, the roofless stone church wall beyond, smoke rising in thin threads. Nothing moves but smoke and a little ash on the wind. Hold, then **logo click**. | 35 mm, 1.5 m, a continuous slow push forward (2 m over 6 s, ease out to almost still, never dead), aim on the church wall. **Foreground: a charred post, soft, passing frame left.** Deep focus once the smoke clears. | Flat grey overcast, desaturated (the colour has gone out, as `belfry_empty`); the only warm note a dull ember glow in one ash mound. Wind, a faint crackle, distant surf. No music swell |

**Shot lengths:** A1 3.5 s, A2 5.5 s (one continuous breath each); A3 6 s including the 2 s hold; S1 6-7 s.
**Order in the edit:** parchment > A1 > A2 > desk photo (crack tilt) > split: A3 | Balangiga lowering (B10 L) > parchment
("He has" struck, "We have") > push > S1 > logo.

## Framing contract for the crack (for the ch 10 agent: please match)

`ch1011_SHOTS.md` doesn't exist yet (Dec 1), so this is the left half's spec; **the ch 10 Balangiga bell-lowering shot
should mirror it** (or tell me in `ch12_LOG.md` what it needs changed):

| | Left half: Allentown 1777 (A3) | Right half: Balangiga 1901 (ch 10 belfry lowering) |
|---|---|---|
| Frame | 1056 x 1080 portrait half, 10% bleed on the inner edge | the same, bleed on its inner (left) edge |
| Camera | 1.7 m above the church floor, 15 degrees down, 35 mm-equivalent | 1.7 m above the **belfry floor**, 15 degrees down, same lens |
| Bell | inner (right) third, lip at 55% > 30% of frame height over 4 s, eased | inner (**left**) third, same heights, same timing |
| Rope | from the crown up to a block above, then down and **outward to frame left** at ~35 degrees | from the crown up to a block on the headstock beam, then down and **outward to frame right** |
| Haulers | two men leaning back at the outer (left) edge, plus one kneeling at the opening | two soldiers (us_c9 P4 rope pose / 11th Infantry) at the outer (right) edge, plus one at the opening |
| Light | warm lantern key from the outer (left) edge, low | cold grey daylight from the arches on the outer (right) side |
| Direction | the bell goes **down** into the floor | the bell goes **down** through the belfry floor |

Both bells read about the same size in frame (the Balangiga bells are of similar scale; match by eye).

**Reference image for the left half:** `flow/in/ch12/ch12_al2_lowering_hero.jpg` (Dec 1) already has this layout: haulers
at the left edge, the rope up to the block and down into the floor gap, the kneeler at the inner side. The Balangiga shot
can be laid out as its mirror image.

## What each shot needs

**Set (Blender, `ep3/blender/allentown.py`, queued; nothing built by this agent):** the church interior (one end and one
long wall: whitewashed fieldstone, small-paned window, pulpit with sounding board, benches), floor of wide boards with a
removable section and joists below, the under-floor space with straw and small bells, shear legs with a block, rope (soft
curve), lantern (emissive, flicker), the State House bell (new, low-poly bronze, crown loops, no crack, faint band);
exterior gable end with the door, stone walls, shingled roof edge; Conestoga wagon; **a low-poly 3D horse** (four
instances, procedural idle: head bob, ear flick, tail swish, weight shift; harness as simple straps). Horses are 3D rather
than cards because A1's truck moves past them at close range and a card team would pop.

**Samar (S1):** reuse the Ep 2 town kit (`ep2/blender/ph_town.py`) and the **ch 8 burned-village dressing** (another
agent's plan). Needs from ch 8: a burned variant (post stubs, ash mounds, scorched palms, smoke threads, ember glow,
grey look), the stone church shell (`balangiga.py` 1901_empty soot treatment), and a ground-level camera with a smoke
veil for the parchment push. Logged in `ch12_LOG.md` for the ch 8 agent.

**Plates (Flow, `flow/in/ch12/`):**

| # | File | For |
|---|---|---|
| AL1 | `ch12_al1_church_exterior_night.jpg` | A1 / modelling: the stone church's gable end at night, door open, lantern light, Conestoga and four-horse team |
| AL2 | `ch12_al2_lowering_hero.jpg` | A2: inside by lantern light, the bell going down through lifted planks on shear legs, men on the rope |
| AL3 | `ch12_al3_reverse_from_below.jpg` | the reverse: from under the floor up through the opening, the bell descending toward us, lantern faces above (alt for A2/A3) |
| AL4 | `ch12_al4_detail_sheet.jpg` | modelling sheet on cream: the 1777 bell (no crack, no yoke, rope through crown), shear legs and block, Conestoga wagon, horse and harness, lantern, floor boards and joists |
| SM1 | `ch12_sm1_samar_burned_town.jpg` | S1: the burned town, grey, smoke, no figures (palette and dressing reference for ch 8/S1) |

**Sprites (facing v3):**

| id | Who | Kit |
|---|---|---|
| **pa77_farmer** (hero) | Young Pennsylvania German farmer, ~25: shirtsleeves rolled, madder-red waistcoat, tan breeches, grey stockings, buckled shoes, round black felt hat | **Full v3**: T1-T3, G1, W1, E1, H1, F1; P1 rope pull (lowering, leaning back, hand over hand) at 0 / 45 / 90; P2 rope pull at 135 / 180 + kneeling steadying the bell; P3 carrying an armful of straw at 45 / 90 / 135 |
| **pa77_hand** | Second hauler, ~45, heavier build, linen shirt, butternut-brown waistcoat, leather breeches, flat broad hat | T1-T3; P1/P2 rope pull at the same bearings as the farmer (so two haulers can stand in line) |
| **pa77_elder** | The lantern holder (the pastor, generic), ~60: dark brown coat, black waistcoat, white neckcloth, grey hair tied back, tricorn optional | T1-T3; P1 lantern held low over the opening (kneeling and standing) at 45 / 90 / 135 |
| **pa77_driver** | Wagon driver / militiaman, ~30: linen hunting shirt with a fringed cape, belted, brown breeches, leggings, round hat, a whip | T1-T3; P1 holding the leader's bridle, holding the jerk line, standing with a lantern at 45 / 90 / 135 |
