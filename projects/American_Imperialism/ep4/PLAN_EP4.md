# Ep 4 plan: decisions and the 3D scene list

Started Dec 3, 2026, from `HANDOFF_EP4.md`. Working title **America's Backyard** (Ellis picks the final title with the
thumbnail).

## Decisions (Ellis, Dec 3)

| Topic | Decision |
|---|---|
| Runtime | **About 15 min.** On the earlier episodes' ratio (Ep 2: 2,337 words became 15:31; Ep 3: 2,555 became 17:59), 15:00 finished is about 2,050 narration words plus about 200 of testimony. (Corrected Dec 3: an earlier note said 2,300-2,500, which is nearer 16:30-17:30.) Script draft 1 is 2,633 + 220, about 19:00; the cut menu is in `script/SCRIPT.md` |
| Extra room | Goes to **the canal workers' story** (gold and silver rolls, about 5,600 deaths, a West Indian worker's own words). The rest goes to breathing room and plainer explanation. Cuba 1906-09, more Mexico/Patton and the Dominican occupation stay at one line or out |
| Series answer | **A:** "So, betrayal or expression? [beat] In the Caribbean, both, and by now the ideals had become the reason." |
| Péralte's death photo | **A tasteful comic** (Ep 3 rule: shadows and aftermath, never the body). Only his living portrait is shown as a photo |
| Péralte's letter | **A testimony voice reads it in English** (our own literal translation of the 1919 French; Haitian-accented if a good voice exists). Ellis picks the voice from a reel |
| Ep 3 loose ends | The Ep 3 session finishes them. This session stays off the Ep 3 files |
| Git | The Ep 3 session commits when v7 is done; that branch gets merged into the Ep 4 branch before any 3D work. Script and Flow work don't need it |
| Fact-check | All nine script changes in `FACTS.md` apply (Wilson listed, not ranked; "racketeer for capitalism"; the "speak softly" split; and so on) |
| Narration speed | **Series voice (eleven_v4_turbo), sped up after recording with ffmpeg atempo 1.10** (Ellis, Dec 3: tests F 1.06 and G 1.10 both sounded good; 1.10 chosen for length). Speech only, pauses untouched, word timings rescaled (`tools/record_all.sh`, `VOICE_STRETCH=1.10`). Not used: the API speed setting (eleven_v4 ignores it), multilingual_v2 (Ellis: sounds bad), rubberband (reverby). Saves about 1:30 on the finished cut |
| Still open | Music direction (one Suno cue per chunk), the grid colourways per act, the final title |

## 3D scenes: proposal v1 (for Ellis's review)

**The bar:** Ep 3 had 57 3D shots and 4:58 of 3D across 10 set groups in 17:59. Ep 4 at about 15 min aims for **about
4:45-5:15 of 3D, about 45-50 shots, 11 set groups**, each one a *moment with an action that reads* (Ep 3: the bell rung,
the Kawit band, the coal handoff, the Senate vote), not an establishing plate. Every set gets look v2, card figures and the
ch 4-5 detail pass. One lighting idea per set, so they don't blur together.

| # | Ch | Place and date | What happens on screen (the action that reads) | Light | Est. | Shots | Tier |
|---|---|---|---|---|---|---|---|
| 1 | 4 | **Strait of Magellan, April 1898**, USS *Oregon* (moved from the cold open to ch 4 on Dec 3; trim to about 20 s) | Green water over the bow, the ship pitching under snow-streaked cliffs; cut below to the stokehold (Ep 3 kit), stokers feeding the fires; back up to a lookout in the spray; doorway into the route map | storm, slate and white spray | 35 s | 5 | A |
| 2 | 3 | **Havana, May 20, 1902**, Plaza de Armas, the governor's palace | U.S. flag lowered, Cuban flag raised, the crowd's hats go up; crane up over the rooftops to a U.S. warship still in the harbour (Ep 2 harbour set reused) | bright noon, flags in wind | 25 s | 3 | B |
| 3 | 4 | **Colón, night of Nov 3, 1903** | Colombian troops on the waterfront beside a train that won't carry them; the *Nashville*'s searchlight sweeps over them from offshore | night, one moving searchlight | 25 s | 3 | B |
| 4 | 4 | **Culebra Cut, about 1912** (hero) | A canyon cut in steps, steam shovels loading dirt trains, a distant dynamite blast, a slide; workers tiny against the scale | hot haze, red earth, dust | 35 s | 5 | A |
| 5 | 4 | **The pay car and the two towns** (the new canal workers' beat) | Two pay windows, GOLD and SILVER: a short line of white Americans, a long line of West Indian workers; then crowded silver-roll barracks against gold-roll bungalows with screened porches | late-day sidelight | 25 s | 3 | A |
| 6 | 4 + 10 | **Miraflores Locks**: Aug 15, 1914 and Dec 31, 1999 | SS *Ancon* rises in the chamber, electric "mules" tow, the gates swing; held in silence for the "two weeks after World War I" deadpan. **Reprise in ch 10:** same set at sunset in 1999, a modern ship passing, the U.S. flag lowered and Panama's raised | clean morning / sunset | 40 s | 5 | A |
| 6b | 5 (end) | **The Great White Fleet, Dec 1907 to Feb 1909** (hero; added Dec 3 at Ellis's request, about 30 s) | Hampton Roads, departure day: sixteen white battleships steam past in a single column, a salute fires from the presidential yacht (Roosevelt seen from behind on its deck, never his face), and the camera rises until the line of ships reaches the horizon. Dissolve to the same column in calm water in the Strait of Magellan, reusing set 1 (still no canal in 1908, an echo of the *Oregon*). The ships' route is then drawn around the globe on the series map. It closes Roosevelt's chapter: the fleet came home just before he left office, and that hands off to Taft | crisp winter sun, white hulls on grey-blue water; calm, clear light at Magellan | 30 s | 4 | A |
| 7 | 6 | **Corinto, Nicaragua, Aug 1912** | Marines and sailors come ashore by launch onto the long pier and board the train inland (Butler's battalion went to Managua by rail) | humid, volcano haze | 20 s | 3 | B |
| 8 | 7 | **Veracruz, April 21, 1914** | Boats pull for the waterfront under the warships, smoke rises from rooftops (fighting kept distant); the "SIX MONTHS LATER" hard cut lands here | overcast, smoke | 25 s | 3 | B |
| 9 | 7 | **Chihuahua desert, 1916** (hero) | Pershing's column: trucks and cavalry raise dust trails, a JN-3 drones overhead; ends on the lone biplane over empty desert for "never caught him" | heat shimmer, long lens | 35 s | 4 | A |
| 10 | 7 | **Port-au-Prince, July 28, 1915** | Dawn, Marines land at the wharf below a city climbing the hills | pink dawn | 20 s | 2 | B |
| 11 | 1 + 10 | **Haiti's legislative chamber, June 19, 1917** (the **cold open** since Dec 3, and the climax; about 45 s across both) | Push through the parchment into the chamber: gendarmes clear the members, a figure in the doorway (seen from behind) reads the decree, the doors swing shut, then the empty chamber with dust in the light through the shutters, held for the circled running cut and 2 s of silence | shutter light shafts | 30 s | 4 | A |
| | | | | | **5:45** | **44-49** | |

**If it has to be trimmed** (to about 5:00): sets 3 and 7 become 2D v2 pieces, and set 10 merges into set 11 as one Haiti set.

**Great White Fleet, to verify before the script locks:**
- departure from Hampton Roads on December 16, 1907, with Roosevelt reviewing from the presidential yacht *Mayflower*;
- 16 battleships, about 14,000 sailors;
- the passage through the Strait of Magellan (February 1908);
- the visits to Japan (October 1908);
- the return on February 22, 1909, and Roosevelt leaving office on March 4, 1909;
- the total distance (about 43,000 miles).

The fleet needs:
- a Flow side-view plate of a 1907 white-hulled battleship (Connecticut class);
- a sailor sprite set in 1907 whites, lining the rails.

**Kept in 2D on purpose:** the Péralte comic (ch 9), the Columbus raid aftermath (archival), the Dominican customs house
(the Judge cartoon and a vector piece), the Bunau-Varilla signing (desk: his cutout, the treaty as a vector card, a clock).

**Real people:** none of them modelled. Butler, Bunau-Varilla, Roosevelt and the others appear only as archival cutouts in 2D.
In 3D, anyone who stands for a real person is seen from behind or in silhouette.

**Reuse:** the Ep 2 Havana harbour, the Ep 3 stokehold and ship kit, look v2, the walk kits, `cards_hook.py`.

**New sprite sets (Flow, 7.5 heads tall, empty-hand cells for props):**
- U.S. sailors 1898 (the stokers can be reused)
- Cuban crowd 1902
- Colombian soldiers 1903
- West Indian canal workers and gold-roll foremen
- Marines and sailors 1912-17 (khaki, campaign hats)
- U.S. cavalry and truck crews 1916
- Haitian legislators and gendarmes 1917
- 1999 canal officials (distant)

Props held in hands: flag halyards, shovels, pay envelopes, rifles, the decree.

**Flow:** `flow/FLOW_PROMPT.md` predates the Ep 3 lessons and this list (it has passive plates with no people, and no pay car,
Havana square, chamber action or 1999). Rewrite it once this list is approved.
