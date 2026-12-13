# Ep 4 testimony slots (VOICE lines)

Written by `tools/extract_chapters.py` from `SCRIPT.md`. The narrator does not voice these: Ellis provides the voices.
Each slot is a `[pause]` mark in the chapter's `chNN_*.txt` (0.6 s of silence after `tools/beats.py`); the edit lays
the testimony in at that point and opens the gap to the testimony's length. Consecutive lines in the same exchange
share one slot. A slot after a chapter's last narration line sits after the end of that chapter's WAV.

| # | Ch | Narration line before the slot | Speaker | Quote | Words | Slot in the take |
|---|---|---|---|---|---|---|
| 1 | 1 | ...spring, the President of the United States had told Congress why America was going to war. | Woodrow Wilson, 1917 | "The world must be made safe for democracy." | 8 | ch01 end, after 23.12 s |
| 2 | 4 | ...ng. Just before he became president, he told a crowd in Minnesota about a saying he liked. | Theodore Roosevelt, 1901 | "Speak softly and carry a big stick, you will go far." | 11 | ch04 16.97 s (before "Translation: be polite") |
| 3 | 4 | Years later, Roosevelt told a crowd how he saw it. | Theodore Roosevelt, 1911 | "I took the Isthmus and started the canal and let Congress debate, not about the canal but about me." | 19 | ch04 end, after 106.98 s |
| 4 | 5 | ...t the canal asked Caribbean workers to write down what they remembered. Dottin wrote this. | Alfred Dottin, 1963 | "Death was our constant companion. I shall never forget the train loads of dead men being carted away daily, as if they were just so much lumber." | 27 | ch05 47.71 s (before "About fifty-six hundred") |
| 5 | 6 | ...eep in debt to Europe. In a private letter, Roosevelt said he didn't want to take it over. | Theodore Roosevelt, 1904 | "I have about the same desire to annex it as a gorged boa constrictor might have to swallow a porcupine wrong-end-to." | 21 | ch06 46.06 s (before "Roosevelt didn't. Instead") |
| 6 | 6 | Years later, Roosevelt wrote about the voyage. | Theodore Roosevelt, 1913 | "In my own judgment the most important service that I rendered to peace was the voyage of the battle fleet round the world." | 23 | ch06 end, after 79.15 s (then sub_mid) |
| 7 | 8 | That fall, Wilson gave a speech in Mobile, Alabama. | Woodrow Wilson, 1913 | "The United States will never again seek one additional foot of territory by conquest." | 14 | ch08 16.22 s (before "Translation: no more") |
| 8 | 11 | ...Haiti and asked for help. More than a hundred of his followers signed the letter with him. | Charlemagne Péralte, 1919 | "Cruel and unjust, the Yankees have for four years brought ruin and destruction to our land." | 16 | ch11 23.70 s (before "In the fall") |
| 9 | 11 | ...Haiti and asked for help. More than a hundred of his followers signed the letter with him. | Charlemagne Péralte, 1919 | "We demand that our land be set free." | 8 | same slot as #8 |
| 10 | 11 | ...Haiti and asked for help. More than a hundred of his followers signed the letter with him. | Charlemagne Péralte, 1919 | "We are ready to give everything to free Haiti, and to defend what President Wilson himself declared: the right of small nations to rule themselves." | 25 | same slot as #8 |
| 11 | 12 | ...ragua and Haiti, retired with two Medals of Honor. In 1935, he wrote about his own career. | Smedley Butler, 1935 | "I spent most of my time being a high-class muscle man for Big Business, for Wall Street and for the bankers. In short, I was a racketeer for capitalism." | 29 | ch12 37.29 s (before "A racketeer is") |

Times are from the takes of Dec 4, 2026 (`public/audio/chNN_*.words.json`, "pauses"), after the 1.10 speed-up: the 0.6 s
gap starts at that time. 9 slots, 11 lines, 201 testimony words, about 80 s at 150 wpm. Re-voicing a chapter moves them (read
the new "pauses"), and re-running `extract_chapters.py` drops this column. The other `[beat]` marks are narrator beats, not slots.

**Check before recording the testimony:** `tools/qv4.py` has older wording for two Péralte lines (peralte_1 "ruin and misery",
peralte_3 "...and to make them..."); SCRIPT.md draft 2 says "ruin and destruction" and "...to defend what President Wilson
himself declared: the right of small nations to rule themselves." The card text and the take must match the script.
