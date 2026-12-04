# Ep 3: fixes from Ellis's notes on rough cut v1 (Dec 2, 2026)

Times are in `ep3_roughcut_v1_amb.mp4`. Shot numbers are from `ep3_roughcut_v1_shots.csv`.

## A. Edit and sound (draft_cut3.py / sfx_bed3.py): fast, no new art
1. **Opening sound = the bell.** The 0:00 sting reads as a bassy thud. Swap in a real bell strike with a bright attack
   and a long ring, the close bell from shot 1 or a new ElevenLabs take, and keep only a little low end under it.
2. **Logo clicks are back.** Every brand beat (the intro logo and the 16 chapter-break logo chunks) is muted in
   draft_cut3.py line 378 (`its own sound muted`). Unmute them so the Ep 1/2 clicks play, and level-match them.
3. **Cannons at 3:24 louder** (ch3_m3, the mock battle): a closer, heavier boom with a delayed echo across the bay,
   about +6 dB, ducked less under the voice.
4. **Cut the ceasefire document** (shot 45, 3:28, a 4.65 s silent insert).
5. **Cut the parchment at 15:52** (shot 181, decl_we_have, 4.57 s) and go straight to the burned Samar town.
   Trim that town's 8.5 s silent lead-in to about 3 s.
6. **10:25 cut** (shots 122-123): a 4.6 s hold on the McDonald quote, then a 3 s silent ch8_c3 shot before the logo.
   Drop the ch8_c3 shot and cut the hold to about 0.5 s.
7. **Dead air.** v1 has 62 holds (144 s) and 14 silent inserts (47 s), about 3 min 10 s in all. New rule: a hold is
   at most 0.4 s unless it's a deliberate breath. The deliberate breaths are the cold-open wipe, the "burn" breath
   before 9:09 and the chapter ends: about 8 of them, 1.5-2.5 s each. The piece speeds up to the voice instead of
   the voice waiting for the piece. Expected saving: 2-2.5 min.
8. **Twain:** drop the text card (qc_twain, 6:17). Show the skull-and-crossbones flag under the narration from the
   start of the line.
9. **Kawit at 1:48 too short** (shot 21, kawit_k0, 1.8 s): give it the whole line, "Aguinaldo grew up in Kawit, a small
   town on Manila Bay, and at twenty-five he became its mayor" (about 7 s), and put the desk photo after it.
10. **Mispronunciation:** "Cixi" is said wrong. It should be about "TSUH-shee". Re-voice that line with a phonetic
    spelling and splice it in.
    **Ellis: where were the other mispronunciations?**

## B. 2D redesigns (2D agent)
11. **Fewer wood desks.** There are 31 desk pieces. Keep the wood for the documents that are really on a desk
    (letters, the Act page, the ledger). Move the rest onto **grid paper** in three colourways (black, orange, teal),
    one colourway per act so it reads as a system and not as random changes. Also add a light colour wash per act to
    the wood desks that stay.
12. **Every photo of a person becomes a cutout**, with the Ep 2 Hay treatment: the halftone cutout from `qcard.cutout()`
    with `photo=`, on the grid paper, with a soft drop shadow and a slow push. About 25 portraits.
13. **Pesos** (desk_hongkong, 2:12-2:25): replace the paper slip with a vector SVG illustration of an 1890s silver peso
    (a coin stack), with the 400,000 count animating up.
14. **New quote style:**
    - The words appear one at a time, timed to the narrator's words.json, on a solid colour field.
    - Key words are picked out in the episode accent colour.
    - A small animated illustration sits beside the text, matched to the quote. Examples: the League's quotes get a
      flag shrinking into a chain, Gompers gets a factory gate, Carnegie gets a ledger.
    - It replaces the paper quote cards for all 21 quotes. The League segment (5:47-6:30) goes first, as the pilot.

## C. 3D and animation fixes (Blender agent, one at a time)
15. **Grayson scene** (ch67, around 7:20): the Filipino soldiers' march looks wrong. Re-time the walk kit so the feet
    don't slide, give each figure its own offset and stride, and use only the walking cells that alternate legs.
16. **9:10, the walking woman** (ch8 B1/B2, a burning town): the walk reads badly. Fix the step rate against the ground
    speed and the facing, or swap her for the new 3/4 back walk kit (`ph_flee_pair` pose request) if it has come in.
17. **Boxers on screen** (desk_boxers, 10:52): a new animated piece. Boxer card figures (Flow sprites, the series'
    flat travel-poster look, red sashes and spears) drill and march on a black field with a red rising-sun glow.
    It's 2D-composited, so no new 3D set is needed. These are anonymous figures, so it doesn't break the no-AI-likeness
    rule.
18. **ch15 opener** (17:17, still a slate): build it, or cut to the existing 2018 bell shots.

## Order
1. **A1-A10, a re-cut v2 in about half a day.** I'll send it to you so you can check the pacing first.
2. **B14 pilot (the League quotes) and B11 background samples.** Ellis approves the look before it rolls out.
3. **Then B12, B13 and the B14 roll-out (2D agent) and C15-C17 (Blender agent),** in parallel because they don't
   share files.
4. **v3 cut,** then the polish pass from the earlier logs.

**Status, Dec 2:** Ellis wants the v2 re-cut to wait for his Suno cues (music/SUNO_CUES_EP3.md). Section A is on hold until the music files arrive.
