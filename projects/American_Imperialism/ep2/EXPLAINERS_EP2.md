# Ep 2 explainers: the agreed designs (Ellis approved Nov 27, "I like it"; add an ordinary-Americans badge)

Look and rules: `tools/ex_style.py` (palette, reading time, safe frame, Ep 2 word timings). Ep 1 references:
`../ep1/tools/explainers.py`, `badges.py`, `vec_test.py`, `pacmap.py`, `vkit.py`; clips `../ep1/renders/tests/explainers.mp4`,
`badges.mp4`. Each explainer is one script `tools/ex_<name>.py` rendering 1920x1080 at the kit's FPS into
`build/ex_<name>/`, encoded to `D:/15minhistory_renders/projects/American_Imperialism/ep2/renders/explainers/ex_<name>.mp4`
with the chapter narration under it for review. Timings come from the narration words (`Words2('chNN_...')`), never typed
by hand.

**Colours:** TEAL = the United States (and explaining); CORAL = Cuba, the Philippines, Puerto Rico, Guam (the places);
SPAIN = faded ochre; ORANGE strips = labels and dates.
**Reading time:** every on-screen text stays fully visible at least `read_time(text)` s; definitions and key claims 4 s or
more. Run long rather than cut text early, and report any overrun against the narration slot.
**Visual quality:** this must look better than Ep 1, not merely match it: considered composition, depth on the desk
(soft shadows, slight parallax between layers), eased motion, no dead frames, a calm push on long holds. Flow plates are in
`flow/in/expl_*.png` where noted; use them as drawn objects on the desk (Ep 1 rule: never a raw full-screen AI plate).
**One map:** a single period-style Caribbean-and-Atlantic sheet (bone land on the dark sea, teal frame, as Ep 1's Pacific map),
built from Natural Earth land (`../ep1/assets/geo/ne_50m_land.geojson`) in one projection, reused by every flat map beat.

| # | Name | Ch | Slot | Owner |
|---|---|---|---|---|
| 1 | `title` THE SPANISH-AMERICAN WAR | 2 | ~9 s | A (maps) |
| 2 | `cuba_spain` Florida, 90 miles, Cuba, the line to Spain | 3 | ~8.5 s | A |
| 3 | `farms` fighters and farms, then reconcentration | 3 | ~13 s | A |
| 4 | `one_in_ten` at least 150,000 | 3 | ~7.5 s | B (diagrams) |
| 5 | `headline` yellow journalism grows; the Yellow Kid | 4 | ~14.5 s | B |
| 6 | `badges_why` who wanted the war (sugar, bases, ordinary Americans) | 5 | ~9 s | C (badges + 3D) |
| 7 | `pressure` Weyler home, HOME RULE OFFERED, riots, the ship sent | 5 | ~20 s | A |
| 8 | `two_cards` CEASE-FIRE ORDERED / INDEPENDENCE: NO; the Teller line | 6 | ~20.5 s | A |
| 9 | `maine` the bow cutaway and three stamps | 6 | ~22 s | B |
| 10 | `manila` 3D map swing to Manila Bay | 7 | ~18 s | C |
| 11 | `guam` the cruiser, the fort, the rowboat, hats off | 7 | ~12.5 s | A |
| 12 | `bars` IN BATTLE vs DISEASE | 7 | ~6 s | B |
| 13 | `two_accounts` Shafter and García across the gate | 8 | ~23 s | B |
| 14 | `paris` the table, four islands change colour, empty chairs | 8 | ~23 s | A |
| 15 | `badges_return` the badges light, a Cuban flag card unlit | 11 | ~22.5 s | C |
| 16 | `philippines` 3D map swing to the Philippines, the guarded town | 11 | ~7 s | C |

## The designs

1. **title** — an old map sheet, the name in a printed banner across the Caribbean. On "which makes it sound like a fight
   between two countries" the camera settles on SPANISH and AMERICAN; a small Cuban flag card sits off the banner's edge,
   cut by the frame. On "Cubans aren't in that name" it nudges in and is still left out.
2. **cuba_spain** — start on Florida; a dotted line with "90 MILES" carries to Cuba, which fills coral. On "ran it from
   across the Atlantic" a long ochre line pulls east to Spain; the camera follows far enough to feel the distance. Small pins
   "1868" and "1895" on the island.
3. **farms** — close map of the countryside: fighters = small coral dots in the hills, farms = roof icons. On "fed the
   fighters and hid them" thin food lines run from farms to dots. On "went after the families" the farms empty one by one,
   each roof dotting a line of people into a walled town; the lines to the fighters go dark. Few dots, big moves. Ends clean
   for the RECONCENTRATION term card (built separately).
4. **one_in_ten** — ten figure icons in a row; one turns grey on "one in every ten people on the island"; AT LEAST 150,000
   above. Plain and quiet, no death imagery; held a beat longer than needed.
5. **headline** — one front page, flat: a small true headline grows across three steps, bigger and blacker each time, to a
   full-page banner with a dramatic drawing (Flow plate `expl_frontpage_drawing.png`). No readable words in the headlines
   (bars), or only invented neutral ones. On "a cartoon kid in a yellow nightshirt" the Yellow Kid pops in at the corner
   (Flow plate `expl_yellow_kid.png`, after Outcault's public-domain 1896 character).
6. **badges_why** — Ep 1's pitch badges slide in over the map of Cuba: the Businessman lands on the sugar coast "SUGAR";
   the Admiral drops an anchor on the Caribbean "BASES"; NEW: an **ordinary Americans** badge (a newspaper reader, plain
   hat, in the badges' style) "HORROR AT THE CAMPS" on "A lot of ordinary Americans had a simpler reason". Then the slot ends
   (Roosevelt's desk photo follows as a desk piece).
7. **pressure** — on the Cuba map: Weyler's card slides off the island back toward Spain ("Spain called General Weyler
   home"); a card drops on Cuba: HOME RULE OFFERED, with the Spanish flag still over it; on "riots broke out in Havana" small
   sparks over Havana; on "McKinley sent a battleship" a small white ship icon heads for Havana (the cut then goes to the 3D
   harbor). Four beats so 20 s stays alive.
8. **two_cards** — two cards play on Spain's side like a hand: CEASE-FIRE ORDERED (face up), then INDEPENDENCE: NO (slapped
   down). On "Congress voted" the joint resolution of April 20 (a page; real scan to come, placeholder page for now): the
   camera travels to the fourth clause and "leave the government and control of the island to its people" lifts in coral.
9. **maine** — a clean side cutaway of the bow: coal bunker, the magazine wall beside it, the waterline (Flow reference
   `expl_maine_cutaway.png`, redrawn flat). On "the Navy said a mine" a mine shape appears under the hull, stamp 1898 MINE; on
   "a coal fire next to the ship's gunpowder" the bunker glows and heat spreads to the magazine, stamp 1976 ACCIDENT; on "could've
   been either" both drawings half-faded together, stamp 1998 EITHER; on "They went to war anyway" the stamps stay, the
   drawing dims. No blast, no bodies.
10. **manila** — the 3D tilted map (Ep 1's `blender/map3d.py` / `mapshots.py`, render repo): lifts off the Caribbean, swings
    west across the Pacific, the Philippines light coral, dives toward Manila Bay at dawn; Spain's ships go dark one by one on
    "in a single morning". A small date tag MAY 1, 1898.
11. **guam** — on the Pacific map, a small island zoom: one cruiser icon fires, a puff from the fort; a rowboat comes out; cut
    to the port official cards (`tests/lookdev/assets/sprites/c_port_off/`, pa2/pa3) in the boat, hats off; hold 1.5 s on "No one
    had told them there was a war". This is the gag: the hold matters more than the map.
12. **bars** — a short bar IN BATTLE (under 400), then one more than five times longer, DISEASE (over 2,000), which keeps
    growing past where you expect it to stop. One beat.
13. **two_accounts** — split frame, the gate down the middle: SHAFTER's traced portrait on the city side, GARCÍA's on the road
    side (photos in `img/archival/`). Each man's points appear under his card as said. Shafter: INVITED GARCÍA / GARCÍA REFUSED
    WHILE SPAIN'S OFFICIALS KEPT THEIR JOBS / INDEPENDENCE: NOT A GENERAL'S QUESTION. García: NEVER INVITED / THE REVENGE RUMOR:
    "TOO ABSURD TO BELIEVE". On "Both accounts agree on one thing" both columns fade; one line remains across the gate: THE CUBAN
    ARMY STAYED OUTSIDE. Evenly weighted.
14. **paris** — plan view of a long table, SPAIN and UNITED STATES chairs, a small map of the four islands on the table. Cuba,
    Puerto Rico, Guam, the Philippines change colour one at a time ochre to teal (Cuba striped teal: occupied, not annexed); a
    price tag $20,000,000 on the Philippines. On "There were no Cubans at the table in Paris" the camera pulls back: empty chairs
    along the sides labelled CUBA, PUERTO RICO, THE PHILIPPINES. The key image of the chapter.
15. **badges_return** — the badges from #6 on the dark desk, lighting one at a time as named: real horror at the camps (the
    ordinary-Americans badge), bases and markets (Admiral, Businessman), papers that wanted readers (a NEW newspaper badge), an
    explosion nobody understood (a NEW small *Maine* badge). On "weren't asked what should happen next" one Cuban flag card sits
    unlit at the end of the row. Must match Ep 1's badge rows exactly.
16. **philippines** — the same 3D swing as #10, slower, ending on a guarded town with a different flag on the tower (the
    countryside set's town shot with an American flag swapped in, `ep2/blender/countryside.py` in the render repo, CARDS=1); cut
    to the end screen on "American".
