# Ep 4 SET 6 "Miraflores Locks, Aug 15, 1914 and Dec 31, 1999": build spec (scene code `set06`)

Dec 4, 2026. PLAN row 6 (ch 5 + ch 12, 40 s, 5 shots, priority A). Pattern: SET 11 (`set11_haiti.py`, `set11_kit.py`,
runners, contact, anchors) and SET 4 (`worker_variants.py`). Code: repo `ep4/blender/set06_*.py`, `ep4/tools/set06_*`.
Status / resume: `set06_STATUS.md`. Log: repo `ep4/blender/NOTES_set06.md`.

## 0. Script lines this set carries

| Ch | Stage direction (SCRIPT.md) | Narration |
|---|---|---|
| 5 | SET 6, Aug 15, 1914: the *Ancon* in the chamber, mules towing, gates swinging open. No music. Hold. | "The canal opened on August 15th, 1914. Two weeks earlier, World War One had broken out in Europe, and the world's front pages were full of the war." (~10 s + hold) |
| 12 (open) | SET 6: wide, late afternoon, a ship rising in the chamber. | "So let's go back to the question. Was this a betrayal of American ideals, or an expression of them?" (~6 s) |
| 12 (reversal) | SET 6, Dec 31, 1999: sunset, a modern ship passing; the U.S. flag comes down and Panama's goes up. | "The United States ran the Panama Canal for most of the twentieth century, until a 1977 treaty agreed to hand it over. On December 31st, 1999, the canal became Panama's." (~12 s) |

Note: the ch 12 open is a third use of the set the PLAN row does not list (s06_05 below; same build, relit).

## 1. Facts (checked Dec 4; sources at the end)

- **The *Ancon*** made the first official transit on **Aug 15, 1914**, Cristóbal (Atlantic) to Balboa (Pacific),
  i.e. **north to south**; the *Cristóbal* made an unofficial trip on Aug 3 (FACTS.md item 11). A Library of Congress
  photo caption has the *Ancon* **entering the west chamber of the Miraflores lower locks** that day.
  - **So at Miraflores she was LOWERED, not raised** (she rose at Gatún, came down at Pedro Miguel and Miraflores).
    The stage direction says "rises". The narration never says rise or fall, so fixing it costs nothing. **The build
    defaults to the fact (the water falls; the wet band appears on the walls; the ship sinks between the walls), and
    `DIR=up` flips it.** Question Q1.
  - The transit took most of the day (she left Cristóbal in the morning, reached Balboa in the afternoon), so Miraflores
    was in the **afternoon**. Ellis's note asks for a "clean, bright morning". The light is built as a clean, bright,
    high sun from the east-south-east (a mood, not a clock); ch 12's late afternoon is the low version. Not blocking.
  - *Ancon* (1902, Maryland Steel; Panama Railroad Steamship Co.): about 149 m (489 ft) long, 17.4 m beam, one tall
    black funnel, two masts with cargo booms, a white midships superstructure, a black hull with a red boot-top (plate
    `sv_ancon_1914`). On Aug 15 she flew dress flags; officials and guests on deck (no named person is shown).
- **Miraflores locks (1914):** two flights (upper and lower), twin parallel chambers, each **305 m x 33.5 m**
  (1,000 x 110 ft), lift about 16.5 m in two steps (more at low Pacific tide). **The tallest gates on the canal**
  (about 25 m / 82 ft) because of the Pacific tides. Mitre gates: each leaf about 19.8 m (65 ft) wide, 2.1 m (7 ft)
  thick, hollow steel, riveted, a walkway with railings on top; each leaf swung by a **bull wheel** (a big horizontal
  gear in a pit in the wall top) and a strut arm. Walls of mass concrete poured in lifts (pour lines) and monoliths
  (vertical joints); centre wall about 18 m wide; recessed ladders, bollards, lamp posts along the walls. The control
  house stands on the centre wall (two storeys, arched windows, tiled hip roof: plate `c_miraflores_1914`).
- **The mules (1914):** **40 electric towing locomotives built by General Electric** (Schenectady) for the opening;
  rack-and-pinion on a 1.52 m (5 ft) gauge track along the wall tops (2 mph towing on the rack, 5 mph free), power
  from a slot conductor; a windlass with the tow cable. Usually 4 per ship (2 forward, 2 aft), 6 for big ships.
  They climb inclines between the lock levels. **By 1999 they were Mitsubishi units** (from 1964): longer, boxier,
  silver-grey, cabs at both ends. The 1999 shots use the modern silhouette.
- **Dec 31, 1999:** under the 1977 Torrijos-Carter Treaties (signed Sept 7, 1977) control passed **at noon** Panama
  time. The flag change was at the **Administration Building, Balboa Heights**, not at the locks; the formal
  ceremony with Jimmy Carter and President Mireya Moscoso was on **Dec 14** at the **Miraflores Locks**. One source
  (Harvard ReVista) says the U.S. flag was actually lowered the evening before (Dec 30, 5 p.m.) in a quiet ceremony,
  and Panama's raised at noon Dec 31. **Coordinator's fact check (script draft 2, Dec 4): the U.S. flag came down on
  Dec 30; Panama's went up at noon on Dec 31. So the Dec 31 shots are a high, clean NOON and show only Panama's flag
  going up** (the U.S. staff stands bare beside it). The place stays the locks' centre wall (see Q2). **No real person is modelled**: the official, the
  sailor and the Panamanian official are generic cards.

## 2. The set (one geography for all seven shots)

Metres, +y = up-canal (north-west in reality, "north" here), +x east, z = 0 the lower-lock wall coping.
- West chamber x -42.5..-9 (the *Ancon*'s, plate), centre wall x -9..9, east chamber x 9..42.5, side walls 17 m wide.
- Lower gates at y -150 (open to the Pacific reach, sea level z -11), middle gates at y +150; the upper lock beyond
  with its coping at z +8.5, the mule tracks climbing an incline at y 150-175 (the "steps" read in the wides).
- Water: upper pool z -2.5, lower pool z -11 (8.5 m step). Chamber floor z -24.
- Walls: pour lines every 1.52 m, monolith joints every 11 m, a wet/algae band from the low to the high water line,
  hull scuffs, rust stains under bollards and ladders, recessed ladders, bollards, iron railings at the coping, lamp
  posts (1914: concrete posts with a lantern), the towing track (two rails + rack) and a return track.
- Gates: two leaves each at the lower and middle gates, ribbed steel (horizontal girders, rivet rows texture), walkway
  and railings, bull wheel + strut in a pit. They mitre upstream (+y).
- Control house on the centre wall at y +120..150: cream stucco, two storeys, arched windows, terracotta hip roof,
  lamp posts, a flagstaff (1914: U.S. flag; 1999: the two staffs of s06_07).
- Beyond: the lower approach and the Pacific reach (south), the spillway lake (Miraflores Lake, east), hand-sculpted
  ridges in three hazed layers (Ancón Hill shape south-east), palms and jungle clumps on the banks, a designed sky.
- Life: water moving (fine ripples, slow boils while the level changes, foam lanes drifting), gulls (a few, slow),
  flags in wind, people on the walls, smoke from the *Ancon*'s funnel (soft volume, not balls), the mules' cables.

Models (silhouette first): the ***Ancon*** (lofted hull, sheer, raked bow, counter stern, forecastle and poop, white
midships house with a boat deck and four boats, one tall raked funnel, two masts with crossed booms and stays);
**GE mule 1914** (low body, raised centre cab with windows, sloped end hoods, windlass and cable, rack truck);
**Mitsubishi mule 1999** (long box, cabs at both ends, silver); **container ship 1999** (Panamax: 294 x 32.3 m, navy
hull, red bottom, a container stack in muted colours, white aft house, tan funnel with a black top: plate
`sv_container_1999`).

## 3. Light (colour script)

| Moment | Key | Sky / haze | Notes |
|---|---|---|---|
| 1914 (s06_01-04) | sun elev 38, az 115 (ESE), warm white | clean pale-blue to cream sky, light haze ramp on the ridges | cool blue-violet shadows on the cream concrete (plates); a shaft box over the chamber for light through funnel smoke; rim from a low back area light |
| ch 12 open (s06_05) | sun elev 14, az 250, amber | warm haze | long shadows across the chamber |
| 1999 (s06_06-07) | **noon** (fact check): sun elev 58, az 182 (the high southern sun at 9 N), clean white | deep blue zenith to a pale horizon, light haze | hard short shadows; the flag backlit by the high sun (translucent cloth, a rim area light), a cool north-sky fill |

look_v2: `cardlight levels rim contact grade key`, mood `day` (1914) / `day` + warm grade (1999).

## 4. Shot list (24 fps, 24-frame head and tail handles)

| Shot | Ch | Body | What | Camera |
|---|---|---|---|---|
| s06_01 | 5 | 6.0 s | Wide, low from the west wall coping by the lower gates looking up the chamber: the *Ancon*'s bow and funnel between the walls, four mules, cables taut, the water falling (the wet band appears), the ship sinking below the coping | 24 mm, z 1.5, slow push 3 m + crane down 0.4 m |
| s06_02 | 5 | 4.0 s | The mule: low on the centre-wall track; the GE mule rolls toward the lens, the cable down to the bow chock, the operator at the cab window, the black hull towering beyond | 35 mm, dolly back with the mule |
| s06_03 | 5 | 4.5 s | The gates swing: from the centre wall by the hinge, the two leaves swing back into their recesses, the bull wheel turning in the foreground pit, gate tenders on the walkways, the Pacific reach opening behind | 28 mm, slow pan with the leaf |
| s06_04 | 5 | 8.0 s | **The hold (no music):** low wide from the lower approach wall, the *Ancon* towed out through the open gates toward the lens, control house and the upper steps beyond, people on the walls, gulls | 35 mm, very slow push 2 m |
| s06_05 | 12 | 5.0 s | Late afternoon wide from the west bank: a steamer rising in the chamber (`DIR=up`), long shadows | 40 mm, slow lateral 3 m |
| s06_06 | 12 | 6.5 s | Noon, Dec 31, 1999: the container ship passing out of the west chamber, six modern mules, hard noon light | 42 mm from the east bank, slow lateral track |
| s06_07 | 12 | 6.5 s | The flag: low angle at the staff on the centre wall, the high sun behind the cloth; Panama's flag goes up (the Panamanian official hauls), the U.S. staff stands bare beside, two U.S. officials stand by; the container stack slides past behind | 28 mm, slow push and tilt up |

Ch 5 body 22.5 s, ch 12 18 s: 40.5 s.

## 5. People (cards)

| Who | Set | Where |
|---|---|---|
| Mule operators | `c_ep4_canal_worker_v1..v7` (T cells) | in the cab windows (small) |
| Line handlers / gate tenders | `c_ep4_canal_worker` + variants | the walkways, the coping by the gates |
| 1914 onlookers | `c_ep4_goldroll_k`, `c_ep4_goldroll_f`, workers v1-v7 | the centre wall and the control house, varied, never in sync |
| *Ancon* guests | goldroll k / f (small, at the rail) | the boat deck |
| 1999 U.S. official | `c_ep4_official1999` (T1-T3) | by the staffs |
| 1999 sailor | `c_ep4_sailor1999` (P1 pa1-pa3) | cut, unused after the fact check (only for a Dec 30 lowering shot) |
| Panamanian official (flag up) | `c_ep4_panama1999` (P2 pa1-pa3) | the Panama staff |

Rope cells: P1 / P2 have **no rope drawn** (fists only), so nothing is erased; the 3D halyard runs from the truck
pulley to the fist points recorded in set.json `fist` (`ep4/tools/set06_anchors.py`) and on to the flag.
Card rules: head-and-torso anchors, CLIP alpha, 1-frame swaps, walkers on ones under a moving camera, no breathing on
walkers, varied crowds (variants, tints, phase offsets).

**Flow needs:** none blocking. Nice to have: (a) 1914 opening-day passengers at a ship rail (men and women in 1914
dress, waving), (b) a 1914 lock line-handler in the act of casting a line, (c) a sailor / official P cell with the
flag folded (end of s06_07).

## 6. Questions for Ellis (only what changes the build)

1. **Q1, rise or fall:** at Miraflores the *Ancon* was lowered (south-bound to the Pacific). Keep the fact (default:
   the water falls, the ship sinks between the walls, the gates open to the sea) or the script's "rises" (`DIR=up`)?
2. **Q2, the place of the 1999 raising:** it was at the Administration Building, Balboa Heights, not the locks. The set
   stages Panama's flag going up at noon on the locks' centre wall by the control house (the script says "at the canal
   building"). Keep the locks (one set, the bookend with 1914), or a separate Administration Building set?
   (Option, not built: a Dec 30 sunset shot of the U.S. flag coming down, then the Dec 31 noon raising.)

Sources: FACTS.md item 11; Wikipedia "SS Ancon"; navsource.org/archives/12/171467.htm (LoC caption, west chamber of the
Miraflores lower locks); czbrats.com/Builders/towingloc.htm and pancanal.com (GE mules, rack, 5 ft gauge, Mitsubishi
from 1964); ethw.org Milestones: Panama Canal Electrical and Control Installations, 1914; revista.drclas.harvard.edu
"A Tale of Two Flags"; history.com "Panama Canal turned over to Panama"; CBS "U.S. hands canal to Panama".
