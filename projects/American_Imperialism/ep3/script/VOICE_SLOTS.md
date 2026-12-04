# Ep 3 testimony slots (VOICE lines)

Written by `tools/extract_chapters.py` from `SCRIPT.md`. The narrator does not voice these: Ellis provides the voices.
Each slot is a `[pause]` mark in the chapter's `chNN_*.txt` (0.6 s of silence after `tools/beats.py`); the edit lays
the testimony in at that point and opens the gap to the testimony's length. Consecutive lines in the same exchange
share one slot. A slot after a chapter's last narration line sits after the end of that chapter's WAV.

| # | Ch | Narration line before the slot | Speaker | Quote | Words | Slot in the take |
|---|---|---|---|---|---|---|
| 1 | 8 | A soldier from Kansas, Theodore Conley, wrote home about the trenches. | Theodore Conley, Kansas regiment, letter, 1899 | "They are lying everywhere. The trenches are full of them." | 10 | ch08 28.70 s (before "By the end") |
| 2 | 8 | ...n a village, his men burned every house. A senator asked him about the women and children. | Sen. Joseph Rawlins | "But is that within the ordinary rules of civilized warfare?" | 10 | ch08 57.25 s (before "A corporal, Richard"; v6) |
| 3 | 8 | ...n a village, his men burned every house. A senator asked him about the women and children. | Gen. Robert Hughes | "Those people are not civilized." | 5 | same slot as #2 |
| 4 | 8 | ...n a village, his men burned every house. A senator asked him about the women and children. | Sen. Joseph Rawlins | "Then I understand you to say it is not civilized warfare?" | 11 | same slot as #2 |
| 5 | 8 | ...n a village, his men burned every house. A senator asked him about the women and children. | Gen. Robert Hughes | "No; I think it is not." | 6 | same slot as #2 |
| 11 | 8 | A corporal, Richard O'Brien, told the committee about a village on Panay in December 1899. | Cpl. Richard T. O'Brien, sworn, May 19, 1902 | "After that two old men came out, hand in hand. ... probably between 50 and 70 years old. They had a white flag. They were shot down." | 26 | ch08 64.19 s (before "His captain called"; added Dec 3, v6, after slot #2-5) |
| 6 | 8 | ...Charles Riley wrote home about soldiers questioning a town's mayor on the island of Panay. | Sgt. Charles Riley, letter, 1900 | "This was done by throwing him on his back beneath a tank of water and running a stream into his mouth." | 21 | ch08 79.63 s (before "The Army's official"; v6, was 70.18) |
| 7 | 8 | ...lling tall tales. In 1902, under oath, Riley's own captain was asked whether he'd seen it. | Capt. Fred McDonald, sworn, 1902 | "I did; yes, sir." | 4 | ch08 end, after 91.91 s (v6, was 82.46) |
| 8 | 11 | ...ller, whom to kill. Waller asked for an age limit, and in 1902 he testified to the answer. | Maj. Littleton Waller, testifying, 1902 | "He said all capable of bearing arms should be killed ... and he gave the instruction of ten years." | 19 | ch11 13.08 s (before "General Smith also") |
| 9 | 11 | ...istmas Day, with their rice and animals, or lose them, and he explained why in his orders. | Gen. J. Franklin Bell, orders, December 1901 | "Neutrality should not be tolerated. Every inhabitant of this brigade should either be an active friend or be classed as an enemy." | 22 | ch11 37.01 s (before "Inside the zones") |
| 10 | 15 | ...Philippines too. China's minister in Washington, Wu Tingfang, had written about that door. | Wu Tingfang, 1900 | "Her door is wide open to the people of the United States, but their door is slammed in the face of her people." | 23 | ch15 35.71 s (before "So was it") |

Times are from the recorded takes of Dec 1, 2026 (`public/audio/chNN_*.words.json`, "pauses"): the 0.6 s gap starts at
that time. 7 slots, 131 testimony words, about 52 s at 150 wpm. Re-voicing a chapter moves them: read the new "pauses".
