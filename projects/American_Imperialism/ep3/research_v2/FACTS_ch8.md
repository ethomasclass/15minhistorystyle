# Ep 3 ch 8 scenes: staging facts (trenches, burned village, Igbaras convent)

Dec 1, 2026, scene agent CH8. Builds on `FACTS_testimony.md` (T1-T3, T7, T8, T13, T15, T16). Labels: **CONFIRMED** (two
sources or a primary), **SECONDARY** (one modern or derivative source), **UNCONFIRMED** (flag for Ellis), **STAGING**
(our choice, not a fact). Rules: no bodies, no violence on screen, no likeness of real people.

## A. The Filipino lines outside Manila, Feb 4-5, 1899

**A1. Where the lines ran.** CONFIRMED (secondary, consistent). The Filipino positions ringed Manila's suburbs: San Juan del
Monte, Santa Ana, San Pedro Macati, Santa Mesa, La Loma (the cemetery ridge north) and, beyond, Caloocan. A signal gun was
reported fired from "Blockhouse No. 7" (the numbered Spanish wooden blockhouses on the old defence line).
- https://en.wikipedia.org/wiki/Battle_of_Manila_(1899); https://opinion.inquirer.net/?p=149406 (NYT 1899 quoted).
- **Staging use:** the trench line runs along the edge of a bamboo thicket above rice paddies, a weathered wooden
  blockhouse on a stone footing to one side, a far church tower (Santa Ana) in haze.

**A2. What the ground was like.** CONFIRMED (1899 press). US troops "advanced over rice fields and through dense undergrowth
and bamboo thickets, in which the enemy had constructed intrenchments", taking San Juan del Monte and Santa Ana.
- https://paperspast.natlib.govt.nz/newspapers/CHP18990207.2.27.1 (cable report, Feb 7, 1899).
- **Staging use:** paddy dikes, bamboo clumps, low earth parapets; dry season (February), so paddies stubbled and cracked,
  not flooded. Grey morning, smoke from burned huts and the guns drifting low.

**A3. The Santa Ana trench was circular.** CONFIRMED (Signal Corps caption, via FACTS_testimony T16): "the trench was
circular, and the picture shows but a small portion." Lafayette College record, https://exhibits.lafayette.edu/s/museumstudies/item/38203
- **Staging use:** a gently curving trench, so the camera looking along it loses its end round the bend (no end in sight).
  We never show the photograph's content.

**A4. Filipino soldiers' dress.** CONFIRMED (secondary). The Philippine Republican Army's uniform was the rayadillo (blue-white
pinstripe); soldiers and junior officers wore **straw hats**; many in the lines wore ordinary clothes.
https://en.wikipedia.org/wiki/Philippine_Republican_Army ; https://agmohio.com/LRPhilippine_Republic_Uniforms.htm
- **Staging use:** the abandoned objects: wide flat-crowned woven straw hats (some with a rayadillo-blue band), a split
  bamboo water tube, a woven buri sack, a broken bamboo ladder, scattered brass cartridge cases. No weapons left lying
  (reads as battlefield clutter / bodies nearby), no blood, no cloth bundles that could read as a body.

**A5. Kansas at Caloocan.** CONFIRMED. The 20th Kansas fought on the northern line and "was the first to enter Caloocan on
February 10." https://spanamwar.com/20thkansashistory.htm ; NHHC glass slide "20th Kansas Volunteer Infantry at the Battle
of Caloocan", https://history.navy.mil/our-collections/photography/wars-and-events/spanish-american-war/spanish-american-war-in-glass/20th-kansas-volunteer-infantry-at-the-battle-of-caloocan.html
- Conley's letter is not dated to a place (FACTS_testimony T13: newspaper and date UNRESOLVED). **Staging use:** a generic
  "line outside Manila", not labelled Santa Ana or Caloocan on screen. Otis's cable is Feb 7 (received), so the "morning
  after" plate is Feb 5-6.

## B. The volunteers' campaign dress, 1899

**B1. Rifle: the trapdoor Springfield.** CONFIRMED. Volunteers got the .45-70 Springfield (black powder); regulars the Krag.
https://www.americanrifleman.org/articles/2018/2/13/guns-of-the-spanish-american-war-1898 ;
https://www.ksgenweb.org/archives/dickinson/bios/footnote.htm . Some volunteers (2nd Oregon) got Krags in spring 1899.
- **Staging use:** long single-shot rifle, wooden full stock, no magazine box on the side.

**B2. Shirt, hat, leggings.** CONFIRMED in outline, details SECONDARY. Heavy blue flannel shirt (2nd Oregon issue), the
drab M1889 campaign (slouch) hat, canvas leggings, a blanket roll over the shoulder, the Mills canvas cartridge belt.
https://www.oregonhistoryproject.org/articles/historical-records/second-oregon-crosses-river-in-philippines-1899 ;
https://nationalinterest.org/node/185386
- **Trousers UNCONFIRMED** for the 20th Kansas in Feb 1899: sky-blue kersey (regulation) or locally made khaki/brown. The
  Funston studio portrait (Kansas Memory) is an officer.
- **c_us_inf fits:** blue flannel shirt, sky-blue trousers, campaign hat, canvas leggings, blanket roll, Springfield-type
  rifle. Seen small in grey smoke, the trouser colour won't read. **Use c_us_inf** for 1899; make its v3 kit as `us_vol99`.

**B3. Panay, Nov 1900.** The men at Igbaras were the 26th U.S. Volunteers and a detachment of the 18th Infantry (mounted:
"went to his saddle", Riley, FACTS_testimony T1). By late 1900 khaki trousers with the blue shirt were usual.
- **Staging use:** the guards at the convent are **c_us_c9** (blue shirt, khaki trousers, campaign hat, 1901): the right
  look. Two saddled horses at a rail by the convent.

## C. The burned village

**C1. The burning orders and their result.** CONFIRMED (FACTS_testimony T3, T8): Hughes, "They usually burned the village",
"every one of them"; Igbaras "fired between eight and nine in the morning and by twelve was entirely destroyed".
- **C2. How a nipa town burns.** SECONDARY / general knowledge: bamboo, nipa and cogon thatch burn completely; what stands
  after is the **hardwood corner posts (harigue)**, charred, some leaning, the stone church and convent (lime-and-coral
  stone walls), stone stairs and wells. Stone church roofs of the time were often timber-framed tile or nipa: a fire can
  bring the roof down and blacken the wall above each window while the walls stand.
- **Staging use (V2):** the V1 view exactly, then: every hut gone to a rectangle of grey ash with 4-9 black posts (some
  snapped at different heights), stone house-steps left, a scorched fence line of stubs, banana plants brown and drooping,
  palm fronds singed to a brown crown, the church walls whole but **soot streaks above every opening and the roof half
  fallen in** (rafters showing), bell tower standing. Thin white smoke threads from three or four ash heaps. A cooking pot
  and an upturned rice mortar (lusong) are the only domestic things. No people, no animals except a far bird.

**C3. Render repo check:** `ep2/blender/ph_town.py` has **no burned variant** (switches: WAR, STOCKADE, TOWER, LOOK
day/morning/evening; four cooking-fire smokes). A `BURNED=1` switch is needed (Blender queue; see ch8_SHOTS). Ch 12's
"Samar burned town" can reuse the same switch.

## D. Igbaras, Panay, Nov 27, 1900

**D1. The setting was the convent.** CONFIRMED (1902 press reports of Riley's testimony): Riley "was present in the convent at
Igbaras November 27, 1900, when the 'water cure' was administered to the presidente"; the presidente was "escorted to the
convent". Harrison Press-Journal (Neb.), Apr 17, 1902, https://nebnewspapers.unl.edu/lccn/2018270202/1902-04-17/ed-1/seq-5/ocr/ ;
Asheville Times, Apr 18, 1902, https://newspapers.digitalnc.org/lccn/sn84020684/1902-04-18/ed-1/seq-1/
- Riley (sworn): "Don't take him inside. Right here is good enough" (FACTS_testimony T1): the second round was outside,
  at the tank. A 1902 Utah report of testimony puts a prisoner "in a convent corridor" under a ~100-gallon tank (town not
  named in the excerpt): https://newspapers.lib.utah.edu/details?id=4085773 (not read; 418).
- **Correction to the launch prompt:** not a "town hall" (tribunal) but the **convent (convento)** beside the church. The
  script's "a stone town hall" should read "a stone convent" in the SET note.

**D2. The Igbaras convent.** SECONDARY. The church (St. John the Baptist) and "the biggest convent in Panay" were built of
limestone in 1872-78 (Fr. Celestino Fernández); both destroyed later (1948 earthquake / floods); ruins remain.
https://igbarasismyhometown.blogspot.com/2022/05/igbaras-church-and-its-altar.html ; https://gcatholic.org/churches/asia-east/64616
- No 1900 photograph found. **Staging use:** a long two-storey convento in the Panay type: thick whitewashed limestone ground
  floor with arched openings and an arcade (the "corridor"), timber upper storey with sliding capiz windows under a tiled
  roof, beside a coral-stone church front. The tank: a timber cask-shaped or square plank tank (~100 gallons, about 0.8 m
  across) on a four-post timber stand about 2 m high, a pipe and faucet below, under the arcade's end (rain-fed from the
  roof gutter, STAGING).

**D3. Time of day: UNCONFIRMED vs the script.** Riley's letter: "Arriving at Igbaras at daylight, we found everything
peaceful"; the questioning followed, so the water cure was by day. The burning: Smith says morning; McDonald says "that
night". The script asks for night. **STAGING proposal:** the blue hour before dawn with lanterns still lit (keeps the
script's lantern stillness, avoids claiming a night-time act). Ellis to choose; the Blender set does both (LOOK=night|dawn).
- Also flag: the letter is dated Nov 25 but the testimony gives Nov 27 for the event (one of the two is wrong in the
  reprint). Not on screen.

**D4. Who was there.** CONFIRMED (T1): men of the 18th Infantry under Capt. Edwin Glenn, Lt. Conger, contract surgeon Lyons;
Riley's company of the 26th Volunteers. **Staging use:** figures far off and unidentifiable: two sentries at the arcade, one
seated on the steps, a lantern; nobody near the tank. Nothing shown.

## Open
- 20th Kansas trouser colour (B2). The Conley letter's date and place. A photograph of the Igbaras convent before 1948.
