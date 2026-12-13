# Owner B: status Dec 7, 2026 (halftone portraits + draft 2 re-key)

## Resume point (read this first)
- **Portraits are HALFTONE now** (Ellis, Dec 7): `tools/pv4_cut.py` (Ep 3's pv2_cut method: hand-traced silhouette, CLAHE,
  45-degree halftone, cream newsprint border in scissor facets) -> `img/portraits/<name>_ht.png` (14 people) and
  `portraits_ht_contact.jpg`; `HALFTONE_DONE.txt` written. `ex_style4.portrait()` and `qcard4.find_portrait()` return the
  `_ht.png`; `desk_kit4.person_credit()` uses `pv4_cut.PORTRAITS[name]['credit']`. Duotones stay on disk, unused.
  Re-trace: `python -X utf8 tools/pv4_cut.py grid <name>` (grid image in build/pv4/grid/), edit `pts`, `pv4_cut.py <name>`.
- **Everything is keyed to draft 2's recorded narration** (ch 1-13 recorded). Re-keyed: desk_platt, desk_tr (McKinley tape
  dropped), desk_bunau_varilla, desk_mosquito (stamp first, then the swamps flip), desk_monroe, desk_taft, desk_villa,
  desk_july1915, desk_haiti_treaty, desk_constitution (VOTED DOWN -> REFUSED), desk_butler_order ("thirteen years",
  NEXT SESSION: 1930), desk_peralte (slot end fixed: "the occupation" matched too early), desk_fourteen_points; terms
  platt_amendment (shorter definition), monroe_doctrine (slot = the whole Monroe sentence), coup (slot to "murdered."),
  corvee. Quote cards (qv4.py): dottin lead/name/credit, tr_took and tr_fleet leads, tr_police is now narrator-read
  ("an international police power."), no translation lines on tr_police/tr_fleet, Péralte lines 1 and 3 in draft 2
  wording, butler card uses butler_old, tr_stick comma + illo nudged clear of the text.
- Layout fixes (QA): three_presidents (push 0.05, tape lower: the end crop), platt (cutout off the lit Teller line),
  mosquito (stamp framed), fourteen_points (notes sheet no longer cropped right).
- Check keys any time: `python -X utf8 build/check_keys.py desk_ep4` (every scene/Wd.at phrase against the words.json).
- Backups of the pre-Dec 7 code: build/desk_ep4_pre_dec7.py.bak, build/terms_ep4_pre_dec7.py.bak.
- Testimony takes are NOT recorded: quote cards voice them from estimates (takes EST). Re-run `qv4.py --refresh` when the
  v-files land in public/audio/.
- Not touched: comic_peralte.py (another agent builds the comic from Flow panels).
- RENDERED Dec 7 on the real voice: 23 desk, 13 terms, 11 quote cards, endscreen (ch13 VO). Contacts:
  renders/2d/desk_ep4_contact_dec7.jpg, renders/2d/term/terms_contact_dec7.jpg, renders/2d/quote/quote_contact.jpg.
  Overruns all <= 2.0 s; largest: desk_monroe +2.00, desk_presidents_return +1.86, desk_fourteen_points +1.88,
  desk_tr +1.76, term_corvee +1.74, desk_recognize +1.70, desk_convention_vote +1.68, term_platt_amendment +1.64.
- Weak / open: desk_presidents_return NO VOTE stamp is small; desk_treaty_night teal pen line is faint on orange;
  Péralte's only photo is 368 px (soft); Dartiguenave's plate is washed out; the Bunau-Varilla cutout keeps a chair/hand
  blob at bottom right; Monroe/Zelaya/Butler-young/Villa use LoC refs, not the archival file (credits updated).
- Logs: logs/b_desk_dec7a.txt, b_desk_dec7b.txt, b_terms_dec7b.txt, quote/run_dec7.txt; b_render_log.txt (all).

---
# (older) Owner B (desk, terms, docs, brand, comic): status at the 22:00 UTC stop, Dec 4, 2026

## Resume point (read this first)
Script **draft 2** became `script/SCRIPT.md` and ch 1-11 were **recorded at 16:30** (ch 12-13 not yet). Every B piece was
keyed to draft 1's words, so 16 pieces no longer find their phrases in the recorded narration. Next session:
1. `python -X utf8 tools/desk_ep4.py --stills` and `tools/terms_ep4.py --stills`: each `FAILED ... KeyError: '<phrase>'`
   names the phrase to re-key. Read the new wording in `public/audio/chNN_*.words.json` (or `script/SCRIPT.md`), change
   the `scene(...)` slot and the `Wd.at(...)` cues, and check each tape/card still matches what's said.
2. Broken (phrase gone): desk_platt, desk_tr, desk_bunau_varilla, desk_mosquito, desk_monroe, desk_taft, desk_villa,
   desk_july1915, desk_haiti_treaty, desk_constitution, desk_butler_order, desk_fourteen_points (ch 12 not recorded:
   re-key to draft 2), term_platt_amendment, term_monroe_doctrine, term_coup, term_corvee. comic_peralte also needs a
   check (its cue phrases may have changed; it was killed mid-render).
3. Still resolve but re-check the words (draft 2 trimmed lines): desk_peralte (slot fell from ~11 s to 5.8 s: cut its
   cards), desk_presidents_return (ch 12 still estimated), all the others in `logs/b_render_log.txt`.
4. Then render all: `desk_ep4.py`, `terms_ep4.py`, `comic_peralte.py`, `brand_ep4.py end` (once ch13 exists, the VO
   lays itself in). Re-run `docs_ep4.py` only if a card's wording changes.
5. When agent D's `img/portraits/<name>_duo.png` land, re-render every desk piece (placeholders are halftone prints).

Launched in the last minutes (real ch 2-8 narration): desk_three_presidents, desk_come_back, desk_platt_articles,
desk_treaty_night, desk_butler, desk_wilson, desk_recognize, desk_steam_shovel, terms protectorate / diplomacy /
intervention / racketeer. Check `logs/b_final_*.txt` and `logs/b_render_log.txt` for which finished before the stop.

## Tools (ep4/tools)
desk_kit4.py (shared: Ep 3 desk kit pointed at Ep 4, grids per act, person() with D cutout or placeholder, Pad vector
drawing, autocam framing, finish/ffprobe/log; also fixes Ep 3's shadow-box tint bug) · docs_ep4.py (14 vector document
cards) · desk_ep4.py (23 desk pieces, EXPLAINERS_EP4 numbers) · terms_ep4.py (13 term cards) · brand_ep4.py (intro, break,
title with a TITLE slot / `--title`, endscreen) · comic_peralte.py (4-panel comic, a 1.6 s planned breath after "shot him").

## At the stop (21:48 UTC)
Finished on the REAL narration (final unless D's portraits land or Ellis changes things): desk_three_presidents,
desk_come_back, desk_platt_articles, desk_convention_vote, desk_treaty_night, desk_wilson, desk_recognize,
desk_steam_shovel, term_diplomacy, term_intervention. Re-render (killed or out of memory: run at most 3 at once):
desk_butler, term_protectorate, term_racketeer. desk_platt's render in renders/2d/desk_platt is draft 1 and timed to an
estimate: it's stale. Brand (intro, break, title, endscreen) and docs (14 cards + PNGs) are done.

## Dec 7: comic_peralte rebuilt from Flow panels
`tools/pv4_comic_peralte.py` (Ep 3 water-cure comic method; `--stills`, `--at t`, `--masks`) ->
`C:/15minhistory_renders/ep4/renders/2d/comic/comic_peralte.mp4` (19.82 s, 1920x1080, 24 fps, h264 + aac 48k, ffprobed)
+ `comic_peralte_contact.jpg`, 12 stills, `comic_peralte_amb.wav` (ambience alone). Build: `build/v2/comic_peralte/`.
Supersedes the code-drawn `tools/comic_peralte.py` (left untouched). Panels `flow/in/comic_peralte/cp_panel{1,2,3,4,5}_*_r1.jpg`
(P3 alternate `_door_photographer_r1` not used). No body, no weapon, no gore: shadows and aftermath only.
- **Narration:** ch11_peralte.wav 23.90 -> 41.72 (+0.80 s tail). Split at 29.94 (between "him." and "The") and everything
  after shifted **+1.2 s**: the breath is piece 6.04-7.24 (ambience only). Piece times: "In the fall" 0.50, "shot" 5.54,
  "him." ends 5.94, "The Marines tied" 7.34, "photographed" 9.42, "and spread" 10.28, "Haitians" 13.92, "a symbol" 16.86,
  "occupation." ends 19.02.
- **Timeline:** P1 night camp wipes in 0-0.38, holds through "shot him."; dissolve P1 > P2 (ashes, same framing) 5.98-6.68
  in the breath; pan to P3 (door, camera shadow) 6.95-7.45; pan to P4 (handbills) 9.95-10.50; pan to P5 (ridge sunrise)
  13.50-14.05; P5 grows to full bleed 15.27-16.17. Boxes ride with their panels: "Northern Haiti, / the night of /
  October 31, 1919." typed 0.50-2.00; "The next day." on The/Marines/tied (7.34-7.90); "A symbol of the fight against the
  occupation." on the narrator's own words (16.86-18.40); captions clear 19.50-19.80.
- **Motion:** P1 fire flicker + glow breathing + sparks, mist drift, star twinkle, foliage sway, silhouettes creep 1.5 px;
  P2 smoke wisps, ember pulse, mist, stars fading; P3 dust motes + blowing dust, pigeon head bobs, the right pigeon flies off
  on "photographed" (inpainted from the wall), ground shimmer, crowd shadows breathing, palms; P4 palms/banana sway, dog
  breathing, handbill corner lifting, street motes; P5 clouds drifting, valley mist, the painted birds flying (inpainted),
  grass/leaf sway, sun glow brightening. All pre-seeded births, no loops.
- **Sound:** voice -18.5 LUFS (raw), ambience -36.5 LUFS (auto-levelled), mix -18.5 LUFS. Night crickets (low-passed) +
  far wind + smoulder crackle under P1; crickets thin out and pre-dawn birds come in through the breath / P2; far village
  (roosters) + low murmur under P3/P4 with the pigeon's wings at 9.42; dawn birds + wind under P5. Stems from ep3/sfx.
- **Weak:** nobody has listened to the ambience yet (levels by meter only; the cricket loop carries a faint lantern hiss);
  the flying pigeon is a flat gull-like stroke, small and gone in ~0.5 s; the handbill corner lift is very subtle; the
  dissolve P1 > P2 lands mid-breath, so P2 is fully alone only ~0.3 s before the pan; slight inpaint smudge where the right
  pigeon sat; full render takes ~26 min (3 s/frame).
