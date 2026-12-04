# Ep 3 2D cleanup list (main-session review, Dec 2)

Fix these in one pass after Ellis answers the open questions. **Finishing pass (Dec 2): ticked items are done; details in `tools/NOTES_2d.md` "Finishing pass".**

1. [x] `desk_bells` (#75): the "written for Aguinaldo" note stays half-hidden under the cards from about 29 s. Fade it out
   when the Wyoming card lands.
2. [x] `ex_stepping_stones` (#18): the "COAL" gauge label is 22 px; raise it to at least 28 px.
3. [x] Coastlines in #9, #61 and the end of #12 look blobby at Manila Bay scale. Hand-trace the bay and coast (the 1:10m download was not approved).
4. [x] `desk_ep3.py` points at a renamed stereo file and fails. Fix the path.
5. [~] Trimmed where reading time allows: desk_play +1.72, desk_league +1.74, #52 +1.74, #69 +1.82, desk_hay +1.22, #22 +4.05 (the planned lower third). ex_guerrilla stays +2.16 (2.5 s floor, so the edit holds). #18 +1.85, #3 +1.73. Overruns over 2 s: #3, #18, #22, #52, #69, desk_play, desk_hay, desk_league, ex_guerrilla. Either the edit holds,
   or trim the holds.
6. [ ] LEFT FOR THE EDIT. Frame-match the map hand-offs (SH1, B1, K1, HK1) and the crack transition (#70, right half B7) once those 3D renders
   exist.
7. [~] Stand-ins waiting on real items (5 of 7 found and swapped in; 2 still missing):
   - [ ] Hay's Open Door note (FRUS 1899 not reachable by script; Puck still stands in, #21 and #54);
   - [ ] Waller's court-martial page (S. Doc. 213 not found; #58 keeps the Minneapolis Journal column);
   - [x] a photo of the 1946 ceremony (#81);
   - [x] a period seal (#73, 1903 engraving, small);
   - [x] Wu Tingfang's article (#77, NAR July 1900 p. 9);
   - [x] Taft's 1909 portrait (#83);
   - [x] the Insurrection title page (#39).
8. [ ] NOT IN THIS PASS. VERIFY the FY2018 NDAA slip in #75.
9. [ ] LEFT FOR THE EDIT. #61 assumes gap 2 is resolved map-first, with Z1 moved to 29.06 s. Confirm this in the edit.
10. [x] qc_tillman has no portrait: find a real photo of Tillman (LOC has some).
11. [ ] STILL BLOCKED (Dec 2: only the 831x1200 Acta copy exists anywhere searched). #14 is blocked: the real Act page hasn't been found, and its matching phrases need checking.
12. [ ] LEFT FOR THE EDIT (Ellis's takes). Testimony cards (#41, 44, 45, 47, 59, 64, 78): once Ellis's takes exist, re-run `qcard.py --testimony`.
13. [ ] LEFT FOR THE EDIT (Ellis picks). The end screen needs a music cue; Ellis picks it.
