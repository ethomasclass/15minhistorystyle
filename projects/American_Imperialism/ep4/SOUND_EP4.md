# Ep 4 "America's Backyard": music and sound

Built by `tools/mix4.py` (music, clicks, duck, master), `tools/sfx_bed4.py` (ambience + hits), `tools/sfx_gen4.py` (library).
Exact in/out times of the current cut: `C:\15minhistory_renders\ep4\previews\cut\ep4_mix_<version>_report.txt`.

## Cue sheet (only cues we already own; no cue used twice)
| # | Where | Cue (episode it came from) | Length / LUFS / bpm as delivered | Why |
|---|---|---|---|---|
| - | Cold open, to the last word of the Wilson quote | none | - | Boots, the debate, the pen, the doors. Sound carries it |
| 1 | "...democracy." to the intro jingle | Gate Open (Ep 2), its first 5 s | 39.6 s / -17.7 / 62 | One hushed breath on the word, then the click |
| 2 | Ch 2, the question, and the title | The Question (3) (Ep 3) | 64 / -14.6 / 62 | The series' own question slot |
| 3 | Ch 3, Cuba and Platt | Keep Them (Ep 3) | 60.8 / -16.2 | An ironic waltz: papers signed about people who are not in the room |
| 4 | Ch 4, big stick and the canal | Heist (Ep 1) | 144.2 / -15.2 / 92 | "I took the Isthmus" |
| 5a | Ch 5, the ditch, up to the Dottin card | Camps (Ep 2) | 65.4 / -14.1 / 78 | Labour and disease; stops before he speaks |
| - | Dottin, the deaths, the locks opening | none | - | Task rule. The whistle and the crowd are the sound of the opening |
| 5b | The chain of bases | Same Islands (Ep 1), opening | 134.3 / -14.1 / 99 | Calls back to Mahan's chain in Ep 1 |
| 6 | Ch 6, the police | A Splendid Little War (Ep 2) | 94 / -14.8 / 112 | Swagger: the fleet and the stick |
| 7 | Ch 7, dollars | Anti-Imperialists (Ep 3) | 119.9 / -16.1 / 123 | Ragtime for bankers |
| 8a | Ch 8, Wilson's promise | Jingo (Ep 2) | 26.4 / -14.8 / 117 | Bright and sure of itself; cut dead at SIX MONTHS LATER |
| - | Veracruz, the first shot | none | - | Oars, far guns, one bell |
| 8b | Mexico | The War Nobody Named (Ep 3) | 118.8 / -16.3 / 117 | It was one |
| 9 | Ch 9, Haiti | First Shot (Ep 3) | 49.1 / -16.1 | Dread under the landing |
| 10 | Ch 10, He has / We have | Howling He Has (Ep 3) | 149.2 / -15.4 | The ideals-against-acts cue. Out on the circle, then 2 s of silence |
| - | Ch 11, Péralte | none | - | Room tone and the comic's own night bed |
| 12 | Ch 12 and the end screen | Back to the Question (Ep 3) | 133.7 / -15.9 | Same job as in Ep 3: quiet start, rises to the answer |

Cues are fitted to their span by removing or repeating whole beats at the best-matching point (numbers in the report), never by fading early.
Weakest joins by the match score (under 0.6): Heist loop, Back to the Question, Jingo. Listen to those first.

## Levels
| Layer | Level |
|---|---|
| Narration and testimony | -18 LUFS |
| Music bed | -23.6 LUFS, ducked 6.5 dB under the voice (about -30) |
| Ambience | main layer 13 LU under the voice, ducked 4 dB; other layers by the offsets in `BEDS` |
| Hits | set one by one (`SPOTS`, -24 to -36 LUFS), ducked 3 dB |
| Logo clicks | -21 (break), -17 (intro), -22 (title), not ducked |
| Master | -14 LUFS integrated, limiter at 0.80 (4x oversampled) |

Target check: music 12-15 dB under the voice in the 300 Hz-5 kHz band (what a phone plays). v2 measures 15.1 dB. Result per version: `ep4_roughcut_<version>_phonecheck.txt`.

## Ambience and effects
- Ambience plays only under 3D shots. Under 2D: none, except very quiet room tone where the music is out (so silence is never digital zero) and the Péralte comic's own bed.
- Per set (first layer is the main one):

| Set | Bed | Spot effects |
|---|---|---|
| 11 Haitian legislature | Debate behind doors > murmur > empty wooden hall | Boots, paper, pen stops, chairs, doors and latch |
| 11 street | Village morning, flag rope, breeze | - |
| 1 Oregon | Storm sea from high up + rigging gale; stokehold | Bow slam, coal |
| 2 Havana | A hushed crowd > a cheering crowd | Cheer and bells on the Cuban flag |
| 3 Colón | Night rain, frogs, low voices; far swell | Far ship's bell |
| 4 Culebra | Shovels and dirt trains from the rim | Far dynamite (the earth slide is made but its shot is out of v2) |
| 5 Pay line / town | The line's murmur; a town in the evening | - |
| 6 Locks 1914 / 1999 | Quiet crowd on the walls / a big ship and flags | Gates, whistle / cheer on the flag |
| 6b Fleet | Open swell, halyards, far crowd; wind in the Strait | Gun salutes, whistle |
| 7 Corinto | Boots on a pier, harbor | Train starting |
| 8 Veracruz | Harbor, far battle; then only wind | One church bell |
| 9 Chihuahua | Trucks, horses; then the plane, very far | Biplane pass |
| 10 Haiti 1915 | Open swell at dusk; evening and boots | Far bugle |

- **Water:** every water bed is heard from a distance and moves (long swells with air above them). `storm_sea_loop` was built from two takes because the first single take sounded close and splashy.
- Made new for this episode through the ElevenLabs sound-effects API: 26 sounds; 28 copied from the Ep 3 library. Prompts in `sfx\SFX_MANIFEST.md`.
- `SPOTS` times count from frame 0 of each 3D clip. Shots still shown as slates have estimated times: check each one when its clip lands.

## Master v2 changes (Dec 13)
- Gate Open head 8 dB lower (its 371-394 Hz pad whined over the doors and brand break); The Question enters over 1.2 s.
- New spot `mosquito_pass_spot` (ElevenLabs, in sfx/SFX_MANIFEST.md) on the mosquito card, -34 LUFS, while the mosquito is on screen.
- Ch 11: no chamber room tone. `air_floor_loop` (made in sfx_bed4.air_floor, not generated) 20 dB under the old room tone under the Peralte desk and quote; the comic only on its own bed; the black after it is silent; s06_05's bed starts on its cut.
