# Ep 4 pronunciation decisions (Dec 4, 2026)

**How it was checked.** Test renders through the series voice and settings (eleven_v4_turbo, stability 0.75, style 0, max pause
0.25, atempo 1.10): `public/audio/pron_test/p1-p3.txt/.wav`. Each hard word was then cut out of the audio by its word timing and
transcribed ALONE with ElevenLabs Scribe (`tools/pron_check.py`), so the transcriber can't guess the name from context; the
same check was run on the final takes (clips in `public/audio/pron_test/clips/`). The assistant can't listen: Scribe shows what
word it sounds like, not the stress, so the rows marked **EAR** still need Ellis.

**Where the respellings live.** In `PRONOUNCE` in `tools/voice.py` (as in Ep 3), applied only to the text sent to the voice.
The `chNN_*.txt` files and the `words.json` keep the real spelling, because the quote cards and slot look-ups read words.json
(a respelling typed into the .txt would reach the screen). Nothing on screen is respelled.

| Word | Target | Sent to the voice | Result | Reason |
|---|---|---|---|---|
| Péralte (6x, ch 11-12) | pay-RALT | **Pay-ralt** | Clips heard as "Payrolled / Payroll", 0.5 s each. **EAR**: check the stress is on RALT | As written it wavered ("Peralt", "Peralta", "Peraltas": a final vowel some of the time). "Pay-RALT" in capitals was fine in ch 11 but in ch 12 the voice SPELLED OUT the letters ("Pay R-A-L-T", 1.3 s), so capitals are out |
| Mobile (Alabama, ch 8) | moh-BEEL | **Mo-beel** | Heard "Mobile". **EAR** | As written, the clip was heard as "mobile app" (MOH-bul, the phone) |
| *Ancon* (2x, ch 5) | an-KOHN | **An-cone** | Heard "Ancone" both times. **EAR**: Ellis's call, AN-kon (the U.S. Navy's usual way) is one line to undo | Named for Ancón, Panama; as written it came out with a short o ("Ancon") |
| Bunau-Varilla (3x, ch 4) | boo-NOH vah-REE-yah | as written | Heard "Buno varia", "Buno various", "Bruno Valeria". **EAR** on the third (100.4 s in ch04): a possible L | No L sound in the tests or the first two; the respelling "Boo-noh Vah-ree-yah" tested no better, so not used |
| Charlemagne | SHAR-luh-mayn | as written | OK | |
| Philippe | fih-LEEP | as written | OK | |
| Culebra | koo-LEB-rah | as written | OK ("Kulebra") | |
| Guantánamo | gwahn-TAH-nuh-moh | as written | OK | |
| Victoriano Huerta (5x) | veek-tor-ee-AH-no WHERE-tah | as written | OK (one clip heard "Where though?", i.e. WHERE-tah) | |
| Veracruz | vair-uh-KROOZ | as written | OK | |
| Pancho Villa | VEE-yah | as written | OK (heard "Via", no L) | |
| Dottin (2x) | DOT-in | as written | OK ("Dutton") | |
| Smedley, Taft, Platt, Monroe, Barbados, Nicaragua, Haiti/Haitian | | as written | OK | |
| isthmus, corollary, coup, protectorate, racketeer | ISS-muss, KOR-uh-lair-ee, koo | as written | OK | |
| Years (1776 ... 1999), 1890s | "seventeen seventy-six", "eighteen nineties" | spelled out by `voice.py number_words()` | OK | |
| "May 20th", "August 15th", "December 31st" | ordinals | as written | OK | |
| "fifty-six hundred" (5,600 is on the card only) | | as written | OK | Scribe writes it "5,600" |
| U.S. | "U S" | as written | OK | |
| "George the Third", "World War One" | | as written | OK | |

Not in the narration (cards or pictures only), so not tested: Dartiguenave, Colón, Corinto, Tampico, Chihuahua, Zelaya,
Port-au-Prince, Miraflores, Gatún, Hay, Bizoton, gendarmerie, corvée. Port-au-Prince (port-oh-PRANCE) and the others will need
this pass if a later draft voices them.

Testimony voices (recorded later): the same names come up in "I took the Isthmus" (ISS-muss) and Péralte's caption only.
