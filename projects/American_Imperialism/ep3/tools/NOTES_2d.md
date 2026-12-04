# Ep 3 2D toolkit: progress log

Plan: `../EXPLAINERS_EP3.md` (87 pieces, owners A/B/C). Look and rules: `../../PRODUCTION_PLAYBOOK.md` §2-3.

## Dec 2, 2026: foundations + three look samples (for Ellis to approve)

### Foundations (every builder imports these)

| File | What | Notes |
|---|---|---|
| `ex_style3.py` | Ep 3 rules: palette (+ `CHINA` porcelain blue `#5D7FD6` / `#3F5DB0`, **provisional, Ellis to approve**; five greys + hatches for the other powers), `Words3` (ep3 `public/audio/chNN_*.words.json`), `read_time` / `hold_until`, `slot3(stem, first, last)`, `stage3`, `out_dir(kind)`, `retarget(module)`, `no_d(path)`, `contact_sheet()` | Build intermediates in `ep3/build/<name>/`. Renders in `C:/15minhistory_renders/ep3/renders/2d/<kind>/` (kind = desk, map, quote, term, decl, brand, samples...). `no_d()` refuses any D: path. Puts `ep3/tools` ahead of `ep2/tools` on `sys.path`. |
| `desk_kit.py` | port of Ep 2's desk kit | Ep 3 narration, `ARC` = ep3 archival, `ARC2` = Ep 2 archival (reuse), Flow textures still from `ep2/flow/in`, tabletop copied from Ep 2's bake. `slot(stem, first, last)` is word-based (no rough cut yet). |
| `desk_ep3.py` | Ep 3 desk pieces (owner B) | `aguinaldo` (#7) built. `--stills`, `--out samples`. |
| `ex_maps3.py` | Ep 3 map kit (owner A) | Imports Ep 2's `ex_maps` and retargets it. New: `PacAsia` sheet (Bay of Bengal to Hawaii, NE 1:50m), `ph_rings()` (49 islands, each its own shape), `islets()`, `east_coast()` at true scale, `cuba_ring()`, `finish3()`. |
| `ex_philippines3.py` | #3 ex_philippines (map) | built. |
| `qcard.py` | port of Ep 2's quote card (owner C) | Ep 3 narration, C: renders. New: `layout='hearing'` (two-speaker testimony card) and testimony timing (`voice=`: from Ellis's take `public/audio/<voice>.words.json` when it exists, else a 150 wpm estimate). Ep 2's CARDS replaced by Ep 3's (`hearing` so far). |
| `terms_ep3.py` | port of terms_ep2 | TERMS: katipunan, sphere, guerrilla (no vignettes yet: `vig=None`), reconcentration (Ep 2's vignette). Stills checked (sphere). |
| `decl_ep3.py` | port of decl_ep2 | `decl_consent` (#2) re-keyed to ch 2 and checked (stills). `decl_armies` / `ledger2` kept as Ep 2 references, not in PIECES. |
| `brand_beats.py` | port of Ep 2's | OUT on C:, Ep 3 title text, END_VO = ch16. **Still Ep 2's:** TITLE_BG plate, END_CUE, end-screen labels, T_MORE/T_SUB. |
| `sub_button.py` | port, adapted to Ep 3's line | no LIKE (line has none), 1/1 NEEDED tag on "two-thirds". Frames checked; `.mov` not rendered yet. |

Ep 2's files were copied, never edited. `ex_maps`, `ex_two_cards`, `kit`, `vkit`, `declaration` are imported as is and
retargeted at run time (module globals), so nothing writes into ep1/ep2.

### Samples (`C:/15minhistory_renders/ep3/renders/2d/samples/`)

1. **Desk:** `desk_aguinaldo.mp4` (#7, ch 3 0.37-7.00): the real Aguinaldo portrait (LoC Bain, c. 1901, silver print) on the
   desk, name tape, the real Keystone stereo half of his family's house in Kawit drops in on "Kawit", tape KAWIT, ON MANILA
   BAY, coral MAYOR / OF KAWIT / AT AGE 25 stamp pressed into the print on "twenty-five" (desk shake). 7.99 s vs 6.63 s slot
   (+1.36 for the stamp's reading time). Render 102 s. Contact: `desk_aguinaldo_contact.jpg`.
2. **Map:** `ex_philippines.mp4` (#3, ch 2 10.15-29.22): see RENDER LOG below.
3. **Testimony:** `qc_hearing.mp4` (#44, ch 8): see RENDER LOG below.

### Problems / open

- **Testimony voices don't exist yet** (VOICE_SLOTS 2-5 are Ellis's). The hearing card times the turns at an estimated
  150 wpm and its audio goes silent after the narration line; re-run `python -X utf8 qcard.py hearing` once
  `public/audio/v02_rawlins ... v05_hughes.words.json` exist (names in CARDS; rename to match the takes).
- **The hearing page is typeset** from the printed record's text (S. Doc. 331, part 1, p. 559, research/sources OCR,
  corrected) because no page scan is in hand; credit says "PAGE SET FROM S. DOC. 331, P. 559". A real scan is on the
  to-find list (ask before downloading).
- **Maps at 1:50m.** The Philippines has 49 rings; the plan's 1:10m (and admin-1 for Cavite/Batangas) needs a Natural
  Earth download: ask Ellis.
- **brand_beats intro/break can't be re-cut**: their source, `projects/Balloon_War/v2/renders/Balloon_War_v2_1080p.mp4`,
  is no longer on C: (only `thumbnails/` is there). Needs the Paper Bombs/Balloon War render restored, or the Ep 2
  copies recovered from D: once it is repaired.
- Term card: long terms (SPHERE OF INFLUENCE) run the strip close to the pronunciation line; nudge `pron` down for those.
- Map render is slow (~3-4 s a frame in Chromium: 220 per-frame attribute updates over a heavy SVG sheet).

## RENDER LOG
| Sample | File | Length vs slot | Render time |
|---|---|---|---|
| desk #7 | `samples/desk_aguinaldo.mp4` (+ `_contact.jpg`) | 7.99 s vs 6.63 s (+1.36) | 1 min 45 s |
| map #3 | `samples/ex_philippines.mp4` (+ `_contact.jpg`) | 21.25 s vs 19.07 s (+2.18: UNITED STATES, 1898 reading time; trim the strip to "U.S., 1898" or start it 0.3 s earlier if Ellis wants ≤2 s) | 15 min 45 s (638 frames, ~1.5 s a frame) |
| testimony #44 | `samples/qc_hearing.mp4` (+ `_contact.jpg`) | 19.89 s; narration 54.44-57.37 s of ch 8, then the estimated testimony (silent) | 5 min 49 s |

All three are 1920x1080 30 fps with the chapter narration under them. Nothing committed.

## Owner B2 (Dec 2, 2026): chapters 9-15, desk pieces and desk diagrams

**New files (added; no shared file was changed):** `desk_b2.py` (14 desk pieces; imports `desk_ep3` / `desk_kit` as is),
`crack.py` (#70, the new split tool), `ex_badges3.py` (#76, Ep 1's badge row via `vec_test`, imported). New code-drawn
props in `desk_b2.py` (no faces): `typed_slip`, `flag_card` (1900 flags), `sycee_row`, `pictogram`, `calendar_leaf`,
`ph_south_card` (NE 1:50m rings from `build/geo_pacasia_98_-8_212_46.json`), `DoorCard` (a paper door that swings shut:
a stand-in for #21's Flow prop), world-pinned `wtext` / `counter` / `bar` overlays.
Output: `C:/15minhistory_renders/ep3/renders/2d/<piece>/<piece>.mp4` + stills + `<piece>_contact.jpg`. Every clip checked
with ffprobe (1920x1080, video + audio, length); the silent intermediates in `build/` deleted. Log: `build/logs/b2_render_log.txt`.

| # | piece | length vs slot | real images / notes |
|---|---|---|---|
| 50 | desk_boxers | 16.33 vs 14.45 (+1.88) | Boxers stereo half (publisher's caption credited). Wrecked-station photo not in hand: four tapes only |
| 51 | desk_cixi | 9.71 vs 8.07 (+1.64) | Cixi, Xunling c. 1903; stamp JUNE 21, 1900 / WAR / ON THE POWERS |
| 52 | ex_eight_armies | 9.13 vs 6.99 (+2.14) | flag cards (code), Allied Forces stereo; 18,000 / 2,500 (FACTS 7) |
| 53 | ex_indemnity | 17.53 vs 16.67 (+0.86) | sycee, 450,000,000 count, TAELS tape, bars at one scale ($24.44M vs $20M) |
| 55 | desk_captured_taft | 14.17 vs 12.63 (+1.54) | Aguinaldo (#7 print, stamped CAPTURED), NY Tribune Mar 29 1901 cutting, Taft at his desk |
| 58 | desk_smith_waller | 13.40 vs 12.61 (+0.79) | Smith, Waller (later photo, says so), Minneapolis Journal Apr 28 1902 "Smith's Trial" column (names Waller's testimony) in place of the S. Doc. 213 page |
| 67 | ex_toll | 18.77 vs 15.99 (+2.78 = 2 s planned hold + 0.78) | figures at 1 = 2,000 people; 1 in 40 ringed; dip to black |
| 69 | desk_liberty_bell | 11.90 vs 9.83 (+2.07) | Old Liberty Bell 1904 (inscription legible); ends on the crack for #70 |
| 70 | crack | 7.87 vs 5.85 (+2.0 hold, planned) | LEFT = A3 preview `ch12_crackL_r2.mp4` (528x540 upscaled); RIGHT = **stand-in**, the real c. 1901 Company C bell photo. Re-run `crack.py --left <A3 final> --right <B7 crack-right>` when the 3D halves exist |
| 72 | desk_over | 11.43 vs 11.43 (0) | NY Tribune July 4 1902, Roosevelt 1902, typed slip of Proclamation 483 ("at an end" coral), PH map card, EXCEPT THE MORO SOUTH |
| 73 | desk_washington | 4.63 vs 3.19 (+1.44) | Second Philippine Commission (Taft presiding); seal not in hand |
| 75 | desk_bells | 49.67 vs 47.67 (+2.0 hold, planned) | NAR Sept 1899 page + both quotes; Ft D. A. Russell postcard (497 px, small); NDAA slips FY2000/2006/2013 BLOCKED, FY2018 "allowed" (**VERIFY** the FY2018 attribution); F. E. Warren 2018; Villamor Dec 11 2018 (tape says Manila, Dec 11, not Balangiga Dec 15) |
| 76 | badges_return3 | 13.03 vs 12.08 (+0.95) | Ep 1 row; CHINA MARKET (porcelain), COALING STATIONS + ember line, TO BE RULED + McClure's page |
| 77 | desk_closed_door | 17.83 vs 17.13 (+0.70) | Puck "As to China", code door card swings shut, Exclusion Act p. 1 RENEWED 1902, Wu Tingfang. Wu's NAR July 1900 page not in hand (not shown) |
| 81 | desk_1946 | 5.57 vs 5.25 (+0.32) | **no ceremony photo in hand**: calendar leaf JULY 4 1946 (a Thursday), INDEPENDENT stamp, teal "= America's birthday" |
| 83 | desk_taft_president | 5.98 vs 4.21 (+1.77) | Taft desk print + two tapes; 1909 portrait not in hand |

**Skipped (open questions / undecided):** #60 desk_howling (the "over ten" cartoon: Ellis to decide); #54 desk_doorstep
(gap 5: owner undecided, Blender vs 2D, must frame-match CH9-4; also needs #21's door card).
**Overruns over ~2 s:** #52 (+2.14), #69 (+2.07); #67/#70/#75 are planned holds. **Wanted downloads** (ask Ellis): Taft
1909 portrait, July 4 1946 ceremony photo, Wu's NAR July 1900 page, Waller court-martial page, Fengtai station ruins.

## Owner B1 (ch 2-8 desk pieces + #42), Dec 2, 2026

**Files (new, nothing shared was changed):** `desk_b1.py` (all 13 pieces; imports desk_ep3 helpers and desk_b2's
`DoorCard` / `flag_card` / `typed_slip`, so #21's door card is the same object B2's #77 shuts), `svg_png.mjs` (one SVG ->
transparent PNG through the vector kit's Playwright Chromium; puts Ep 1's `vec_test.badge()` onto the raster desk).
New in desk_b1: `FlipCard` (a card that turns over), `flag_card2` (Spain; the revolution's red sun flag, NOT a "KKK"
flag, which US viewers would misread), ticket, play booklet + cast page, index card, Luzon map card, chips, silhouette card.
Run: `python -X utf8 desk_b1.py [names]` / `--stills`. Log: `build/logs/b1_render_log.txt`.

**Note for desk_ep3.py:** `CROPS['kawit_home']` points at `ch03_aguinaldo_home_kawit_stereo_c1899.jpg`, which no longer
exists (the file is `ch03_aguinaldo_home_stereo_c1900.jpg`); `desk_ep3.aguinaldo` will fail. Not edited: B1's final
#7 uses the right file. Its tape no longer says "HIS FAMILY'S HOUSE" (the manifest says the house isn't identified).

**Reading rule:** read_time from full display, except a line typed in sync with the voice (Otis, McKinley), counted
from the first typed word.

| # | Piece | Length vs slot | Real images / substitutes |
|---|---|---|---|
| 5 | desk_come_back | 4.33 s (+0.00) | Balangiga bell, Co. C (1909 book). Ends on #7's first frame exactly |
| 7 | desk_aguinaldo | 8.00 s (+1.37) | final of the approved sample |
| 11 | desk_hongkong | 14.54 s (+1.57) | Aguinaldo c. 1898 (LoC). No banknote or Junta photo in hand; no rifle picture ("SPENT ON GUNS" stamp) |
| 15 | desk_play | 5.73 s (+2.02) | prop, credited as one |
| 16 | cap_ceasefire | 4.65 s silent insert (plan 3.3: 7 words need 3.3 s after typing) | Chartran painting not in hand: recreated telegraph form |
| 21 | desk_hay | 17.83 s (+2.22, incl. the 1 s Hay beat) | Hay 1902; Puck "The Open Door" May 1899 stands in for the note (not in hand) |
| 24 | desk_mckinley | 5.50 s (+1.07) | McKinley 1897 |
| 25 | desk_kipling | 15.95 s (+1.50) | Kipling 1899, McClure's p. 1, Ep 1 badges |
| 26 | desk_league | 12.93 s (+2.20) | pamphlet, Twain, Carnegie 1905, Addams (later photo), Cleveland (Ep 2) |
| 39 | desk_insurrection | 14.01 s (+1.50) | Postigo prison 1901 ("Officers of the Insurgent Army"); index card recreated. Title page not in hand |
| 40 | desk_otis | 4.23 s (+0.80) | Otis engraving; recreated form |
| 42 | ex_guerrilla | 13.23 s (+2.16) | desk diagram (Luzon card, NE 1:50m), not ex_diag vector |
| 46 | desk_long_bow | 8.05 s (+1.46) | reply page not in hand: slip set from the 4 quoted words only |

Over 2 s: desk_play, desk_hay, desk_league, ex_guerrilla (2.0-2.2 s). Skipped: none of B1's pieces hangs on an open
question. Avoided: Agnew 1898 "now insurgents" photo (rifles aimed).

## Owner A (maps), Dec 2, 2026

Tool: **`ex_maps_a3.py`** (new; nothing shared was edited). One CLI for all owner A pieces:
`python -X utf8 ex_maps_a3.py <piece> --test [t ...]` (stills) / `python -X utf8 ex_maps_a3.py <piece> --chunks 4` (render in
4 parallel Chromium chunks, encode, chapter narration under it, contact sheet, ffprobe check, then the build folder is
deleted). Timings all from `Words3`; audio cut just before the next narration word. Sheets: PH (k=200), Manila Bay/Batangas
(k=1000), China (k=60), Pacific (k=30), Pacific-to-Caribbean (k=22), all NE 1:50m. Provinces (Cavite, Batangas), Qing
China (1898), the five spheres, the U.S. wash and the lakes (Taal, Laguna de Bay) are hand-drawn outlines clipping the
1:50m land. China = `CHINA` (provisional). #22 reuses Ep 2's `ex_paris` (chair, place_card, price_tag, floor) and
the approved delegate sprites; its real print is Ep 2's Treaty of Paris signature page (credit line on screen).

| # | Piece | File (`C:/15minhistory_renders/ep3/renders/2d/<piece>/<piece>.mp4` + `_contact.jpg`) | Length vs slot |
|---|---|---|---|
| 3 | ex_philippines | copied from `samples/` (the approved sample, not re-rendered) | 21.25 vs 19.07 (+2.18) |
| 9 | ex_cavite | Cavite lights from Kawit, Spain's flags fall back to Manila, 1896 -> 1897 ring round the bay | 11.28 vs 10.93 (+0.35) |
| 12 | ex_two_routes | HK -> Manila Bay teal route, MAY 1, 1898, six ochre ship cards tip and go grey; ends holding the route | 5.16 vs 4.81 (+0.35) |
| 13 | ex_luzon | Luzon coral from Kawit, LUZON, / THE MAIN ISLAND, push to Kawit's pulsing pin | 4.46 vs 3.29 (+1.17) |
| 18 | ex_stepping_stones | coal bed -> Pacific, ember line SF-Hawaii-Guam-Manila-Shanghai, coal gauge, 2,000 MI ruler, tapes, NAVY BASE + MARKETS badges, China blue, 400,000,000 PEOPLE -> customers | 22.41 vs 20.31 (+2.10) |
| 19 | ex_spheres | five grey hatched zones + flag cards on the names, U.S. traders nudged off the coast | 9.64 vs 9.29 (+0.35) |
| 22 | ex_paris3 | the table, PH ochre -> teal, $20,000,000 -> LESS THAN $3 A PERSON, pull back: no chairs, place card; lower third held in silence | 18.13 vs 13.73 (+4.40 = the planned lower-third hold 4.05 + 0.35) |
| 48 | ex_to_china | Manila -> Tianjin troopship route, SUMMER 1900, 9TH INFANTRY, FROM MANILA | 5.67 vs 4.81 (+0.86) |
| 49 | ex_north_china | railways, mines, ports, missions, FOREIGN COURTS seal over Tianjin, 1898, the lower Yellow River floods, farms grey | 17.88 vs 17.53 (+0.35) |
| 56 | ex_samar_dive | coral sparks across the islands, dive to Samar, Balangiga pin | 5.80 vs 4.91 (+0.89) |
| 61 | ex_batangas | BATANGAS / south of Manila, a dashed line round 8 towns, countryside greys, DEC 1901 | 8.22 vs 7.87 (+0.35) |
| 84 | ex_to_caribbean | the swing east, Cuba lights coral, THE PROMISE, 1898 struck, 1901 in teal | 6.24 vs 4.33 (+1.91) |

**Overruns over ~2 s:** #18 +2.10 (CUSTOMERS / MARKETS need reading time after "customers", the slot's last word); #22's
+4.40 is the planned lower third. **Skipped:** none (no owner A piece hangs on the listed open questions).

**Problems / open:**
- 1:50m coastline is blobby at the Manila Bay scale (#9, #61, the end of #12); 1:10m + admin-1 would fix it (download not
  approved). Province outlines are hand-drawn, approximate.
- #61 assumes the plan's proposal (map first, Z1 moved to 29.06: gap 2); the Bell bubble (C) lands at ~24.0 over it, room
  left right of the strips. #9 leaves the Kawit area clear for C's Aguinaldo bubble (A to compose it in the edit).
- Frame-matched hand-offs not matched to the 3D (no 3D renders to match yet): #18 opens on a generic ember glow (SH1),
  #56 ends on Balangiga at zoom ~2 (B1), #13 ends on Kawit (K1), #12 holds the teal route (HK1).
- #56's bell strike is a sound for the edit (not in the clip). Small UI text in the #18 coal gauge ("COAL", 22 px) is
  under the 28 px label rule; it is decorative.

## Owner C (quotes, terms, bubbles, Declaration, overlays, brand), Dec 2, 2026

All renders are 1920x1080 at 30 fps, checked with ffprobe (39 files). Clips in `C:/15minhistory_renders/ep3/renders/2d/<kind>/`
have the narration under them. Overlays and bubbles are ProRes 4444 alpha in `overlay/`. Each piece has a `_contact.jpg`,
and the whole set is in `2d/ownerC_contact.jpg`. Intermediates in `ep3/build/` were deleted. Logs are in
`build/logs/ownerC_*.log`.

### Built (overrun = how long the piece runs past its narration slot)
| # | Piece | File | Length (overrun) |
|---|---|---|---|
| 2 | decl_consent | decl/decl_consent.mp4 | 11.15 s (+1.50) |
| 4 | decl_question | decl/decl_question.mp4 | 6.79 s (+0.94) |
| 23/66/74 | decl_mark1/2/3 | decl/decl_mark1.mp4, decl_mark2.mp4, decl_mark3.mp4 | 2.3, 2.3, 3.0 s (silent; mark3 ends with a 0.5 s dip to black) |
| 68 | decl_he_has | decl/decl_he_has.mp4 | 12.97 s (+1.00); grievance word boxes measured on the 5000 px scan (P_WORDS) |
| 71 | decl_we_have | decl/decl_we_have.mp4 | 4.60 s (silent); the push ends large on "We have", not on bare fibres (check against S1) |
| 79 | decl_answer | decl/decl_answer.mp4 | 10.89 s (+1.00) |
| 80 | ledger3 | decl/ledger3.mp4 | 19.07 s (+1.50) |
| 8 | t_katipunan | term/term_katipunan.mp4 | 9.61 s (+2.60); the vignette is a flat flag with ONE K (three K's read as KKK to a U.S. viewer), a generic primer sheet and a seal |
| 43 | t_guerrilla | term/term_guerrilla.mp4 | 5.64 s (+3.01); the definition writes from 0.35 s (`def_at`) |
| 65 | t_reconcentration | term/term_reconcentration.mp4 | 17.28 s (+1.25); Ep 2's card as is (the plan's slip, stereo and 1898 page are not added) |
| 27 | q_principle (teal) | quote/qc_principle.mp4 | 9.12 s (+1.26); broadside typeset for this video, with the parchment's teal underline |
| 28 | q_carnegie (dark) | quote/qc_carnegie.mp4 | 9.49 s (+1.05) |
| 29 | q_twain (quiet) | quote/qc_twain.mp4 | 11.28 s (+1.24); his own sentence set on the sheet, the spoken phrase marked |
| 30 | twain_flag | quote/qc_twain_flag.mp4 | 2.60 s, silent; the 45-star flag flips to Twain's |
| 31 | q_gompers (coral) | quote/qc_gompers.mp4 | 12.96 s (+1.30) |
| 32 | q_tillman (dark) | quote/qc_tillman.mp4 | 16.86 s (+1.26); no portrait (none in hand); page set from *Republic or Empire?*, with the teal Translation note |
| 33 | q_open_letter (quiet) | quote/qc_open_letter.mp4 | 14.83 s (+1.05) |
| 41/44/45/47/59/64/78 | qc_conley, qc_hearing, qc_riley, qc_mcdonald, qc_waller, qc_bell, qc_wu | quote/ | 7.5 / 19.9 / 11.7 / 9.9 / 10.2 / 12.3 / 12.7 s. Testimony is ESTIMATED at 150 wpm, and the clips are silent after the narration |
| 10/62 | bubble_aguinaldo, bubble_bell | overlay/*.mov | 4.5 s each, centre (1350, 300); lay at ch03 17.06 s and ch11 23.82 s |
| 34/36/37/57/63/82 | ov_two_thirds, ov_tally, cap_two_days, ov_borrinaga, ov_christmas, ov_june12 | overlay/*.mov | lay times are printed in `ownerC_overlays.log` |
| 1/86 | intro, break | brand/intro.mp4, brand/break.mp4 | copied from `ep1/renders/brand/` (the same channel beats; Ep 1 untouched). This unblocks both |
| 35 | sub_mid | brand/sub_button.mov (+ sub_mid_preview_over_plate.mp4 with the VO) | 5.97 s |
| 85 | endscreen | brand/endscreen.mp4 | 20 s; ch16 VO and clicks, NO music (Ellis picks the cue: set END_CUE, then run `brand_beats.py endaudio`) |

### Testimony re-run (once Ellis's takes exist)
Name the takes `public/audio/v01_conley, v02_rawlins, v03_hughes, v04_rawlins, v05_hughes, v06_riley, v07_mcdonald,
v08_waller, v09_bell, v10_wu` (.wav + .words.json). Then run `python -X utf8 qcard.py --testimony`, which reads the takes'
word times and mixes them under the cards (`mix_takes`). The estimate rate is the single setting `VOICE_WPM`.

### Skipped (open questions for Ellis, or blocked)
- #6 title (title after ch 1 or ch 2?), #17 chunk_stepping (chunk titles?), #20 t_sphere (Puck), #38 content_note, #87 tags.
- #14 decl_two_declarations: the real Acta page is still to find, the matching phrases need checking (VERIFY), and it
  must match K3's frame.
- The end screen's music: Ellis picks the cue. It also isn't laid over #84's last frame (A's map, not rendered yet).

### Changes to shared tools (all additions; existing behaviour unchanged)
- `qcard.py`: new CARDS entries and `TESTIMONY`. New functions: `halftone_cut` (a real photo screened as a newspaper
  halftone; `cutout()` branches to it when `cut` has `photo=`), `build_record` (layout 'record': a typeset page, the
  hearing look generalised, with optional prefix, context, doc and portrait), `build_broadside_u`, `tab_svg`/`with_tab`,
  `mix_takes` (called at the end of `render`), `flag_svg`/`render_flag`. `--testimony` and `twain_flag` added to the CLI.
  The hearing spec is unchanged.
- `decl_ep3.py`: 8 Ep 3 pieces added to PIECES.
- `terms_ep3.py`: `vig_katipunan` and `vig_guerrilla` (set on those TERMS entries) and the optional `def_at`.
- `brand_beats.py`: the end-frame text now comes from the constants `NEXT_NOTE` / `BOX_LABELS`, and `T_MORE` / `T_SUB`
  come from ch16's words. Added `make_end3` (CLI `end3`).
- NEW: `overlays_ep3.py` (uses Ep 2's `ex_overlay.mjs` as is) and `bubble.py`.

## Finishing pass (Dec 2, 2026, after Ellis's decisions)

Ellis's answers are in `../EXPLAINERS_EP3.md` ("Ellis's decisions"). This pass builds the pieces that waited on them
and works through `../CLEANUP_2D.md`. Same conventions as above: renders in `C:/15minhistory_renders/ep3/renders/2d/<piece>/`,
narration under every narrated piece, a contact sheet per piece, ffprobe checked (1920x1080, 30 fps), intermediates
deleted. Never D:, no Blender, nothing committed.

### Part 1: the pieces that waited on Ellis

| # | Piece | File (`2d/...`) | Length vs slot | Notes |
|---|---|---|---|---|
| 6 | title | `title/title.mp4` | 5.00 s (brand beat, after ch 1) | Goes after ch 1 (after the intro). Plate = K1's first frame (Kawit from above, the bay), `TITLE_BG`/`TITLE_BG_AT` in `brand_beats.py`. Subtitle cut to 50 px so it fits inside the safe frame. Stamp click only, no music. `python -X utf8 brand_beats.py title` |
| 17 | chunk_stepping | `chunk_stepping/chunk_stepping.mov` (ProRes 4444 alpha) | 3.20 s; lay at ch04 0.00 | The only chapter title. STEPPING STONES highlighter strip (112 px), centred in CS1's clear upper-third sky (checked over the CS1 preview). On at 0.3 s and out into CS2 (2.5 s read floor). `overlays_ep3.py chunk_stepping` |
| 20 | t_sphere | `term_sphere/term_sphere.mp4` | 6.41 vs 5.15 (+1.26) | The definition writes from 0.4 s ("A zone like that" is the definition, then its name). Pronunciation and definition sit lower so they clear the long strip. New vignette: a porcelain-blue CHINA round with three grey wedges, plus a teal U.S. card and a "?". On "and the United States didn't have one", the Puck "No Chance to Criticize" print (1898, kept per Ellis) slides in beside the card, cropped to the cake, John Bull and Uncle Sam, caption kept. The camera eases out to hold both; the definition stays at about 41 px on screen. Credit line on screen. `terms_ep3.py sphere` |
| 38 | content_note | `content_note/content_note.mp4` | 4.00 s, silent | **New wording (logged in `script/SCRIPT.md`, ch 8):** "Next: soldiers' own accounts of torture and killing." That is 8 words, 3.6 s by read_time. The old line had 17 words and needed 6.3 s. Quiet card: dark desk, a small A NOTE above, cream Inter. A silent track; the edit lays room tone. `brand_beats.py content` |
| 60 | desk_howling | `desk_howling/desk_howling.mp4` | 7.58 vs 7.11 (+0.47) | (fork D) Ellis: "use it" as printed. The whole Evening Journal editorial page (May 5, 1902, Homer Davenport) lies on the desk: masthead, "KILL EVERY ONE OVER TEN" caption, the drawing and the bottom line. Calm push to the caption. A typed slip "THE INTERIOR OF SAMAR MUST BE MADE A HOWLING WILDERNESS." types with the voice, the phrase in coral, sourced to S. Doc. 213 (FACTS 25). Credit on screen. New file `desk_finish.py`, log `build/logs/finish_render_log.txt` |
| 54 | desk_doorstep | `desk_doorstep/desk_doorstep.mp4` | 4.21 vs 4.21 (0) | (fork D) Follows `scenes/ch9_BUILDSPEC.md`, which supersedes the plan: the desk runs 83.54-87.60 and CH9-4 opens the leaves from its T0, so the clip ends on T0 with the door shut. The doorway on the last frame is at x 0.308-0.689, y 0.118-0.897 against the spec's 0.31-0.69 / 0.12-0.90; all edges are within 0.003. Puck's "The Open Door" stands in for Hay's note (as in #21). `desk_finish.py` |
| 87 | tags | `tags/tag_*.mov` (11, ProRes alpha) + `tags/tags_contact.jpg` | 3.3-3.8 s each | Lower-left tag: a dark plate with a teal edge, the place on the orange strip and the date in Plex. Each `.mov` starts at its lay time below. `overlays_ep3.py tag_<name>` |
| 14 | decl_two_declarations | **still blocked** | | No high-res Acta page exists: fork R searched again and found only the 831x1200 Commons facsimile. The matching phrases are still VERIFY. |

Tag lay times (chapter WAV seconds; each `.mov` starts there):
- `tag_balangiga2018`: BALANGIGA, SAMAR · DEC. 15, 2018, ch01 0.40.
- `tag_balangiga1901`: BALANGIGA · SEPT. 28, 1901, ch01 15.08 ("September of 1901"; slide it to the 1901 slip frame in the edit).
- `tag_hongkong`: HONG KONG · MAY 1898, ch03 43.32 (HK1).
- `tag_kawit`: KAWIT · JUNE 12, 1898, ch03 49.40 (K1).
- `tag_manila`: MANILA · AUG. 1898, ch03 65.28 (M1).
- `tag_faneuil`: FANEUIL HALL, BOSTON · 1898, ch06 0.38 (B1).
- `tag_senate`: U.S. SENATE · JAN. 1899, ch06 87.72 (S1 is the January debate; the plan said FEB).
- `tag_santa_mesa`: SANTA MESA, MANILA · FEB. 4, 1899, ch07 10.76 (N1).
- `tag_peking`: PEKING · SUMMER 1900, ch09 45.82 (CH9-1).
- `tag_batangas`: BATANGAS · DEC. 1901, ch11 28.96 (Z1 at 29.06, gap 2).
- `tag_allentown`: ALLENTOWN, PA. · SEPT. 1777, ch12 12.42 (A1).

No tag on CS1 (it carries the chunk title) or on the unnamed sets (SH1, MB1, ch 8's line, village and convent).

### Part 2: CLEANUP_2D.md

**Desk fixes and trims (fork D).** The rule is read_time: 0.3 s a word + 1.2 s, with a 2.5 s floor, and at least 4 s for key claims.

| Item | Piece | Length vs slot | Change |
|---|---|---|---|
| 1 | #75 desk_bells | 49.67 / 47.67 (+2.00, the planned hold) | The "written for Aguinaldo" note fades out as the Wyoming card lands. |
| 4 | desk_ep3.py | stills run | `CROPS['kawit_home']` now points at `ch03_aguinaldo_home_stereo_c1900.jpg`. The tape reads HIS HOME TOWN, matching B1's final. |
| 5 | #15 desk_play | 5.43 (+1.72, was +2.02) | NO PART comes 0.3 s sooner. |
| 5 | #26 desk_league | 12.47 (+1.74, was +2.20) | The tabs come sooner and closer together. |
| 5 | #52 ex_eight_armies | 8.73 (+1.74, was +2.14) | FROM MANILA comes 0.4 s sooner. |
| 5 | #69 desk_liberty_bell | 11.65 (+1.82, was +2.07) | The tape lands on "Abolitionists"; the crack tilt is kept. |
| 5 | #42 ex_guerrilla | 13.23 (+2.16, unchanged) | Can't trim: FIGHTER? needs the 2.5 s floor. The flip now lands on "from", same length. The edit holds. |

**Real items (fork R; public-domain downloads approved for this pass).** Each new file is in `img/archival/` with a MANIFEST.md row ("Finishing pass").

| Item | Piece | Real item | Length vs slot |
|---|---|---|---|
| 10 | #32 qc_tillman | Ben Tillman, LoC (G. V. Buck, c. 1905), `ch06_ben_tillman_c1905.jpg`, now the halftone cutout | 16.86 / 15.60 (+1.26) |
| 7 | #83 desk_taft_president | Taft, c. 1909, LoC portrait, `ch15_taft_president_1909.jpg`, in on "and then the country" | 5.98 / 4.21 (+1.77) |
| 7 | #81 desk_1946 | The July 4, 1946 flag change (Commons), `ch15_philippine_independence_flag_july4_1946.jpg` | 5.57 / 5.25 (+0.32) |
| 7 | #73 desk_washington | Seal of the Government of the Philippine Islands (Figueroa engraving, 1903), `ch13_seal_government_philippine_islands_1903.png`, on a card (`seal_card`). The source is only 231 px but holds at the size shown. | 4.63 / 3.19 (+1.44) |
| 7 | #77 desk_closed_door | Wu Tingfang, NAR July 1900 p. 9, "Her door is wide open", `ch15_nar_wu_mutual_helpfulness_p9_jul1900.jpg`. It could also serve #78 q_wu. | 17.83 / 17.13 (+0.70) |
| 7 | #39 desk_insurrection | The 1902 *Correspondence relating to the War with Spain* vol. 2 title page (IA, Cornell), `ch08_correspondence_war_with_spain_insurrection_title_1902.jpg`; it replaces the Postigo photo | 14.01 / 12.51 (+1.50) |
| 5 | #21 desk_hay | AGREED is now stamped on "Hay announced" | 16.83 / 15.61 (+1.22, was +2.22; includes the 1 s Hay beat) |

**Still not found (item 7):**
- **Hay's Open Door note:** HathiTrust and the UW FRUS site refuse scripted access, and IA has no FRUS 1899 volume. Puck's "The Open Door" still stands in, in #21 and #54. Ellis could fetch the page by hand.
- **Waller's court-martial page** (S. Doc. 213): #58 keeps the Minneapolis Journal column.

**Maps (fork M; log `build/logs/fork_m_render.txt`).** Manila Bay, the Cavite coast and the Batangas coast are now hand-traced in code: Bataan, Corregidor at the mouth, the Cavite hook and Sangley Point, Balayan and Batangas bays. No 1:10m download.

| Item | Piece | Length vs slot | Status |
|---|---|---|---|
| 3 | #9 ex_cavite | 11.28 / 10.93 (+0.35) | Re-rendered with the hand-traced bay. |
| 3 | #12 ex_two_routes | 5.16 / 4.81 (+0.35) | Re-rendered; the end frame uses the traced bay. |
| 3 | #61 ex_batangas | 8.22 / 7.87 (+0.35) | Re-rendered with the traced coast. |
| 5 | #22 ex_paris3 | 17.78 / 13.73 (+4.05, was +4.40) | The +4.05 left is the planned lower-third hold; the edit holds. |
| 2, 5 | #18 ex_stepping_stones | 22.16 / 20.31 (+1.85, was +2.10) | COAL label raised to 28 px or more; hold trimmed. |
| 5 | #3 ex_philippines | 20.80 / 19.07 (+1.73, was +2.18) | The U.S. strip and pin now land on "gave", and Spain's strip fades earlier. |

Trace detail: `ex_maps3.py` `HAND_LUZON`, `HAND_MINDORO_N`, `HAND_ISLES` and `hand_coast()` run from Zambales round Subic and Bataan, through Manila Bay and Bacoor Bay, out to Balayan, Batangas and Tayabas bays and Mindoro's north shore; plus Corregidor, Caballo, Maricaban and Verde Island. The trace is spliced into the 1:50m rings and used on every sheet at k >= 150. #12's route enters the bay by Boca Grande. The MANILA BAY labels moved off Bataan.

## Pilot v2 (Dec 2)

Samples for FIXES_V2 section B (items 11-14), for Ellis to approve before any roll-out. All at **1920x1080, 24 fps**, in
`C:/15minhistory_renders/ep3/renders/2d/pilot_v2/` (stills in `stills/`). Never D:, no Blender, nothing committed.
Build files in `ep3/build/pilot_v2/` (render log `render_log.txt`). Review: `pilot_v2_reel.mp4` + `pilot_v2_contact.jpg`.

**New files (nothing existing was edited; desk pieces are re-rendered by monkeypatching at run time):**

| File | What |
|---|---|
| `pv2_cut.py` | Ep 2 Hay cutout from REAL photos: hand-traced silhouette per portrait (`PORTRAITS`, points on the `build/pilot_v2/grid/` images), CLAHE, 45-degree halftone, cream newsprint border cut in straight scissor facets, straight bottom cut. `cut_png(name, width)`, `cut_card()` (desk_kit Card). Traced: aguinaldo, twain, cixi, taft, carnegie, gompers, aguinaldo98 |
| `pv2_grid.py` | grid paper: `orange` (act I, ch 1-6), `black` (act II, ch 7-13), `teal` (act III, ch 14-15) (act mapping is a proposal); `wash_wood()` for the wood that stays |
| `pv2_pesos.py` | 1897 Philippine peso reverse (arms between the pillars, FILIPINAS 1897 / UN PESO; no portrait side) + hand-stacked piles, via `svg_png.mjs` |
| `pv2_desk.py` | re-renders desk pieces on grid paper: swaps `desk_kit.tabletop`, people photos -> cutouts (`PEOPLE`), cream tape on orange, 24 fps. Adds `desk_hongkong_pesos`. `python -X utf8 pv2_desk.py aguinaldo:orange cixi:black ...` |
| `pv2_svg.py` | small 24 fps SVG stage on the kit's `anim_render.mjs` (3 parallel chunks) + ffmpeg encode |
| `qcard2.py` | the new kinetic quote: solid field, name intro then tucked to a label, words on words.json times, key words orange + underline bar, vector illustration, small cutout top right |
| `pv2_portraits.py` | 4.5 s portrait cutouts on grid paper (drop + slow push) |
| `pv2_reel.py` | reel + contact sheet |

**Rendered (length vs slot):**
- `qc2_principle.mp4` 8.22 s (+0.50), teal field, flag shrinks into a chain on "consent of the governed".
- `qc2_carnegie.mp4` 8.25 s (-0.05), black field, ledger: COST column climbs on "cost", TRADE barely on "earn", flag pin on "flag", trade arrow crossed out.
- `qc2_gompers.mp4` 12.06 s (+0.54), coral field, factory gate shuts on "swarm into the United States", padlock on "civilization". Key words picked: "swarm", "engulf" (his loaded words; Ellis to OK).
- qc_twain and the Twain flag are NOT redone (item 8: the plain flag image goes there).
- `pt_aguinaldo` / `pt_twain` (orange), `pt_cixi` (black), `pt_taft` (teal): 4.5 s each, silent.
- `desk_aguinaldo_orange` 7.99 (+1.36), `desk_cixi_black` 9.71 (+1.64), `desk_taft_president_teal` 5.98 (+1.77): same timings as the finals; portraits now cutouts (the Taft-at-desk room photo stays a print).
- `desk_hongkong_pesos_orange` 14.54 (+1.57): the 400,000 PESOS slip replaced by five peso stacks dropping on "four hundred thousand pesos" with the count running up; SPENT ON GUNS stamped on the grid in dark ink.
- `desk_kipling_wood_orange` 15.95 (+1.50): the "documents stay on wood" sample with the act I wash (k=0.22).

**Open / weak:** desk pieces still overrun +1.4-1.8 s (their old timings; the new 0.4 s hold rule is not applied to them).
Twain's cutout is muddy (low-contrast photo, head bowed). The orange wash on wood barely shows (wood is already warm).
Cutout traces are hand-made; the chain links bunch slightly at the far end. Peso design is simplified and the coin
legend is illustrative (check against a real 1897 peso before roll-out). Resume: re-run the commands above.

## Roll-out v2 (Dec 2, done)

Ellis approved the pilot. Output `C:/15minhistory_renders/ep3/renders/2d/v2/<piece>/<piece>.mp4` (same names as v1),
1920x1080, 24 fps. Never D:, no Blender, no downloads, nothing committed. Resume by re-running the commands below.

- **Quotes** (`qv2.py`, the qcard2 roll-out, 12 cards, Twain skipped): `python -X utf8 qv2.py [keys]`; log `build/v2/quotes_log.txt`.
- **Cutouts**: 12 new traces in `pv2_cut.PORTRAITS` (tillman, waller, bell, wu, hay, cleveland, kipling, mckinley, addams,
  otis, smith, roosevelt) on grid images from the new `pv2_gridimg.py` (`build/v2/grid/`); Twain re-screened with levels
  + stronger CLAHE (`pre`, `clahe`, `gamma`, `sharp` options added to cut_png).
- **Desks** (`rollout_v2.py`, 29 pieces): `python -X utf8 rollout_v2.py <piece ...>` (or `--stills`); log `build/v2/desk_log.txt`.
- **badges_return3** on teal grid: `python -X utf8 badges_v2.py`.
- Pesos: crowned pillars with PLUS / ULTRA, Granada point and the Bourbon escutcheon added to the arms (`pv2_pesos.face`).

**Done (Dec 2).** 42 pieces in `v2/`, all ffprobe-checked (1920x1080, 24 fps, audio). List with kind, act, length and
slot: `v2/v2_pieces.csv`; one frame each: `v2/v2_contact.jpg`.
- 12 quotes (qcard2): 5 narrator, 7 testimony on Ellis's takes (mixed in; testimony start time in the CSV's kind column).
  Twain pieces not redone (the plain flag goes there, in the edit). Chain links in qc_principle spaced by arc length.
- 25 desks moved to grid (orange 6, black 13 incl. ex_guerrilla/ex_eight_armies/ex_indemnity/ex_toll, teal 4 + badges_return3);
  5 kept on wood with the act wash at k=0.46 (cap_ceasefire, desk_kipling: orange; desk_insurrection, desk_long_bow,
  desk_howling: black). decl_* / ledger3 untouched.
- 19 people cutouts in use (7 pilot + 12 new). Group/room photos (Taft at desk, the Commission, Boxers, Allied march,
  Co. C bell, Villamor, F. E. Warren) stay prints.
- Slot fit: every desk ends <= slot + 0.4 s (rollout_v2.fit: the last <=2.5 s are sped up, 1.0-1.95x; ex_toll and
  desk_bells lost their planned 2 s holds, the dips kept). Quotes end <= slot + 0.15 s; testimony 0.5 s after the take.
- Fixes: pesos camera wider/left (labels no longer cut), seated Aguinaldo smaller and lower; Kipling page + cutout moved
  below the red quote band, name tape off the credit line; ex_toll tapes moved off the FILIPINO SOLDIERS line; source
  credits fade after 3.5 s; teal hand cream on teal grid; cap_ceasefire keeps its 4.65 s (silent insert).

**Weak / open:** endings that relied on a reading hold (stamps, last tapes) now get ~1 s; desk_smith_waller's WALLER
tape still overlaps HIS TESTIMONY; desk_boxers' "= martial arts" touches its tape; ex_guerrilla's END OF 1899 stamp
cut at the left on the last frame (as v1); McKinley's cutout is soft (1132 px source); Kipling/orange wash is still
subtle on warm wood; badges strips are small (Ep 1 size); the peso legend order is from memory (FILIPINAS 1897 / UN PESO).
desk_howling keeps the approved Davenport cartoon (a firing squad drawing) per Ellis's earlier "use it".

## Comic: water cure (Dec 2, 2026)

`pv2_comic_watercure.py` -> `C:/15minhistory_renders/ep3/renders/2d/v2/comic_watercure/comic_watercure.mp4` (20.33 s,
1920x1080, 24 fps) + `_contact.jpg`, 12 stills, `comic_watercure_amb.wav` (the ambience alone). Five Flow panels
(`flow/in/watercure/wc_panel*_r1.jpg`); the act is shown only in shadow (P3), with no face or body and no blood.
- **Replaces** roughcut v4 shots #96 (ch8_c1_r2), #97 (ch8_c1b_r2), #98 + #99 (qc_riley): cut 8:49.005 -> 9:09.355.
  Narration in: ch08 57.196 s (the "Some" at t 0.78); narration out 70.149 s (end of "Panay." at t 12.86); Riley's take at
  t 13.094 (cut 542.099), last word ending at t 19.93 (cut 548.94). The piece runs 0.67 s past the old #99 out (9:08.69), so
  #100 desk_long_bow starts at its src 0.07 (it was -0.60, a held first frame). "The Army's" lands at cut 549.44.
  The voice matches the cut's VO to within 1 ms (cross-correlated).
- Order: P2 can (0-6.25, "torture ... water cure ... waterboarding") > P1 street (to 10.75, "In 1900 ... questioning") >
  P4 witnesses (to 12.72, "a town's mayor on the island of Panay") > P3 shadows, growing to full bleed at 13.2-14.05 under
  the take. Caption boxes (Special Elite 53 px, cream, ink rule; the tab reads SGT. CHARLES RILEY, LETTER HOME, 1900) type
  word by word on v06's word times: box 1 top-left, box 2 bottom-right after his pause. P3 dissolves to P5 from "stream"
  (18.56-19.56). The captions clear over the last 0.3 s.
- The page: ink-grey with fibre and halftone dots, 5 px cream borders, 64 px gutters, eased 0.55 s pans, a light grain
  over everything. A Ken Burns push on every panel (1.0-1.11).
- Living motion (Ellis's note): P1 clouds, 3 gull strokes, palm and foreground sway, dust at the feet; P2 stream streaks,
  splash droplets, drips; P3 stream streaks, puddle ripples, the shadows breathing (5 % toward P5 plus a 1 px drift), leaf
  sway, a cloud shadow on the wall; P4 motes in the doorway light, the fringe swaying, a street shimmer and flicker; P5 drops
  forming and falling from the spout with rings, a bird crossing, the same sway and cloud shadow. Particles come from
  pre-seeded random births, so nothing loops.
- Sound: narration + take raw (voice -18.3 LUFS); ambience -36.6 LUFS: a procedural distant trickle (bubbles low-passed at
  3.4 kHz, air, 37/61/93 ms reflections) under P2 / P3, `bal_dawn_village_loop` low under P1 / P4, and `faucet_drip_spot`
  low on P5's drop impacts.
- **Weak:** in the dissolve the tank turns from a shadow silhouette into wood; P4 is only on screen for ~1.5 s; box 2
  wraps "mouth." onto its own line; the ambience levels haven't been checked by ear; in P3 the can already lies on its side
  (as Flow drew it).

## Dec 3, 2026: decl pages as flat vector cards + the sped pieces re-timed to 1.0x

Ellis (Dec 3): "use cards for declaration pages. Render to look like the real docs in our flat vector style." No scan is
shown in any piece. All renders `C:/15minhistory_renders/ep3/renders/2d/v2/<piece>/<piece>.mp4` (+ `_contact.jpg`, stills),
1920x1080, ffprobe-checked, listed in `v2/v2_pieces.csv` (12 rows added). Never D:, no Blender, nothing committed.

**New `decl_v2.py`** (pv2_svg stage, 24 fps): `python -X utf8 decl_v2.py [piece ...] [--test t ...]`; log `build/v2/decl_v2/render_log.txt`.
- 1776 card: the Stone engraving's layout (0.82 sheet; IN CONGRESS, JULY 4, 1776 in IM Fell SC; Old English title with
  STATES OF AMERICA large; one full-width script block; John Hancock large; six signature columns), flat parchment, flat
  edge band, two fold creases, a flat drop shadow. Real type (IM Fell English Italic) on the opening, the "We hold these
  truths" block (consent line) and the grievance block; every other line is a stylised script stroke.
- Acta cards: the cover (three-line French Script title, as on the NLP manuscript) and a ruled text page in a slanted hand;
  the key phrase "y bajo la protección / de la Poderosa y Humanitaria Nación / Norte-Americana," is set in real type.
  Layout taken from `img/archival/ref_acta_1898/` (reference only, see MANIFEST).
- Marks keep the episode's build-up: orange highlighter band on the line, teal underline 1 (#23), 2 (#66), the loop (#74).

| Piece | Act / ground | Length vs slot | Note |
|---|---|---|---|
| #14 decl_two_declarations | I orange | 4.55 / 4.15 (+0.40) | Replaces the v5 slate (2:33). The 1776 card on the left, the Acta cover and text page over it (the page slides in, 0.45 s); tapes KAWIT, JUNE 12, 1898 and PHILADELPHIA, 1776; the camera pushes into the Acta's phrase by "under"; the band sweeps "y bajo la protección" on "under the protection of" and "de la Poderosa ... Norte-Americana" on "the United States"; a dark tape "THE MIGHTY AND HUMANE / NORTH AMERICAN NATION" (IN ENGLISH, FROM THE SPANISH) from "protection". |
| #2 decl_consent | I orange | 10.05 / 9.65 (+0.40) | Header, then down to the consent line on "the consent"; band on the words; "The people have to say yes." written in the teal hand on a cream slip. |
| #4 decl_question | I orange | 6.25 / 5.85 (+0.40) | LIVING UP TO IT? / WALKING AWAY? on their words. |
| #23 decl_mark1 | I (card fills frame) | 1.75 / 1.74 (free) | underline 1 draws 0.22-0.77 s. |
| #66 decl_mark2 | II | 1.75 / 1.74 (free) | underline 2. |
| #74 decl_mark3 | II | 2.31 / 2.31 (free) | the loop, then 0.45 s dip to black. |
| #68 decl_he_has | II black | 12.38 / 11.97 (+0.40) | Fades up on the whole card; the grievance lights word by word over two lines; teal underline on "burnt our towns". |
| #79 decl_answer | III teal | 10.29 / 9.89 (+0.40) | All marks; strips, Q1 dims on "it was a betrayal"; the six tabs in on "some Americans said", tip on "They lost". |

**Re-timed to 1.0x** (`retime_v2.py`, log `build/v2/retime_log.txt`; small opt-in flags added to the builders, defaults unchanged):

| Piece | v5 cut | Now | Change |
|---|---|---|---|
| ex_paris3 | 17.78 s, sped 1.20x, cut at 14.7 | 14.10 / 13.73 (+0.37) | `b_paris3(v2=True)`: the silent lower-third gag (PHILIPPINES / population / price) is dropped (it needed ~4 s after the line); the empty seats + place card come 0.3 s sooner, the pull-out 0.4 s sooner. |
| ex_to_china | ~5.6 s, sped 1.20x | 5.13 / 4.81 (+0.32) | `b_to_china(v2=True)`: 9TH INFANTRY tape and TIANJIN on "American soldiers"; ends at slot + 0.35; the end camera holds Manila to Tianjin (the tape no longer slides off). |
| crack | 7.87 s, sped 1.24x | 6.25 / 5.85 (+0.40) | `crack.build(hold=0.4)`; the plate is now the v2 desk_liberty_bell's last frame; RIGHT half is the B7 crack-right render `previews/ch1011/ch1011_crackR_r2.mp4` (was the Co. C photo stand-in); 24 fps. |
| ledger3 | 19.07 s, sped 1.20x | 17.97 / 17.57 (+0.40) | `ledger3(v2=True)`: ends 0.4 s after "answered back."; look unchanged (Ep 1-2 Ledger card). |

**Cut builder (`draft_cut3.py`, two small edits):** the #14 slate is now `S(P2('decl_two_declarations'), None)`; in `S()`, a
v2 free insert drops its `speed` (decl_mark1-3 play 1.0x). A plan() dry run puts every listed piece at 1.0x with holds of
0.19-0.33 s. The next cut (v6) picks all 12 up; nothing was re-cut here.

**Weak / open:** the Acta phrase spelling/hyphenation ("Norte-Americana") is VERIFY (no transcription reachable); the slot
is short (4.15 s) so the English tape is on ~2.6 s (read_time wants 3.3), and the piece would breathe better if the cut
started it at "The declaration borrowed words" (54.9 s, now under K2); the close-ups fill the frame with the card, so the act
grid only shows in the openings (two_declarations, consent, he_has); the stylised script strokes are regular arches;
ex_paris3's place card is on ~1.6 s and the lower-third gag is gone; ledger3's last row finishes writing at the line's end.
