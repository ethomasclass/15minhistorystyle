# Ep 4 Flow log (concept plates + concept sheets)

Prompts: `FLOW_PROMPT_V2.md`. Flow project **EP4** (created Dec 3 2026 18:54), Image defaults: Nano Banana 2.1, 16:9, **x1**,
thinking High. References uploaded to the project: `1_style_reference.jpg`, `2_palace_plate.jpg`, `concept_us_c9.jpg`.
Driven from one agent session in the right-hand panel; each prompt starts "Generate exactly one 16:9 image".

## Progress

| # | name | status | takes | notes |
|---|---|---|---|---|
| A1 | h_chamber_1917 | done | take 1 + 1 edit | Take 1 had a cream border (copied from 2_palace_plate.jpg, which has one) and a modern 4-blade fan (coordinator note). Fixed with the image viewer's own "What do you want to change?" edit (keeps the composition): 2-blade brass 1910s fan, full bleed. Take 1 kept as `h_chamber_1917_take1_border.jpg`. Two side-panel edit attempts failed ("Sorry, this image failed to generate", not charged) and the agent then regenerated a different room instead (not downloaded) |
| A2 | h_corridor_1917 | done | 1 | Full bleed (prompt now says "no cream border"). Light bars good, closed double door at the end; red fire bucket is the spot colour |
| A3 | h_exterior_1917 | done | 1 | Good: cream portico building across a dusty square, palms, mountains, Haiti flag blue/red with a white palm panel (no lettering). Drawn straight-on, not 3/4; flag colours a touch brighter than the palette |
| A4 | h_portauprince_1915 | done | 1 | Wharf foreground, twin-tower cathedral, gingerbread balconies, town up the hills, pink dawn. Warships are generic two-funnel grey cruisers (not a specific class); tiny US flags on them |
| A5 | h_inserts_1917 | done | 1 | On #00FF00. (a) the khaki-sleeve hand holds what reads as a sealed ENVELOPE (folded flaps, wax seal on the front) rather than a single folded sheet with the seal showing through; (b) pen hand, also khaki sleeve, squiggle handwriting (no real letters), small grey cast shadow on the page; (c) the latch is a barrel bolt plus hasp on a door edge, reads fine but is slightly modern-hardware |

**Download method (works):** open the newest tile in the viewer (JS computes tile centre), read its auto title, viewer
download icon > 2K Upscaled (2752x1536 JPG), file lands as `<Title_words>_<hash>_2K.jpg`. Match on the title prefix: another
session (Ep 3 sprites) downloads its own `Animator_...` / `sprite_...` 2K files into the same Downloads folder. Renaming tiles
in Flow did not stick. Targeted edits: use the viewer's own "What do you want to change?" box (the side-panel agent tends to
fail, then regenerate a new composition).

**Dec 3 correction (Ellis, via coordinator): faces must have eyes.** "Featureless or simple faces" was wrong; concept
prompts now say "simple flat faces with eyes, brows, nose and mouth, like the attached series reference (not detailed, not
realistic, no recognisable real person)", with `concept_us_c9.jpg` attached as face + layout reference (FLOW_PROMPT_V2.md
updated). The officer keeps a generic face (seen only from behind in scenes).

| # | concept | status | takes | notes |
|---|---|---|---|---|
| C1 | ep4_haiti_lawmaker | done | 1 + 1 face edit | Take 1 faces mostly blank (kept as `_take1_nofaces.jpg`). Viewer edit with us_c9 attached added simple eyes/brows/mouth, everything else unchanged. Row of 4 men (frock coat with papers, 3-piece with watch chain, grey-haired double-breasted, young 3-piece) + profile + back (frock-coat tails) + seated (floating; seat not drawn, as asked). No head-and-shoulders close-up / swatches (layout override). |
| C2 | ep4_gendarme | done | 1 + 2 edits | Face edit 1 (us_c9 attached) copied the reference's LIGHT skin onto the faces while the hands stayed dark (kept as `_edit1_lightfaces.jpg`); edit 2 restored deep brown skin, faces with eyes. Khaki high-collar tunic, peaked cap, breeches, puttees, slung rifle; front/3-4/profile/back/walk/close-up. Swatches turned all-dark in edit 2 (cosmetic). |
| C3 | ep4_officer | done | 1 | Generic face (only a nose on the front view; fine, he is only seen from behind). Campaign hat, khaki tunic with Sam Browne strap, breeches, brown boots; back view, 3/4 back, walking-away pose holding a folded paper, back-of-head close-up. Front boots are plain riding boots but the back view shows laced leggings (inconsistent). Prompt order of attachments was swapped (concept first) and the text adjusted to match |

| # | plate | status | takes | notes |
|---|---|---|---|---|
| B1 | c_culebra_cut_1912 | done | 1 | Strong: stepped red terraces, a big slide, dirt trains on the benches, jungle rim, hazy. The steam shovels sit on CRAWLER TRACKS (1912 Bucyrus shovels ran on railroad trucks): model them on rails |
| B2 | c_paycar_towns_1912 | done | 1 | Pay car with two blank windows (small dark round shapes inside read like heads; paint out), silver-roll barracks with laundry lines on the left hill, gold-roll screened-porch bungalows on stilts on the right. Good |
| B3 | c_miraflores_1914 | done | 1 | Black-hull one-funnel steamer in the chamber, cables to towing units, red-tile control tower. Gates drawn as flat box gates, not mitre pairs; the "mules" look like small trucks; the real control house is a long two-storey building, not a tower. Use the archival Ancon/Pedro Miguel photos for the locks themselves |
| B4 | c_miraflores_sunset | done | 1 | Good lighting ref (low sun down the chamber, pink/gold water, violet hills). Layout differs from B3 (it is a lighting reference only); mules again truck-like |
| C1 | s_oregon_storm_1898 | done | 1 | Grey battleship pitching between snowy cliffs, big faceted swells, one burnt-orange pennant. Has an extra aft pole mast (Oregon had one military mast); spray is close and splashy (the water rule wants distant moving wash) |
| C2 | sv_oregon_1898 | done | 1 | Flat side view, two buff funnels, fighting-top mast, end turrets, boats. Extra aft mast again; funnels too far apart; small US flag aft (no text) |
| C3 | sv_connecticut_1907 | done | 1 | White hull, buff upperworks, three funnels, two masts, gilt bow scroll, end turrets. Masts are plain poles with small tops, wing turrets drawn as casemates |
| C4 | sv_ancon_1914 | done | 1 | Black hull, white amidships house, one black funnel, two masts with cargo booms, boats. Good |
| C5 | sv_jn3_1916 | done | 2 | Take 1 BAD (copied the style reference's panels under the plane, a man at a desk, lettering on a paper; kept as `_take1_bad.jpg`). Take 2 sent with NO attachment and a "one subject only" prompt: clean, but wings shown as short chunky slabs and the lower wing too short; use the archival JN-3 photo for geometry |
| C6 | sv_container_1999 | done | 1 + local crop | Came back with a cream border; cropped locally (54/46 px) and rescaled to 2752x1536 (`_take1_border.jpg` kept). Muted container colours, no lettering |
| C7 | s_hampton_roads_1907 | done | 1 + local crop | Column of white/buff battleships steaming away, wakes, smoke, snowy shore with bare trees. Thin cream strip at the bottom cropped locally (`_take1_strip.jpg` kept). Ships have TWO funnels (Connecticut class had three) and only five are visible; the instanced 3D fleet fixes both |
| D1 | d_havana_1902 | done | 1 + local crop | Arcaded two-storey palace, balcony, garden plaza, palms, Cuban flag already flying. Cream border cropped locally (`_take1_border.jpg` kept). The real Palacio de los Capitanes Generales is a heavier baroque block with a deeper portico; use archival stereo for detail |
| D2 | d_colon_night_1903 | done | 1 | Night waterfront, verandah houses with warm windows, cold locomotive + coaches, gunboat's searchlight across the water. Gunboat reads a bit like a trawler |
| D3 | d_corinto_1912 | done | 1 | Long pier on piles with rail track and boxcars, tin-roof town, smoking volcano, grey 3-funnel cruiser with a tiny US flag, moored launch. Two small "J"-like marks on the cruiser bow may read as letters (paint out) |
| D4 | d_veracruz_1914 | done | 1 | Arcaded waterfront, domed church, lighthouse tower, two grey battleships with CAGE masts (correct for 1914), boats, one distant smoke column. Good |
| D5 | d_chihuahua_1916 | done | 1 | Tent rows, column of canvas-top trucks, dirt track, yucca and mesquite, bare mountains, haze. Trucks have closed cabs and look 1920s-30s (1916 trucks were mostly open-cab); a far truck canvas may have faint marks. My auto border-crop misfired on the pale sky here and was undone |
| C4 | ep4_canal_worker | done | 1 | Four varied Black workers (pickaxe, shovel, drill, empty-handed) + profile + back; faces with eyes. The "long drill" came out as a spiral AUGER (should be a plain steel churn/rock-drill bar) |
| C5 | ep4_goldroll | done | 1 | Clerk (boater, waistcoat, sleeve garters) and foreman (pith helmet, khaki, rolled plan), front/3-4/profile; slim (~9 heads bare). The foreman's BACK view is a hybrid: boater + white sleeves with garters + khaki vest (redraw the back from the khaki man) |
| C6 | ep4_sailor98 | done | 2 | Take 1 BAD (two rows made the figures ~4.5-5 heads, and a glowing copy of the us_c9 cup man appeared; kept as `_take1_bigheads.jpg`). Take 2 with "seven figures in ONE row, filling the height" + "do NOT copy any figure from the second image": stoker (singlet, neckerchief, dungarees, shovel) x4 views, lookout (pea coat, flat cap, binoculars) x3. Stokers are barefoot |
| C7 | ep4_cuban_crowd | done | 1 | Five people + two backs: woman with fan, man in white suit, worker, man waving straw hat, woman with parasol. Everyone is light-skinned: a 1902 Havana crowd should include Afro-Cuban men and women (Ellis to decide). Hat-waver's parasol touches the next woman (cut-out overlap) |
| C8 | ep4_colombian_soldier | done | 1 | Blue-grey tunic, red-piped kepi, X-straps, cartridge box, boots, slung rifle; 5 views. Reads like a French/European regular and too well-equipped; 1903 Colombian troops at Colón were mostly mestizo/Afro-Colombian conscripts in light drill, often in alpargatas. Ellis's eye needed |
| C9 | ep4_marine1912 | done | 1 | Marine (campaign hat, khaki, leggings, cartridge belt, slung rifle) x5 incl. walk; sailor (navy jumper, white cap) x4. Marine eyes drawn as thin lines; the four sailors overlap each other (cut-out problem) |
| C10 | ep4_cavalry1916 | done | 1 | Trooper (OD shirt, breeches, laced leggings, campaign hat) x4, driver with cap+goggles x2, mounted trooper. The horse is drawn 3/4 front (not profile) and far too big for the rider |
| C11 | ep4_sailor1907 | done | 1 | Whites with dark collar flap and black neckerchief, white cap; front/3-4/profile/back. No separate "at attention" pose (the front view serves) |
| C12 | ep4_official1999 | done | 1 | American official (dark suit) x3, Panamanian official (light suit, darker skin) front+back, flag-party sailor (US-style whites) x3. A Panamanian flag party would need Panamanian uniforms |

**Heads tall (measured Dec 3):** total height / (top of head or hat to chin), and an estimated bare-head figure
(crown estimated under the hat): lawmaker 7.0 (no hats); gendarme 6.1 to cap / ~7.4 bare; officer 6.3 / ~7.6; canal
worker 6.4 / ~7.9; gold roll 7.9 to boater / ~9 bare (slim); sailor98 stoker 7.5 bare, lookout 6.7 to cap; Cuban crowd
6.6 / ~7.8; Colombian 6.0 / ~7.2; Marine 5.7 / ~7.0; cavalry 5.5 / ~7.0; sailor1907 6.3 / ~7.5; official 7.7 (no hats).
Bare-head figures are estimates (+-0.5). No sheet is big-headed after the sailor98 retake. Lesson: keep concept sheets to
ONE row of full-height figures; two rows halve the figure height and Flow then draws big heads.

**Contact sheets:** `in/plates_contact.jpg` (21 plates), `in/concepts/concepts_contact.jpg` (12 concepts with heads tall).

**State at stop (Dec 3, ~20:30):** everything in the brief generated. Not done: no sprite sheets (by design, waiting for
Ellis's approval of the concepts). Flow project EP4 holds every take incl. the failed/edited ones.

## Dec 3, round 2 (Ellis approved concepts + plates with changes)

Old takes kept as `*_v1.jpg`. References re-uploaded to the EP4 project by file name (pose guides PG_T1-3, walk guides,
PG_P_* pose guides, TEMPLATE_v3, every concept as `concept_ep4_<id>.jpg`, `h_inserts_1917.jpg`); uploaded assets can be
found with the grid's Search box and edited in the viewer, which keeps file names on download.

| item | result | takes |
|---|---|---|
| concept_ep4_cuban_crowd | Redone: eight people in one row, about half Afro-Cuban (headscarf woman, worker in white shirt, Afro-Cuban man waving his straw hat, back views of the hat-waver and the headscarf woman), white-suit man, high-collar lady, mixed-race woman in grey. Faces with eyes. Some hands come close to the neighbour (watch when cutting) | 1 |
| concept_ep4_colombian_soldier | Redone: light drill (white and pale khaki) conscripts, kepis and a straw hat, barefoot and rope sandals, old rifles at rest, mestizo and Afro-Colombian; 3/4 x3, profile, back, at ease, seated with rifle across knees. The seated man overlaps the standing man's feet (cut-out touch) | 1 |
| concept_ep4_cavalry1916 | Viewer edit (keep standing figures, redraw horse in profile): horse stayed 3/4. Side-panel regen with the concept attached: Flow copied the 3/4 horse again (`_take2_rejected.jpg`). Third try with NO concept attached, text only: **`concept_ep4_cavalry1916_mounted.jpg`**, horse and rider in strict profile. Scale: saddle about 0.57 of the rider's head height (spec 0.68), so the horse reads slightly small (back about 1.25 m if the man is 1.70 m). Use `concept_ep4_cavalry1916.jpg` (= v1) for the standing trooper and the driver, `_mounted` for the rider | 3 |
| concept_ep4_goldroll | Viewer edit "redraw only the last figure": foreman's back view now pith helmet, khaki shirt, X suspenders, breeches, laced boots; clerk's back view unchanged. Both men now consistent | 1 edit |
| h_inserts_1917 | Viewer edit: (a) is now a single cream sheet letter-folded in thirds, partly open, no envelope, no seal; (b) and (c) unchanged | 1 edit |

## Sprite sheets (facing v3), Dec 3 round 2

Method: concept (or an approved sheet of the same character) + ONE pose guide from `flow_templates/pose_guides/`
(PG_T1/T2/T3 for turnarounds and pose sheets at those bearings, PG_<view>_a for walks), prompt = README paste block +
proportion line + face line + "#00FF00, NOT cream/grey, no boxes or lines". Saved full size (2K, 2752x1536) to
`in/sprites/<id>/sprite_<id>_<code>.jpg`; rejected takes in `in/sprites/<id>/_superseded/`. Not cut.

**Key lesson:** with a multi-figure concept attached, Flow copies the CONCEPT's layout (T3 take 1: five figures incl. a
headless one; H1 take 1: five figures and literal grey mannequin limbs). Fixes that worked: "EXACTLY THREE figures... use the
concept ONLY for costume, IGNORE its layout", then for walks/poses attach the character's own approved T sheet (three
figures, already on model) instead of the concept, and say the far limbs are "darker costume colour, never grey".

| id | code | takes | notes |
|---|---|---|---|
| ep4_officer | T3 | 2 | 135 / 157.5 / 180, all from behind; 135 shows only an ear and cheek edge. Boots: plain riding boots at 135, laced leggings at 157.5/180 (the concept itself is inconsistent) |
| ep4_officer | H1 | 2 | Take 2 with T3 attached as the character ref: three 3/4-back walk frames, far leg darker in frames 2-3 (weak in frame 1); frame 3's whole figure is a shade darker |
| ep4_officer | F1 | 1 | Back walk, three frames, small stride (front/back walks get the other half by mirroring) |
| ep4_officer | P1 | 1 | Folded paper in the right hand at his side (reads a little thick, like a card block, at 135) |
| ep4_officer | P2 | 1 (2nd prompt) | Starting to unfold a small paper at belt height; paper visible at 135/157.5, hidden at 180 (correct from behind) |
| ep4_officer | P3 | 1 | The first "P2" prompt came back as a wide-open sheet held up at chest height = reading: used as P3 |
| ep4_haiti_lawmaker | A_T1 | 1 + 1 edit | Man A = frock-coat man (moustache). Take 1 had a stray pair of legs and all three at ~3/4; viewer edit fixed (front / slight / 3/4). Used as the character ref for A's other sheets |
| ep4_haiti_lawmaker | A_T2 | 1 + 1 edit | Take 1 had no profile; edit gave 67.5 / strict profile / 112.5 |
| ep4_haiti_lawmaker | A_T3 | 1 | 135 / 157.5 / 180, frock-coat back vent and waist buttons |
| ep4_haiti_lawmaker | B_T1 | 2 | Take 1 (concept + PG_T1) came back with FIVE figures of the grey-haired man, whose face may read as a well-known actor: rejected, man B switched to the younger man in the blue three-piece. Take 2 with the "layout swap" trick: attach an approved sheet (A_T1) as the LAYOUT and the concept as the CHARACTER: exactly three figures, right bearings. Middle figure drawn slightly smaller |
| ep4_haiti_lawmaker | B_T2 | 1 | Swap from A_T2: left figure nearer 50 than 67.5; profile and 112.5 good |
| ep4_haiti_lawmaker | B_T3 | 1 | Swap from A_T3, plain lounge jacket back |
| ep4_haiti_lawmaker | A_W1 | 1 | Came from the first G1 prompt: Flow kept T1's turned stance, so the result is a clean 3/4-front walk = W1 |
| ep4_haiti_lawmaker | A_G1 | 1 + 1 edit | Second G1 prompt still turned frames 2-3; edit made all three face the viewer (contact / down / passing) |
| ep4_haiti_lawmaker | A_P1 | 1 | Seated writing, no chair/desk drawn, pen hand empty at 0 and 90 (a tiny pen appears at 45: paint out) |
| ep4_haiti_lawmaker | A_P2 | 1 | Seated, head turned over the shoulder in surprise |
| ep4_haiti_lawmaker | A_P3 | 1 | Rising, halfway up (hands at the sides rather than pushing on a desk) |
| ep4_haiti_lawmaker | A_P4 | 1 | Standing, papers and a book gathered to the chest |
| ep4_haiti_lawmaker | B_P5 | 1 | Swap from A_T3: man B from behind (135/157.5/180) looking back over his shoulder, papers in hand |
| ep4_gendarme | T1 | 1 + 1 edit | Layout swap from lawmaker A_T1 + gendarme concept. Right figure faced LEFT; edit turned him right. Used as the gendarme character ref |
| ep4_gendarme | T2 | 1 + 1 edit | Left figure came out front-on; the edit turned it but ADDED a fourth figure: order is ~55, ~67.5, profile, 112.5 (FACINGS_V3: keep, note order, the cutter takes what is there) |
| ep4_gendarme | T3 | 1 | Swap from A_T3: 135 / 157.5 / 180, rifle on the right shoulder |
| ep4_gendarme | E1 | 1 | Clean profile walk to image-right; the rifle is missing in frame 2; far limbs only slightly darker |
| ep4_gendarme | W1 | 1 | 3/4-front walk, rifle slung in all frames |
| ep4_gendarme | P1 | 1 + 2 edits + local flip | Rifle at rest. Flow kept drawing the 90-degree figure facing LEFT; two viewer edits failed, so the right figure was mirrored locally (`flipfig.py`: connected-component mirror inside its own box, hole filled with the background median green). Mirroring puts his rifle on the near side |
| ep4_gendarme | P2 | 1 + 1 edit + local flip | Open-hand gesture toward a door (= the build spec's "arm out, directing toward a door"). Edit added the middle figure's gesture; right figure mirrored locally as in P1 |
| ep4_gendarme | F1 | 1 | Back walk, rifle on the right shoulder (build-spec extra) |
| ep4_officer | H1g | 1 | Build-spec extra: 3/4-back walk with the RIGHT hand in an empty grip (no paper). Frame 3 drawn as a straight back view; an edit turned it but then showed his face in near-profile, so take 1 is kept (face hidden is the rule) |
| ep4_officer | F1g | 1 + 1 edit | Back walk with the right-hand empty grip; frame 1 came out 3/4 back, edit made it a straight back view |
| ep4_haiti_lawmaker | A_P6 | 1 | Seated, guide PG_SIT_a: 3/4 back / profile / back, forearms at desk height |
| ep4_haiti_lawmaker | A_P7 | 1 | Seated from behind, head turned back over the shoulder, surprised |
| ep4_haiti_lawmaker | A_P8 | 1 | Standing, speaking, right hand raised, papers in the left hand (0/45/90) |
| ep4_haiti_lawmaker | B_G1 | 1 | Layout swap from A_G1: front walk |
| ep4_haiti_lawmaker | B_H1 | 1 | Layout swap from officer H1: 3/4-back walk (middle frame a little small) |
| ep4_haiti_lawmaker | B_F1 | 1 | Layout swap from officer F1g: back walk |
| insert | h_inserts2_1917 | 1 + 1 edit | (A) officer's right hand hanging in a khaki sleeve, empty pinch grip, no paper; (B) pen hand in a black civilian frock-coat sleeve with white cuff on a page of squiggles. The first take gave the officer's hand dark skin (my prompt said brown for both); edit made it light peach (`_take1_darkhand.jpg` kept) |
| ep4_canal_worker | T1 | 1 | Ref concept_ep4_canal_worker + TEMPLATE; came out 5 figures (0, 22.5, 45, profile, back), all usable, kept as T1. First 3 cropped to `tests/flow_src/ref_ep4_canal_T1.jpg` (uploaded) as the reference for the rest |
| ep4_canal_worker | T3 | 1 | 135/157.5/180 |
| ep4_canal_worker | E1 | 1 | Profile walk; frames close together, frame 3 slightly turned |
| ep4_canal_worker | P1 | 1 + 1 failed edit | Digging with empty hands on a shaft: weak, the dig does not read without the tool; take 1 kept |
| ep4_canal_worker | P2 | 1 + 1 edit | Pick swing in 3 phases, strict profile, empty fists aligned on one handle; no pose guide attached (text only + T1 ref). Edit put the hat back on the left figure |
| ep4_canal_worker | P3 | 1 | Pay line, bareheaded, hat held in both hands (0/45/90) |
| ep4_canal_worker | P4 | 1 + 1 edit | Reaching up to a pay window, empty palm up (guide PG_P_wave_a). Edit turned the right figure to strict profile reaching forward (take 1 in `_superseded`) |
| ep4_canal_worker | contact | - | `sprites/ep4_canal_worker/canal_worker_contact.jpg`; about 7.0 heads tall (bare head, P3). T2 not made (T1 already has the profile) |

Note: the 2K upscale can take 30+ s after an edit; the menu shows "Upscaling your image, download will start automatically". Wait for it rather than clicking again.
Resume point: next set is ep4_goldroll (T1-T3, P1 clerk counting coins, P2 foreman with plans). The edited goldroll concept is not uploaded yet (upload `concept_ep4_goldroll.jpg` under a new name first).
| ep4_goldroll | (refs) | - | Edited goldroll concept split into halves and uploaded as `concept_ep4_goldroll_clerk.jpg` / `concept_ep4_goldroll_foreman.jpg` (tests/flow_src). Codes: K = clerk, F = foreman |
| ep4_goldroll | K_T1, K_T2, K_T3 | 1 each | Layout swap (layouts: canal T1, lawmaker A T2, lawmaker A T3). Boater, white shirt with sleeve garters, charcoal waistcoat |
| ep4_goldroll | F_T1, F_T2, F_T3 | 1 each | Same layouts. Pith helmet, khaki, braces, laced boots |
| ep4_goldroll | K_P1 | 1 | Counting coins at a pay table: left palm cupped, right pinch, head bowed, no coins drawn (guide PG_P_carry_a, 0/45/90) |
| ep4_goldroll | F_P2 | 1 | Directing: left fist at the chest (rolled plan under the arm, not drawn), right arm pointing toward image-right (guide PG_P_wave_a). Front figure points a little upward |
| ep4_goldroll | contact | - | `sprites/ep4_goldroll/goldroll_contact.jpg`. Clerk 6.7 heads to hat top, foreman 6.3 to helmet top; bare-head estimate about 8 (heads a little small) |

Note (Dec 4): the 2K upscale began failing ("Upscaling failed!") after many downloads in one page session; reloading the Flow page fixed it. Page helpers are now in `scratchpad/helpers.js` + `helpers2.js` (re-inject after a reload).
Resume point: next set is ep4_sailor98 (stokers shovelling coal in 3 phases at 45/90; lookout T1-T3 and P2 with binoculars).
| ep4_sailor98 | (refs) | - | Concept split and uploaded as `concept_ep4_sailor98_stoker.jpg` / `_lookout.jpg`. Codes: S = stoker, L = lookout |
| ep4_sailor98 | S_P1a | 1 + 1 edit | Shovelling stroke, 3 phases at 45, empty fists (guide PG_P_shovel_a). Take 1 read as a stride; the edit made frame 1 bend low with fists near the floor and frame 3 thrust forward; frame 2 unchanged. WEAK: empty-hand shovelling only half reads |
| ep4_sailor98 | S_P1b | 1 + 1 failed edit + 1 regen | Profile version. Attempt with S_P1a as the pose image just copied it (no turn); a "turn to profile" edit changed nothing; a fresh text-only generation is kept: left and right close to profile, middle still 3/4, fists apart (reads a bit like punching). WEAK |
| ep4_sailor98 | L_T1, L_T2, L_T3 | 1 each | Layout swap. Navy pea coat, flat cap |
| ep4_sailor98 | L_P2 | 1 | Binocular pose, empty curled hands at the eyes, 0/45/90 (guide PG_P_look_up_b). Reads well |
| ep4_sailor98 | contact | - | `sprites/ep4_sailor98/sailor98_contact.jpg`. Lookout 6.5 heads to cap top (bare ~7.5-8) |

Note: the Flow tab froze twice (renderer unresponsive) after many generations; navigating to the project URL recovered it. The old flowTop scanned every element; it now walks only the tile's parents.
Resume point: next set is ep4_marine1912 (T1-T3; E1, W1, F1; P1 stepping down from a boat; P2 climbing into a train car).
| ep4_marine1912 | (refs) | - | Marine half of the concept cropped and uploaded as `concept_ep4_marine1912_marine.jpg`. Rifle slung on the right shoulder, right hand on the sling, on every sheet |
| ep4_marine1912 | T1, T2, T3 | 1 each | Layout swap. T1 front figure lets the rifle hang (no hand on sling); T2 right figure is nearer a back view than 112.5 |
| ep4_marine1912 | E1 / W1 / F1 | 1 each | Walks from PG_profile_a / PG_q_front_a / PG_back_a, far limbs darker. All good |
| ep4_marine1912 | P1 | 1 | Stepping down from a boat, profile, 3 phases (raised start, step down, bent-knee landing); no boat drawn; text only + concept |
| ep4_marine1912 | P2 | 1 | Climbing into a railway car, profile: reach for the rail, knee up, pull up (fists on an invisible rail). Frame 3 not lifted much; rifle stayed on the shoulder rather than the back |
| ep4_marine1912 | contact | - | `sprites/ep4_marine1912/marine1912_contact.jpg`; about 6.2 heads to hat top |

Resume point: next set is ep4_sailor1907 (T1-T3; P1 at the rail; P2 waving a cap). The sailors in `concept_ep4_marine1912.jpg` (right side) may match; check concept_ep4_sailor1907.jpg first.
| ep4_sailor1907 | T1 | 2 | Take 1 (canal T1 as layout) gave 5 near-front figures (`_superseded`); take 2 with lawmaker A T1 as layout is right (0/22.5/45) |
| ep4_sailor1907 | T2 | 1 | Came out as 4 figures copying the concept (front, ~30, strict profile right, back). Profile is good; 67.5 and 112.5 missing |
| ep4_sailor1907 | T3 | 1 | Good |
| ep4_sailor1907 | P1 | 1 | At the rail: 135 (over the shoulder) / profile / near-front (not quite 45); forearms forward, hands clasped on an invisible rail; lean is slight |
| ep4_sailor1907 | P2 | 1 + 1 edit | Waving the cap (cap drawn, bareheaded). Take had 4 figures, one not waving; the edit removed it. All three face front (not 45) and the waving arm switches between figures |
| ep4_sailor1907 | contact | - | `sprites/ep4_sailor1907/sailor1907_contact.jpg`; 6.3 heads to cap top (~7.5 bare) |

Resume point: next set is ep4_official1999 (T1-T3; P1 and P2 hauling a halyard, rope fists; guide PG_P_rope_pull_a).
| ep4_official1999 | (refs) | - | Concept has 3 people; split and uploaded as `concept_ep4_official1999_us.jpg` (navy suit), `_pan.jpg` (Panamanian official, tan suit), `_sailor.jpg` (1999 sailor in whites). My reading of "official1999 T1-T3; P1/P2 halyard": T sheets = US official; P1 = sailor hauling down; P2 = Panamanian official hauling up. Check this is what Ellis meant |
| ep4_official1999 | T1, T2, T3 | 1 each | Layout swap (lawmaker A T1/T2/T3). All good |
| ep4_official1999 | P1 | 1 + 1 edit | 1999 sailor hauling a halyard, empty rope fists (guide PG_P_rope_pull_a). Take had all fists high; the edit gave high / face / chest-waist progression. Fists not exactly on one vertical line; legs keep the guide's stride |
| ep4_official1999 | P2 | 1 + 1 edit | Panamanian official hauling to raise the flag; same edit as P1. Middle frame's fist covers part of the face |
| ep4_official1999 | contact | - | `sprites/ep4_official1999/official1999_contact.jpg`; US official about 7.2 heads (bare head) |

Resume point: remaining sets are cuban_crowd, colombian_soldier, cavalry1916 (riders in profile only; mounted walk if possible). Then optional Haiti nice-to-haves.
| ep4_cuban_crowd | CR1, CR2 | 1 each | Text-only + new crowd concept (re-uploaded as `concept_ep4_cuban_crowd_r2.jpg` so the picker cannot grab the v1). Three different people per sheet, cheering/clapping/waving, mostly Afro-Cuban and mixed; they face nearer the front than 45 |
| ep4_cuban_crowd | CR3 | 1 | Back views of three people watching to the right (hat-waver, head-wrap woman, white-suit man) |
| ep4_colombian_soldier | T1 | 1 + 1 edit | Layout swap (lawmaker A T1) with the new concept (`_r2`). Take had all three at ~30-45; edit turned the left one to front. Barefoot, light drill, kepi, rifle grounded |
| ep4_colombian_soldier | T2 | 1 | Came out as 5 figures copying the concept (mixed white and khaki drill): 30, 45, profile, two back views. Kept as a multi-angle sheet; no separate T3 |
| ep4_colombian_soldier | E1 | 1 | Profile march, rifle on the shoulder, barefoot, far limbs darker. Good |
| ep4_cavalry1916 | E1 | 2 | Mounted walk, strict profile (text + mounted concept `_r2`). Take 1 drew the horses huge, overlapping and cut off (not kept). Take 2 with explicit size limits is right: horse scale correct, walk phases visible; figures are small (~500 px each at 2K) |
| set 10 | contacts | - | `sprites/ep4_cuban_crowd/cuban_crowd_contact.jpg`, `sprites/ep4_colombian_soldier/colombian_soldier_contact.jpg` (6.0 heads to cap, ~6.9 bare), `sprites/ep4_cavalry1916/cavalry1916_contact.jpg` |
| ep4_gendarme | P3 (nice-to-have) | 1 | Pulling a door shut: reach, pull, fist at the hip; empty hand, no door. Figures are 3/4 rather than strict profile |
| ep4_haiti_lawmaker | B_W1 (nice-to-have) | 1 | Layout swap from A_W1 (uploaded as `ref_layout_W1.jpg`) with B_T1: 3/4-front walk, matches B |

### Round 2 status (Dec 4)
All PART 2 sets done: officer, haiti_lawmaker, gendarme, canal_worker, goldroll, sailor98, marine1912, sailor1907, official1999, cuban_crowd, colombian_soldier, cavalry1916. Each has a contact sheet in its sprites folder. SET 11 required extras done; nice-to-haves done: gendarme P3 (door), lawmaker B_W1. Not done: B_P1/P3/P4, lawmaker C T1-T3. Weekly usage at the end: 66%.

## Dec 4, sprite redo round (Ellis-approved fixes)

Method changes that worked: (1) tools are drawn when the prompt says "HOLDS A REAL <tool> IN BOTH HANDS... clearly drawn" with text only + concept (no pose guide, whose prop wording invited empty fists); (2) a stronger proportion line (`PROP2`: "PROPORTIONS ARE CRITICAL... exactly 7.5 heads tall... SMALL head on a long body... legs half his height") cut heads by ~0.5 head; (3) for turnarounds, PG_T1/T2/T3 + a SINGLE-figure character crop (uploaded `ref_ep4_colombian_fig.jpg`, `ref_ep4_sailor1907_fig.jpg`, `ref_ep4_gendarme_fig.jpg`) gives exactly three figures with the mannequins' smaller heads; with the multi-figure concept attached Flow drew six figures. A viewer edit "make the heads 15% smaller" barely changed the heads and softened the whole image (rejected). Heads below: to hat/cap top, plus a bare-head estimate (+-0.5).

| id | code | takes | notes |
|---|---|---|---|
| ep4_canal_worker | P1 | 1 | Dig arc in strict profile with a long-handled shovel in both hands: boot on the blade / levering a load of earth / tossing clods. About 7.0 heads (bare estimate), same as the rest of the set. Old take in `_superseded/sprite_ep4_canal_worker_P1_v1.jpg` |
| ep4_sailor98 | S_P1a | 2 | 45 degrees, coal shovel (D-grip, square blade) in both hands: scoop from a coal heap / loaded at hip / pitching coal off the blade. Take 1 heads ~6.6 (kept as `_superseded/..._S_P1a_v2_bigheads.jpg`); take 2 with PROP2 ~7.2 bare |
| ep4_sailor98 | S_P1b | 1 | Same stroke in profile; frame 3 strict profile, frames 1-2 nearer 60-70 degrees. Shovel reads clearly. ~7.1 bare |
| ep4_colombian_soldier | T1 | 2 + 1 failed edit + 1 reject | Layout-swap take (6.2 to kepi) and a PG_T1+concept take with 6 figures rejected; kept take: PG_T1 + single-figure ref: 0 / 22.5 / ~40, barefoot, pouches and strap, rifle at rest. 6.9 to kepi top, ~7.5-8 bare (old 6.0 / ~6.9) |
| ep4_colombian_soldier | T2 | 2 | PG_T2 + ref: ~50 / profile / ~135 (the left is not turned as far as 67.5, the right a bit past 112.5). 6.1 to kepi, ~7.5 bare. Take 1 (~35 / profile / ~120) kept as `_superseded/..._T2_alt.jpg`; the old 5-figure T2 as `_T2_v1_5figs.jpg` |
| ep4_colombian_soldier | T3 | 1 | New. PG_T3 + ref: 135 / 157.5 / 180, rifle upright at his right side. ~6.8 to kepi |
| ep4_sailor1907 | T2 | 1 | PG_T2 + `ref_ep4_sailor1907_fig.jpg`: ~65 / strict profile / ~125, exactly three figures. 6.25 to cap (~7.4 bare), matches the set |
| ep4_sailor1907 | P2 | 3 | Cap wave, all three at 45, bareheaded, cap in the same (image-left / right) arm in every frame: left of head / overhead / over the head. Take 1 switched arms; take 2 fixed it (kept as `_superseded/..._P2_take2.jpg`); take 3 slightly smaller heads and a wider arc. STILL BIG-HEADED: ~6.6 heads bare (Flow enlarges the cheering bare head) |
| ep4_gendarme | P3 | 1 | Strict profile facing right, pulling a door shut: open hand on the door edge / gripping the brass handle / fist on the handle at the hip. The door is drawn as a narrow dark-brown edge-on slab in each frame (cut it with the figure or mask it out). Frame 2 leans in rather than back. 6.2 to cap (set 6.1). Old 3/4 take in `_superseded/..._P3_v1_3q.jpg` |
| ep4_marine1912 | P2 | 2 | Climbing into a railway car, profile: reach / knee up / whole figure lifted with green under the boots. Take 1 cut the boots at the bottom edge (`_superseded/..._P2_take1_edgecut.jpg`); take 2 asked for 70% height: frame 1's boot soles still touch the bottom edge by a few px. 6.2 to hat |
| contacts | - | - | Rebuilt: canal_worker, sailor98, colombian_soldier, sailor1907, marine1912 (`<set>_contact.jpg`). Gendarme has no contact sheet (Haiti set left alone apart from P3) |

Generations this round: 17 (+1 viewer edit). Weekly usage at the end: 68%.

## Dec 4, Haiti round 3 (lawmakers C/D/E, B seated, new inserts)

Ellis notes: "more variety of lawmaker sprites"; "Hand holding the paper looks dainty and not correct"; pen insert looked upside down.
Method: one single-figure concept per man (text + `ref_lawA_style_fig.jpg` as STYLE ONLY), cropped to `ref_law{C2,D,E}_fig.jpg` and uploaded; `ref_lawB_fig.jpg` from B_T1. **PG_T1 + single-figure ref came back big-headed (~5.5-5.8 heads, figures ~85% of frame) for C and D, even with an explicit SIZE line** (3 takes for C, 1 for D). The **layout swap** (A's own sheet as LAYOUT + single-figure ref as CHARACTER) kept A's size and head (~6.0-6.5 heads, same as A/B), so every kept sheet uses it: layouts `ref_ep4_lawmakerA_T1/T2/T3.jpg`, `ref_lawA_P6/P1/P7/P3.jpg` (uploaded). Trade-off: in the T1 swaps the left figure drifts from 0 to ~20 degrees (bearings ~20/35/40 instead of 0/22.5/45). The PG takes with correct T1 bearings but big heads are in `_superseded` (`C_T1_pg_bigheads`, `D_T1_pg_bigheads`). P6 = seated 3/4 back / profile / back; P1 = seated 0/45/90, forearms at desk height, head bowed; P7 = seated from behind, head turned back, startled; P3 = rising, half up, 0/45/90.

| id | code | takes | notes |
|---|---|---|---|
| ep4_haiti_lawmaker | concepts C/D/E | 1 each | `concept_ep4_haiti_lawmaker_{C,D,E}.jpg`. C: ~65, grey hair + full grey beard, heavy-set, black frock coat, pin-striped trousers. D: ~28, clean-shaven, slim, round wire spectacles, light grey lounge suit, dark red tie. E: ~45, light tan skin, wavy hair, big walrus/handlebar moustache, brown tweed three-piece, gold watch chain, green tie |
| ep4_haiti_lawmaker | C_T1 | 4 | Kept: swap take (~6.0 heads, bearings ~25/40/40). 3 PG takes rejected for big heads (in `_superseded`) |
| ep4_haiti_lawmaker | C_T2, C_T3, C_P6, C_P1, C_P7, C_P3 | 1 each | Swap. T2 ~50/90/~140; frock-coat back with tails at T3 |
| ep4_haiti_lawmaker | D_T1 | 2 | PG take 5.5 heads (`_superseded`); kept swap take ~6.5 heads, bearings ~20/35/40 |
| ep4_haiti_lawmaker | D_T2, D_T3, D_P6, D_P1, D_P7, D_P3 | 1 each | Swap. Spectacles in every view, lounge-jacket back |
| ep4_haiti_lawmaker | E_T1, E_T2, E_P6, E_P1, E_P7, E_P3 | 1 each | Swap, ~6.5 heads. E_P7 trousers come out grey-brown, a shade off the jacket |
| ep4_haiti_lawmaker | E_T3 | 2 | Take 1 copied A's frock-coat tails (`_superseded/..._E_T3_take1_frocktails.jpg`); take 2 with "SHORT lounge jacket, no tails" in the text is right. That line was added for all later E and B cells |
| ep4_haiti_lawmaker | B_P6, B_P1, B_P3 | 1 each | New (B had no seated/rising cells). Swap with `ref_lawB_fig.jpg`; slate-blue three-piece, moustache |
| ep4_inserts_r3 | insert_ep4_hand_decree | 1 + 1 viewer edit | Text only. Big weathered Marine officer's right hand, khaki cuff with brass button, thumb on top and all four fingers wrapped round (full grip, no raised little finger). Take 1 paper read as an envelope (`_superseded/..._take1_envelope.jpg`); viewer edit made it a sheet folded in thirds, red wax seal edge at the lower end. 3/4 side view at hip height |
| ep4_inserts_r3 | insert_ep4_hand_grip_empty | viewer edit of the above | Letter and seal removed, hand in the same grip, same angle and position (pixel-matched for the 3D prop). Tiny bump on the index fingertip; green a shade lighter than #00FF00 |
| ep4_inserts_r3 | insert_ep4_pen_writing | 2 | From above/behind, dark-skinned hand from the bottom edge in black sleeve + white cuff, nib up-left on the page, tail down-right over the knuckle; cursive lines upright for the writer (bottom of page at the cuff), lower page blank. Take 1 held the pen sideways (`_superseded/..._take1_sideways.jpg`). The hand reads a little blocky |
| contact | - | - | `sprites/haiti_contact_r3.jpg` (rows C, D, E; then B_P6/P1/P3 + 3 inserts) |

Generations this round: 39 (+2 viewer edits). Weekly usage at the end: 70%.

## Dec 4, canal round 2 (workers B and C, pick swing)

Folder `in/sprites/ep4_canal_worker2/`. Method: one single-figure concept per man (text + `ref_lawA_style_fig.jpg` as STYLE ONLY), cropped and uploaded as `ref_canalB_fig.jpg` / `ref_canalC_fig.jpg`; then the layout swap (layout image + single-figure ref + PROP2). Layouts: `ref_ep4_canal_T1.jpg` (T1 and the P sheets, for size), `ref_ep4_lawmakerA_T2/T3.jpg`, and the existing canal E1 and P2 sheets uploaded as `ref_canal_E1_layout.jpg` / `ref_canal_P2_layout.jpg`. Props drawn with "HOLDS A REAL <object>... clearly drawn".
**2K upscale stopped working after 5 downloads this session** (silent, or "Upscaling failed!"; a page reload did not fix it). B_T1, B_T2 are real 2K upscales; every later cell is the 1K original (1376x768) resized 2x Lanczos locally to 2752x1536 (`_1k` originals in the session scratchpad `r4/`). Re-download those from Flow at 2K later if the softness shows.
A "What's new" changelog modal appeared after the reload and caught a prompt in the viewer's edit box (cleared, nothing generated).

| id | code | takes | notes |
|---|---|---|---|
| ep4_canal_worker2 | concept B / C | 1 each | `concept_ep4_canal_worker2_{B,C}.jpg`. B: ~50, broad, grey-flecked short beard, brown flat cap, collarless off-white shirt with rolled sleeves, braces, patched grey-brown trousers. C: ~20, tall and lean, clean-shaven, broad straw hat, white sleeveless undershirt, khaki trousers, black boots. Both faces clearly differ from the existing worker (felt hat, rust shirt, no beard) |
| ep4_canal_worker2 | B_T1 | 2 | Both takes drift to ~0 / 30 / 35 (middle and right nearly the same turn). Take 2 (lawmaker A T1 layout) kept; take 1 (canal T1 layout, figures a little bigger) in `_superseded`. ~6 heads to cap top, ~6.5-7 bare |
| ep4_canal_worker2 | B_T2 | 1 | ~45 / strict profile / ~135 |
| ep4_canal_worker2 | B_T3 | 1 | 135 / 157.5 / 180, X braces on the back, knee patch visible |
| ep4_canal_worker2 | B_W1 | 1 | Side (profile) walk to image-right, swap from canal E1; far leg darker; middle frame slightly smaller (as in E1) |
| ep4_canal_worker2 | B_P1 | 1 | 0/45/90 holding a small brown pay envelope in both hands at chest height, head bowed. At 90 the envelope is seen nearly edge-on (thin but visible) |
| ep4_canal_worker2 | C_T1 | 1 | ~0 / 30 / 35 (same drift as B). ~7 heads |
| ep4_canal_worker2 | C_T2 | 1 | ~45 / strict profile / ~135 |
| ep4_canal_worker2 | C_T3 | 1 | 135 / 157.5 / 180 |
| ep4_canal_worker2 | C_P1 | 1 | Leaning on a real long-handled shovel (pointed blade on the ground, hands stacked on the handle end), 0/45/90. Heads ~6.5, build reads a little less lean than the T sheets |
| ep4_canal_worker2 | C_P2 | 1 | Pay envelope pinched in the right hand over a few silver coins on the open left palm, 0/45/90, head bowed |
| ep4_canal_worker | P2_pick | 1 | Saved as `ep4_canal_worker2/sprite_ep4_canal_worker_P2_pick.jpg`. Existing man, real pick-axe in both hands, strict profile: raised behind the head / coming down / head driven into the ground. Frame 1 head turns slightly toward the viewer; pick tips come close to the left and lower-right edges but are not cut |
| contact | - | - | `ep4_canal_worker2/canal_worker2_contact.jpg` |

Generations this round: 13 (1 retry). Usage at start 74% weekly (coordinator lifted the 78% stop).

## Dec 4, sets round 1 (remaining Ep 4 sets): PREPARED, NOT STARTED

Stopped by the 22:00 UTC hard stop before Flow was opened (the portraits round had not finished; `PORTRAITS_DONE.txt` did not exist at 21:20 UTC). **Nothing generated, no tab opened, `SETS_R1_DONE.txt` not written.**

**Resume point:** everything is in `ep4/flow/sets_r1_prep/`.
- `prompts.js`: paste into the Flow page console after `helpers.js` + `helpers2.js`; it fills `window.S` with one prompt per key, in the order of SPECS_SUMMARY section 3.
- `refs_to_upload/`: new references to upload to the EP4 project first: `ref_ep4_driver_fig.jpg`, `ref_ep4_marine_fig.jpg`, `ref_ep4_lookout_fig.jpg` (single figures), `ref_ep4_lookout_T3.jpg`, `ref_ep4_cuban_CR3.jpg`, `ref_ep4_marine_T3.jpg` (three-figure layouts).
- `grab.sh` / `keep.sh` / `mont.py`: move a fresh download (2K, or 1K upscaled 2x), measure heads, copy into place, build a contact sheet.

| key | need | attach (first = layout, second = character) | save as |
|---|---|---|---|
| tr_back | Must 1 | `ref_ep4_lawmakerA_T3.jpg` (style/size only) | `sprites/ep4_tr_back/sprite_ep4_tr_back_P1.jpg` (all three straight back views, no profile) |
| driver | Must 2 | `ref_lawA_P6.jpg` + `ref_ep4_driver_fig.jpg` | `sprites/ep4_cavalry1916/sprite_ep4_cavalry1916_D_P1.jpg` |
| flag_U, flag_C | Must 3 | `ref_ep4_marine_fig.jpg` (character for U; style only for C) | `sprites/ep4_flagparty1902/sprite_ep4_flagparty1902_{U,C}_P1.jpg`; the rope is DRAWN, vertical, through both fists |
| marine_P3 | Should 4 | `ref_lawA_P6.jpg` + `ref_ep4_marine_fig.jpg` | `sprites/ep4_marine1912/..._P3.jpg` |
| blue_concept, then blue_T1 / T3 / F1 / tiller | Should 5 | concept: `ref_ep4_marine_fig.jpg` (style); crop it to `ref_ep4_bluejacket_fig.jpg`; then `ref_ep4_lawmakerA_T1` / `_T3` / `ref_layout_F1` + the crop; tiller: the crop only | `sprites/ep4_bluejacket1912/` |
| col_P1, col_P2 | Should 6 | `ref_lawA_P1.jpg` + `ref_ep4_colombian_fig.jpg`; P2: the fig only | `sprites/ep4_colombian_soldier/..._P1/_P2.jpg` |
| cr4, cr5 | Should 7 | `ref_ep4_cuban_CR3.jpg` (style/size only) | `sprites/ep4_cuban_crowd/..._CR4/_CR5.jpg` |
| town | Should 8 | `ref_ep4_cuban_CR3.jpg` (style/size only); then a second sheet of the boy with his head turned, from a crop of the boy (prompt not written) | `sprites/ep4_haiti_townspeople/` |
| mt_back, mt_qback | Should 9 | `concept_ep4_cavalry1916_mounted_r2.jpg` | `sprites/ep4_cavalry1916/..._F1m / _H1m.jpg` |
| mt_10th | Should 10 | same | `..._E1_10th.jpg` |
| flier | Should 11 | none (text only) | `sprites/ep4_cavalry1916/..._flier.jpg` |
| look_P3 | Should 12 | `ref_ep4_lookout_T3.jpg` | `sprites/ep4_sailor98/..._L_P3.jpg` |
| officer07 | Should 13 | `ref_ep4_lawmakerA_T3.jpg` (style/size only) | `sprites/ep4_navyofficer1907/..._T3.jpg` |
| sv_mayflower, sv_truck | Should 14 | none | `in/sv_mayflower_1907.jpg`, `in/sv_truck_1916.jpg` |
| mt_up, look_P4, nica, vera | Nice | as above (mounted concept; lookout T3; CR3 as style) | - |

Prompts are untested: expect the usual one retry on bearings and head size. Flow tips from the canal round still apply ("What's new" pop-up after a reload; 2K upscale fails after about 5 downloads, then save 1K and log it).

## Dec 4, duotone portrait cutouts (agent D) - PARTIAL, stopped at the 22:00 UTC hard stop

Method: 2-3 public-domain refs per person (`img/portrait_refs/<name>/`, sources in `img/portrait_refs/SOURCES.md`), resized copies uploaded to EP4 as `pr_<name>_<a|b|c>.jpg` (all 34 uploaded, incl. the ones not yet generated). New side-panel session; refs attached via "Add ingredients" + asset search; prompt = `DUO(n, who, clothes, face)` in `scratchpad/portraits_d/duo.js` (head-and-shoulders, "KEEP THE FACE EXACTLY AS IN THE PHOTOS", ink black + warm cream halftone, flat #00FF00). Keyed with `ep4/tools/key_duo.py` (green-dominance alpha, 1 px choke, despill, largest blob).
**2K upscale did not work** (menu click produced no file, same failure the canal agent hit). All raws are **1K (1376x768), re-download at 2K later** from the EP4 grid (tiles titled "Man portrait cutout" etc., Dec 4 ~21:30-21:47 UTC).

| name | refs | takes | notes |
|---|---|---|---|
| roosevelt | a,b,c | 1 | Strong likeness, pince-nez + cord. 1K |
| wilson | a,b,c | 1 | Strong. 1K |
| taft | a,b,c | 1 | Strong. 1K |
| peralte | a (only living portrait) | 1 | Matches the one source; face reads as cream like the washed-out source photo. Tight bust (no shoulders), like the source. 1K |
| butler_old | a,b,c | 1 | Strong (1927 ribbons, collar globe-and-anchor). 1K |
| butler_young | a (1914 Veracruz crop), b (1898) | 1 | Moderate: a frontal face Flow built from a small 3/4 crop; slight smile; Marine campaign hat. Check before use. 1K |
| bunau_varilla | a,b,c | 1 | Strong (moustache, uniform collar, medal). 1K |
| platt | a,b,c | 1 | Strong (white beard, spectacles). 1K |
| huerta | a,b | 1 | Good. 1K |

**Resume point:** not yet generated: zelaya (pr_zelaya_a = 1913 crop, b = 1895 engraving), villa (a,b,c), monroe (a,b,c), dartiguenave (a only), hay (optional; a,b). Assets are already uploaded; just attach + `DUO(...)`. Then re-download all at 2K, re-key, rebuild `portraits_contact.jpg`.

## Dec 7, Péralte comic panels + sets round 1 (PARTIAL: stopped when the Flow tab froze)

**2K upscale works again today** (every cell below is a real 2752x1536 upscale). Helpers: `prompts.js` cannot be eval'd in the page any more (Trusted Types); it was converted to `prompts.json` with node and loaded with `fetch` from a local `python http.server` on 127.0.0.1. The send button sits at the `flowBtn('arrow_forward')` coordinates; the old tile-count wait no longer works (the grid is virtualised), so wait on the first tile's `src` changing instead.

**Comic panels** (`in/comic_peralte/`, text + `ref_ep3_comic_style.jpg` = Ep 3's wc_panel1 as STYLE ONLY):
| panel | takes | notes |
|---|---|---|
| cp_panel1_camp_r1 | 1 | Night forest camp, campfire under a thatched lean-to, two dark silhouettes creeping in from the lower right, mist, moon |
| cp_panel2_ashes_r1 | 1 viewer edit of P1 | Same framing pixel-aligned, grey pre-dawn, fire out, smoke thread, tin cup, nobody: dissolves from P1 |
| cp_panel3_door_r1 | 1 + 1 viewer edit | Take 1 (`cp_panel3_door_photographer_r1.jpg`) showed the photographer under his cloth; the edit left only the camera's shadow on the empty door. Crowd shadows lower left, pigeons |
| cp_panel4_handbills_r1 | 1 | Woman, man in straw hat, boy from behind looking at handbills; the handbills carry small generic grey bust silhouettes (no body) |
| cp_panel5_dawn_r1 | 1 | Villagers on a ridge from behind, sunrise over misty mountains, one woman with a folded paper |
Comic built by `ep4/tools/pv4_comic_peralte.py` -> `C:/15minhistory_renders/ep4/renders/2d/comic/comic_peralte.mp4` (see `build/B_STATUS.md`).

**Sets round 1, made** (prompts from `sets_r1_prep/prompts.js`; refs uploaded today: the six in `refs_to_upload/` + `ref_ep4_bluejacket_fig.jpg`):
| key | file | takes | notes |
|---|---|---|---|
| tr_back (Must 1) | sprites/ep4_tr_back/sprite_ep4_tr_back_P1.jpg | 1 | Three straight back views, no face: hat on / lifting / held high at arm's length (right arm). Overcoat reads single-breasted from behind (fine) |
| driver (Must 2) | sprites/ep4_cavalry1916/sprite_ep4_cavalry1916_D_P1.jpg | 1 | 3/4 back / profile / back, seated, fists forward. No goggles on the cap (a cap badge instead); the straight back view reads almost standing |
| flag_U (Must 3) | sprites/ep4_flagparty1902/sprite_ep4_flagparty1902_U_P1.jpg | 1 | Strict profile, rope drawn vertical through both fists, high / face / chest. Good |
| flag_C (Must 3) | sprites/ep4_flagparty1902/sprite_ep4_flagparty1902_C_P1.jpg | 1 | Cream linen suit, boater, moustache, same rope phases. Good |
| marine_P3 (Should 4) | sprites/ep4_marine1912/sprite_ep4_marine1912_P3.jpg | 1 | Seated, rifle upright between the knees, 3/4 back / profile / back. Good |
| blue_concept (Should 5) | sprites/ep4_bluejacket1912/concept_ep4_bluejacket1912.jpg | 1 | Rifle held upright in the hand rather than slung; cropped to `ref_ep4_bluejacket_fig.jpg` (uploaded) |
| blue_T1 / T3 / F1 / tiller | sprites/ep4_bluejacket1912/sprite_ep4_bluejacket1912_{T1,T3,F1,P1_tiller}.jpg | 1 each | T1 bearings drift ~0/20/30 (as usual); T3 and F1 good, collar flap shows; tiller: right fist at the hip, left hand on hip, knees hardly bent |
| col_P1 (Should 6) | sprites/ep4_colombian_soldier/sprite_ep4_colombian_soldier_P1.jpg | 1 + 1 viewer edit | Seated, rifle across the thighs. Take 1's profile rifle was a foreshortened stub; the edit drew it whole |
Contact: `in/sprites/sets_r1_contact_part1.jpg`. Generations today: 5 comic + 2 comic edits + 12 sprites + 1 edit = 20.

**Resume point:** col_P2 was sent (`ref_ep4_colombian_fig.jpg` only) at the moment the Flow tab froze; it may be in the EP4 grid (check, don't resend blindly). Then cr4, cr5, town (+ the boy sheet), mt_back, mt_qback, mt_10th, flier, look_P3, officer07, sv_mayflower, sv_truck; Nice: mt_up, look_P4, nica, vera. Then task 3: re-download at 2K the Dec 4 1K cells (canal_worker2 B_P1 onward, portraits).
**Why stopped:** after ~20 generations the Flow tab's renderer hung; closing it left a hung tab outside the agent's tab group, and every new flow.google.com tab now hangs on load too (same renderer process). Ellis needs to close the frozen Flow tab(s) in Chrome (or restart Chrome) before the next run.

## Dec 7 (resumed): Should 7-14, Nice, 2K re-downloads (DONE)

col_P2 had landed in the EP4 grid; it was kept, not resent. All sprites below are real 2K downloads under `in/sprites/`.

| Item | File(s) | Notes |
|---|---|---|
| col_P2 | ep4_colombian_soldier/..._P2 | Standing, hand shading the eyes; good |
| cr4 / cr5 | ep4_cuban_crowd/..._CR4, _CR5 | Back views: waving crowd and watchers; good |
| town + boy | ep4_haiti_townspeople/..._TP1, _TP2_boy | Boy sheet made by a viewer edit (back view, head turning to look back); a faint green-on-green smudge above the first view, gone after keying |
| mt_back / mt_qback / mt_10th | ep4_cavalry1916/..._F1m, _H1m_weak_profile, _E1_10th | F1m is a good back view. **Weak:** qback still reads as a profile (the viewer edit can't turn the bearing). E1_10th has one larger rider in the middle |
| flier | ep4_cavalry1916/..._flier | **Weak:** the busts are large, in a heavier low-poly style than the other cards |
| look_P3 | ep4_sailor98/..._L_P3 | Binoculars; good |
| officer07 | ep4_navyofficer1907/..._T3 | Good |
| sv_mayflower / sv_truck | in/sv_mayflower_1907.jpg, in/sv_truck_1916.jpg | The Mayflower's bow is a little doubled; the truck is good |
| fixes | cavalry D_P1 (driver goggles added by edit), bluejacket P1_tiller (knees bent by edit) | Goggles show on the profile view only |
| Nice: mt_up / nica / vera | ..._P_up, ep4_nicaragua_townspeople/..._NT1, ep4_veracruz_townspeople/..._VT1 | P_up has faint green ghost blobs below the horses (key check). In vera the woman and child touch hands. **look_P4 was dropped** after two failed tries |

**2K re-downloads** (task 3) are in ep4_canal_worker2: B_P1, B_T3, B_W1, C_T1, C_T2, C_T3, C_P1, C_P2, and P2_pick. The old 1K files were moved to `_superseded`.
- The Dec 4 duotone portraits were skipped: the halftone `_ht` portraits supersede them.
- Old cells were found two ways: grid search, and canvas-matching the viewer's neighbour strip against local 1K signatures. `match2k.py` checked each download (MSE under 60).

**Method notes:**
- When the grid doesn't refresh, click the side-panel image to open the result.
- `prep` clicks the arrow_back button instead of calling history.back, which hung.

**Contact sheets:** `in/sprites/sets_r1_contact.jpg` (27 cells; part1 removed) and `in/sprites/ep4_canal_worker2/canal_worker2_contact.jpg`.
