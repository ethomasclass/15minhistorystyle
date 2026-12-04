# Ep 3 2D pieces: the plan (draft for Ellis, Dec 2, 2026)

Every NON-3D beat of "The Road to China": desk pieces, maps, diagrams, quote and testimony cards, term cards, portrait
bubbles, the Declaration pieces, the 2D overlays laid on 3D shots, and the brand beats. Plan only: nothing is built yet.
Same format as `../ep2/EXPLAINERS_EP2.md` (the one Ellis approved).

**Inputs:** `../PRODUCTION_PLAYBOOK.md` §3, `script/SCRIPT.md`, `TRANSITIONS.md`, `FACTS.md`, `script/VOICE_SLOTS.md`,
`img/archival/MANIFEST.md`, the shot plans (`COLD_OPEN_SHOTS.md`, `KAWIT_SHOTS.md`, `scenes/ch*_SHOTS.md`), and the recorded
narration `public/audio/chNN_*.words.json` (Dec 1 takes). **Every slot below is a real word time from those files**
(seconds into the chapter WAV, first word's start to last word's end). Re-voicing a chapter moves them: the tools read
`Words3(stem)` and never hard-code times.

**Renders:** `C:\15minhistory_renders\ep3\renders\2d\<type>\<name>.mp4` (alpha overlays and bubbles as ProRes 4444 `.mov`
in `...\2d\overlay\`). **Never D:** (every Ep 2 tool has `D:/15minhistory_renders/...` in `OUT`, `OUT_DESK`, `OUT_TERMS`
and the brand scripts; each Ep 3 port repoints it). Never in git.

**Rules carried over:**
- **Reading time** (`ex_style.read_time`: 0.3 s a word + 1.2 s, floor 2.5 s; definitions and key claims at least 4 s). A
  piece whose text needs longer than its slot **runs long and reports the overrun**; the edit holds in a real breath.
  Overruns are listed per piece. Holds of 3-4 s feel long to Ellis, so overruns are kept to about 2 s or less.
- **Real images first.** Every real image is a print on the desk (`desk_kit.photo()` / `sheet()`: border, curl, wear,
  shadow). **No AI-drawn likeness of a real person**: portraits are real photographs or already-approved sprites only.
  This changes the quote card: Ep 2's halftone cutouts were drawn in Flow; Ep 3 makes the halftone in code from the real
  photograph (new `qcard` option, see Tools). Flow is used only for props with no face (a ticket, a door card, a play cover)
  and textures. **Ask Ellis before any download** (the "to find" list is a request, not a go).
- **No violence on screen.** No bodies, no weapons aimed at people, no photographs of the dead. Testimony is words on the
  real printed page, with a caption ending "· read aloud", room tone only (no music) under the hardest lines.
- **Picture matches the words under it**; first person named on a map gets a portrait bubble; every new place gets a
  "why here" beat (maps).
- Nothing under 2D pieces in the ambience mix (playbook §6).

**Colours:**
- **TEAL** `#2FE0C4` = the United States (and anything that explains: underlines, handwriting).
- **CORAL** `#FF6F61` = the Philippines, and the other places taken (Guam, Hawaiʻi, Cuba in callbacks).
- **CHINA = PORCELAIN BLUE `#5D7FD6`** (dark `#3F5DB0`), proposed: blue-and-white porcelain, clearly apart from teal
  (green-cyan), coral, the orange label strips and Spain's ochre; it avoids red/yellow flag clichés. **Ellis to approve.**
- **The five other powers** in China (Britain, France, Germany, Russia, Japan): five warm/cool greys, each with its own
  hatch (diagonal, dots, cross, horizontal, vertical) and a small flag card, so they read as "outsiders" against China's
  blue without spending new hues. Spain = faded ochre `#C9A24B`. ORANGE strips = labels and dates. BONE/CREAM = paper.

---

## 1. Every 2D piece, in episode order

Slot = narration words (first ... last) and seconds in that chapter's WAV. "Free" = a silent insert between two lines
(adds time to the cut). "V#" = a testimony slot from `VOICE_SLOTS.md` (the voice is Ellis's; length estimated at 150 wpm
until the voice files exist). Tool paths: ep2 = `../ep2/tools/`, ep1 = `../ep1/tools/`, ep3 = `tools/` (ports to make).

| # | Name | Ch | Type | Slot (words, seconds) | Length | Tool | Owner |
|---|---|---|---|---|---|---|---|
| 1 | `intro` Chunk intro + jingle | after 1 | brand | after the ch 1 logo click | 5.5 s | ep2 `brand_beats.py` port | C |
| 2 | `decl_consent` the consent line | 2 | decl | "In 1776, America told the world" ... "The people have to say yes." 0.48-9.98 | 9.5 s | ep2 `decl_ep2.py` port (`decl_ep3.py`) | C |
| 3 | `ex_philippines` 7,000 islands to scale | 2 | map | "The Philippines is a country" ... "gave up the Philippines too." 10.30-29.22 | 18.9 s | ep2 `ex_maps.py` PacSheet + NEW `ex_maps3.py` PH sheet | A |
| 4 | `decl_question` the episode question | 2 | decl | "So when the United States took the Philippines" ... "or walking away from it?" 29.54-35.24 | 5.7 s (+0.6 run) | `decl_ep3.py` | C |
| 5 | `desk_come_back` bell photo slides off Aguinaldo | 2 | desk | "We'll come back to Balangiga." ... "Navy brought home." 35.46-39.64 | 4.2 s | ep2 `desk_kit.py` (`desk_ep3.py`) | B |
| 6 | `title` THE ROAD TO CHINA · 1898-1902 | after 2 | brand | after ch 2 (script) | 5 s | `brand_beats.py` port | C |
| 7 | `desk_aguinaldo` portrait + MAYOR OF KAWIT, AGE 25 | 3 | desk | "Emilio Aguinaldo grew up in Kawit" ... "became its mayor." 0.52-7.00 | 6.5 s | `desk_ep3.py` | B |
| 8 | `t_katipunan` | 3 | term | "In 1895 he secretly joined" ... "out of the islands." 7.26-14.12 | 6.9 s | ep2 `terms_ep2.py` port (`terms_ep3.py`) | C |
| 9 | `ex_cavite` Cavite lights, Spain falls back | 3 | map | "When the revolution began in 1896" ... "led the whole revolution." 14.40-25.18 | 10.8 s | `ex_maps3.py` PH sheet | A |
| 10 | `bubble_aguinaldo` | 3 | bubble | on #9, from "Aguinaldo's men" (~16.0) | 4.5 s | NEW `bubble.py` (from ep2 `bubble_roosevelt.py`) | C |
| 11 | `desk_hongkong` pesos, ticket, the Junta | 3 | desk | "By the end of 1897" ... "spent on guns." 25.36-38.18 | 12.8 s | `desk_ep3.py` | B |
| 12 | `ex_two_routes` the fleet, then one ship | 3 | map | "In May of 1898" ... "ships in Manila Bay," 38.48-43.30 (HK1 3D follows) | 4.8 s | `ex_maps3.py` | A |
| 13 | `ex_luzon` Luzon fills coral | 3 | map | "Aguinaldo's army took most of Luzon, the main island," 46.02-49.16 (K1 3D follows) | 3.1 s | `ex_maps3.py` | A |
| 14 | `decl_two_declarations` Act page over the 1776 page | 3 | decl | from the K3 flag-sun match (~55.4) "...borrowed words from the American one" ... "the United States." 61.54 | 6.2 s | `decl_ep3.py` (NEW piece) | C |
| 15 | `desk_play` THE BATTLE OF MANILA, A SHORT PLAY | 3 | desk | "The Spanish and American commanders secretly agreed on a fake one." 84.90-88.46 | 3.6 s (+1.0 run) | `desk_ep3.py` | B |
| 16 | `cap_ceasefire` MEANWHILE, IN WASHINGTON | 3 | desk | free, after "raised a white flag." 96.94 | 3.3 s | `desk_ep3.py` | B |
| 17 | `chunk_stepping` STEPPING STONES on the sky | 4 | brand | over CS1 3D: "So why keep the Philippines?" 0.52-2.24 (+ into CS2) | 3.0 s | ep2 `ex_overlay.mjs` (NEW `overlays_ep3.py`) | C |
| 18 | `ex_stepping_stones` the coal line to China | 4 | map | from SH1's ember match "so if you wanted" 8.10 ... "four hundred million customers." 28.26 | 20.2 s | `ex_maps3.py` + NEW ember line; ep1 `vec_test.badge()` | A |
| 19 | `ex_spheres` five zones on China's coast | 4 | map | "By 1898, Britain, France" ... "got the best deals." 28.52-37.66 | 9.1 s | `ex_maps3.py` Asia sheet | A |
| 20 | `t_sphere` SPHERE OF INFLUENCE (+ Puck) | 4 | term | "A zone like that is called" ... "didn't have one." 37.96-42.96 | 5.0 s (+0.5 run) | `terms_ep3.py` + `desk_kit.photo()` | C |
| 21 | `desk_hay` Hay, the note, the OPEN DOOR card | 4 | desk | "In 1899, America's top diplomat" ... "Hay announced that they had." 43.18-58.64 + the scripted beat | 15.5 s + 1.0 s hold | `desk_ep3.py` | B |
| 22 | `ex_paris3` the table, $20,000,000, the lower third | 5 | explainer | "In December of 1898" ... "nobody asked the Filipinos." 0.50-14.08 | 13.6 s + 3.6 s lower third | ep2 `ex_paris.py` port | A |
| 23 | `decl_mark1` one teal underline | 5 | decl | free, after 14.08 (the gag cut) | 2.3 s | `decl_ep3.py` | C |
| 24 | `desk_mckinley` | 5 | desk | "President William McKinley decided" ... "govern themselves," 14.38-18.90 (MB1 3D from "and that if") | 4.5 s | `desk_ep3.py` | B |
| 25 | `desk_kipling` portrait, McClure's page, two badges | 5 | desk | "In 1899, the British poet" ... "a white man's duty." 26.28-40.58 | 14.3 s (+0.8 run) | `desk_ep3.py` + ep1 badges | B |
| 26 | `desk_league` the pamphlet, 25,000, four portraits, six tabs | 6 | desk | "including Mark Twain" ... "for very different reasons." 10.88-21.46 | 10.6 s | `desk_ep3.py` | B |
| 27 | `q_principle` PRINCIPLE | 6 | quote | "The League's statement of beliefs" ... "consent of the governed." 21.76-28.88 | 7.1 s (+1.5) | ep2 `qcard.py` port, broadside | C |
| 28 | `q_carnegie` MONEY | 6 | quote | "Andrew Carnegie, the steel millionaire" ... "Carnegie wrote." 29.18-36.88 | 7.7 s | `qcard` desk layout | C |
| 29 | `q_twain` CONSCIENCE | 6 | quote | "Mark Twain proposed a new flag" ... "skull and cross-bones." 37.18-46.46 | 9.3 s | `qcard` letter (doc) | C |
| 30 | `twain_flag` the flag card flips | 6 | quote | free, after 46.46 | 1.8 s | `qcard` (end beat of #29) | C |
| 31 | `q_gompers` JOBS | 6 | quote | "The labor leader Samuel Gompers" ... "our civilization." 46.78-57.74 | 11.0 s | `qcard` desk | C |
| 32 | `q_tillman` RACE | 6 | quote | "Senator Ben Tillman" ... "to become Americans." 58.00-72.86 | 14.9 s | `qcard` desk + teal note | C |
| 33 | `q_open_letter` HOME | 6 | quote | "Black Americans saw something familiar." ... "lynchings at home." 73.16-86.32 | 13.2 s | `qcard` letter (doc) | C |
| 34 | `ov_two_thirds` 2/3 NEEDED | 6 | overlay | on S1 3D: "which needed two-thirds of the Senate." 88.9-91.32 | 3.5 s | `overlays_ep3.py` | C |
| 35 | `sub_mid` the subscribe reminder | after 6 | brand | `sub_mid.wav` (5.36 s), laid over a pre-roll of S3 (the Senate) | 5.4 s | ep2 `sub_button.py` port | C |
| 36 | `ov_tally` 57 / 27 / 56 NEEDED | 7 | overlay | on S3/S4 3D: "fifty-seven votes" 6.00 ... "more than it needed." 10.58 | 4.6 s | `overlays_ep3.py` | C |
| 37 | `cap_two_days` TWO DAYS EARLIER (on the black) | 7 | overlay | free, between 10.58 and 10.86 (in S4's black) | 2.5 s | `overlays_ep3.py` | C |
| 38 | `content_note` the quiet card | before 8 | brand | free, after the ch 7 logo click | 6.3 s | `brand_beats.py` port | C |
| 39 | `desk_insurrection` the report, the strike, the teal name | 8 | desk | "The United States called it" ... "Philippine-American War." 0.46-12.82 | 12.4 s | `desk_ep3.py` | B |
| 40 | `desk_otis` the cable | 8 | desk | "Washington:" 21.0 ... "some 500 of their dead." 24.48 | 3.5 s (+0.5 run) | `desk_ep3.py` | B |
| 41 | `q_conley` | 8 | quote | V1 at 28.70 (A2 3D carries the first words) | ~5.5 s | `qcard` letter (doc) | C |
| 42 | `ex_guerrilla` the army breaks up | 8 | explainer | "By the end of 1899" ... "a farmer from a fighter." 29.44-40.36 | 10.9 s | ep2 `ex_diag.py` | B |
| 43 | `t_guerrilla` GUERRILLA WARFARE | 8 | term | "Fighting like that is called guerrilla warfare." 40.64-43.12 | 2.5 s (+2.0 run) | `terms_ep3.py` | C |
| 44 | `q_hearing` Rawlins / Hughes, two voices | 8 | quote | V2-V5 at 57.25 | ~16 s | `qcard` letter + NEW two-speaker parts | C |
| 45 | `q_riley` | 8 | quote | V6 at 70.18 | ~10 s | `qcard` letter (doc) | C |
| 46 | `desk_long_bow` the Army's reply | 8 | desk | "The Army's official reply" ... "telling tall tales." 70.90-77.34 | 6.4 s | `desk_ep3.py` | B |
| 47 | `q_mcdonald` the oath | 8 | quote | "In 1902, under oath" 77.64-82.32, then V7 at 82.46 | ~8 s | `qcard` letter (doc) | C |
| 48 | `ex_to_china` Manila to the China coast | 9 | map | "In the summer of 1900" ... "to China." 0.50-5.16 | 4.7 s | `ex_maps3.py` Asia sheet | A |
| 49 | `ex_north_china` railways, mines, missions, the flood | 9 | map | "In northern China" ... "farms of the north." 5.44-22.82 | 17.4 s | `ex_maps3.py` N. China sheet | A |
| 50 | `desk_boxers` the stereo card, BOXERS = MARTIAL ARTS | 9 | desk | "In 1899, a movement rose" ... "railway stations." 23.10-37.40 | 14.3 s | `desk_ep3.py` | B |
| 51 | `desk_cixi` the photograph, the war card | 9 | desk | "In June of 1900, China's ruler" ... "foreign powers." 37.72-45.64 | 7.9 s | `desk_ep3.py` | B |
| 52 | `ex_eight_armies` eight flags, 18,000, 2,500 | 9 | explainer | "Eight countries sent" ... "straight from the Philippines." 53.36-60.20 | 6.8 s | `ex_diag.py` | B |
| 53 | `ex_indemnity` the silver, TAELS, $24M vs $20M | 9 | explainer | "In 1901, China had to pay" ... "the whole Philippines." 66.12-82.64 | 16.5 s | `ex_diag.py` (ep2 `ex_bars.py` grammar) | B |
| 54 | `desk_doorstep` the door card stands up | 9 | desk | "The Philippines was the doorstep to China," 83.54-86.00, hands off to CH9-4 3D | 2.5 s | `desk_ep3.py` (see gap 5) | B |
| 55 | `desk_captured_taft` CAPTURED; Taft at his desk | 10 | desk | "Emilio Aguinaldo was captured" ... "governor of the islands." 0.52-13.00 | 12.5 s | `desk_ep3.py` | B |
| 56 | `ex_samar_dive` the bell over the map, dive to Samar | 10 | map | "Plenty of Filipinos kept fighting." ... "on the island of Samar." 13.92-18.68, lands in B1 3D | 4.8 s | `ex_maps3.py` PH sheet | A |
| 57 | `ov_borrinaga` historian credit | 10 | overlay | on B3 3D: "According to the Filipino historian Rolando Borrinaga" ... "rice." 35.96-41.78 | 5.8 s | `overlays_ep3.py` | C |
| 58 | `desk_smith_waller` Smith's photo, Waller's record | 11 | desk | "The general sent to Samar" ... "testified to the answer." 0.48-12.94 | 12.5 s | `desk_ep3.py` | B |
| 59 | `q_waller` | 11 | quote | V8 at 13.08 | ~9 s | `qcard` letter (doc) | C |
| 60 | `desk_howling` the Journal page, held distant | 11 | desk | "General Smith also wanted no prisoners" ... "howling wilderness." 13.82-20.78 | 7.0 s | `desk_ep3.py` | B |
| 61 | `ex_batangas` the province, a circle per town | 11 | map | "In the province of Batangas" ... "December of 1901." 21.14-28.86 (see gap 2) | 7.7 s | `ex_maps3.py` PH sheet | A |
| 62 | `bubble_bell` J. Franklin Bell | 11 | bubble | on #61, from "General J. Franklin Bell" 24.0 | 4.5 s | `bubble.py` | C |
| 63 | `ov_christmas` calendar DEC 25 | 11 | overlay | on Z2 3D: "by Christmas Day" 31.32 ... "in his orders." 36.84 | 5.5 s | `overlays_ep3.py` | C |
| 64 | `q_bell` the order | 11 | quote | V9 at 37.01 | ~10.5 s | `qcard` letter (doc) | C |
| 65 | `t_reconcentration` the Ep 2 card returns | 11 | term | "Moving country people into guarded zones has a name." ... "partly to stop it." 43.16-59.04 | 15.9 s | `terms_ep3.py` (Ep 2 card) | C |
| 66 | `decl_mark2` the second underline | 11 | decl | free, after 59.04 | 2.3 s | `decl_ep3.py` | C |
| 67 | `ex_toll` three figures | 11 | explainer | "More than four thousand two hundred" ... "people on the islands." 59.32-75.16 | 15.8 s + 2 s hold, dip to black | `ex_diag.py` | B |
| 68 | `decl_he_has` the grievance | 12 | decl | "The Declaration of Independence has a list" ... "lives of our people." 0.48-12.30 | 11.8 s | `decl_ep3.py` (ep2 `decl_armies` move) | C |
| 69 | `desk_liberty_bell` the lip, the inscription, the crack | 12 | desk | "One was the State House bell" ... "the Liberty Bell." 22.10-31.78 | 9.7 s | `desk_ep3.py` | B |
| 70 | `crack` the split: Allentown / Balangiga | 12 | desk | "That was what a king did" 32.14 ... "to their allies." 37.84 + 2 s hold | 7.7 s | NEW `crack.py` | B |
| 71 | `decl_we_have` "He has" struck, "We have" in teal | 12 | decl | free, after the crack hold; pushes into S1 3D | 4.5 s | `decl_ep3.py` | C |
| 72 | `desk_over` the proclamation, AT AN END, the Moro card | 13 | desk | "On July 4th, 1902" ... "fighting for years." 0.48-11.76 | 11.3 s | `desk_ep3.py` | B |
| 73 | `desk_washington` Taft, the seal, APPOINTED IN WASHINGTON | 13 | desk | "The Philippines now had a government chosen in Washington." 12.04-15.08 | 3.0 s (+0.5 run) | `desk_ep3.py` | B |
| 74 | `decl_mark3` the circle | 13 | decl | free, after 15.08 | 2.3 s | `decl_ep3.py` | C |
| 75 | `desk_bells` the quiet chapter, three stops | 14 | desk | "In 1899, a representative" ... "the smallest one rang." 0.50-48.02 + 2 s hold | 50 s | `desk_ep3.py` (one long camera path) | B |
| 76 | `badges_return3` four badges light | 15 | explainer | "The United States wanted China's market" ... "needed to be ruled." 6.50-18.28 | 11.8 s | ep2 `ex_badges.py` / ep1 `badges.py` | B |
| 77 | `desk_closed_door` Puck's door, the Act, the door shuts, Wu | 15 | desk | "John Hay asked the world" ... "written about that door." 18.54-35.52 | 17.0 s | `desk_ep3.py` | B |
| 78 | `q_wu` | 15 | quote | V10 at 35.71 | ~11 s | `qcard` letter (doc) + portrait | C |
| 79 | `decl_answer` three marks on the line | 15 | decl | "So was it a betrayal" ... "They lost." 36.50-46.24 | 9.7 s | `decl_ep3.py` | C |
| 80 | `ledger3` row 3 writes in | 15 | decl | "Every episode of this series" ... "answered back." 46.56-63.98 | 17.4 s (+1-2 s run) | `decl_ep3.py` (ep2 `ledger2`) | C |
| 81 | `desk_1946` July 4, 1946 | 15 | desk | "The Philippines became independent on July 4th, 1946, America's birthday." 64.24-69.34 | 5.1 s | `desk_ep3.py` | B |
| 82 | `ov_june12` JUNE 12 on the sky | 15 | overlay | on K6 3D: "June 12th," 72.64 ... "discretion of another." 79.74 | 7.1 s | `overlays_ep3.py` | C |
| 83 | `desk_taft_president` SECRETARY OF WAR, 1904 · PRESIDENT, 1909 | 15 | desk | "William Howard Taft went home" ... "then the country." 80.04-84.10 | 4.1 s (+0.5 run) | `desk_ep3.py` | B |
| 84 | `ex_to_caribbean` the swing east | 15 | map | "And in Cuba, the promise" ... "being rewritten." 84.32-88.50 | 4.2 s | `ex_maps3.py` (PacSheet + Ep 2 Carib) | A |
| 85 | `endscreen` | 16 | brand | "Thanks for watching." ... "I'll see you then." 0.46-8.42, then ~12 s more | ~20 s | `brand_beats.py` port | C |
| 86 | `break` the logo snap | all joins | brand | after ch 1-10 and 12-14 (13 times; none after ch 11, which dips to black) | 1.8 s each | `brand_beats.py` port (re-render: the Ep 2 copy was on D:) | C |
| 87 | `tags` place/date tags (optional) | 1-15 | overlay | on first frames of new 3D places | ~3 s each, ~10 tags | `overlays_ep3.py` | C |

**Count: 87 pieces** = 26 desk · 11 map · 6 explainer · 14 quote · 4 term · 2 bubble · 10 decl · 8 brand · 6 overlay
(the overlay type is new: small 2D graphics over 3D shots, kept separate from brand). Two more terms live inside other
pieces as term strips: OPEN DOOR (#21) and TAELS (#53).

---

## 2. The designs

**Look for all of them:** Ep 1's wooden desk and Ep 2's flat vector map sheet; soft shadows, a slight parallax between
desk and paper, eased motion, a calm push on every hold, no dead frames. Type: Abril on the orange tape labels, Inter for
body, Special Elite / IM Fell for period print, Nanum Pen for teal handwriting. Body text 36 px+, labels 28 px+, inside
96/54 px. Every real image gets a one-line mono credit (LoC / NARA / Internet Archive / Commons) bottom left, as Ep 2.
Files marked **have** are in `img/archival/` (the file prefixes there use an older chapter numbering; ignore them).

### Chapter 2, The Question

1. **intro** — Ep 2's Chunk intro and jingle as is, right after the ch 1 logo click (the bell has been the only score
   until here).
2. **decl_consent** — the series parchment (Ep 1's W. J. Stone engraving, same frame and camera as Eps 1-2). The move from
   the heading down to "the consent of the governed", held large and lit; on "The people have to say yes" the teal hand
   writes it under the line. The same frame returns in #4, #23, #66, #74, #79, so keep the line's screen position fixed.
3. **ex_philippines** — the series Pacific sheet (bone land, dark sea, teal frame). Open wide on the Pacific with Hawaiʻi,
   Guam and the Philippines in coral (the Ep 2 state); dive west to the archipelago. On "seven thousand islands" the islands
   draw in as a scatter of small coral shapes (NE 1:10m, hand-simplified); on "Southeast Asia" a strip SOUTHEAST ASIA. On
   "about seven million people" a tag 7,000,000 PEOPLE (1898). For size, a teal outline of the U.S. East Coast (Maine to
   Florida) slides over the islands at the same scale (the script's picture note). On "Spain had ruled it for three hundred
   years" the islands wash ochre with a tag SPAIN · 1565-1898; on "went to war with Spain" a tiny Cuba inset lights at the
   right edge (FREE CUBA?), and on "gave up the Philippines too" the ochre peels off to coral with a teal U.S. pin. No real
   image (a period map would add nothing the sheet doesn't say).
4. **decl_question** — back on the parchment, the consent line lit. Two orange strips drop under it as the question is
   asked: LIVING UP TO IT? on "living up to that idea", WALKING AWAY? on "walking away from it". Hold to read (4 words +
   3 words: both fully readable by 35.8 s; runs 0.6 s past the line).
5. **desk_come_back** — on the desk, the 1901 photograph of Company C with a Balangiga bell (**have**:
   `ch09_balangiga_bell_9th_infantry_c1901.jpg`, cropped to the bell and the men's legs, no faces large) lies on top. On
   "We'll come back to Balangiga" a small teal pin note "SAMAR, 1901" is written on its border; on "First, the man the U.S.
   Navy brought home" a hand-less slide pulls the print off frame and reveals Aguinaldo's portrait under it (the same print
   #7 opens on). A match cut into ch 3.
6. **title** — Ep 2's TitleCard grammar (dimmed plate, orange highlighter title, teal subtitle, handwritten dates): THE ROAD
   TO CHINA / the Philippines, the Open Door, and the War Nobody Named / 1898-1902. The script wants it "on the sky of the
   next scene", but ch 3 now opens on the desk, so the plate behind it is a still of K1 (Kawit from above, gold sky) or the
   ch 3 Hong Kong plate. **Ellis: after ch 1 (as Ep 2) or after ch 2 (as the script)?**

### Chapter 3, The Ally

7. **desk_aguinaldo** — the portrait (**have** `ch04_aguinaldo_portrait_c1901.jpg`, the white suit; crop to waist up)
   already on the desk from #5; the camera settles on it. On "Kawit" a tape label KAWIT, MANILA BAY. On "at twenty-five he
   became its mayor" an ink card stamps beside it: MAYOR OF KAWIT, AGE 25 (orange tape). Optional: Kawit K0 (3D, the house
   quiet) as a 2.5 s cut-in from "a small town on Manila Bay" (KAWIT_SHOTS K0). Note: the photo is c. 1901 (he is ~32);
   credit line says "c. 1901".
8. **t_katipunan** — term card on card stock: KATIPUNAN on the strip, "kah-tee-POO-nahn" in teal Plex; definition (the
   script's words): "A secret society sworn to drive Spain out of the islands." Vignette: a real 1890s Katipunan document
   (the *Kartilya*, the society's primer, **to find**) as a small print with a red-wax-style seal and the K-K-K flag card
   (a flat flag, no face). Writes on at "secretly joined", definition from "the Katipunan" (9.84), held to 14.12 (4.3 s).
9. **ex_cavite** — the PH sheet zoomed to Manila Bay and Cavite (province outline from NE admin-1). Kawit pinned. On "the
   revolution began in 1896" a date card 1896; Cavite fills coral from Kawit outward; three small ochre SPAIN cards on
   three towns tip over and slide back toward Manila on "first big victories". On "by 1897 Aguinaldo led the whole
   revolution" the coral spreads in a soft ring to the provinces around the bay and a card 1897 replaces 1896.
10. **bubble_aguinaldo** — the first naming on a map: a round bubble cut from the **real photo** (same file as #7, face
    and shoulders), cream ring, pointer tail to Kawit, tag EMILIO AGUINALDO / KAWIT, 1869-1964. Pops on "Aguinaldo's men"
    (~16.0), bobs, shrinks out at 20.5. ProRes alpha; laid inside #9 (A composes it, C makes it).
11. **desk_hongkong** — "neither side could win": two small cards, a Spanish flag card and a Katipunan flag card, slide
    together and stop, a pencil line between them (STALEMATE, 1897 in teal hand). On "Spain paid Aguinaldo to leave" a real
    1890s Banco Español Filipino banknote print (**to find**) and a cheque-shaped tape 400,000 PESOS slide in; on "sailed to
    Hong Kong" a steamship ticket card HONG KONG (Flow prop, no text but the destination); on "a British colony on the coast
    of China" a small tape BRITISH COLONY; on "spent on guns" a rifle silhouette card (flat, unaimed, lying flat) lands on
    the notes. If found, the real 1898 photo of the exiles in Hong Kong (the "Hong Kong Junta", **to find**) is the last
    print, held. Ends clean for the map.
12. **ex_two_routes** — the PH sheet pulled out to show Hong Kong. On "an American fleet" a teal dotted route draws from
    Hong Kong (Mirs Bay) to Manila Bay; on "sank Spain's ships" six small ochre ship cards in the bay tip and go grey (no
    flames). Date tag MAY 1, 1898. The second route (one ship, one figure card) is left to HK1 (3D), which follows at
    "and an American ship" 43.42; the map's last frame holds the teal route so HK1's ship reads as its continuation.
13. **ex_luzon** — 3 s: Luzon outlined and filled coral from Cavite outward on "most of Luzon", a strip LUZON, the main
    island. Ends on Kawit's pin pulsing, so K1's crane down onto Kawit reads as the same place.
14. **decl_two_declarations** (TRANSITIONS #1, desk half) — the K3 push ends on the flag's sun; match to the seal of the
    *Acta de la Proclamación de Independencia* (real page, **to find**: NLP Digital Collection; fall back to Flow only for
    the paper, with the real lines placed as type). The camera slides along its lines; on "borrowed words from the American
    one" the 1776 parchment fades up under it at 50% for 12 frames, the 2-3 truly matching phrases lit coral on both and
    aligned to the same frame line (pick from the Act's English translation against 1776, FACTS 14: **VERIFY** before
    build); the Act fades, then returns for "under the protection of", which lifts in coral (ink lift, not a box). Then the
    cut back to K4.
15. **desk_play** — a small bound stage-play booklet drops on the desk (Flow prop: cream card cover, period type set by us):
    THE BATTLE OF MANILA / A SHORT PLAY. On "secretly agreed" it flips open to a cast list: SPAIN · UNITED STATES; a third
    line is ruled out in teal: FILIPINO ARMY — NO PART. Runs ~1.0 s past the line (the cast list's reading time).
16. **cap_ceasefire** (the CUT gag) — a caption card slides in over a real print of the Peace Protocol signing (Chartran's
    1899 painting "Signing of the Peace Protocol", White House collection, PD; **to find**): MEANWHILE, IN WASHINGTON, AUG
    12: CEASE-FIRE SIGNED. Read time 3.3 s (the script's 1.5 s is too short for 7 words). The news reached Manila Aug 16
    (FACTS 11; not shown).

### Chapter 4, Stepping Stones

17. **chunk_stepping** — the chunk title on CS1's clear sky (CS1 frames the upper third for it): STEPPING STONES in the
    TitleCard style, smaller, on from 0.3 s, off as CS2 cuts. **Ellis: chunk titles on every chapter or only this one?**
18. **ex_stepping_stones** (TRANSITIONS #2, map half) — starts on SH1's last frame: the glowing coal bed becomes the dark
    Pacific and the first ember sits on San Francisco (A matches SH1's end frame exactly). A steamship card with a small
    fuel gauge sets out west; the route **burns as an ember line**, the gauge draining. On "every few thousand miles" a ruler
    tick 2,000 MI. Stops flare and refill the gauge: HAWAIʻI (on "Hawaiʻi became" 13.38, a tape U.S., 1898), GUAM (16.24,
    "taken from Spain"), MANILA (on "the next stop" 19.04). Ep 1's Admiral badge (A NAVY BASE) lights at the side at the
    Manila stop. On "At the end of that line was China" (20.02) the line reaches the China coast, China washes porcelain
    blue, and a counter runs to 400,000,000 on "four hundred million people"; on "customers" the Businessman badge lights
    (MARKETS) and the counter's label flips PEOPLE to CUSTOMERS. No Mahan bubble (he isn't named in the recorded line).
19. **ex_spheres** — the Asia sheet, China blue. On each power's name (Britain, France, Germany, Russia, Japan, 28.52-33.5)
    a grey hatched zone spreads from its port (Weihaiwei/Hong Kong; Guangzhouwan; Jiaozhou/Qingdao; Port Arthur/Dalian;
    Fujian/Taiwan) with its flag card; on "where their own businesses got the best deals" small trader cards from outside
    are nudged off the coast. The blue is visibly eaten at the edges, never covered.
20. **t_sphere** — the term card lands on the map's corner: SPHERE OF INFLUENCE, "SFEER of IN-floo-ence"; definition: "A
    zone where one foreign country's businesses get the best deals." On "and the United States didn't have one" (41.12) the
    Puck centrefold "No chance to criticize" (**have** `ch03_puck_no_chance_to_criticize_1898.jpg`, cropped to Uncle Sam's
    end of the table and John Bull) slides in beside the card. Definition visible 38.9-43.5 (4.6 s). **Ellis: keep Puck here
    or drop it?** (The better China-carving image, Le Petit Journal's "China cake", 1898, is on Commons and needs a
    hand download.)
21. **desk_hay** — Hay's portrait (**have** `ch03_john_hay_c1902.jpg`, small master: keep it at half-screen) falls in on
    "John Hay"; a strip SECRETARY OF STATE. On "asked those powers" his Open Door note (FRUS 1899, the Sept 6, 1899 note,
    real page, **to find**) lands beside it, "equal terms" underlined in teal when said. On "That became the Open Door
    policy" a small paper door card (Flow prop, two leaves, OPEN printed on it) stands up in front of the note, with a term
    strip OPEN DOOR: "every country trades in China on equal terms" (held to the end, 4.6 s). The gag: on "None of them
    really agreed" five small grey flag cards on the edge of the note turn face-down one by one; on "Hay announced that they
    had" a stamp AGREED thumps onto the note anyway. Then hold one beat on Hay's face, silence (the script's CUT), and the
    logo snap. This door card is the one that swings open in ch 9 and shuts in ch 15: build it once, reuse it.

### Chapter 5, Keep Them?

22. **ex_paris3** — Ep 2's `ex_paris` plan view (the long table, SPAIN and UNITED STATES chairs), now with only the
    Philippines on the table sheet: it changes ochre to teal on "handed over the Philippines", the $20,000,000 tag hangs on
    it; on "less than three dollars a person" the tag flips to LESS THAN $3 A PERSON. On "nobody asked the Filipinos" the
    camera pulls back: no third set of chairs (empty floor where they'd be). Ends on the lower third (the CUT gag):
    PHILIPPINES / Population: about 7.6 million / Price: $20 million, held 3.6 s. Real print on the table edge: the treaty's
    signature page (**have** in Ep 2: `../ep2/img/archival/ch07_treaty_of_paris_signatures_1898.jpg`).
23. **decl_mark1** — hard cut to the parchment's consent line; one teal underline draws (0.6 s); silence, 2 s total plus
    in/out. The underline stays in #66, #74, #79.
24. **desk_mckinley** — McKinley's portrait (**have** `ch05_mckinley_johnston_1897.jpg`) falls in; on "weren't fit to
    govern themselves" the phrase writes under it in grey type as a quote from his own view (not teal: it isn't the
    show's explanation). MB1 (3D) takes over on "and that if America left".
25. **desk_kipling** — Kipling's engraved portrait (**have** `ch05_kipling_portrait_1899.jpg`) lands; then the first page of
    *McClure's*, Feb 1899 (**have** `ch05_mcclures_white_mans_burden_feb1899.jpg`, no subtitle shown, FACTS 16) slides over
    half of it. "Take up the White Man's burden" lifts off the page (ink lift) on the words; "Half devil and half child" closes
    the first stanza, so it lifts from the same page. On "Translation:" Ep 1's
    MISSIONARIES and "SCIENCE" badges (ep1 `vec_test.badge()`) slide in from the right and light together; teal handwriting
    "= a white man's duty" under them. Runs ~0.8 s past the line for the badges' labels.

### Chapter 6, The Anti-Imperialists

26. **desk_league** — cut from B2 on "including": the League pamphlet "In the Name of Liberty", Tremont Temple, April 4,
    1899 (**have** `ch05_anti_imperialist_league_protest_1899.jpg`) is on the desk; a coral ink figure 25,000+ MEMBERS is
    stamped on its corner. Four photo prints drop in a fan as named: Twain (**have** `ch05_mark_twain_1902.jpg`), Carnegie
    (**to find**), Addams (**to find**), Cleveland (**have** in Ep 2 `ch05_grover_cleveland_1893.jpg`), each with a small name
    tape, about 1.2 s apart (11.30, 12.4, 13.6, 15.58). On "for very different reasons" six small index tabs fan out of the
    pamphlet: PRINCIPLE · MONEY · CONSCIENCE · JOBS · RACE · HOME (tabs reused as the corner tab on #27-#33).
27. **q_principle** — broadside layout (no portrait, it's an organization): the League's platform (Chicago, Oct 1899, real
    print, **to find**; fall back to the Tremont pamphlet). The line builds on the narrator: "governments derive their just
    powers from the consent of the governed", with a teal underline under "consent of the governed" that is the *same*
    underline style as the parchment's. Background: teal. Tab PRINCIPLE.
28. **q_carnegie** — desk layout: Carnegie's halftone cutout (made in code from a **real** photo, **to find**); orange strip
    ANDREW CARNEGIE / steel millionaire; source line *North American Review*, Aug 1898 ("Distant Possessions"). Builds
    "Trade does not follow the flag." Background: dark. Tab MONEY.
29. **q_twain** — letter layout with doc: Twain's cutout from the **have** photo; the sheet is the real page of "To the Person
    Sitting in Darkness", *North American Review*, Feb 1901 (**to find**); marks underline "with the white stripes painted
    black and the stars replaced by the skull and cross-bones" as said. Background: quiet (bone). Tab CONSCIENCE.
30. **twain_flag** — the CUT gag: a flat U.S. flag card on the desk flips over to Twain's version (white stripes painted
    black, a skull and crossbones in the canton), hold 1.5 s plus the flip. Credit: "Mark Twain's proposal, 1901".
31. **q_gompers** — desk layout: Gompers cutout (**have** `ch05_samuel_gompers_c1911.jpg`; credit says c. 1911); strip SAMUEL
    GOMPERS / labor leader, AFL; source: his 1898 speech "Imperialism: Its Dangers and Wrongs" (printed pamphlet, **to
    find**). Builds "swarm into the United States and engulf our people and our civilization." The quote is his, built in
    grey, not coral (it's not the show's voice). Background: coral. Tab JOBS.
32. **q_tillman** — desk layout: Tillman cutout (**to find**); strip SEN. BEN TILLMAN / South Carolina; source: *Congressional
    Record*, Senate, Feb 1899 (**to find** the page). Builds the quote; on "Translation:" the teal handwritten callout "he
    didn't want Filipinos to become Americans" writes beside it (the de Lôme device). Background: dark. Tab RACE.
33. **q_open_letter** — letter layout, no portrait: the real *Open Letter to President McKinley by Colored People of
    Massachusetts* (1899, LoC pamphlet, **to find**) as the sheet; on "for the liberation of alien islanders" the phrase
    lifts coral; "couldn't stop lynchings at home" is narration (not lifted). Background: quiet. Tab HOME. Source line under
    the sheet.
34. **ov_two_thirds** — on S1 (the Senate, packed galleries): a small card 2/3 NEEDED lands in the upper right on
    "two-thirds of the Senate" and stays into S2's rack to the leaflet, then fades with the logo.
35. **sub_mid** — Ep 2's panel, trimmed to the new line ("Quick favor: hit subscribe. It's free, and it doesn't need
    two-thirds of the Senate."): no LIKE button this time; the cursor glides in and clicks SUBSCRIBE on "subscribe", the bell
    rings, then on "two-thirds of the Senate" a tiny 1/1 NEEDED tag pops on the button (the joke in picture). Laid over a
    5.4 s pre-roll of S3 (the Senate, ch 7), so the joke sits on the chamber.

### Chapter 7, The First Shot

36. **ov_tally** — on S3: a tally card in the lower third counts YEA 57 (on "fifty-seven"), NAY 27 (on "twenty-seven"), then
    NEEDED 56 under them on "That was one vote more than it needed", the 57 and 56 side by side. Leaves as the leaflet
    falls (S4).
37. **cap_two_days** — in S4's black (the leaflet covers the lens): TWO DAYS EARLIER, white Special Elite, centred, 2.5 s;
    crickets under it; N1's lantern fades up out of it.

### Chapter 8, The War Nobody Named

38. **content_note** — quiet card (dark desk, cream type, no music): "The next part of this video includes soldiers'
    descriptions of torture and killing, in their own words." 17 words = **6.3 s** by the reading rule (the script says 4 s:
    **Ellis to confirm**).
39. **desk_insurrection** — a 1902 War Department volume, title page with PHILIPPINE INSURRECTION in its own type (real,
    **to find**: *Correspondence Relating to the War with Spain ... and the Philippine Insurrection*, 1902, or the War
    Department annual report). On "Philippine Insurrection" the words underline grey; on "a word for a rebellion against a
    lawful government" a small definition tape: INSURRECTION = rebellion against a lawful government. On "lawbreakers in
    their own country" INSURRECTION gets a thin coral strike; on "Historians call it" PHILIPPINE-AMERICAN WAR is written
    above in teal hand.
40. **desk_otis** — cut on "Washington:" from A1: the cable as printed in the 1902 *Correspondence* (real page, **to find**;
    a telegraph-form texture only if no page is found), the line "Have buried some 500 of their dead" lifting in ink, no
    picture. Otis's small portrait print (LoC, **to find**) on the corner with OTIS, U.S. COMMANDER. Runs 0.5 s long.
41. **q_conley** — letter layout, doc: the *Soldiers' Letters* pamphlet (1899, Anti-Imperialist League, real page, **to
    find**) with Conley's lines building on the voice; caption "Theodore Conley, Kansas volunteer, letter, 1899 · read
    aloud". No portrait (none known). Background: dark. Room tone only.
42. **ex_guerrilla** — on the PH sheet's Luzon (desaturated, ash tones as ch 8's grammar): one big coral ARMY card. On
    "broken into small bands" it splits into a dozen small coral cards that scatter into village icons (roofs) and forest
    icons (tree clumps); on "struck and then vanished" two of them dart out and back. On "couldn't tell a farmer from a
    fighter" one card flips (a farmer with a hoe / a fighter with a hat, both flat silhouettes, no weapons raised) and flips
    back.
43. **t_guerrilla** — term card: GUERRILLA WARFARE, "guh-RIL-uh"; definition: "Small bands strike, then vanish into
    villages and forests." The narration defines it before naming it, so the card lands at 40.64 and holds 4 s: **runs
    ~2 s past** 43.12 (B1 can start under its tail if the edit prefers).
44. **q_hearing** — letter layout, two speakers: the real hearing page (*Affairs in the Philippine Islands*, Senate Doc. 331,
    1902, part 1, Hughes's testimony, **to find**), the exchange building line by line as voiced, each part tagged RAWLINS
    or HUGHES on a small strip (new two-speaker parts). Optional small real portraits of both (**to find**). Caption "U.S.
    Senate hearing, March 3, 1902 · read aloud". "Those people" (not "These", FACTS T3). No music.
45. **q_riley** — letter layout, doc: Riley's letter as printed in 1901 (the Northampton paper's page if findable; else as
    reprinted in Senate Doc. 205, 1902, **to find**). Caption "Sgt. Charles Riley, letter, 1900 · read aloud". **Conflict:**
    ch8_SHOTS puts C2 (the tank, 3D) under this voice; the testimony rule puts the printed page there. Proposal: C2 for the
    first ~3 s of the voice, then the page with the words building (gap 3).
46. **desk_long_bow** — the War Department's reply (real page, **to find**, same volume as #45); "draw the long bow" lifts
    in ink; teal handwriting "= telling tall tales" beside it.
47. **q_mcdonald** — the hearing page again (p. 2753, **to find**) drops in on "under oath"; on V7 "I did; yes, sir." builds
    in ink, the ellipsis rule (VERIFY 13) kept as printed. Caption "Capt. Fred McDonald, sworn, 1902 · read aloud". Hold
    1.5 s in silence; logo snap.

### Chapter 9, The Siege

48. **ex_to_china** — the context line "In the summer of 1900, American soldiers went from the Philippines to China": on the
    Asia sheet, a teal dotted troopship route from Manila Bay north-west to Taku/Tianjin; a small tape 9TH INFANTRY, FROM
    MANILA (FACTS: the 9th came from the Philippines). Date tag SUMMER 1900.
49. **ex_north_china** — zoom to northern China (porcelain blue): the five sphere hatches from #19 return faintly. On
    "railways" railway lines draw in from the ports (hand-drawn period lines, not survey-accurate), on "mines" small pick
    icons, on "ports" anchor icons; on "missionaries were converting villagers" a church icon in each sphere; on "under
    their own countries' laws instead of China's" a small seal card FOREIGN COURTS stamps over Tianjin. On "the Yellow River
    flooded" the river swells (blue-grey wash) across the farmland, farm icons sink to grey. Optional: ch9 plate P5 (Flow,
    railway across flooded fields) as an illustrated card (no people's faces), only if Ellis wants it.
50. **desk_boxers** — the stereo card "Company of Boxers, Tien-Tsin" (**have** `ch07_company_of_boxers_tientsin_c1901.jpg`,
    one half; credit flags it as the publisher's caption). On "the West called its members the Boxers" a tape BOXERS; on
    "because they practiced martial arts" a small card = MARTIAL ARTS. On "attacked missionaries, Chinese Christians,
    churches and railway stations" four small text tapes in a column, plus a period photo of a wrecked railway station
    (ruins only, no people; e.g. Fengtai station, 1900, LoC stereo, **to find**).
51. **desk_cixi** — the Empress Dowager's real photograph (Yu Xunling, c. 1903, Freer|Sackler, PD, **to find**) falls in
    with a strip EMPRESS DOWAGER CIXI / China's ruler; on "declared war on the foreign powers" a card stamps: JUNE 21, 1900:
    CHINA DECLARES WAR. (The script's "portrait bubble" is a desk print here, since she isn't on a map.)
52. **ex_eight_armies** — eight flag cards line up in a row on the desk (Britain, Russia, Japan, France, Germany, U.S.,
    Italy, Austria-Hungary); a counter runs to ABOUT 18,000 on "eighteen thousand"; on "many of the Americans came straight
    from the Philippines" the U.S. card glows teal, ABOUT 2,500, and a thin dotted line runs from it off the edge labelled
    FROM MANILA. CH9-3 (3D) takes "The soldiers came to rescue..." Real print optional beside the row: "Allied Forces on the
    March" stereo (**have** `ch07_allied_forces_march_tientsin_1900.jpg`).
53. **ex_indemnity** — on "four hundred and fifty million taels" a stack of silver ingots builds as a bar on the desk and a
    counter runs to 450,000,000; term strip TAELS: "an old Chinese measure of silver" (on 71.06, held 4.5 s); on "about one
    for every person in China" a tag 1 PER PERSON with the 400,000,000 figure from ch 4. On "The American share" a smaller
    teal stack $24 MILLION slides out, then the ch 5 price tag $20,000,000 (coral, the Philippines) is laid beside it: the
    teal bar is visibly taller. Hold that comparison through "the whole Philippines". Real print optional: the Boxer
    Protocol's signature page (1901, **to find**).
54. **desk_doorstep** (TRANSITIONS #4, desk half) — back on the desk: Hay's 1899 note and the same door card from #21, now
    standing up. A slow 50 mm push into it on "The Philippines was the doorstep to China"; at 86.04 ("and the United States
    had just walked through it") the leaves start to swing and CH9-4 (3D) takes over. The doorway must match CH9-4's frame
    1 (centred x = 0.50, y 0.12-0.90). See gap 5 on who renders it.

### Chapter 10, Back to Balangiga

55. **desk_captured_taft** — Aguinaldo's portrait again (same print as #7, now with a crease); a stamp CAPTURED, MARCH 1901;
    on "swore loyalty to the United States" a small real print of Aguinaldo after his capture (1901, **to find**: e.g.
    aboard the *Vicksburg*). On "a judge from Ohio, William Howard Taft" Taft at his desk (**have**
    `ch06_taft_governor_at_desk_manila_c1901.jpg`) slides over; strip WILLIAM HOWARD TAFT, tape GOVERNOR, JULY 1901, and a
    teal note "later: president" on "who'd later be president". (No bubble: he isn't on a map.)
56. **ex_samar_dive** — the bell transition: one bell strike (sound) over the PH sheet; on "Plenty of Filipinos kept
    fighting" small coral sparks (not flames) appear across Luzon, Samar and Leyte; on "Now go back to Balangiga, on the
    island of Samar" the map dives to Samar's south coast and Balangiga's pin, and dissolves into B1's high view (A matches
    B1's first frame). B1 should start on "Samar." (~18.3), not on "Now go back" (gap 4).
57. **ov_borrinaga** — on B3: a small credit card lower left: ROLANDO BORRINAGA / Filipino historian ("According to"), on from
    37.76 to 41.78; the line that cites him ("destroyed the town's rice") is his alone (VERIFY 18).

### Chapter 11, The Howling Wilderness

58. **desk_smith_waller** — Smith's photograph (**have** `ch06_gen_jacob_h_smith_c1902.jpg`) falls in on "Jacob Smith", strip
    GEN. JACOB SMITH; on "Major Littleton Waller" Waller's real photograph (USMC, **to find**) beside it; on "in 1902 he
    testified" the court-martial record (Senate Doc. 213, 57th Cong., 2nd sess., the testimony page, **to find**) slides over
    both, ready for #59. No music from here to #60.
59. **q_waller** — letter layout on that record page; the voiced line builds, the record's own "..." kept. Caption "Maj.
    Littleton Waller, testifying, 1902 · read aloud". Dark background, room tone.
60. **desk_howling** — the *New York Journal* cartoon page (May 5, 1902) or its reprint in *The Literary Digest*, May 17, 1902,
    p. 667 (**to find**; the Commons copy has thin provenance). **No-violence rule:** the cartoon shows blindfolded children
    before a firing squad. Proposal: show the page **held distant and cropped to the caption band** "KILL EVERY ONE OVER TEN"
    and the masthead, with the drawing out of frame or under a sheet; credit NEW YORK JOURNAL, 1902. On "a howling
    wilderness" the phrase writes on as a typed slip from the court record. **Ellis to decide** the crop or a typeset-only
    version.
61. **ex_batangas** — the PH sheet, Batangas province south of Manila (NE admin-1), a "why here" tag SOUTH OF MANILA. On
    "drew a line around each town" a white dashed circle draws around each of 6-8 town dots, one after another; the
    countryside between goes grey. A calendar card DEC 1901 sits in the corner. Needs Z1 (3D) to move to 29.06 (gap 2).
62. **bubble_bell** — first naming on a map: Bell's real photograph (LoC, **to find**) in the round bubble, tag GEN. J.
    FRANKLIN BELL / Batangas, 1901; pops on "General J. Franklin Bell" (~24.0), out by 28.5.
63. **ov_christmas** — on Z2: a small paper calendar card in the upper left turns its leaf to DEC 25 on "by Christmas Day";
    a tape under it: MOVE INSIDE, OR LOSE THEM on "or lose them". Leaves at 36.84.
64. **q_bell** — letter layout: Bell's order as printed (his telegraphic circulars, Batangas, Dec 1901, published 1902, or
    in Senate Doc. 331 part 2, **to find**); the two sentences build on the voice, "an active friend or be classed as an
    enemy" underlined. Caption "Gen. J. Franklin Bell, orders, December 1901 · read aloud".
65. **t_reconcentration** — Ep 2's RECONCENTRATION term card (same card, same art, re-rendered) drops on the desk on "has a
    name", its word covered by a paper slip that pulls away on "reconcentration" (53.12), so the name lands on the line.
    Beside it on "When Spain did it in Cuba" Ep 2's reconcentrados stereo (**have** in Ep 2
    `ch03_reconcentrados_matanzas_1898_stereo.jpg`: check it has no dead, else use the Ep 2 `one_in_ten` figure row) and
    the tape AT LEAST 150,000 CUBANS DIED. On "In 1898, the United States had gone to war partly to stop it" an Ep 2 period
    front page (**have** in Ep 2, e.g. `ch06_what_senator_proctor_saw_in_cuba_1898.jpg`) slides in with a teal stamp 1898.
    Definition visible from 53.12 to 59.04 (5.9 s). For returning viewers, it is literally the Ep 2 card.
66. **decl_mark2** — hard cut to the parchment: the first underline is there; a second draws under it. Silence 2 s.
67. **ex_toll** — three plain figures, one at a time, on the dark desk, each as a short bar of small flat figure icons at
    one scale (the Ep 2 `one_in_ten` style; no death imagery): MORE THAN 4,200 AMERICAN SOLDIERS (teal) on 59.32; MORE THAN
    20,000 FILIPINO SOLDIERS (coral) on 63.20; AS MANY AS 200,000 FILIPINO CIVILIANS (coral, paler) on 66.00, which runs far
    past the others; on "violence, hunger and disease" three small tapes; on "about one in every forty" a row of forty tiny
    figures with one greyed. Source line: U.S. Department of State, Office of the Historian. Hold 2 s, dip to black (no
    logo).

### Chapter 12, He Has, We Have

68. **decl_he_has** — the parchment fades up from black; Ep 1/Ep 2's grievance move (dim, the line lights word by word as
    read, the orange wash): "He has plundered our seas, ravaged our Coasts, burnt our towns, and destroyed the lives of our
    people." "burnt our towns" gets the teal underline on the word.
69. **desk_liberty_bell** — a close real photograph of the Liberty Bell's lip with the inscription legible (NPS photo, PD,
    **to find**); the camera slides along it as "Proclaim LIBERTY throughout all the Land unto all the Inhabitants thereof"
    is read, the words catching light (the spelling as on the bell, VERIFY 25). On "Abolitionists later named it" a tape
    THE LIBERTY BELL, 1835 NAME. At 31.0 the camera starts its tilt up the crack (TRANSITIONS #5).
70. **crack** — the crack runs past the bell's edge and across the frame as a jagged animated split (a matte, NEW tool). On
    "That was what a king did to America" the left half fills with A3 (Allentown, 3D portrait half); on "In the Philippines,
    Americans did it to their allies" the right half with the Balangiga lowering (ch 10 B7's crack-right render). Small
    tapes in each half: ALLENTOWN, 1777 / BALANGIGA, 1901. Hold 2 s on the two halves (no sound but ropes), then the crack
    closes. Uses ch12_SHOTS' framing contract.
71. **decl_we_have** — back on the parchment: "He has" is struck through in teal and "We have" written above it in the teal
    hand; then the camera pushes into the parchment fibres, which become S1's smoke (the 3D push takes over). No narration;
    about 4.5 s.

### Chapter 13, "Over"

72. **desk_over** — the July 4, 1902 proclamation, as printed (a Chronicling America front page of July 4, 1902 reporting
    it, e.g. *New-York Tribune* or *Evening Star*, **to find**, plus the proclamation text page if found). On "declared the
    war over" the words AT AN END lift in coral. On "In the south, Muslim Filipinos" a small map card of Mindanao and Sulu
    (coral) slides in, a tape EXCEPT THE MORO SOUTH; optional a period photo of Moro leaders (posed portrait, c. 1900, LoC,
    **to find**; nothing from Bud Dajo).
73. **desk_washington** — Taft's desk photo again, a seal of the Philippine Commission / Insular Government (real, **to
    find**), and a tape APPOINTED IN WASHINGTON on "chosen in Washington". The real page option: the Philippine Organic Act,
    July 1, 1902 (Statutes at Large, PD).
74. **decl_mark3** — hard cut to the parchment: two underlines there; the line is circled in teal. Silence 2 s. Dip to black,
    logo.

### Chapter 14, The Bells (the quiet chapter)

75. **desk_bells** — one slow camera path, three stops, a rack focus between them, no music change, no humor, slower
    reading. **Stop 1** (0.50-23.02): the *North American Review*, Sept 1899, "Aguinaldo's Case Against the United States"
    (**have** `ch09_nar_aguinaldos_case_sept1899.jpg`); "By a Filipino" underlined on "signed only"; the two quoted lines
    lift one at a time (11.16-18.60, then 19.48-23.02) and stay up through the pauses. **Stop 2** (23.90-29.68): the
    Wyoming bells at Fort D. A. Russell (photo c. 1925 if a PD copy exists, **to find**; else the U.S. Embassy 2018 photo of
    the bells after removal from the F.E. Warren wall, PD); a small map card with pins: WYOMING (2) and SOUTH KOREA (1).
    **Stop 3** (29.96-48.02): no 1990s newspaper clippings (copyrighted); instead the three U.S. NDAA moratorium texts
    (FY2000, FY2006, FY2013, congress.gov, PD) as three typed slips stamped BLOCKED on "blocked their return three times";
    on "In 2018, Congress allowed it" the FY2018 NDAA's bell section with a teal tick; on "the bells came home" the 2018
    hand-over photograph (U.S. government, DVIDS or U.S. Embassy Manila, PD, **to find**: people reaching to touch a bell).
    Hold 2 s on it; dip to black; logo.

### Chapter 15, Back to the Question

76. **badges_return3** — Ep 1's badge row (ep1 `badges.py`, the Ep 2 badges_return grammar), unlit on the dark desk; they
    light at once on "the same reasons this series started with" (11.2), then each gets its Ep 3 card as named: on
    "customers" the Businessman with a small porcelain-blue CHINA MARKET card; on "coaling stations" the Admiral with the ch
    4 ember line; on "some people needed to be ruled" the Preacher and the Scientist together with Kipling's page (from
    #25). Must match Ep 1's row exactly.
77. **desk_closed_door** — on "John Hay asked the world to keep China's door open" the Puck cover "As to China" (1902,
    **have** `ch03_puck_as_to_china_open_door_1902.jpg`: Uncle Sam holding the "China Trade" door open) lands; on "America
    kept its own door shut" the ch 4 door card, standing beside it, swings shut (the Puck door stays open: the contrast).
    On "Congress renewed the Chinese Exclusion Act" the Act's first page (**have** `ch10_chinese_exclusion_act_page1_1882.jpg`)
    with a tape 1882 and a card RENEWED 1902, AND EXTENDED TO THE ISLANDS (the 1902 act's page, Statutes at Large, PD,
    **to find**, optional). On "Wu Tingfang" his photograph (**have** `ch10_wu_tingfang_washington_1900.jpg`) and strip
    WU TINGFANG / China's minister in Washington. Ends with his July 1900 *North American Review* article sliding in (**to
    find**), ready for #78.
78. **q_wu** — letter layout: Wu's cutout from the real photo, the NAR page as the sheet; the line builds on the voice, "door
    is wide open" in teal, "slammed in the face of her people" in porcelain blue. Caption "Wu Tingfang, *North American
    Review*, July 1900 · read aloud".
79. **decl_answer** — the parchment, the consent line with its underline, two underlines and circle (the three marks of #23,
    #66, #74 together). On "a betrayal of American ideals, or an expression of them?" the two strips from #4 return
    (LIVING UP TO IT? / WALKING AWAY?); on "it was a betrayal" WALKING AWAY? stays lit and the other dims. On "some Americans
    said so at the time" the six League tabs from #26 slide in under the line; on "They lost." they tip over. (The script's
    "back to the bells" is not possible here: no 3D shot is planned for it.)
80. **ledger3** — Ep 2's Ledger card (`decl_ep2.ledger2`, same place and size as Eps 1-2): rows 1 (Hawaiʻi) and 2 (Cuba)
    written; row 3 writes itself in on the words: EP 3 · 1898-1902 · SAID: "equal and impartial trade with all parts of the
    Chinese Empire" (Hay, July 3, 1900) · DID: fought its allies; zones for Filipino families; shut the door on Chinese
    people · ANSWERED BACK: Emilio Aguinaldo, Wu Tingfang. The row runs 1-2 s long for its reading time; the edit holds.
81. **desk_1946** — a real photograph of the July 4, 1946 independence ceremony in Manila (U.S. Army Signal Corps, PD,
    **to find**) falls in, strip JULY 4, 1946; on "America's birthday" a teal note "= the U.S. Fourth of July".
82. **ov_june12** — on K6's sky: JUNE 12 in the TitleCard face, on from "June 12th" (72.64), then on "not dependent upon the
    will and discretion of another" a small tape PROCLAMATION NO. 28, 1962 beneath; off as K6 ends.
83. **desk_taft_president** — the ch 10 Taft print, then his presidential portrait (LoC, 1909, **to find**) dropped on top;
    tapes SECRETARY OF WAR, 1904 and PRESIDENT, 1909 on "the War Department" and "the country". Runs ~0.5 s long.
84. **ex_to_caribbean** — the Pacific sheet swings east across the ocean to Ep 2's Caribbean sheet; Cuba lights coral with a
    small tape THE PROMISE, 1898 → 1901 on "already being rewritten" (a teal pen strikes through "1898"). Cut to the end
    screen on the last word.

### Chapter 16, End screen

85. **endscreen** — Ep 2's layout (logo lockup, THANKS FOR WATCHING, two video frames smaller with vertical buffer, the
    subscribe circle): left NEXT: THE CARIBBEAN, right WATCH: EPISODE 2, over #84's last frame defocused. The ch 15 cue
    carries through at the same level (`endaudio`).
86. **break** — the logo snap (LogoBreak lead + chunk_snap click) at each chapter join. Re-render to C: (the Ep 2 copy lived
    on the corrupted D:).
87. **tags** (optional) — small place/date tags on the first frame of each new 3D place, lower left: BALANGIGA, SAMAR · DEC
    15, 2018; SEPT 28, 1901; HONG KONG · MAY 1898; KAWIT · JUNE 12, 1898; MANILA · AUG 1898; FANEUIL HALL, BOSTON · 1898;
    U.S. SENATE · FEB 1899; SANTA MESA · FEB 4, 1899; PEKING · SUMMER 1900; BATANGAS · DEC 1901; ALLENTOWN, PA · 1777.
    **Ellis to approve** (the narration says most of these already).

---

## 3. Real images to find (ask Ellis before downloading)

Sources: **LoC** = loc.gov / tile.loc.gov (JSON API `fo=json`, IIIF `pct:` sizes); **ChronAm** = Chronicling America;
**Commons** = Wikimedia Commons (API for sizes/URLs; upload.wikimedia.org was rate-limited last session, so pace requests);
**IA** = Internet Archive (pull page images, not PDFs: the layered-PDF pitfall); **NARA**; **congress.gov / govinfo**.

| Ch | For | What to look for | Suggested source |
|---|---|---|---|
| 3 | #8 | The *Kartilya ng Katipunan* or another 1890s Katipunan document (a printed or handwritten page, PD) | Commons ("Kartilya ng Katipunan"); NLP Digital Collection |
| 3 | #11 | A Banco Español Filipino banknote of the 1890s (e.g. 5 or 10 pesos, 1896 issue), front | Commons (banknote scans, PD by age) |
| 3 | #11 | The 1898 group photograph of the Filipino exiles in Hong Kong ("Hong Kong Junta"), Aguinaldo among them | Commons; LoC *World of 1898* |
| 3 | #14 | *Acta de la Proclamación de Independencia del Pueblo Filipino*, June 12, 1898, the last page with signatures/seal, high-res (only an 831x1200 copy found so far) | NLP Digital Collection (RB01.RB120120411); Commons PDF as fallback |
| 3 | #16 | "Signing of the Peace Protocol", Théobald Chartran, 1899 (Aug 12, 1898 at the White House) | Commons (White House Historical Assoc. image, PD) |
| 4 | #19/#20 | Le Petit Journal, "En Chine: le gâteau des Rois et... des Empereurs", Jan 16, 1898 (the China cake) | Commons `File:China, the cake of kings and emperors, Le Petit Journal 1898.jpg` (hand download) |
| 4 | #21 | Hay's Open Door note, Sept 6, 1899 ("Mr. Hay to Mr. White"), printed page | *FRUS 1899* (Univ. of Wisconsin Digital Collections FRUS; IA; HathiTrust) |
| 6 | #26/#28 | Andrew Carnegie, portrait c. 1895-1905 | LoC P&P (Bain / Brady-Handy / cph) |
| 6 | #26 | Jane Addams, portrait c. 1898-1910 | LoC P&P; Commons |
| 6 | #27 | Platform of the American Anti-Imperialist League (Chicago, Oct 17, 1899), printed page | IA ("Liberty Tracts"); LoC; Commons |
| 6 | #28 | Carnegie, "Distant Possessions: The Parting of the Ways", *North American Review*, Aug 1898, first page | IA `sim_north-american-review_1898-08` |
| 6 | #29 | Twain, "To the Person Sitting in Darkness", *North American Review*, Feb 1901, the page with the flag line | IA `sim_north-american-review_1901-02` |
| 6 | #31 | Gompers, "Imperialism: Its Dangers and Wrongs" (Saratoga speech, 1898), printed | IA; LoC; AFL publications |
| 6 | #32 | Ben Tillman, portrait c. 1895-1905 | LoC P&P (Brady-Handy) |
| 6 | #32 | *Congressional Record*, Senate, Tillman's speech with "ten millions more of different or of differing races" (early Feb 1899) | govinfo (bound Congressional Record); HathiTrust |
| 6 | #33 | *Open Letter to President McKinley by Colored People of Massachusetts* (1899), title and the "liberation of alien islanders" page | LoC (Daniel A. P. Murray pamphlet collection, African American Perspectives) |
| 8 | #39 | Title page with "Philippine Insurrection" in its own type: *Correspondence Relating to the War with Spain ... and the Philippine Insurrection* (1902) or a War Dept. annual report | IA; HathiTrust |
| 8 | #40 | Otis's cable (Feb 1899) as printed in that *Correspondence* vol. 2; Gen. Elwell Otis portrait | IA; LoC P&P |
| 8 | #41 | *Soldiers' Letters: Being Materials for the History of a War of Criminal Aggression* (Anti-Imperialist League, 1899), the Conley letter's page | IA; LoC |
| 8 | #44/#47 | *Affairs in the Philippine Islands* (Senate Doc. 331, 57th Cong., 1902): Hughes's exchange (part 1) and McDonald's answer (p. 2753); portraits of Gen. Robert P. Hughes and Sen. Joseph L. Rawlins | IA / HathiTrust (the hearings); LoC, Commons (portraits) |
| 8 | #45/#46 | Riley's letter as printed (Northampton paper, Mar 1901, or reprinted in Senate Doc. 205, 1902) and the War Dept. "draw the long bow" reply | ChronAm (if the paper is there); IA / HathiTrust (S. Doc. 205) |
| 9 | #50 | A wrecked railway station, 1900 (ruins only, no people), e.g. Fengtai | LoC stereographs |
| 9 | #51 | Empress Dowager Cixi, photograph by Yu Xunling, c. 1903-05 | Freer|Sackler archives (PD); Commons |
| 9 | #53 | Boxer Protocol (Sept 7, 1901), signature page (optional) | Commons |
| 10 | #55 | Aguinaldo after his capture, 1901 (aboard the *Vicksburg*, or in Manila) | LoC; Commons |
| 11 | #58/#59 | Maj. Littleton W. T. Waller, photograph; the court-martial record page with his testimony (Senate Doc. 213, 57th Cong., 2nd sess.) | USMC History Division via Commons (PD); IA / HathiTrust |
| 11 | #60 | *The Literary Digest*, May 17, 1902, p. 667 (the Journal cartoon reprinted), or the *Evening Journal*, May 5, 1902 | IA (*Literary Digest* vol. 24); Commons as fallback (thin provenance) |
| 11 | #62/#64 | Gen. J. Franklin Bell, portrait; his Batangas telegraphic circulars (Dec 1901, printed 1902) | LoC P&P; IA / HathiTrust |
| 12 | #69 | The Liberty Bell's lip, the inscription legible (and the crack) | NPS photos (PD) via Commons; LoC |
| 13 | #72 | July 4, 1902 front page reporting Roosevelt's proclamation ("insurrection ... at an end") | ChronAm (*New-York Tribune*, *Evening Star*, *San Francisco Call*) |
| 13 | #72 | Moro leaders, posed portrait, c. 1899-1905 (nothing from Bud Dajo) | LoC P&P |
| 13 | #73 | Seal of the Philippine Commission / Insular Government; Philippine Organic Act (July 1, 1902) first page | Commons; Statutes at Large (LoC / govinfo) |
| 14 | #75 | Bells at Fort D. A. Russell c. 1925 (rights?); the 2018 F.E. Warren removal photo (U.S. Embassy, PD); the 2018 hand-over in Manila with people touching a bell (DVIDS / U.S. Embassy, PD; avoid the PNA photo for a monetized video); NDAA FY2000/2006/2013/2018 bell sections | Commons `File:Balangiga bells after removal from brick wall display in F.E. Warren AFB.jpg`; DVIDS; congress.gov |
| 14 | #75 | The bell at Camp Red Cloud, South Korea (2nd Infantry Division), any PD U.S. Army photo | DVIDS; Commons |
| 15 | #77 | The 1902 act extending Chinese exclusion (Apr 29, 1902), Statutes at Large page (optional) | LoC Statutes at Large; govinfo |
| 15 | #77/#78 | Wu Tingfang, "Mutual Helpfulness between China and the United States", *North American Review*, July 1900, the page with "Her door is wide open" | IA `sim_north-american-review_1900-07` |
| 15 | #80 | Hay's circular of July 3, 1900 (*FRUS 1900*) with "equal and impartial trade with all parts of the Chinese Empire" (for the credit line; optional print) | FRUS (UW Digital Collections; IA) |
| 15 | #81 | The July 4, 1946 independence ceremony, Luneta, Manila (U.S. Army Signal Corps) | NARA; Commons |
| 15 | #83 | Taft presidential portrait, c. 1909 | LoC P&P |

**Reuse (no download):** Ep 2 `../ep2/img/archival/`: Cleveland (1893), Treaty of Paris signatures and text p. 1, the Cuba
reconcentrados stereo and Proctor page (check for the dead before use), Roosevelt 1902 (if a Roosevelt print is wanted in
#72), Dewey's fleet at Manila (option for #12). Ep 1: Mahan portrait and *Sea Power* title, the coaling photos (options for
#18). All 27 files in `img/archival/` are used (Tartar Wall photos are 3D references; Manila bridge, insurgent squad,
Malolos, Malinta, Utah battery and the San Juan bridge are spares for desk inserts if the 3D slips).

---

## 4. Coverage

Total narration about 920 s (15:21) plus about 52 s of testimony. With the shot plans as written, **3D covers about 290 s**
(ch 1 all; ch 3 about 45 s; ch 4 7.6 s; ch 5 7.2 s; ch 6 19.3 s; ch 7 all; ch 8 about 38 s; ch 9 15.2 s; ch 10 about 53 s;
ch 11 12.9 s; ch 12 about 15 s incl. the crack halves; ch 15 10.1 s) and **2D covers about 625 s** (ch 2, 13, 14, 16 all).
Silent 2D inserts add about 25 s to the cut (#16, #23, #30, #37, #38, #66, #71, #74, the crack hold), and reading-time
overruns about 8 s more.

**Gaps and double bookings (every narration second was checked against the SHOTS files and the table):**

1. **Ch 15, 0.50-6.24, "So let's go back to the question. How did the United States end up at war with the people who'd
   fought beside it?"** — the script's SET (Balangiga 2018, wide, evening, crowd gone, the three bells under the roof) is in
   no SHOTS file. Options: a new 3D shot from the cold-open 2018 court (crowd off, evening light); or 2D: hold the ch 14
   hand-over photograph (#75's last print) for 5.7 s. **The only true gap.**
2. **Ch 11, 21.14-28.86** — Z1 (3D) and the script's EXPL province map both claim "In the province of Batangas ... December
   of 1901". Proposal: #61 map first (a "why here" beat and Bell's bubble), Z1 shortened to start at 29.06 and share
   29.06-36.84 with Z2. Or keep Z1 there and make the map a 3 s inset on Z1's sky.
3. **Ch 8, V6 (70.18)** — C2 (3D, the tank) vs #45 (the printed letter, per the testimony rule). Proposal: C2 under the first
   ~3 s, then the page.
4. **Ch 10, 15.96-18.68** — B1's VO starts at "Now go back to Balangiga", but the bell-over-the-map dive (#56) needs those
   words. Proposal: B1 from "Samar." (~18.3).
5. **Ch 9, 83.54-86.04** — the desk lead-in to CH9-4 (#54). The door card opens in 3D, so the desk half is best rendered in
   Blender as part of CH9-4 (the desk as a textured plane, B supplies the plate and props); otherwise B renders it 2D and
   hands off on a matched frame. Decide the owner.
6. **Hand-offs that must match frames** (not gaps, but they fail if done separately): SH1 → #18 (ember bed = Pacific, ch 4
   8.10); K3 → #14 (flag sun = seal, ch 3 ~55.4); #56 → B1 (ch 10); #54 → CH9-4; #71 → S1 (parchment to smoke); #12's teal
   route → HK1.
7. **Script picture notes without a piece, on purpose:** the ch 3 EXPL cards at the Manila walls (M1/M2 already say it; can
   be added as an overlay if Ellis wants); the Mahan bubble (not named); "Then back to the bells" in ch 15 (no shot).

---

## 5. Owners and size

| Owner | Pieces | Rough size |
|---|---|---|
| **A, maps** | #3, 9, 12, 13, 18, 19, 22, 48, 49, 56, 61, 84 (12) | ~123 s of picture. Plus the kit: a Philippines detail sheet (NE 1:10m land + admin-1 for Luzon, Cavite, Batangas, Samar), an Asia/North China sheet (coast, Yellow River, hand-drawn railways, five sphere hatches, porcelain-blue China), the ember-line route, and three frame-matched hand-offs to 3D. Medium-heavy. |
| **B, diagrams and desk** | desk #5, 7, 11, 15, 16, 21, 24, 25, 26, 39, 40, 46, 50, 51, 54, 55, 58, 60, 69, 70, 72, 73, 75, 77, 81, 83 (26); diagrams #42, 52, 53, 67, 76 (5) | ~330 s of picture (desk_bells alone is 50 s), most of the real images, and the new `crack.py`. The heaviest: if there's capacity, split it B1 (ch 2-8 desk + #42) and B2 (ch 9-15 desk + #52, 53, 67, 76, crack). |
| **C, quote, term, bubble, decl, brand, overlays** | quotes #27-33, 41, 44, 45, 47, 59, 64, 78 (14); terms #8, 20, 43, 65 (4); bubbles #10, 62 (2); decl #2, 4, 14, 23, 66, 68, 71, 74, 79, 80 (10); brand #1, 6, 17, 35, 38, 85, 86, 87 (8); overlays #34, 36, 37, 57, 63, 82 (6) | 44 pieces but many are short or reuse Ep 1-2 frames (~360 s incl. the 20 s end screen and optional tags). Real work: the qcard port with real-photo halftones and two-speaker parts, the ledger row, the two-declarations overlay. The 7 testimony cards wait for Ellis's voice files (their lengths are estimates). |

**Tools (ports first, one shared style file):**
- `tools/ex_style3.py` — Ep 2's `ex_style` pointed at Ep 3: `Words3` (ep3 stems), the palette plus `CHINA`, `OUT` on
  `C:\15minhistory_renders\ep3\renders\2d\`. Every Ep 3 script imports it. **Port** (small).
- Ports with C: paths: `desk_ep3.py` (on `desk_kit`), `terms_ep3.py`, `decl_ep3.py`, `qcard.py`, `ex_paris3.py`,
  `brand_beats.py`, `sub_button.py`; `ex_diag.py`, `ex_bars.py`, `ex_badges.py` and ep1 `badges.py` / `vec_test.py` imported as is.
- **NEW `ex_maps3.py`** — the PH detail and North China sheets, the porcelain-blue China and sphere hatches, the ember line.
- **NEW in `qcard.py`** — halftone cutout made in code from a real photo (no Flow-drawn portraits), and two-speaker parts
  (speaker strips) for the hearing.
- **NEW `bubble.py`** — `bubble_roosevelt.py` generalised to any real photo (or approved sprite) and tag.
- **NEW `crack.py`** — the animated jagged split compositing the two 3D half renders over the Liberty Bell photo.
- **NEW `overlays_ep3.py`** — small alpha overlays on 3D (tally, 2/3, calendar, credit, JUNE 12, chunk title, tags) on
  Ep 2's `ex_overlay.mjs`.

**Open questions for Ellis:** the China colour (porcelain blue); title after ch 1 or ch 2; chunk titles on every chapter;
the Journal cartoon (crop or typeset only); Riley's slot (C2 then page?); Batangas map vs Z1; the content note at 6.3 s;
Puck in the sphere card; place tags; the ch 15 opener (new 3D shot or the 2018 photo); and the download list in §3.

## Ellis's decisions (Dec 2, 2026)
1. The look of the three samples is approved ("Looks good").
2. China is porcelain blue `#5D7FD6`.
3. The title card goes after ch 1, right after the cold open.
4. Chapter titles: only the ch 4 chunk title.
5. The "Kill every one over ten" cartoon: **use it** as printed. Ellis's call; it's a period editorial cartoon, shown as a
   document on the desk.
6. The content note: **shorten the text** to read in 4 s.
7. The Puck cartoon on the spheres card: keep it.
8. Place tags: yes, the first time each new 3D location appears.
9. Natural Earth 1:10m download: **not approved**. Hand-trace Manila Bay and the Batangas coast for the close maps.
