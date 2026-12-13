# Ep 4 testimony voice auditions (Dec 7, 2026)

One take per candidate, each reading all of that speaker's lines from `script/VOICE_SLOTS.md` (lines split by a paragraph break, so the model pauses between them). Same testimony settings as Ep 3: `eleven_v4_turbo`, stability 0.55, similarity 0.85, style 0, speaker boost. Each take levelled with `ep3/tools/level_voice.py` to -18 LUFS / -1 dBTP like the narration (the MP3s measure -18.2 to -18.5 LUFS).

`reel_<speaker>.mp3` plays the three candidates in order, a short beep before each. Single takes: `<speaker>_<n>_<voicename>.mp3`.

All takes checked with Scribe: every word right. (Roosevelt 2 / Monty: Scribe wrote "debatenot" for "debate, not": he runs the two words together with no comma pause.)

Most candidates are ElevenLabs **shared-library** voices, used by ID straight from the library: none was added to the account (its 10 voice slots are full). Using one for the final may still work the same way; if not, a slot has to be freed first.

## Woodrow Wilson (1913 Mobile; 1917 war message)

| # | File | Voice | Voice ID |
|---|---|---|---|
| 1 | `wilson_1_Franklin.mp3` | Professor Franklin - US Southern, professorial, middle-aged (library) | `pcwemM6qyvpbUfFznWix` |
| 2 | `wilson_2_Peyton.mp3` | Peyton - older Southern gentleman, slow and warm (library) | `2vX7BgSsBHAZXgGpgSmQ` |
| 3 | `wilson_3_JaySnead.mp3` | Jay Snead - subtle Virginia accent, warm, middle-aged (library) | `8PLyYbjWFxKg4dpZdnGS` |

## Theodore Roosevelt (1901, 1904, 1911, 1913, in date order)

| # | File | Voice | Voice ID |
|---|---|---|---|
| 1 | `roosevelt_1_Andrew.mp3` | Andrew - Fifties Announcer, Mid-Atlantic/Transatlantic accent (library) | `p0Gik0TBCfzjohLCb7Mr` |
| 2 | `roosevelt_2_Monty.mp3` | Monty - elderly upper-class East Coast American (library) | `tUVMjP56ZNYXlKLsRXbo` |
| 3 | `roosevelt_3_AlbertSquid.mp3` | Albert B. Squid - high energy, mature, upbeat (library) | `f1w4R5zdOEHtIZfIaVFa` |

## Alfred Dottin, West Indian canal carpenter, writing in 1963

| # | File | Voice | Voice ID |
|---|---|---|---|
| 1 | `dottin_1_Mark.mp3` | Mark - authentic Barbadian (Bajan) English, middle-aged (library) | `Jn9LBPL9pg5fYKItY9xI` |
| 2 | `dottin_2_Gilbert.mp3` | Gilbert - professional Barbadian male, middle-aged (library) | `CNNTMtT8oo2LcWpdnuQU` |
| 3 | `dottin_3_Osmond.mp3` | Osmond - calm Caribbean (Jamaican) man, middle-aged (library) | `7oYxdwScIOJFps2lOXJ0` |

## Charlemagne Péralte, 1919 letter (our English translation; 3 lines)

| # | File | Voice | Voice ID |
|---|---|---|---|
| 1 | `peralte_1_Dickens.mp3` | Dickens Kreyol - native Haitian Creole speaker, warm (library) | `o7g0i2WCUnyMgGVcALaE` |
| 2 | `peralte_2_Jerry.mp3` | Jerry - middle-aged Haitian American, calm, deep (library) | `uOTaQ3KfK7rOT2MpeNyr` |
| 3 | `peralte_3_Kevin.mp3` | Kevin - Black Caribbean man, French first language, calm (library) | `eRcsJdPMOM0mtGC03ul7` |

## Smedley Butler, Marine general, 1935

| # | File | Voice | Voice ID |
|---|---|---|---|
| 1 | `butler_1_MoeMathews.mp3` | Moe Mathews - older, Marine Corps-forged authority (library) | `9oa4l5rZznK9dXRwFpSB` |
| 2 | `butler_2_Flint.mp3` | Flint - Commanding Presence, old, husky (in account) | `qAZH0aMXY8tw1QufPN0D` |
| 3 | `butler_3_Xavier.mp3` | Xavier - veteran soldier, deep, growly (library) | `YRJMFMoNhLEYl3Nae0G6` |

## Picks (Ellis, Dec 7, 2026)

Dottin 1 (Mark), Péralte 3 (Kevin; Ellis switched from Jerry the same evening, Jerry takes kept in public/audio/old/peralte_jerry/), Butler 2 (Flint): recorded by `tools/record_testimony.sh` into `public/audio/v04_dottin`,
`v08_peralte_1`..`v10_peralte_3`, `v11_butler` (.wav + .words.json); Scribe check 5/5 word-perfect (`public/audio/testimony_check.md`);
listening copies in `review/testimony/`. Wilson and Roosevelt: Ellis's Voice Design voices "Woodrow Wilson" (WXCQVOKARb7m4EPXsSc1) and "Teddy Roosevelt"
(ED9gSNHdO6C1cRPJsEk3), recorded the same night. All 11 lines Scribe word-perfect.
