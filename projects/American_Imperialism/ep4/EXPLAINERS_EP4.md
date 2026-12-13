# Ep 4 2D pieces: the plan (draft for Ellis, Dec 4, 2026)

Every NON-3D beat of "America's Backyard": maps, diagrams, desk pieces, quote and testimony cards, term cards, portrait
bubbles, the Declaration pieces, overlays on 3D, and the brand beats. Same format as `../ep3/EXPLAINERS_EP3.md` (the one
Ellis approved).

**Inputs:** `../PRODUCTION_PLAYBOOK.md` §3, `script/SCRIPT.md` (draft 1, ch 1-13), `PLAN_EP4.md` (3D sets), `FACTS.md`,
`img/archival/MANIFEST.md`, `HANDOFF_EP4.md` (the 2D lessons).

**Update Dec 7:** draft 2 is recorded and every slot in §1 now comes from the real `chNN_*.words.json` (re-run
`plan_slots4.py` after any re-record). The original note follows. **The narration isn't recorded yet.** Every slot below is an **estimate** from the script: 178 wpm divided by the 1.10
atempo speed-up = 0.306 s a word, +0.55 s a [beat], +0.25 s between paragraphs, first word at 0.50 s (seconds into that
chapter's WAV, first word's start to last word's end). `tools/ex_style4.py` `Words4('ch04')` reads the real
`public/audio/chNN_*.words.json` as soon as a chapter exists and falls back to the estimate until then; every tool reads
times through it and **never hard-codes a time**. `python -X utf8 tools/plan_slots4.py` reprints every slot below (re-run it
after recording). Testimony (VOICE) slots are separate takes: length estimated at 150 wpm until the takes exist.

**Renders:** `C:\15minhistory_renders\ep4\renders\2d\<kind>\<name>.mp4` (alpha overlays as ProRes 4444 `.mov` in
`...\2d\overlay\`). Intermediates in `ep4/build/<name>/`. **Never D:** (`ex_style4.no_d()` refuses it). Never in git.

**Rules carried over (Ep 3 + handoff):**
- **Reading time** `read_time`: 0.3 s a word + 1.2 s, floor 2.5 s; definitions and key claims 4 s. A piece whose text needs
  longer than its slot runs long and **reports the overrun**; keep overruns to about 2 s.
- **Grid paper, one colourway per act** (not the wood desk, except for papers really on a desk). Proposal: **orange** ch 1-6
  (Promise and Big Stick), **black** ch 7-10 (Dollars and Morals; the script switches to black at Wilson, ch 8, so ch 7 could
  stay orange: Ellis to pick), **teal** ch 11-12 (the Reckoning). Maps keep the series map sheet (dark sea, bone land, teal
  frame) in every act.
- **Every photo of a person is a duotone/halftone cutout** on grid paper (agent D makes them, list in §3). Archival photos sit
  **behind** card figures. **Documents are flat vector cards** like the real page, never scans.
- **Quotes are kinetic** (words build on a colour field, synced to the take's words.json, accent word, small matched
  animation), caption ending "· read aloud".
- **No violence on screen.** Péralte's death is a comic of shadows and aftermath (Ep 3 rule). Veracruz/Columbus: counters and
  aftermath only.
- **Picture matches the words under it.** First person named on a map gets a **portrait bubble**; every new place gets a
  **"why here"** beat.
- No ambience under 2D except a comic's own bed. Holds at most 0.4 s unless a deliberate breath.

**Colours (Ep 4 roles):**
- **TEAL** `#2FE0C4` = the United States, and anything that explains (underlines, routes, handwriting).
- **CORAL** `#FF6F61` = the places acted on.
- **ORANGE** `#FF9F1C` = tape labels and dates. **BLACK** `#111111` = type, act field. **BONE/CREAM** = paper.
- **Country treatments (PROPOSED, Ellis to approve):** when several countries are on one map, each stays in the coral family
  (so "acted on" always reads coral) and is told apart by tint and hatch, never a new hue:

  | Country | Fill | Hatch | Why |
  |---|---|---|---|
  | Cuba, Puerto Rico | coral `#FF6F61` | none | the first two; full coral |
  | Panama | coral | none | carved out in coral from grey Colombia |
  | Haiti | coral | dots | shares Hispaniola with the DR, so the hatch tells them apart |
  | Dominican Republic | coral tint `#FF9C92` | horizontal lines | |
  | Nicaragua | coral tint `#FF9C92` | diagonal lines | |
  | Mexico | pale coral `#FFC7C0` | vertical lines | the biggest; pale so the map doesn't go all coral |
  | Colombia | warm grey `#b3aa9a` | none | not occupied; the country Panama is cut from |
  | Venezuela | pale coral | none | the 1902 blockade |
  | Britain, Germany, Italy (warships) | greys | diag / cross / horizontal | Ep 3's "outsiders" greys, flag cards |

  A small flag card names each country the first time it lights, so colour is never the only cue.

---

## 1. Every 2D piece, in episode order

Slot = narration words (first ... last) and **real** seconds in that chapter's recorded WAV (draft 2, `plan_slots4.py`,
Dec 7; the old draft-1 estimates are gone). "Free" = a silent insert between two
lines (adds time to the cut). "V" = a testimony take (estimate at 150 wpm). Owner: **A** = maps and diagrams; **B** = desk
pieces (and the comic); **C** = quotes, terms, Declaration, overlays, brand; **D** = portrait cutouts (feeds A, B, C).
Tool paths: ep3 = `../ep3/tools/`, ep4 = `tools/`.

| # | Name | Ch | Type | Slot (words, est. seconds) | Length | Tool | Owner |
|---|---|---|---|---|---|---|---|
| 1 | `q_wilson_democracy` "The world must be made safe for democracy." | 1 | quote | V after "going to war." (white on black, DEMOCRACY accent) | ~3.2 s + 1.5 s hold | ep3 `qv2.py` port | C |
| 2 | `tag_port_au_prince` PORT-AU-PRINCE, HAITI · JUNE 1917 | 1 | overlay | "Haiti, a country" ... "for two years." 10.74-17.78 | 7.0 s | `overlays_ep4.py` | C |
| 3 | `break` the logo click | all joins | brand | after ch 1-10 and 12 (none after ch 10's dip; ch 11 dips to black) | 1.8 s each | ep3 `brand_beats.py` port | C |
| 4 | `intro` Chunk intro + jingle | after 1 | brand | after the ch 1 logo click | 5.5 s | `brand_beats.py` | C |
| 5 | `decl_consent` the consent line | 2 | decl | "In 1776, America told" ... "have to say yes." 0.48-8.92 | 8.4 s | ep3 `decl_v2.py` port | C |
| 6 | `ex_teller` hemisphere, Cuba + PR coral, TELLER AMENDMENT card | 2 | map | "In 1898, before it went" ... "to its people."" 9.24-17.46 | 8.2 s | `ex_maps4.py` | A |
| 7 | `desk_three_presidents` TR · Taft · Wilson, BIG STICK · DOLLARS · MORALS | 2 | desk | "Over the next twenty" ... "in the Marines?" 17.72-32.26 | 14.5 s | ep3 `pv2_desk.py` port | B |
| 8 | `ex_series_pullback` the map pulls back, Hawaiʻi and the Philippines faint | 2 | map | "This is the last" ... "expression of them?" 32.64-40.26 | 7.6 s | `ex_maps4.py` | A |
| 9 | `desk_come_back` the chamber still, a door card | 2 | desk | "We'll come back" ... "promise to Cuba." 40.46-43.30 | 2.8 s | `pv2_desk` port | B |
| 10 | `title` AMERICA'S BACKYARD · 1898-1917 | after 2 | brand | on the sky of SET 2 or a map | 5 s | `brand_beats.py` | C |
| 11 | `ex_cuba_90` dive to Cuba, Florida for scale, 90 MILES | 3 | map | "Cuba is an island" ... "for three years." 0.46-6.42 | 6.0 s | `ex_maps4.py` | A |
| 12 | `desk_platt` Teller card slides left, the Platt card, Platt cutout | 3 | desk | "In 1901, Congress said" ... "who proposed it." 6.72-16.78 | 10.1 s | `pv2_desk` + `decl_v2` cards | B |
| 13 | `desk_platt_articles` three articles light, padlock / rifle / anchor | 3 | desk | "Cuba couldn't sign" ... "for naval bases." 17.02-29.04 | 12.0 s | `pv2_desk` | B |
| 14 | `desk_convention_vote` JUNE 12, 1901, chips 16 vs 11 | 3 | desk | "The Cubans writing" ... "votes to eleven." 29.32-36.36 | 7.0 s | `pv2_desk` | B |
| 15 | `decl_mark1` one teal underline | 3 | decl | free, after "votes to eleven." | 2.3 s (+1.5 s silence) | `decl_v2` port | C |
| 16 | `t_protectorate` | 3 | term | "A country that's independent" ... "called a protectorate." 36.58-41.60 | 5.0 s | ep3 `terms_ep3.py` port | C |
| 17 | `ex_guantanamo` the pin, STILL THERE (camp photo card) | 3 | map | "Cuba had become one" ... "still there today." 41.88-46.26 | 4.4 s | `ex_maps4.py` | A |
| 18 | `ex_puerto_rico` PR lights, GOVERNOR: APPOINTED IN WASHINGTON, 1917 card | 3 | map | "Puerto Rico, Spain's other" ... "vote for president." 52.08-58.84 | 6.8 s | `ex_maps4.py` | A |
| 19 | `desk_tr` Roosevelt cutout, PRESIDENT, 1901 | 4 | desk | "Theodore Roosevelt became" ... "in Cuba." 0.48-7.18 | 6.7 s | `pv2_desk` | B |
| 20 | `t_diplomacy` | 4 | term | "How countries deal" ... "called diplomacy." 7.50-10.84 | 3.3 s | `terms_ep4` | C |
| 21 | `q_tr_stick` STICK, the tapping stick (+ frame and Translation line) | 4 | quote | frame "Roosevelt's version came" ... "saying he liked." 11.10-16.82, V (~4.4 s), "Translation: be polite" ... "see the stick." 17.72-20.94 | 5.7 + 4.4 + 3.2 s | `qv2` port | C |
| 22 | `ex_canal_wants` Central America, ROOSEVELT WANTS A CANAL; *Oregon* in SF, war in Cuba | 4 | map | "Roosevelt wanted a canal" ... "in San Francisco." 21.24-31.22 | 10.0 s | `ex_maps4.py` | A |
| 23 | `ex_oregon_route` the teal line round Cape Horn, 66 DAYS (after SET 1) | 4 | map | "With no shortcut" ... "sixty-six days." 31.50-38.20 | 6.7 s | `ex_maps4.py` | A |
| 24 | `ex_route_vs_horn` NY → SF 13,000 MI vs the canal, ALMOST 8,000 SHORTER | 4 | map | **free, silent** (draft 2: cards only, no words): after "sixty-six days." (38.20), before "The best place to dig" (38.50) | 7.4 s (adds to the cut) | `ex_maps4.py` | A |
| 25 | `ex_panama_colombia` the S-neck, ISTHMUS strip, PART OF COLOMBIA, Hay-Herrán REJECTED | 4 | map | "The best place to dig" ... "senate said no." 38.50-52.52 | 14.0 s | `ex_maps4.py` | A |
| 26 | `ex_nashville` gunboat card off Colón, NOV 2 / NOV 3 | 4 | map | "That November, leaders" ... "waiting offshore." 52.78-58.48 | 5.7 s | `ex_maps4.py` | A |
| 27 | `ex_panama_splits` Panama grey → coral, RECOGNIZED BY THE U.S., NOV 6 | 4 | map | "Three days later" ... "from a Frenchman." 66.76-77.44 | 10.7 s | `ex_maps4.py` | A |
| 28 | `desk_bunau_varilla` cutout, French canal works print | 4 | desk | "Philippe Bunau-Varilla was" ... "in Washington." 77.74-86.94 | 9.2 s | `pv2_desk` | B |
| 29 | `cap_bunau_varilla` lower third: Signed for Panama / Citizen of France | 4 | overlay | free, after "in Washington." | 1.5 s hold + read (≈3.3 s) | `overlays_ep4.py` | C |
| 30 | `desk_treaty_night` treaty card, NOV 18, NIGHT clock, train card, $40,000,000 | 4 | desk | "Bunau-Varilla signed the treaty" ... "No Panamanian signed the treaty." 87.22-103.96 | 16.7 s | `pv2_desk` + `pv2_pesos` coin port | B |
| 31 | `decl_mark2` second underline | 4 | decl | free | 2.3 s (+1.5 s) | `decl_v2` | C |
| 32 | `q_tr_took` TOOK, Panama lifts off a small map | 4 | quote | frame "Years later, Roosevelt told" ... "how he saw it." 104.24-106.84, then V (~7.6 s) | 2.6 + 7.6 s | `qv2` | C |
| 33 | `desk_steam_shovel` TR at the steam shovel (insert in SET 4, no narration) | 5 | desk | "Digging the canal" ... "miles of mountains." 0.52-8.20 | 7.7 s | `pv2_desk` | B |
| 34 | `desk_mosquito` vector mosquito over the Zone, swamp cards flip | 5 | desk | "The first enemy" ... "mosquitoes bred." 8.48-15.52 | 7.0 s | `pv2_svg` port | B |
| 35 | `ex_islands_workers` island cards stream workers to Panama | 5 | map | "Most of the digging" ... "Barbados and Jamaica." 15.82-20.78 | 5.0 s | `ex_maps4.py` | A |
| 36 | `q_dottin` the quiet card, room tone | 5 | quote | frame "In 1963, a historical" ... "Dottin wrote this." 40.66-47.54, then V (~10.8 s) | 6.9 + 10.8 s | `qv2` | C |
| 37 | `ex_deaths_5600` markers fill to 5,600, four of five coral | 5 | diagram | "About fifty-six hundred" ... "came from the Caribbean." 48.48-56.78 | 8.3 s | `ex_diag4.py` | A |
| 38 | `ex_locks` the canal cross-section: Atlantic → Gatún locks (3 steps up) → lake 85 ft → Pedro Miguel + Miraflores → Pacific; a ship rides it | 5 | diagram | **free / option** (not in the script): a silent ~7 s insert before SET 6, or under SET 6's first line. **Ellis to place** | ~7 s | `ex_diag4.py` | A |
| 39 | `ex_mahan_chain` stepping stones + Caribbean bases, the canal joins the oceans, Admiral badge | 5 | map | "With the canal, the chain" ... "was finished." 67.86-73.28 | 5.4 s | `ex_maps4.py` | A |
| 40 | `desk_monroe` engraving, 1823, EUROPE / THE AMERICAS line | 6 | desk | "Back in 1823" ... "the Americas." 0.48-6.32 | 5.8 s | `pv2_desk` | B |
| 41 | `t_monroe_doctrine` | 6 | term | "That warning is called" ... "Monroe Doctrine." 6.64-8.84 | 2.2 s | `terms_ep4` | C |
| 42 | `ex_venezuela` three grey warship cards close on Venezuela, DEC 1902 | 6 | map | "By 1904, Roosevelt worried" ... "decide to stay." 9.08-15.60 | 6.5 s | `ex_maps4.py` | A |
| 43 | `q_tr_police` POLICE, whistle (draft 2: the narrator reads it, no V, no Translation) | 6 | quote | "So Roosevelt told Congress" ... "police power."" 15.88-25.58 | 9.7 s | `qv2` | C |
| 44 | `ex_corollary` the Roosevelt Corollary sequence: MONROE DOCTRINE card + COROLLARY clip, the arrow flips, EUROPE, KEEP OUT → AMERICA, COMING IN | 6 | map | "A rule that follows" ... "America, coming in."" 25.88-38.00 | 12.1 s | `ex_maps4.py` | A |
| 45 | `q_tr_boa` the round boa (+ frame naming the DR) | 6 | quote | frame "The first test" ... "take it over." 38.24-45.90, then V (~8.4 s) | 7.7 + 8.4 s | `qv2` | C |
| 46 | `ex_customs_house` the Judge cartoon print, then the customs-house diagram: ships → port house → taxes; the U.S. receiver takes the till; 55% to creditors / 45% to the government | 6 | diagram | "Roosevelt didn't." ... "government's money." 46.82-56.90 | 10.1 s | `ex_diag4.py` | A |
| 47 | `ex_fleet_route` the Great White Fleet round the globe (after SET 6b), stop in Japan, Magellan | 6 | map | "To reach the Pacific" ... "still no canal." 69.78-76.48 | 6.7 s | `ex_maps4.py` (world sheet) | A |
| 48 | `q_tr_fleet` FLEET, white ships (draft 2: a 7-word frame before it, no Translation) | 6 | quote | frame "Years later, Roosevelt wrote" ... "about the voyage." 76.80-78.98, then V (~9.2 s) | 2.2 + 9.2 s | `qv2` | C |
| 49 | `sub_mid` the subscribe graphic | 6 | brand | its own take `sub_mid.wav` 0.48-5.56 (after ch 6) | 5.1 s | ep3 `sub_button.py` port | C |
| 50 | `desk_taft` Taft cutout, GOVERNOR OF THE PHILIPPINES, 1901 | 7 | desk | "The next president" ... "of the Philippines." 0.50-5.00 | 4.5 s | `pv2_desk` | B |
| 51 | `ex_dollars_flow` dollar cards New York → capitals; INVESTMENT strip; they land as rail / crane / bank icons, INFRASTRUCTURE strip | 7 | map | "Taft thought money" ... "pay their debts." 5.32-19.28 | 14.0 s | `ex_maps4.py` | A |
| 52 | `q_taft_dollars` DOLLARS / BULLETS (narrator reads it) | 7 | quote | "Taft told Congress" ... "Dollar Diplomacy." 19.62-26.52 | 6.9 s | `qv2` | C |
| 53 | `ex_nicaragua` Nicaragua between Honduras and Costa Rica, Zelaya bubble, BROWN BROTHERS loan card, CUSTOMS COLLECTED BY AN AMERICAN | 7 | map | "Nicaragua, in Central America" ... "loans were repaid." 26.78-42.04 | 15.3 s | `ex_maps4.py` + bubble | A |
| 54 | `cap_nicaragua` lower third DOLLAR DIPLOMACY / Nicaragua, 1912 / over 2,000 | 7 | overlay | free, after "Marines and sailors landed." | ≈4.5 s | `overlays_ep4.py` | C |
| 55 | `desk_butler` young Butler, MAJOR, U.S. MARINES; UNTIL 1933 | 7 | desk | "One of their officers" ... "until 1933." 48.92-56.94 | 8.0 s | `pv2_desk` | B |
| 56 | `desk_wilson` Wilson cutout (act → black), PRESIDENT, 1913 | 8 | desk | "Woodrow Wilson became" ... "Moral Diplomacy." 0.46-13.04 | 12.6 s | `pv2_desk` | B |
| 57 | `q_wilson_foot` FOOT (+ frame, Translation) | 8 | quote | frame "That fall, Wilson" ... "Mobile, Alabama." 13.26-16.12, V (~5.6 s), "Translation: no more" ... "by force." 16.92-19.54 | 2.9 + 5.6 + 2.6 s | `qv2` | C |
| 58 | `cap_six_months` SIX MONTHS LATER on SET 8 | 8 | overlay | free (hard cut, 1.5 s, no music) | ~2.5 s | `overlays_ep4.py` | C |
| 59 | `ex_mexico_huerta` Mexico below the border, Huerta bubble, TOOK POWER, FEB 1913 | 8 | map | "Mexico, the country" ... "was murdered." 19.90-32.10 | 12.2 s | `ex_maps4.py` + bubble | A |
| 60 | `t_coup` | 8 | term | "took power by force," ... "called a coup," 27.40-29.70 (**inside #59**: drawn on the map as a term strip by default, so no cut-away mid-sentence) | 2.3 s | `terms_ep4` | C |
| 61 | `desk_recognize` card stack, U.S.: NO slides out | 8 | desk | "Many countries accepted" ... "hadn't been elected." 32.42-37.52 | 5.1 s | `pv2_desk` | B |
| 62 | `ex_tampico_veracruz` Tampico pin, ARRESTED / RELEASED, 21-GUN SALUTE, troops to Veracruz, the *Ypiranga* card | 8 | map | "In April of 1914" ... "about to land." 37.78-48.32 | 10.5 s | `ex_maps4.py` | A |
| 63 | `ex_veracruz_counters` two counters, 17 / 150+, HUERTA OUT, JULY 1914 | 8 | diagram | "Seventeen Americans" ... "forced out." 48.70-54.52 | 5.8 s | `ex_diag4.py` | A |
| 64 | `desk_villa` Villa cutout, COLUMBUS, MARCH 9, 1916, the post office print | 8 | desk | "In 1916, a Mexican" ... "eighteen Americans." 54.78-63.10 | 8.3 s | `pv2_desk` | B |
| 65 | `ex_every_pin` the occupations timeline map: Veracruz 1914, Haiti 1915-34, DR 1916-24, Pershing 1916-17, Cuba 1917, Nicaragua 1912-33, a bar per country on a 1910-1935 timeline | 8 | map | "If you're keeping count" ... "in Nicaragua." 72.38-84.14 | 11.8 s | `ex_maps4.py` | A |
| 66 | `t_intervention` | 8 | term | "Stepping into another" ... "called intervention." 84.50-88.02 | 3.5 s | `terms_ep4` | C |
| 67 | `ex_three_columns` three columns under TR / Taft / Wilson, Wilson's pins bigger and longest | 8 | diagram | "Roosevelt and Taft had" ... "lasted longer." 88.28-93.04 | 4.8 s | `ex_diag4.py` | A |
| 68 | `ex_hispaniola` Hispaniola, Haiti west third, the DR east, 1804 | 9 | map | "Haiti is the second-oldest" ... "in 1804." 0.48-9.56 | 9.1 s | `ex_maps4.py` | A |
| 69 | `desk_july1915` JULY 1915, flat palace gates, closed, no figures | 9 | desk | "In July of 1915" ... "the same day." 9.86-18.00 | 8.1 s | `pv2_svg` | B |
| 70 | `desk_haiti_treaty` the treaty card: CUSTOMS · FINANCES · POLICE, SEPT 16, 1915 | 9 | desk | "By September" ... "nineteen years." 26.48-36.88 | 10.4 s | `decl_v2` cards | B |
| 71 | `decl_he_has` the grievance + Translation | 10 | decl | "The Declaration of Independence" ... "stood up to him." 0.48-16.30 | 15.8 s | `decl_v2` | C |
| 72 | `desk_constitution` draft constitution card, FOREIGNERS MAY OWN LAND, DRAFTED IN WASHINGTON | 10 | desk | "The room at the start" ... "their own." 16.52-30.42 | 13.9 s | `decl_v2` cards | B |
| 73 | `desk_butler_order` older Butler, COMMANDER, HAITIAN GENDARMERIE, Dartiguenave | 10 | desk | "The officer who walked" ... "thirteen years." 30.64-43.28 | 12.6 s | `pv2_desk` | B |
| 74 | `decl_we_have` "He has" struck, "We have" in teal, push into SET 11 | 10 | decl | "That was what a king" ... "to a republic." 43.68-48.84 | 5.2 s | `decl_v2` | C |
| 75 | `decl_mark3` the circle, 2 s silence | 10 | decl | free | 2.3 s + 2 s | `decl_v2` | C |
| 76 | `desk_peralte` Péralte cutout, quiet grid | 11 | desk | "Charlemagne Péralte was" ... "revolt against it." 0.50-12.82 | 12.3 s | `pv2_desk` | B |
| 77 | `q_peralte` the 1919 letter as a vector page, English lines build (3 takes) | 11 | quote | frame "In 1919, while world" ... "letter with him." 13.02-23.60, then 3 V (~6.4 + 3.2 + 10.0 s) | 10.6 + 19.6 s | `qv2` / `decl_v2` | C |
| 78 | `comic_peralte` two panels, shadows and aftermath, ambient motion | 11 | comic | "In the fall of 1919" ... "the occupation." 24.40-41.72 | 17.3 s | ep3 `pv2_comic_*` port | B |
| 79 | `desk_presidents_return` the three cutouts, tabs flip | 12 | desk | "Theodore Roosevelt promised" ... "either of them." 5.96-20.42 | 14.5 s | `pv2_desk` | B |
| 80 | `badges_return4` the four Ep 1 badges light as policies | 12 | diagram | "Each of them gave" ... "didn't get a vote." 20.68-29.62 | 8.9 s | ep3 `badges_v2.py` port | A |
| 81 | `q_butler` older Butler, *Common Sense* card, RACKETEER | 12 | quote | frame "Smedley Butler, the Marine" ... "own career." 29.98-37.14, then V (~11.6 s) | 7.2 + 11.6 s | `qv2` | C |
| 82 | `t_racketeer` | 12 | term | "A racketeer is" ... "for protection." 38.04-41.32 | 3.3 s | `terms_ep4` | C |
| 83 | `decl_answer` the circle, then back to the locks | 12 | decl | "So, betrayal or" ... "become the reason." 41.62-48.82 | 7.2 s | `decl_v2` | C |
| 84 | `ledger4` row 4 writes in, then all four rows, 4 s | 12 | decl | "Every episode of this" ... "answered back." 49.04-64.54 | 15.5 s | ep3 ledger port | C |
| 85 | `desk_fourteen_points` Point V lit, Péralte's letter beside it | 12 | desk | "The words Péralte quoted" ... "Germany's colonies." 73.22-87.34 | 14.1 s | `decl_v2` cards | B |
| 86 | `decl_final` the consent line, no narration | 12 | decl | free, 4 s | 4 s | `decl_v2` | C |
| 87 | `endscreen` | 13 | brand | "Thanks for watching" ... "next time." 0.46-6.52 | 6.1 s | `brand_beats.py` | C |
| 88 | `tags` place/date tags on the first frame of each new 3D place | 1-12 | overlay | ~10 tags | ~3 s each | `overlays_ep4.py` | C |

**Count: 88 pieces** = A 24 (19 maps + 5 diagrams, incl. the optional `ex_locks`) · B 22 (21 desk + 1 comic) · C 42 (12
quotes, 6 terms, 10 decl, 6 brand-type incl. breaks, 8 overlay-type incl. tags).

**Terms drawn inside maps (A), no separate C card:** ISTHMUS (#25), COROLLARY (#44), CUSTOMS HOUSES (#46), INVESTMENT and
INFRASTRUCTURE (#51). Each is a term strip in the C term-card style on the map, held for its read time. C makes the
full-frame cards: diplomacy, protectorate, Monroe Doctrine, coup, intervention, racketeer.

---

## 2. The map and diagram designs (owner A)

All on the series sheet (Ep 2/3 `ex_maps` look: dark sea with paper grain, bone land, graticule, IM Fell sea lettering,
checkered neatline, teal frame), the Ep 3 Caribbean sea art reused (`../ep3/build/carib_sea_*.png`), glide camera with a
slow drift so holds never freeze. Coastlines are the series' Natural Earth 1:50m land already on disk; country borders,
the canal line and the Zone are **drawn by hand** (no new downloads, no elevation data).

- **#6 ex_teller** — wide on the hemisphere (Gulf, Caribbean, Florida to Venezuela). Cuba and Puerto Rico light coral; a
  vector card slides in: TELLER AMENDMENT, 1898, the line "leave the government and control … to its people" highlighted.
  *Why here:* Cuba sits 90 miles off Florida, in the mouth of the Gulf.
- **#8 ex_series_pullback** — the same sheet pulls back (dissolve to the series Pacific sheet) to show Hawaiʻi and the
  Philippines faintly lit (Eps 1-3 pins), the Caribbean in front.
- **#11 ex_cuba_90** — dive to the Florida Strait; a teal measured line Key West → Havana: 90 MILES; the army's flag
  card 1899-1902.
- **#17 ex_guantanamo** — a pin on Cuba's south-east coast, a small print of the 1898 Camp McCalla photo behind the card
  (photo behind), card STILL THERE. *Why here:* a deep, sheltered bay on the Windward Passage, the sea road to Panama.
- **#18 ex_puerto_rico** — the camera slides east; PR fills coral; cards GOVERNOR: APPOINTED IN WASHINGTON, then 1917: U.S.
  CITIZENS · NO VOTE FOR PRESIDENT.
- **#22 ex_canal_wants** — the Americas, North and South; the *Oregon* card (ship silhouette) at San Francisco, a coral
  flash at Cuba (WAR, 1898); a tape strip ROOSEVELT WANTS A CANAL over Central America with a dashed "?" line.
- **#23 ex_oregon_route** — after SET 1: the teal route draws SF → down the Pacific coast → the Strait of Magellan →
  up to Florida/Cuba, ship marker riding it, counter DAY 1 → 66 DAYS.
- **#24 ex_route_vs_horn** — two routes NY → SF: the long one round Cape Horn ABOUT 13,000 MILES (teal dashed), then a short
  line through Panama, the long one fades: ALMOST 8,000 MILES SHORTER.
- **#25 ex_panama_colombia** — tilt down to the isthmus (hand-drawn S-neck), Colombia warm grey, the grey runs up into
  Panama; ISTHMUS term strip with the neck outlined between "two seas" labels; card PART OF COLOMBIA; the Hay-Herrán
  vector card, stamp REJECTED, AUG 1903; a $10,000,000 tab.
- **#26 ex_nashville** — a gunboat card glides in off Colón: USS NASHVILLE, NOV 2; a burst: NOV 3, PANAMA DECLARES
  INDEPENDENCE.
- **#27 ex_panama_splits** — Panama's fill turns from grey to coral and a new border draws; RECOGNIZED BY THE U.S., NOV 6; a
  pen card (treaty, NOV 18) and a small French flag tab on "from a Frenchman".
- **#35 ex_islands_workers** — the eastern Caribbean; island cards BARBADOS, JAMAICA, MARTINIQUE, GUADELOUPE, TRINIDAD; from
  each, a stream of small dots flows along curved lines to the Zone; Barbados and Jamaica streams thickest.
- **#37 ex_deaths_5600** — not a map: a field of small markers (no figures, no bodies: small square tokens) filling row by row
  to 5,600, then four out of five turn coral; card ABOUT 5,600 DIED, 1904-1914; ABOUT 4 IN 5 FROM THE CARIBBEAN. Quiet, no
  bounce.
- **#38 ex_locks** — side-on cross-section, flat vector: Atlantic at sea level, three Gatún lock steps up to Gatún Lake (85
  FT ABOVE THE SEA), the Culebra Cut through the hills, Pedro Miguel (one step) and Miraflores (two steps) down to the
  Pacific. A small ship rides it, each chamber filling as it rises. Labels: GATÚN LOCKS · GATÚN LAKE · CULEBRA CUT · PEDRO
  MIGUEL · MIRAFLORES. Not in the script: an option for Ellis (see §5).
- **#39 ex_mahan_chain** — the series world sheet: Hawaiʻi, Guam, the Philippines light (Ep 3 stepping stones), then Puerto
  Rico and Guantánamo, then the canal draws and the two oceans join; the Admiral badge (Ep 1) in the corner.
- **#42 ex_venezuela** — Venezuela pale coral; three grey hatched warship cards (BRITAIN, GERMANY, ITALY) close on its ports;
  card DEC 1902, BLOCKADE; a "?" stays-anchor icon on "might decide to stay".
- **#44 ex_corollary** — the Roosevelt Corollary sequence on the Atlantic: the vertical line EUROPE | THE AMERICAS, arrow
  pointing east, MONROE DOCTRINE, 1823 card; COROLLARY term strip; a small card clips on + ROOSEVELT COROLLARY, 1904; "EUROPE,
  KEEP OUT" holds, then the arrow flips to point south into the Caribbean and the card reads "AMERICA, COMING IN".
- **#46 ex_customs_house** — opens on the Judge "Hands Off!" print (half a beat), then a flat diagram: a ship unloads crates at
  a port house labelled CUSTOMS HOUSE (term strip: the office at the port that collects taxes on goods coming in); coins flow
  to a till; a teal U.S. RECEIVER, 1905 card sits on the till; the coins split: most to the DR government card "MOST OF THE
  GOVERNMENT'S MONEY". [Exact split for the card is in FACTS; if not confirmed, no percentages are shown.]
- **#47 ex_fleet_route** — the world sheet: the route draws Hampton Roads → Trinidad → Rio → Magellan → San Francisco →
  Honolulu → Auckland → Sydney → Manila → Yokohama → Colombo → Suez → Gibraltar → home; a stop pin pulses at Japan; a
  wink at Magellan "STILL NO CANAL"; counter about 43,000 MILES, DEC 1907 - FEB 1909.
- **#51 ex_dollars_flow** — dollar cards fly from a New York bank card into Managua, Port-au-Prince, Santo Domingo,
  Tegucigalpa; INVESTMENT strip; where they land they flip into flat icons (rail, port crane, bank); INFRASTRUCTURE strip.
- **#53 ex_nicaragua** — Nicaragua (coral tint, diagonal hatch) between Honduras and Costa Rica; Zelaya's portrait bubble;
  the loan card BROWN BROTHERS & CO.; stamp CUSTOMS COLLECTED BY AN AMERICAN. *Why here:* the other canal route (Lake
  Nicaragua drawn).
- **#59 ex_mexico_huerta** — Mexico pale coral below the U.S. border; Huerta's bubble; TOOK POWER, FEB 1913; Mexico City pin.
- **#62 ex_tampico_veracruz** — Tampico pin: SAILORS ARRESTED, APRIL 9 · RELEASED, WITH AN APOLOGY; flag + DEMAND: A
  21-GUN SALUTE; a teal arrow down the Gulf coast to Veracruz; a cargo-ship card GERMAN GUNS FOR HUERTA.
- **#63 ex_veracruz_counters** — two counters side by side: AMERICANS KILLED 17 · MEXICANS KILLED 150+ (number cards only),
  then HUERTA FORCED OUT, JULY 1914.
- **#65 ex_every_pin** — the occupations timeline map. The Caribbean sheet with each pin lighting as it's named (Mexico x2:
  Veracruz 1914, Pershing 1916-17; Haiti 1915; Dominican Republic 1916; Cuba 1917; Nicaragua). Under the map a 1910-1935
  timeline: one bar per country (Nicaragua 1912-33, Haiti 1915-34, DR 1916-24, Veracruz 1914, Pershing 1916-17, Cuba
  1917-22), each bar in its country treatment.
- **#67 ex_three_columns** — three columns under small TR / Taft / Wilson cutouts (D), each with its intervention pins;
  Wilson's column the tallest, pins bigger, staying lit longest.
- **#68 ex_hispaniola** — the island, Haiti (coral, dots) the western third, the Dominican Republic (tint, lines) the rest;
  card 1804: INDEPENDENT. *Why here:* the Windward Passage between Cuba and Haiti, the sea road to the canal.
- **#80 badges_return4** — the Ep 1 badge cards over the three presidents' row (Admiral over a canal card, Businessman over
  a dollar card, Preacher over Wilson, "Scientist" over all three).

**Portrait bubbles on maps:** Zelaya (#53), Huerta (#59); TR/Taft/Wilson small cutouts in #67. They read
`ep4/img/portraits/<name>_duo.png` (agent D) and fall back to a placeholder disc with the name until the file exists.

---

## 3. Portrait list for agent D (duotone cutouts → `ep4/img/portraits/<name>_duo.png`)

| Name (file key) | Who | Chapters | Archival photo (`img/archival/`) | Used by |
|---|---|---|---|---|
| `roosevelt` | Theodore Roosevelt, c. 1904 | 2, 4, 8, 12 | `ch02_theodore_roosevelt_pach_1904.jpg` | B #7, 19, 79; A #67; C #21/32/43/45/48 |
| `taft` | William Howard Taft, 1909 | 2, 7, 8, 12 | `ch02_william_howard_taft_1909.jpg` | B #7, 50, 79; A #67 |
| `wilson` | Woodrow Wilson, 1912 | 1?, 2, 8, 12 | `ch02_woodrow_wilson_pach_1912.jpg` | B #7, 56, 79; A #67; C #1/57 |
| `platt` | Orville H. Platt, 1902 | 3 | `ch03_orville_platt_1902.jpg` | B #12 |
| `bunau_varilla` | Philippe Bunau-Varilla, 1903-04 | 4 | `ch04_bunau_varilla_minister_of_panama_1903.jpg` (book frontispiece; crop the figure) | B #28, C #29 |
| `hay` (optional) | John Hay, 1903 | 4 | `ch04_hay_and_bunau_varilla_state_dept_nov13_1903.jpg` (left figure; dark halftone) | B #30 |
| `monroe` | James Monroe (engraving, 1817) | 6 | `ch05_james_monroe_engraving_1817.jpg` | B #40 |
| `zelaya` | José Santos Zelaya (1913, in exile) | 7 | `ch06_jose_santos_zelaya_1913.jpg` (crop him from the escort) | A #53 bubble |
| `butler_young` | Smedley Butler, 1901 (captain, China) | 7 | `ch06_smedley_butler_captain_china_1901.jpg` (on horseback; crop to the upper body) or the 1914 Veracruz group (`ch07_butler_lejeune_marine_officers_veracruz_1914.jpg`, Maj. Butler) | B #55 |
| `huerta` | Victoriano Huerta, 1913 | 8 | `ch07_victoriano_huerta_1913.jpg` | A #59 bubble |
| `villa` | Pancho Villa, c. 1914 | 8 | `ch07_pancho_villa_bain_c1914.jpg` | B #64 |
| `dartiguenave` | Philippe Sudré Dartiguenave, c. 1915 | 10 | `ch08_president_dartiguenave_haiti_c1915.jpg` | B #73 |
| `butler_old` | Smedley Butler, brigadier general, 1927 | 10, 12 | `ch10_smedley_butler_brigadier_general_1927.jpg` | B #73, C #81 |
| `peralte` | Charlemagne Péralte (living portrait only) | 11, 12 | `ch09_charlemagne_peralte_portrait.jpg` | B #76, 85; C #77 |

No photo exists for Alfred Dottin: his card is type only.

---

## 4. Coverage (estimate)

Narration about 2,633 words ≈ 13:25 at the sped-up rate plus about 1:30 of testimony. 3D (PLAN_EP4 sets 1-11 + 6b) about
5:00-5:45. The table above puts about 9:30 of narrated time in 2D. Silent 2D inserts (#15, 29, 31, 54, 58, 75, 86, optional
#38) add about 25 s. **Re-run `tools/plan_slots4.py` once the chapters are recorded** and re-check every slot.

**Known overlaps to settle (3D vs 2D):**
1. Ch 4 SET 1 (*Oregon*) and #23: SET 1 plays under "the Navy needed the battleship *Oregon*…" and the map takes "With no
   shortcut…" (script order). If SET 1 is trimmed to 20 s it needs free time (a deliberate breath) or to start under #22's
   last line.
2. Ch 5 SET 6 (locks) vs the optional #38 cross-section.
3. Ch 6 SET 6b → SET 1 dissolve and #47: the map takes "The fleet stopped…"; SET 6b plays ~6 s free before "Roosevelt's big
   stick…" (script).
4. Ch 8 SET 8 under "Seventeen Americans…" (script) vs #63 counters: proposal: counters as an overlay on SET 8 (A renders
   alpha) or SET 8 first 2 s then the counters.

---

## 5. Owners and size

| Owner | Pieces | Rough size |
|---|---|---|
| **A, maps and diagrams** | #6, 8, 11, 17, 18, 22-27, 35, 37, 38, 39, 42, 44, 46, 47, 51, 53, 59, 62, 63, 65, 67, 68, 80 (29 incl. sub-beats) | ~250 s. Kit: `tools/ex_style4.py` (shared), `tools/ex_maps4.py` (Caribbean sheet, Americas sheet, world sheet, hand-drawn borders/Zone, country treatments, bubbles), `tools/ex_diag4.py` (deaths field, locks, customs house, counters, columns) |
| **B, desk** | #7, 9, 12, 13, 14, 19, 28, 30, 33, 34, 40, 50, 55, 56, 61, 64, 69, 70, 72, 73, 76, 78, 79, 85 | ~280 s, most of the real images and vector document cards, the comic |
| **C, quotes, terms, decl, overlays, brand** | #1-5, 10, 15, 16, 20, 21, 29, 31, 32, 36, 41, 43, 45, 48, 49, 52, 54, 57, 58, 60, 66, 71, 74, 75, 77, 81-84, 86-88 | ~300 s incl. testimony; the testimony cards wait for the takes |
| **D, portraits** | §3 list (13 + Hay optional) | feeds A/B/C |

**Open questions for Ellis:**
1. The country treatments above (coral family + hatches; Colombia grey).
2. Act colourways: orange ch 1-6, black ch 7-10 (or from ch 8), teal ch 11-12.
3. The canal-locks cross-section (#38): not in the script. Keep it as a ~7 s silent insert before SET 6, or drop it?
4. Ch 8 counters (#63): overlay on SET 8, or full-frame 2D?
5. Terms inside maps (isthmus, corollary, customs houses, investment, infrastructure) instead of separate term cards: OK?

---

## 6. Owner A status (Dec 4, built on the ESTIMATED timings)

**Tools (all in `tools/`):**
- `ex_style4.py`: the shared style module (palette + COUNTRY treatments, `Words4` with the script-estimate fallback,
  `slot4`, `stage4`, `out_dir`, `no_d`, `portrait()`, `retarget`, `contact_sheet`; Ep 3 names aliased).
- `plan_slots4.py`: reprints every slot in §1 from the real or estimated words.
- `ex_maps4.py`: the map kit (`Sheet` over any window, `carib_sheet` / `americas_sheet` / `world_sheet`, hand-drawn
  borders, `cfill`, `bubble` with the agent D hook, `finish4`).
- `ex_maps_a4.py` + `ex_maps_b4.py`: the 22 map pieces (`python -X utf8 tools/ex_maps_b4.py <piece>|all [--test]`).
- `ex_diag4.py`: the 6 diagrams (`python -X utf8 tools/ex_diag4.py <piece>|all [--test]`).
- `maps_contact4.py`: rebuilds `C:\15minhistory_renders\ep4\renders\2d\maps_contact.jpg`.

**Renders:** `C:\15minhistory_renders\ep4\renders\2d\map\<piece>.mp4` and `...\2d\diagram\<piece>.mp4`, each with
`<piece>_contact.jpg` and `stills\`. Audio is a silent track while the chapter is unrecorded (`finish4` lays the real
narration once `public/audio/chNN_*.words.json` exists). **After recording, re-run `ex_maps_b4.py all` and
`ex_diag4.py all`**: every beat moves with the real words. Log: `build/logs/owner_a.log`.

**Portrait bubbles** (`zelaya`, `huerta`, and `roosevelt` / `taft` / `wilson` in `ex_three_columns`) show a "PORTRAIT TO
COME" placeholder until agent D's `img/portraits/<name>_duo.png` exist; re-render those three pieces then.

### RESUME POINT (owner A, hard stop 22:00 UTC Dec 4)

**What happened at the end:** script **draft 2** (`script/SCRIPT.md`, Dec 4 16:26 local) replaced draft 1 while the
renders ran. The slots in §1 are **draft-1 estimates** and most pieces' word anchors no longer match draft 2's wording.
The tools are fine; only the anchor phrases in each `b_<piece>()` need updating.

**Rendered finals (draft-1/2 timing, silent track):** `ex_teller` (draft 1), and whichever of `ex_corollary`,
`ex_panama_splits`, `ex_oregon_route`, `ex_locks` finished before the stop (check `build/logs/owner_a.log`).
**Every other piece has approved-look test stills only** (`build/<piece>/test/`, all in `maps_contact.jpg` marked TEST).

**Next session, in order:**
1. `python -X utf8 tools/plan_slots4.py`: update the PIECES phrases to draft 2 (or the recorded words), then refresh §1's
   slot column.
2. Build check: `python -X utf8 -c "import ex_maps_b4 as B, ex_diag4 as D; [f() for f in list(B.PIECES.values())+list(D.PIECES.values())]"`
   from `tools/`; every `KeyError: '<phrase>'` names a word anchor to re-point to the draft-2 sentence. At the stop these
   still BUILD: ex_series_pullback, ex_cuba_90, ex_oregon_route, ex_panama_splits, ex_mahan_chain, ex_corollary (fixed),
   ex_locks, ex_veracruz_counters, ex_three_columns. The rest need anchors (`ex_teller` too, re-render it).
3. Render: `python -X utf8 tools/ex_maps_b4.py all` and `tools/ex_diag4.py all` (~3-4 min a piece at 4 Chromium
   chunks while other agents render; ~1.5-2 h for all 28). Run two or three jobs in parallel.
4. `python -X utf8 tools/maps_contact4.py`, look at it, then re-render the three bubble pieces when agent D's portraits land.

**Update 21:48 UTC:** draft 2 is now **recorded** (`public/audio/ch01..ch13_*.words.json` exist), so `Words4` already reads
real word times; nothing is estimated any more. Re-anchor the phrases to the recorded words (step 1-2 above), then
re-run `plan_slots4.py` for §1's real slots. `ex_oregon_route` was rendered on the real ch 4 audio: 10.31 s vs its
6.85 s slot (+3.5 s overrun: the "66 days / about 14,000 miles" cards need their reading time; trim the 14,000 card or
let it ride into SET 1's next shot). `ex_locks` is silent (free insert), 12.85 s.

### Owner A, Dec 7 session (draft 2 re-anchor, fixes, full render)

**Slots:** `plan_slots4.py` now carries draft 2's phrases for every piece (all owners) and prints real times; §1's slot and
length columns were rewritten from it (65 rows by script, the quote/free rows by hand). `sub_mid` is its own take.

**Re-anchored to draft 2 (picture follows the new words):**
- `ex_teller` "In 1898, before it went..." (the ABOUT 4 MONTHS tape is gone, not in the words).
- `ex_guantanamo` starts at "Cuba had become one" (t_protectorate keeps the sentence before).
- `ex_puerto_rico`: the GOVERNOR card is dropped (draft 2 doesn't say it); the 1917 citizens card lands on "Puerto Ricans became".
- `ex_oregon_route`: the ABOUT 14,000 MILES card is trimmed and 66 DAYS shows as the words land (was +3.5 s).
- `ex_route_vs_horn`: draft 2 has no words for it, so it is a **silent free insert** (7.4 s) between "sixty-six days." and
  "The best place to dig". Ellis may prefer to drop it (the cards only repeat Ep 4's canal point).
- `ex_panama_colombia`: PART OF COLOMBIA on "part of Colombia."; the Hay-Herrán card comes in on "The United States
  offered", REJECTED stamps under it on "said no".
- `ex_nashville` "That November, leaders..."; `ex_panama_splits` on "Panama signed a treaty".
- `ex_venezuela`: one sentence now; the warship cards come in on "European navies", DEBTS TO EUROPEAN BANKS on "collect
  debts", the strip reads VENEZUELA, DEC 1902 (the word "blockade" is no longer spoken).
- `ex_fleet_route` "To reach the Pacific...": Magellan on "around South America", San Francisco on "like the Oregon", the
  rest of the globe under "still no canal" (Japan a card on the route). 6 CONTINENTS and 43,000 MILES are gone.
- `ex_dollars_flow` to "pay their debts."; `ex_customs_house` from "Roosevelt didn't."; term gloss = the narration's
  ("the port offices that taxed goods coming in").
- `ex_nicaragua`: draft 2 doesn't name Zelaya; his bubble lands on "forced out its president", stamp FORCED OUT, 1909.
- `ex_mexico_huerta` to "was murdered."; the COUP term strip is drawn on the map ("called a coup," is mid-sentence).
- `ex_tampico_veracruz`: draft 2 cut the salute; the 21-GUN SALUTE and HUERTA: NO beats are dropped, ARRESTED and
  RELEASED, WITH AN APOLOGY stay.
- `ex_every_pin`, `ex_islands_workers`, `ex_hispaniola` (the DR is a plain label now), `ex_deaths_5600` (card: 4 IN 5
  WEREN'T WHITE · MOST FROM THE CARIBBEAN), `badges_return4` (no badge narration in draft 2: the four badges light on
  "order," / "prosperity," / "democracy." / "the people being protected", left to right; no POLICY stamps).

**Weak spots fixed:**
- Coasts: `ex_maps4.COAST_FIX` swaps the 1:50m run for a hand-drawn coast in two boxes (the Panama isthmus, both sides; the
  Mosquito Coast and Nicaragua's Pacific side with the Gulf of Fonseca). Close-up pieces also pass `coast=0.45` to
  `base_stage`, which thins the coastal water-lines (they swelled into blobs at 3x).
- World sheet: lat -75..84 and the seam at 95E, so it fills the frame top to bottom at zoom >= 0.93 (no desk above or
  below). Cameras on it: zoom >= 0.93, centre lon -115..-55. Small-scale sheets drop vertices under ~1.2 sheet px (the
  13.8 MB pages timed out in Chromium).
- Mexico's hatch: `COUNTRY['mexico']` has ink/lw/sp softeners (lighter, thinner, wider lines).
- Stamps get a cream backing so they read over hatches and cards; overlapping labels fixed in Venezuela (flags spread,
  the "stay?" tape moved), Nicaragua (loan card moved over the sea), the Philippines/Guantánamo/Puerto Rico labels.
- Portrait bubbles read the halftone cutouts (`<name>_ht.png`, agent D, Dec 7).

### RESUME POINT (owner A, Dec 7 night; cap 38% weekly; stopped at 36%)
- **Rendered (draft 2 audio): all 28 of 28.** Lengths and overruns are in `build/logs/owner_a.log` (use the latest line per
  piece). The contact sheet is rebuilt: `C:/15minhistory_renders/ep4/renders/2d/maps_contact.jpg` (56 stills).
- **Fixed tonight:**
  - The world-sheet TimeoutError: `base_stage` writes the land path once in `<defs>` and `<use>`s it.
  - Bubble clipPath is inlined per frame, so the halftone `_ht.png` portraits sit in circles.
  - Colombia's eastern border is hand-drawn.
  - ex_corollary: the RC tag clears THE AMERICAS, and ATLANTIC is no longer cut.
  - ex_dollars_flow: the INFRASTRUCTURE strip has moved to open sea.
  - ex_venezuela: both tapes are anchored at their right end, at x 1790, inside the safe frame.
- **Overruns over 2 s:** ex_every_pin +2.02, ex_mahan_chain +2.08 (borderline; trim the tail hold or let the edit absorb it).
- **Still weak, in priority order:**
  1. Sea lettering is cropped at the frame edges: MEXICO (cuba_90), CARIBBEAN SEA (hispaniola, also near the 1804
     strip), OCEAN/CARIB (nicaragua), "AN SEA" (puerto_rico). Fix by moving or omitting those `m.seas` entries.
  2. ex_hispaniola: the HAITI and DOMINICAN REPUBLIC labels sit tight together.
  3. ex_panama_colombia, ex_nashville and ex_panama_splits predate the Colombia border change. Re-rendering is optional.
  4. ex_route_vs_horn is a silent free insert (7.4 s). DECIDED Dec 12: Ellis keeps it.
- **Defaults used for the open questions:** tints and hatches, act colours, locks as a silent insert, the Veracruz counters
  as an overlay, terms drawn inside the maps (including the COUP strip in mexico_huerta).
