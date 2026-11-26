# Ep 1 music plan: one track per chunk, eight in all (Nov 25)

A proposal. It replaces the music sections of `RECUT_PLAN.md` (b) and `MUSIC.md` once Ellis signs off. Nothing in the EDLs,
the audio or the code has been changed. The chunks are the eight in `CHUNKING_REVIEW.md` §3 (C1–C8), one logo click between
each. Timestamps are narration seconds in that chapter's `public/audio/*.words.json` (written **ch6 n 96.38**). Video times
(**≈ 7:08**) are estimates.

## The rules this plan keeps

1. **One track per chunk, never two.** A track can drop out and come back inside its chunk (a silence is not a second song),
   but no other track plays there. **Eight tracks in total.** The intro, the title card and every logo click carry only the
   brand's click sounds, as now. The **end screen carries C8's track**, so the `a_newsroom` baked into
   `renders/brand/endscreen.mp4` comes out (re-run `tools/brand_beats.py` with C8's track). Without that it would be a
   ninth track.
2. **Scored like a drama series, not a period piece, and no repeated motif.** Each chunk gets its own sound world, picked for
   what the viewer should feel there. Neighbours always contrast in at least two of these: tempo, density, register, and
   pulse against no pulse. This drops the one-motif architecture in `research/SCORING_RESEARCH.md` §b and the RECUT plan's
   reuse of cue A in ch 9, at Ellis's direction. The callbacks are carried by the pictures instead (the window bookend, the
   Declaration line).
3. **The music tells the viewer how to feel. The narration says what happened.** The voice is deadpan throughout, so the
   music carries the emotion. **Play the pitches straight**: the music believes them, and the irony comes from the cuts into
   silence.
4. **Silence is part of the score.** It goes on all three Declaration lines, every humor hold (1–2 s), the Queen's own words,
   and "Except the asking." During a hole, **mute the track, don't pause it**, so its phrases keep running. Bring it back on the
   downbeat of a new phrase, never mid-phrase.
5. **Levels:** `bed()` from `levels.ts`, 13 LU under the −18 LUFS voice (14 LU in C7 and C8). In the tail, the track lifts to
   ×1.4 over 0.6 s, starting 0.3 s after the last word, then fades over the 0.53 s dip into the click (the RECUT `lift`
   feature). A new track gets measured (`ffmpeg -af ebur128`) and added to `CUE_LUFS` and `music/catalog.json`.
6. **New tracks:** they're sourced from a stock library or made in Suno by the channel's usual method (`music/README.md`
   "Making a new cue"). Keep the channel's bans: no felt piano, pizzicato, ticking clock, solo cello over a pad, clarinet or
   bassoon, music box, ukulele, steel or slack-key guitar, or hula drums. Never search or prompt with "Hawaiian", "island" or
   "tropical". Name new cues with the `ai_` prefix. The description carries no AI-music credit (channel rule).
7. **References** below describe a *feel* to aim for. Nobody needs to license them, and their names never go into a Suno
   prompt.

## The eight tracks at a glance

| # | Chunk | ≈ Video | Feel to cue | Sound world | BPM | Track | Status |
|---|---|---|---|---|---|---|---|
| T1 | C1 The Locked Room | 0:00–0:56 | hushed unease, then the weight of a question | sparse, glassy, intimate, no pulse | free, about 60 | `bw_something_in_the_woods` | **existing, fits** |
| T2 | C2 The Old Guard | 1:08–2:07 | daylight innocence, then the edge of the map | warm acoustic, open air | about 96 | `m_frontier` | **existing, fits** |
| T3 | C3 The Pitch Meeting | 2:09–5:09 | confidence, ambition, the sell | big, bright, driving: strings, brass, piano | 112–120 | `ai_pitches` | **new** |
| T4 | C4 The Same Islands | 5:10–7:06 | convergence, momentum, money with something off | cool mechanical ostinato, low brass later | about 100 | `aw_iron_horse` | **existing, fits** |
| T5 | C5 The Heist | 7:08–9:11 | tension, inevitability, injustice, then a cold aftermath | dark political thriller: low pulse, hits, air | 90–96 | `ai_heist` | **new** (fallback `bw_the_newspaperman`) |
| T6 | C6 He Has, We Have | 9:13–9:35 | grave irony, a charge read aloud | stately, ceremonial, formal | about 66 | `g_founding` (from 33.5 s) | **existing, fits** (upgrade later: `ai_charge`) |
| T7 | C7 Under Protest | 9:37–11:01 | grief with a spine: dignity, resolve, then loss | intimate hymn-like: reed organ or harmonium, a few strings | free, 52–58 | `ai_under_protest` | **new** (temp `rc_resolve` ⚠) |
| T8 | C8 Back to the Question + end screen | 11:03–12:48 | weighing it up, bittersweet clarity, then the next storm | reflective, warm but unresolved, darkening at the end | 72–80 | `ai_reckoning` | **new** |

**The energy across the video:** T1 near-silent, T2 warm and gentle, **T3 the biggest and brightest**, T4 cool and
driving, **T5 the darkest and tightest**, T6 slow and formal, **T7 the quietest**, T8 open and warm, then dark at the very
end. No two neighbours share a tempo band or a lead texture. Pulse alternates with no pulse at the quiet joins (T6 › T7 ›
T8). The two loudest chunks (T3, T5) are never next to each other.

Four tracks exist and four have to be made or found. The new ones replace 13 of the 16 one-feeling cues in
`SUNO_PROMPTS.md` v5, because each new track has to carry its whole chunk, sub-feelings included, as one piece. The v5
Style lines are a fair start, merged as noted under each track.

---

## T1 · C1 The Locked Room (cold open) · 0:00–0:56 · `bw_something_in_the_woods`

- **Story beat:** the Queen is a prisoner in her own palace, and the men who did it are mostly Americans. America's founding
  promise ("the consent of the governed") is set against that, and the series question is asked.
- **Feel:** hushed unease and sympathy, opening into curiosity. Something is wrong in this room, and we're on her side
  before we know why.
- **Brief:** sparse and intimate: a three-note felt-piano question, low muted strings, alto flute, harp. No pulse. Small
  swells, an unresolved ending.
- **Energy curve and hits:**
  - In at frame 0, fading in over 1.0 s, vol **0.166** (RECUT).
  - Its ~15 s swell lands on "The men who put her here aren't a foreign army." (ch1 n 13.50–15.86), so the turn "They're
    mostly Americans." (n 16.08) sits on the swell's crest.
  - **Muted** for the Declaration: from "In 1776" (ch2 n 0.50) through "The people have to say yes." (n 10.10). It's back on
    "The men who locked this door called their government a republic." (n 10.42).
  - The ~40 s swell lands on "betraying its own ideals … or living them out?" (ch2 n 14.96–23.12, "betraying" at n 18.60).
- **Out:** a ×1.4 lift after "First, the old rule." (ch2 n 33.54), held over the dissolve back to the room, then a 1.2 s fade
  with the dip into the intro. The intro, title card and click carry no music.
- **References (feel):** the hushed, curious openings of *The Crown* season 3, the patient restraint of Jóhann Jóhannsson's
  *Prisoners*, and a quiet docuseries cold open that asks before it explains.
- **Existing or new:** **existing, fits.** It's used in one earlier video (*Paper Bombs*, also as its cold open), so it isn't
  worn out. The felt-piano ban applies to new cues, not reuse. *If Ellis wants a fresh one:* search "intimate suspense
  piano strings sparse", "quiet mystery documentary underscore no percussion", "melancholy unresolved ambient strings";
  v5 `ai_locked_room` + `ai_question` merged.

## T2 · C2 The Old Guard · 1:08–2:07 · `m_frontier`

- **Story beat:** America minds its own business (Jefferson), grows across its own continent, buys Alaska (the gold
  joke), and runs out of frontier.
- **Feel:** daylight, warm innocence, America as it liked to see itself, turning uneasy at the edge of the map. It's the
  first breath of fresh air after the cold open.
- **Brief:** a nylon guitar and a solo fiddle trading a folk melody over a light hand drum. Hopeful and open, then low
  strings bring unease in the second half. About 96 BPM, gentle.
- **Energy curve and hits:**
  - In with the fade-up after the click, cue_in 0, vol **0.164**, fading in over 1.0 s.
  - Open and light under Jefferson and Alaska (ch3 n 0.48–29.48).
  - **Muted** from "'Seward's Folly,'" (n 32.70) through the gold nugget's 1 s of nothing. It's back on the next phrase
    after "Then people found gold there." (n 38.28).
  - The cue's turn to unease sits under the frontier paragraph ("For a century …" n 38.58 to "the continent was full." n
    53.96). Nudge cue_in by ear so the low strings arrive on "the edge where their settlements stopped" (about n 41).
  - It doesn't stop dead on "full" (RECUT change): it plays through "So where next?" (n 54.30–55.48).
- **Out:** a ×1.4 lift on the unresolved chord after "So where next?", then a 1.2 s fade with the dip into the click (the
  census sea matching the wall-map sea).
- **References (feel):** Gustavo Santaolalla's spare guitar in *Brokeback Mountain*, the open-plains warmth of a Ken Burns
  Americana bed, and the plain, hopeful fiddle of *Lonesome Dove* (the miniseries).
- **Existing or new:** **existing, fits** (one earlier video, *The Exact Spot*).

## T3 · C3 The Pitch Meeting · 2:09–5:09 · `ai_pitches` (NEW)

- **Story beat:** an empty room, four pitchers, one investor (the United States). The Businessman, the Admiral (and the
  Pacific harbor that "belonged to a queen"), the Preacher and the "Scientist". "It wasn't." Then the Preacher and the
  Scientist were often the same man.
- **Feel:** confidence, ambition, persuasion. We should feel why sensible people bought all four pitches. **The music
  believes the pitch.** It never mocks, never turns sinister. Its comment is made by stopping.
- **Brief:** a polished, self-assured drama score: a driving string ostinato, bright piano chords, warm horns, light
  percussion with claps or a frame drum, no drum kit. 112–120 BPM, a major key, regular 8-bar phrases so the editor can step
  it up at each pitcher. It needs **3:10 or more** as one piece (Extend from the last good section), with at least one
  breakdown to a sustained pad somewhere in the middle.
- **Energy curve and hits:**
  - **Dry until the pitchers appear.** Room tone under the empty room (ch4 n 0.48–17.22) and the silent hard cut on "So let's
    do it for them" (n 18.04).
  - **In** on "A pitch meeting:" (n 19.52), a 2-bar confident intro, vol from `bed()`, fading in over 0.6 s.
  - **Low** (pulse and pad) under the imperialism definition, Britain and the series question (n 23.94–49.42).
  - **Gear 1** on "The Businessman." (n 49.66): the full groove.
  - **Gear 2** on "The Admiral." (n 65.12): horns join.
  - **Thinned** to the pulse under the Mahan quote (n 88.56–95.04), so the words stay clear.
  - **Widest point** on "At the same time, Britain, France and Germany were grabbing colonies" (n 99.72–107.02).
  - **Breakdown** on "Now look at the Pacific." (n 107.28): it drops to the sustained pad. A single held note under "It
    belonged to a queen." (n 114.10–115.66), then 0.5 s of nothing.
  - **Back** on a new phrase at "The Preacher." (n 115.88): warmer, still confident.
  - **Crisp, precise** section on "The 'Scientist.'" (n 134.60).
  - **Hard stop** on "It wasn't." (n 154.54–155.04): 1–2 s of silence, the humor hold.
  - **Back thinned** (bass and pulse only) on "The Preacher and the Scientist were often the same man." (n 155.30), kept
    thin under the Strong quote (n 158.64–169.66).
  - **Out** for "and he called them a race." (n 169.98–171.36), so the line lands dry.
- **Out:** the track's final cadence comes back under the new closing line (CHUNKING_REVIEW fix 1: "… nobody ever put them in
  one room. But they all fit one place."). It buttons on "place", lifts ×1.4 in the 2 s tail, then fades with the dip into
  the click.
- **References (feel):** the self-satisfied grandeur of Nicholas Britell's *Succession* main title (played without its
  wink), the ambition-in-motion of Jeff Beal's *House of Cards* title, and the forward-leaning optimism of Thomas Newman's
  *The Newsroom* opening.
- **Existing or new:** **new.** Nothing in the library is both sincere and long enough. `aw_robber_barons` has menace (it
  comments on the pitch). `w_sea_battle` is heroic but only 1:16. `bw_paper_and_sand` (the RECUT pick) is curious rather than
  confident, and sits too close to T1's world. It's fine as a **temp** for the edit.
  - *Stock search terms:* "confident ambitious orchestral strings ostinato", "corporate drama main title orchestral",
    "optimistic driving strings brass documentary", "power ambition prestige TV underscore", "baroque strings modern
    groove confident".
  - *Suno:* start from v5 #5 `ai_pitches` (it already says "3:00 or more"). Fold in #4 `ai_pitch_room`'s purpose by
    making the intro 2 bars, not a separate cue. Add a `[Break: sustained strings only]` tag about two-thirds in, and fade
    or cut it there by hand.

## T4 · C4 The Same Islands · 5:10–7:06 · `aw_iron_horse`

- **Story beat:** all four pitches fit Hawaiʻi. The dive into Honolulu ("They lived in Honolulu."). The 1875 sugar deal
  and the boom, then 1887: Pearl Harbor and the Bayonet Constitution (THE LINE 1). The McKinley Tariff squeeze, "a fix", a
  new Queen, "For the planters, that settled it."
- **Feel:** convergence and momentum: everything clicking into place. Prosperity with something off underneath. After
  T3's swagger, this one is cooler and impersonal, a machine rather than a salesman.
- **Brief:** a relentless low ostinato (col legno strings, anvil-like metal, a chug that gathers speed), low brass in the
  second half. Impressive, not triumphant. About 100 BPM. Its quiet intro (0–8 s) carries the four questions, and the full
  drive arrives at about 30 s.
- **Energy curve and hits:**
  - In with the fade-up, cue_in 0, vol **0.191**, fading in over 1.0 s.
  - The ostinato sits under the four questions. "Markets?" (ch5 n 3.52), "A navy base?" (n 7.84), "Missionaries?" (n
    10.68) and "And the 'science'" (n 13.26) can each take a hand-placed accent (a muted metal hit) on the question word.
  - It builds through the new pivot line and the dive (CHUNKING_REVIEW fix 2, after ch5 n 15.84), so the dive lands with
    the build.
  - The full drive arrives at about cue 30 s, which falls near "In 1875, a trade deal" (ch6 n 6.14) and runs through
    "Plantations boomed" (n 13.44).
  - The low brass arrives around Kalākaua and the Bayonet Constitution (n 28.62–43.76).
  - **Hard drop** on "Bayonet Constitution" (n 43.96–46.26). It's muted under the Declaration underline and its 1.5 s of
    room tone. It's back on the downbeat at "Then, in 1890, Congress passed …" (n 46.54), lighter: the squeeze.
  - It tightens under "Hawaiʻi's head start was gone overnight." (n 60.26) and "So the planters saw a fix." (n 70.80–72.72).
  - **Thinned** for Liliʻuokalani's entrance (n 79.10–88.30), giving her a moment of space.
  - The last hit is on "For the planters, that settled it." (n 88.52–90.32).
- **Out:** a ×1.4 lift in the 2 s tail on the Liliʻuokalani card, then a 1.2 s fade into the dip and the **new click**. The
  committee room comes up from black (join 41). The cue is 2:05 and the chunk about 1:56, so it fits in one take.
- **References (feel):** the procedural pulse of Cliff Martinez's *Contagion* (a system spreading), the minimalist
  machinery of Philip Glass's *Koyaanisqatsi*, and the "follow the money" momentum of a financial-crime docuseries.
- **Existing or new:** **existing, fits** (one video, *Not in the Picture*). Note that the American West plan reuses it as a
  callback in its Eps 3 and 4. If those ship first, make sure it isn't on three videos before this one. *Fallback search
  terms:* "relentless industrial ostinato documentary", "mechanical pulse strings low brass build", "minimalist momentum
  underscore". Or v5 #6 `ai_same_islands` + #7 `ai_sugar_boom` merged into one 2:00 piece.

## T5 · C5 The Heist · 7:08–9:11 · `ai_heist` (NEW)

- **Story beat:** the Committee of Safety. "This one had help." Stevens lands sailors and Marines from the *Boston*. "I
  yield …" Dole. The flag (THE LINE 2). The planters' version, then Cleveland: "an act of war" and "a substantial wrong".
  "For a moment, Washington's answer was no. Dole refused." The Republic on the Fourth of July. The pineapple payoff. The
  treaty stalls on "a stack of paper." The subscribe plug.
- **Feel:** tension and inevitability, the episode's darkest stretch. Then injustice that nobody undoes, and a held breath
  at the end. Steady and cold, never frantic.
- **Brief:** a political-thriller score: a low string ostinato, a deep pulsing bass, sparse heavy drum hits, rising
  high-string tension, a cold suspended section with no drums. 90–96 BPM, minor, regular 8-bar phrases (there are a lot of
  cuts in and out). It needs **2:20 or more** as one piece.
- **Energy curve and hits:**
  - **In from black:** a low pulse comes up with the fade-up as the lamp clicks off, under "In January 1893, the planters
    acted" (ch6 n 90.58, the line in fix 3).
  - **Dead stop** on "Safety." (n 96.38) with the hard cut to the rifles: 1.5 s of silence.
  - **Dry:** "A small group taking a government by force is called a coup. This one had help." (n 96.62–101.46).
  - **The motor kicks in** 0.2 s before "The help came from the American minister" (n 101.72) and builds to its first peak
    on "the warship USS Boston." (n 109.46–109.92).
  - **Down a level** under "Minister, here, means diplomat" and interventionism (n 110.20–118.52).
  - **Falls to one held low note** under "The Queen would not start a war … under protest:" (n 118.76–125.32), then **out**
    by n 125.4.
  - **Silence** under "I yield to the superior force of the United States of America." (n 125.60–129.18), and it stays out
    through the Dole setup and "Yes, Dole. As in the fruit cups." (to n 135.48), since a humor beat right after her words
    gets no music.
  - **Back low** on "On February 1st" (n 135.80).
  - **Dead stop** on "flag" (n 138.52), the hard cut to THE LINE 2: 1.5 s of silence.
  - **The cold section** (no drums) from "The planters told it differently." (n 143.12).
  - **A rising string line** under Cleveland (n 151.74–173.38), peaking on "put back on her throne." (n 173.38). It's the
    one moment where it sounds as if it might turn.
  - **Silence** for "For a moment, Washington's answer was no." (n 173.64–176.18) and "Dole refused." (n 176.44–177.56) with
    their deadpan holds.
  - **The pulse returns, colder,** on "On July 4th, 1894" (n 177.86).
  - **Out** after "… where the name on those fruit cups comes from." (n 190.94): silence for the payoff hold.
  - **Back, suspended,** on "What the planters wanted …" (n 191.16), then a held, unresolved chord under "But their treaty
    kept stalling in the Senate." (n 198.00–200.16).
- **Out:** a hit on "a stack of paper." (n 203.22). The suspended chord lifts ×1.4 under the subscribe plug and the note,
  then fades over 1.2 s into the dip. With the paper-to-parchment MATCH (CHUNKING_REVIEW), the click lands on silence before
  the Declaration.
- **References (feel):** the cool restraint of Alberto Iglesias's *Tinker Tailor Soldier Spy*, the corporate-wrongdoing
  pulse of James Newton Howard's *Michael Clayton*, and the low, tightening tension of Alexandre Desplat's *Argo*.
- **Existing or new:** **new.** `aw_robber_barons` (RECUT cue E) is smug Gilded Age swagger, too close to T3's confidence
  and too comic for a coup with troops ashore. `j_intrigue` is worn out (eight videos). `g_grip` is only 1:10 and has a
  ticking clock. **Fallback:** `bw_the_newspaperman` (2:40, restrained Washington intrigue that tightens slowly; one earlier
  video), but its walking bass and brushes lean noir.
  - *Stock search terms:* "political thriller underscore tension strings", "espionage drama dark pulse no drums", "conspiracy
    documentary cold ostinato", "tense investigative drama low strings hits".
  - *Suno:* v5 #8 `ai_heist` + #9 `ai_stalled` merged. Keep #8's Style line and add a `[Break: sustained high strings, no
    drums]` section after the first peak and a quiet `[Outro: suspended chord]`. Extend to 2:20.

## T6 · C6 He Has, We Have · 9:13–9:35 · `g_founding` (from 33.5 s)

- **Story beat:** the Declaration's charge against George III ("For taking away our Charters …"). "That was what a king did to
  America. In Hawaiʻi, Americans did it to a queen."
- **Feel:** grave irony, a charge read aloud. A formal, almost courtroom stillness, then the weight landing. After T5's
  thriller, it's a sudden drop into ceremony.
- **Brief:** stately chamber music (harpsichord and string quartet, a slow minuet) darkening into a held low cello note.
  About 66 BPM.
- **Energy curve and hits:**
  - In with the fade-up, **cue_in 33.5**, vol **0.168**, fading in over 0.6 s, under "The Declaration of Independence has a
    list of complaints against King George the Third. One of them:" (ch7 n 0.46–5.50).
  - **Muted** for the grievance itself (n 5.80–12.96): the founding text is read dry, the episode's Declaration rule.
  - **Back** on "That was what a king did to America." (n 13.38), with the held low note under "In Hawaiʻi, Americans did it
    to a queen." (n 16.14–18.80).
- **Out:** a ×1.3 lift on the held note, then a fade with the dip into the click. The next chunk opens in silence.
- **References (feel):** the founding-era chamber writing of Rob Lane's HBO *John Adams*, the court gravity of Debbie
  Wiseman's *Wolf Hall*, and the slow ceremonial weight of *The Crown*'s main title.
- **Existing or new:** **existing, fits for this episode.** But it's now on three videos (*Grip Tighter*, *Good Luck*, *Not in
  the Picture*), which is the channel's worn-out line. This chunk returns in every episode, so the right long-term fix is
  one dedicated signature file, used unchanged in Eps 1–4: v5 #10 `ai_charge` (0:20, with a first 3–5 s that works on its
  own). *Search terms:* "baroque harpsichord strings solemn short", "ceremonial chamber strings grave sting", "stately minuet
  dark ending".

## T7 · C7 Under Protest · 9:37–11:01 · `ai_under_protest` (NEW)

- **Story beat:** the 1895 rising fails. She's arrested, brought "to this room", signs away her throne, is sentenced, and says
  "My palace was my prison." Parole, and "She wrote." The petitions: 21,269 names, "That was the stack of paper" (fix 4), and
  the treaty fails. Her book: "Oh, honest Americans …" [pause] July 7th, 1898: annexed anyway, by joint resolution, because a
  war made a Pacific base useful.
- **Feel:** grief with a spine. Dignity, never pity. Quiet resolve as the count climbs, then plain loss at the flag. It's the
  quietest chunk, and the contrast with T6 is intimacy against ceremony.
- **Brief:** a small reed organ or harmonium with audible bellows, carrying a plain hymn-like tune, and a few sustained strings
  (no solo cello over a pad). Free time, 52–58 BPM, F major with minor turns. The resolve section rises gently but never swells
  big. The last section is one low, hollow sustained chord. It needs **1:30 or more**.
- **Energy curve and hits:**
  - **Dry for the first 24 s:** room tone only under the rising, the arrest, the abdication, the sentence and "My palace was
    my prison." (ch8 n 0.48–24.06). Near-silence is a choice in the heavy chunk, as in *Paper Bombs*' ch 8.
  - **In**, very low, on "She was let out on parole about eight months later, and she didn't stop." (n 24.34), vol from
    `bed(…, 14)`, fading in over 1.5 s. The tune's first phrase starts on "She wrote." (n 28.16–28.68).
  - **Resolve rising** under the petition (n 29.00–40.56), cadencing on "That was the stack of paper." (fix 4). A restrained
    high point on "The treaty never got the votes it needed." (n 40.82–42.76).
  - **Thins** under "In 1898, she published a book …" (n 43.04–47.24).
  - **Out** for her own words, "Oh, honest Americans … so they love theirs." (n 47.46–60.48), and the [pause] (to n 61.40).
    Her voice is alone. (This changes the RECUT plan, which had the hymn's swell under this quote. If it feels too bare in the
    room, let only a held organ chord sit under it at 16 LU, with no melody.)
  - **Back** on the hard cut to the flag swap at "On July 7th, 1898, the United States annexed Hawaiʻi anyway." (n 61.40):
    the low hollow chord, no tune, under the joint-resolution explanation and the war (n 66.08–78.62).
- **Out:** the unresolved chord holds after "looked useful." (n 78.62), lifts only ×1.2 (it's a grave tail), and fades over 2.0
  s with the dip into the click.
- **References (feel):** the restrained, repeating grief of Max Richter's *The Leftovers* ("The Departure"), the spare
  dignity of Arvo Pärt's *Spiegel im Spiegel* as documentaries use it, and the plain hymn-like intimacy of Ken Burns's
  quietest chapters.
- **Existing or new:** **new.** `rc_resolve` (reed harmonium hymn, 1:00) is the closest in the library, but it's an
  ACE-Step cue (⚠, not approved, ask before use). It works as a **temp** from n 24.34, where it just covers the chunk. The
  other library candidates are wrong for this story: `g_world_outside` (the spiritual tradition) and `hb_coffin_ships`
  (Irish).
  - *Stock search terms:* "reed organ hymn instrumental solemn", "harmonium slow dignified documentary", "pump organ
    intimate quiet grief", "sacred minimal strings organ restrained".
  - *Suno:* v5 #11 `ai_under_protest` + #12 `ai_petition` + #13 `ai_annexed` as one piece. Lead with the reed organ (not
    piano), add `[Build: gentle, strings join]` once, then `[Outro: one low sustained chord]`. Exclude `choir` as always:
    "hymn" invites one.
  - *Option for Ellis (not period scoring, but her own music):* **Ke Aloha o ka Haku (The Queen's Prayer)**, which she wrote
    in 1895 while imprisoned in this room. The composition is in the public domain. It would need our own organ-only
    performance from the score, credited on screen, and never imitated by an AI. It would carry real weight here. It's Ellis's
    call, and it should be checked with a Hawaiian cultural reader first.

## T8 · C8 Back to the Question + end screen · 11:03–12:48 · `ai_reckoning` (NEW)

- **Story beat:** "So let's go back to the question." All four pitches spoke the language of American ideals. "But the people
  of Hawaiʻi were never asked." (THE LINE 3) The Ledger. Pearl Harbor. The 1993 apology. "In Hawaiʻi, the answer is both.
  Everything was done in the name of American ideals. Except the asking." Then the war, the *Maine* and the newspaper, and the
  end screen.
- **Feel:** reflection, weighing it up, then bittersweet clarity: an honest, warm, sad resolution, not triumph. At the very
  end, a darker edge (something bigger is coming). Its contrast with T7 is warmth, a gentle pulse and a melody that's allowed
  to sing between the lines.
- **Brief:** a reflective drama score: a gentle piano ostinato (not felt piano: a normal, clear piano), warm sustained
  strings, a soft low pulse. 72–80 BPM, A minor moving toward F major with a minor shadow. One restrained swell. The last
  section darkens: low pulsing strings and a distant deep boom, ending suspended. It needs **2:10 or more**, because it
  also plays under the 20 s end screen.
- **Energy curve and hits:**
  - In with the fade-up, under "So let's go back to the question." (ch9 n 0.48), vol from `bed(…, 14)`, fading in over 1.5 s.
  - **Builds gently** under "All four pitches spoke the language of American ideals … on the Fourth of July." (n 6.14–17.28).
  - **Dead stop** on "But the people of Hawaiʻi were never asked." (n 17.50), the hard cut to the Declaration circle: silence
    through "No vote on annexation was ever held there." (n 20.22–22.60) and its 2 s hold.
  - **Back** on "This series keeps a ledger" (n 22.92) in an even, measured section. Let three phrase starts fall on "What
    America said:" (n 26.10), "What it did:" (n 29.64) and "Who answered back:" (n 32.96). Warmth on "Liliʻuokalani, and
    21,269 of her people." (n 34.12–38.48).
  - **A low shadow** under Pearl Harbor (n 38.74–47.22, "Pearl Harbor." at n 46.86). It softens for the 1993 apology (n
    55.52–61.60).
  - **Thins to one line** on "So, betrayal or expression?" (n 61.98–63.98), then **the one swell** on "In Hawaiʻi, the answer
    is both." (n 64.84–66.74), held under "Everything was done in the name of American ideals." (n 67.10–69.70).
  - **Out** for "Except the asking." (n 70.00–71.18) and the window hold: silence on the Queen.
  - **Back on the hard cut** to the *Maine* tease (n 71.36, join 66), in the track's dark final section: a low pulse rising
    through "a ship that blew up in Havana, Cuba." (n 79.18). A suspended hit on "Or with a newspaper." (n 81.66).
- **Out, the end screen:** the dark section's tail runs under the 20 s end screen at bed level (under the "Thanks for
  watching" line once it's recorded) and fades out over the last 3 s. That replaces `a_newsroom` in `endscreen.mp4`.
- **References (feel):** the honest, reflective Americana of Thomas Newman's *Bridge of Spies* end titles, the open-question
  piano-and-drone cues of Trent Reznor and Atticus Ross in Ken Burns's *The Vietnam War*, and the quiet "previously,
  next time" darkening that ends a prestige drama episode.
- **Existing or new:** **new.** `aw_promise_theme` belongs to the American West series. `r_ending` is worn out (eight videos).
  `bw_a_thousand_cranes` carries a koto line made for *Paper Bombs*. Bringing back T1 would break the one-identity rule (the
  RECUT idea; the window bookend now carries the callback in pictures).
  - *Stock search terms:* "reflective documentary piano strings bittersweet", "thoughtful ending underscore unresolved",
    "emotional restraint drama piano strings pulse", plus a track whose last minute turns "dark tension build" (or pick a
    track that has an alternate "dark ending" version from the same composer, so it stays one track).
  - *Suno:* v5 #14 `ai_reckoning` + #15 `ai_both` + #16 `ai_next` as one piece: `[Verse: piano ostinato, strings]` ›
    `[Swell: warm strings, restrained]` › `[Outro: low pulsing strings, distant boom, suspended]` › `[End]`. Extend to
    2:10.

---

## Hand-offs into the logo clicks (every join)

| Join | Outgoing track | Click | Incoming track |
|---|---|---|---|
| C1 › intro, title › C2 | T1 ×1.4 lift, 1.2 s fade with the dip | brand clicks only (intro 5.5 s, title 5 s, snap) | T2 fades in over 1.0 s with the fade-up |
| C2 › C3 | T2's unresolved chord, ×1.4, 1.2 s fade | snap (sea › sea MATCH) | **none for 18 s**: the empty room plays dry. T3 enters on "A pitch meeting:" |
| C3 › C4 | T3's final cadence on "one place", ×1.4, fade | snap | T4's quiet ostinato fades in with the island card |
| C4 › C5 | T4's last hit on "settled it", ×1.4, 1.2 s fade | **new snap** (the lamp clicks off) | T5's low pulse rises out of black |
| C5 › C6 | T5's suspended chord, ×1.4 under the plug, 1.2 s fade | snap (paper › parchment MATCH) | T6 at cue_in 33.5, fading in over 0.6 s |
| C6 › C7 | T6's held low note, ×1.3, fade | snap | **none for 24 s**: room tone. T7 enters at "She was let out on parole" |
| C7 › C8 | T7's hollow chord, ×1.2, 2.0 s fade | snap | T8 fades in over 1.5 s under "So let's go back to the question." |
| C8 › end screen | T8's dark section continues (hard cut, no dip) | — | the same track, out over the last 3 s |

Two chunks open dry on purpose (C3 and C7), so the click is followed by room tone rather than a new song. That keeps every
other click from feeling like a jingle.

## What to do next

1. **Sign off on the chunk map** (`CHUNKING_REVIEW.md`), especially the new click inside ch 6, which T4 and T5 depend on.
2. **Make or find the four new tracks** (T3, T5, T7, T8). Audition each under the real voice at 13 LU, and reject any take
   that hides consonants. Check the first 30–40 s first.
3. **Temp the edit** with `bw_paper_and_sand` (T3), `bw_the_newspaperman` (T5) and `rc_resolve` (T7, ⚠), and keep T8 to its
   reflective part until a real T8 exists. Every temp still obeys one track per chunk.
4. **Swap the end-screen music** in `tools/brand_beats.py` to T8 when T8 exists.
5. **Retime the hits** against the new `words.json` after the four NEW VO lines are recorded. The ch 4, 5, 6 and 8 timestamps
   above move by the inserted lengths.
