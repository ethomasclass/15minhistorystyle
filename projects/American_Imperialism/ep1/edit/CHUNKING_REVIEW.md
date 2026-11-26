# Ep 1 chunking review: The Pitch Meeting against the Chunk History model (Nov 25)

A proposal. Nothing in `SCRIPT.md`, the EDLs, the audio or the code has been changed. Every new or changed narration line is
marked **NEW VO NEEDED** so Ellis can re-record it. There are four. Timestamps are narration seconds in that chapter's
`public/audio/*.words.json` (written **ch6 n 90.58**). Video times (**≈ 5:10**) are estimates built from the `RECUT_PLAN.md`
positions, plus the extra break and new lines proposed here. The episode runs about **12:50** with the end screen, not 15:00.

The visual plan is the 3D redo (`tests/lookdev/EP1_3D_REDO_SHOTS.md` in the worktree, §3 "Episode transition map").
Join numbers below (**join 41**) are from that table. The "Imperial Isle" scenario isn't used anywhere, and no Ep 2 scene is
planned. The only Ep 2 pointer is the *Maine* tease that the script already ends on.

---

## 1. How the Gilded Age videos chunk (the model)

The model is *Paper Bombs* (Balloon War v2: `Balloon_War/script/SCRIPT_v2_story_arc.md`, `script/v2/ch*.txt`,
`v2/src/ch/*.tsx`) and *Cheap as Dirt* / *Not in the Picture* (American West Ep 2 and Ep 1: `American_West/ep*/script/`).
Five habits show up in every chunk:

| Habit | What it looks like | Example |
|---|---|---|
| **1. One chunk = one chapter = one job** | 1:00–2:20 each. The final chunk can run to about 3:00. Every chunk sits between two logo clicks (`LogoBreak`: dip to black, the coral quarter locks with a click, fade up). The only title card is the episode's own, after the cold open. | *Paper Bombs*: 9 chunks of 1:02–2:17, then 3:00 for the ending. *Cheap as Dirt*: 10 chunks of 64–121 s. |
| **2. It opens by paying the last button** | The first line answers or picks up the line before the click, often word for word. The viewer feels the join because the sentence carries over it. | "So why didn't anyone hear about it?" › click › "Because the newspapers stayed quiet." / "*What do you tell people?*" › click › "That question landed on the desk of a man named Byron Price." / "So it became a race." › click › ch "The Race". |
| **3. A concrete hook in the first 5 seconds** | A date and place, a person, or an object, then the turn. | "May 5, 1945. A Saturday." / "1874. First, a promise." / "Every gold rush goes the same way, in three steps." |
| **4. It closes on a forward pull** | The last line is a short question, a tease or a deadpan landing that points at the next chunk, never a summary. | "So who actually got the gold?" / "Hold onto that phrase." / "And it had already landed." / "But first, a room full of empty chairs." |
| **5. Long loops cross several chunks, and they're paid out loud** | A setup line ("Rei wouldn't find out for decades") is paid later by name or by an unmistakable image. | *Paper Bombs* loop table (A–J): every loop has an "opens" and a "closes" chunk. |

The music follows the chunks. *Paper Bombs* uses one cue per chapter. Ch 5 and 6 share one carried cue, the heavy ch 8 has no
music, and the end screen carries the last chunk's cue (`Ch09.tsx`). That's why the music plan (`MUSIC_PLAN.md`) is built on
the chunk map below.

---

## 2. What Ep 1 does now

The logo clicks today (`BRAND_BEATS.md`): cold open (ch 1+2) › intro, title › ch 3 › ch 4 › ch 5 + ch 6 (no click: the dive)
› ch 7 › ch 8 › ch 9 › end screen. That's **7 chunks**:

| Today's chunk | Length | Against the model |
|---|---|---|
| Cold open (ch 1+2) | 0:56 | **Model-perfect.** Object hook, the question by 0:23, one promise, "We'll come back to this room. First, the old rule." |
| Old Guard (ch 3) | 0:59 | **Model-perfect.** It opens on "stay out of it" and closes on "So where next?", and ch 4 answers both in its first line. |
| Pitch Meeting (ch 4) | 2:54 | **Long but held together** by the four named rounds. It takes 49 s to reach the first pitch, and it closes on a dark fact with no pull. |
| Same Islands + Heist (ch 5+6) | **3:53** | **The problem chunk.** It's twice the model's length, it does two jobs (why Hawaiʻi, then the coup), and its natural break in the middle has no click. Its music had to change cue halfway (RECUT cue D › E). |
| He Has, We Have (ch 7) | 0:21 | A recurring series signature, so it's short on purpose. But it doesn't pick up the button before it ("a stack of paper"). |
| Under Protest (ch 8) | 1:21 | **Strong.** It opens "brought here, to this room" (it pays the cold open's promise) and closes on the war that makes ch 9's tease make sense. It never says aloud that its petition is ch 6's "stack of paper". |
| Back to the Question (ch 9) | 1:26 | **Model-perfect frame** ("So let's go back to the question" › answer › ledger › reversal over the opening image › tease). There's a short digression in the middle (see C8). |

---

## 3. The proposed chunk map (8 chunks, 8 music tracks)

**The one structural change:** add a logo click inside ch 6, between "For the planters, that settled it." (ch6 n 90.32) and
"In January 1893, …" (n 90.58). The 3D plan already goes through black there: join 41 "MATCH through dark (the lamp clicks
off)" opens the committee room. Nothing is re-ordered, and ch 7 stays a standalone signature chunk.

| # | Chunk | Script | ≈ Video | Length | Its job in one sentence |
|---|---|---|---|---|---|
| C1 | **The Locked Room** (cold open) | ch 1 + ch 2 | 0:00–0:56 | 0:56 | Show a queen locked up by Americans, and ask whether that betrays American ideals or lives them out. |
| — | intro, title card, click | brand | 0:56–1:08 | 0:12 | (channel format) |
| C2 | **The Old Guard** | ch 3 | 1:08–2:07 | 0:59 | Show the old rule (stay out of it) and the closing frontier that made people ask "where next?" |
| C3 | **The Pitch Meeting** | ch 4 | 2:09–5:09 | 3:00 | Put the four arguments for empire in one room, each sincere, each "in the name of something Americans believed in." |
| C4 | **The Same Islands** | ch 5 + ch 6 n 0–90.32 | 5:10–7:06 | 1:56 | Show that every pitch fit Hawaiʻi, and how sugar money gave the planters their own reason to want in. |
| C5 | **The Heist** | ch 6 n 90.58–203.22 + subscribe plug | 7:08–9:11 | 2:03 | The coup, done with U.S. help, called a wrong by a U.S. president, and made official on the Fourth of July anyway. |
| C6 | **He Has, We Have** | ch 7 | 9:13–9:35 | 0:22 | Read America's own charge sheet against a king, and turn it around. |
| C7 | **Under Protest** | ch 8 | 9:37–11:01 | 1:24 | The Queen and her people answer back, and annexation happens anyway. |
| C8 | **Back to the Question** | ch 9 + end screen | 11:03–12:48 | 1:25 + 0:20 | Answer the series question for Hawaiʻi ("both … except the asking") and point at the war that made it happen. |

C3 stays long (3:00). It's the one chunk that is a format: four named rounds ("The Businessman." "The Admiral." "The Preacher."
"The 'Scientist.'"), each with its own set and the same crossing-swap camera beat (3D plan §2.2), so each round reads as a small
chunk inside the big one. Section 5 has a split option for it.

### YouTube chapters (suggestion)

The eight chunk titles double as the description's chapter timestamps: 0:00 The Locked Room · 1:08 The Old Guard · 2:09 The
Pitch Meeting · 5:10 The Same Islands · 7:08 The Heist · 9:13 He Has, We Have · 9:37 Under Protest · 11:03 Back to the Question.
Set them from the final cut.

---

## 4. Chunk by chunk

Each card gives the opening line, the closing (hand-off) line, the transition into the next chunk, what works, what doesn't, and
the fix. "Visual" names the join from the 3D plan.

### C1 · The Locked Room (cold open) · 0:56 · ch 1 + ch 2

- **Opens:** "The Queen of Hawaiʻi is a prisoner in her own palace." (ch1 n 0.50)
- **Promise:** "So when America started taking control of other places, was it betraying its own ideals … or living them out?"
  (ch2 n 14.96–23.12), then "It starts with four arguments for going overseas, and some of them still sound convincing." (n 25.62)
- **Closes:** "We'll come back to this room. [beat] First, the old rule." (ch2 n 30.86–33.54)
- **Transition:** the dissolve back to the Queen's room on "We'll come back" (RECUT), a 2 s hold, a dip, then the intro, the
  title card and a click into C2.
- **Verdict:** keep as is. It hits every model beat: a hook without a date, a turn ("They're mostly Americans. Or the sons of
  Americans."), the question by 0:23, a two-part promise (the four arguments, this room), and a "But first" style close (the
  model's "But first, a room full of empty chairs.").

### C2 · The Old Guard · 0:59 · ch 3

- **Opens:** "For most of the 1800s, America had a simple rule for the rest of the world: stay out of it." (ch3 n 0.48)
- **Closes:** "So where next?" (ch3 n 54.30–55.48)
- **Transition:** the census-map sea, a click, then the wall-map sea in the pitch room (join 10: a MATCH across the click, then
  a PULL). The words carry the join too: C3 opens by answering "where next?" with "stop staying out of it."
- **Verdict:** keep as is. It's the cleanest join in the episode and the one to copy.

### C3 · The Pitch Meeting · 3:00 · ch 4

- **Opens:** "By the 1890s, a lot of powerful Americans thought it was time to stop staying out of it." (ch4 n 0.48)
- **Promise:** "So let's do it for them. A pitch meeting: four pitchers, one investor, the United States." (n 18.04–23.58)
- **Closes now:** "By Anglo-Saxon, he meant 'all English-speaking peoples,' and he called them a race." (n 166.30–171.36)
- **Transition:** the Strong quote card, a dip, a click, the ch 5 island card (join 33, a brand cut).

**What works.** The promise is the best in the episode. Each round is announced by name, so the viewer always knows where
they are. "It belonged to a queen." (n 114.10–115.66) is a strong loop seed in the middle.

**What doesn't.**
1. **The muddy start.** The first pitch arrives at n 49.66. Between the promise and the Businessman are the definition of
   imperialism, the Britain aside and the series question again (n 38.72–45.12), which C1 asked about 2:20 earlier.
2. **No forward pull at the close.** The chunk ends on the Strong quote, a dark fact. C4 then opens with a recap ("Four
   pitches. Four different reasons.") to answer a question nobody asked. The model would close on a line that makes the
   viewer want the next chunk.

**Fixes.**

> **1. NEW VO NEEDED** · ch 4, add after the last line (after n 171.36, before the 2 s tail)
>
> *Current last line (keep):* "By Anglo-Saxon, he meant "all English-speaking peoples," and he called them a race."
>
> *Add:* **"These pitches came from different men in different decades, and nobody ever put them in one room. [beat] But
> they all fit one place."**
>
> Why: it closes the chunk on its own opening ("nobody ever put them all in one room", n 10.56–17.22) and turns the click
> into a question (which place?). C4's first image answers it. It's accurate because the dates run from Spencer 1864 to
> Strong 1885 and Mahan 1890, and it says "fit", not "aimed at", because only Mahan wrote about Hawaiʻi himself. The
> rhythm follows VOICE_STUDY rules 1 and 9: a 17-word sentence, then a 6-word landing that ends on "place".

- **Optional cut, no new VO** (Ellis's call): drop "So, in this series' words: was American imperialism a betrayal of American
  ideals, or an expression of them?" (n 38.72–45.12, 6.4 s) and keep "Every one of these pitches was made in the name of
  something Americans believed in." (n 45.42–49.42), which ch 9 pays off. The first pitch then arrives 6 s sooner. Keep the
  line if the full series question is a classroom requirement for this chapter (the `SCRIPT.md` header plans it here).

### C4 · The Same Islands · 1:56 · ch 5 + ch 6 to "that settled it"

- **Opens:** "Four pitches. Four different reasons." (ch5 n 0.52–2.58), then the four questions ("Markets?" … "And the
  'science' told them they had every right.", n 3.52–15.84)
- **Closes:** "For the planters, that settled it." (ch6 n 88.52–90.32)
- **Transition in:** a click from C3's Strong quote to the island card (with the new C3 button, the island card now answers
  "one place").
- **Transition out (new):** the Liliʻuokalani card, a dip, a **new logo click**, then the committee room fading up from
  black as the lamp clicks off (join 41, already built as a move through dark).
- **Inside:** the ch 5 › ch 6 join stays the unbroken dive into Honolulu harbor (join 34), with no click.

**What works.** The four-question stack is the model's "Stack, then 'That means'". The sugar story is told in cause order
(1875 deal › boom › 1887 Pearl Harbor and the Bayonet Constitution › 1890 McKinley Tariff › "a fix" › a new Queen ›
"settled it"). The close is a good deadpan button.

**What doesn't.** The chunk changes subject in the middle and never says so. Ch 5 is about America's four reasons. Ch 6 starts
"Sugar coming into the United States from another country paid a tax at the border" with no line telling the viewer why we're
now talking about tariffs, or whose story this is. The model brings background in "just in time" with a pivot line
(*Cheap as Dirt*: "That's where the railroad comes in.").

> **2. NEW VO NEEDED** · ch 5, add after the last line (after n 15.84, over the dive into Honolulu harbor)
>
> *Current last line (keep):* "And the "science" told them they had every right."
>
> *Add:* **"But the men who most wanted Hawaiʻi to become American didn't live in Washington. [beat] They lived in
> Honolulu."**
>
> Why: it's the pivot from America's reasons to the planters' reasons, and the landing word arrives as the dive lands in
> Honolulu harbor (join 34), so word and picture hit together. It's accurate: the Annexation Club and the Committee of
> Safety (Thurston, Dole and the rest) were Honolulu men. It says "the men who most wanted", not "the planters", because some
> big planters were against annexation, and it keeps rule 5 ("name who did it").

**Edit note.** Ch 6 has to become two assembly units for the new click (for example `ch06a` n 0–90.45 and `ch06b` n
90.45–end), cut from the same take. No re-voice is needed for the split itself.

### C5 · The Heist · 2:03 · ch 6 from "In January 1893" + the subscribe plug

- **Opens now:** "In January 1893, they acted, and they gave themselves a name: the Committee of Safety." (ch6 n 90.58–96.38)
- **Closes:** "But their treaty kept stalling in the Senate. [beat] Partly because of a stack of paper." (n 198.00–203.22),
  then the subscribe plug (`BRAND_BEATS.md` line 1, still to record), the subscribe note, a dip
- **Transition out:** the Senate stack (SE1), a click, the Declaration parchment (join 55, today a plain brand cut)

**What works.** It's the best chunk opener in the episode once it has a click in front of it: a date, a deed and a name that's
also a joke (the hard cut to rifles on "Safety"). It has a real arc: the coup, then "This one had help.", then "I yield", then
both readings (the planters' version, then Cleveland's "act of war"), "For a moment, Washington's answer was no. Dole
refused.", the Fourth of July and the stall. The plug at about 71% sits after the climax and before the heavy chunk, which is
the channel's rule.

**What doesn't.**
1. **A pronoun across a break.** After the new click, "they acted" has no "they". The model restates the subject at a chunk
   start ("That question landed on the desk of a man named Byron Price").
2. **A dense middle.** Four vocab terms arrive in 95 s: coup (n 96.62), interventionism (n 113.64), protectorate (n 135.80) and
   annexation (n 191.16). Three of them come in the first 45 s. This is fixed in the edit (each vocab card gets its full
   hold, and no 3D shot is squeezed under "interventionism"), not in the words.

> **3. NEW VO NEEDED** · ch 6 n 90.58–94.84, re-record one line (one word changes)
>
> *Current:* "In January 1893, **they** acted, and they gave themselves a name: the Committee of Safety."
>
> *Proposed:* **"In January 1893, the planters acted, and they gave themselves a name: the Committee of Safety."**
>
> Why: the chunk now starts after a click, so it needs its own subject. "The planters" is the script's own shorthand for the
> Committee (PL 103-150: it "represented the American and European sugar planters, descendents of missionaries, and
> financiers"). Re-record the whole sentence so the "Safety" timing and the rifle cut stay intact.

- **The hand-off to C6** (no VO): make join 55 a **visual MATCH across the click**: the top sheet of the Senate stack (SE1)
  pushes in until the paper fills the frame, then a click, then fade up on the Declaration parchment at the same scale. The
  "stack of paper" line hangs over the break as a loop. C7 pays it (fix 4).

### C6 · He Has, We Have · 0:22 · ch 7

- **Opens:** "The Declaration of Independence has a list of complaints against King George the Third." (ch7 n 0.46)
- **Closes:** "That was what a king did to America. [beat] In Hawaiʻi, Americans did it to a queen." (n 13.38–18.80)
- **Transition out:** a dip, a click, then C7 fading up on the 1895 rising (N4). The words carry the join: "a queen" ›
  "the Queen's supporters".

**Verdict:** keep as a standalone chunk. It's shorter than any model chunk, but it's the series' recurring George III
signature (SCORING_RESEARCH §b: "every episode"), so it plays like a segment, the same way every episode. Its close is the
best button in the episode. Its weak point is the way in: it doesn't answer "a stack of paper". The paper-to-parchment MATCH
in C5 covers that without words. Fix 4 pays the loop in C7.

### C7 · Under Protest · 1:24 · ch 8

- **Opens:** "In January 1895, the Queen's supporters tried to put her back in power, and they failed. She was arrested and
  brought here, to this room." (ch8 n 0.48–9.28). This pays C1's "We'll come back to this room." (join 56 lands on the cold
  open's first frame.)
- **Closes:** "The country was at war with Spain, and suddenly a navy base in the middle of the Pacific looked useful."
  (n 73.02–78.62)
- **Transition out:** the treaty-bars-to-Pacific explainer, a dip, a click, then C8's question card ("So let's go back to the
  question").

**What works.** It's the quiet chunk the model asks for: no jokes, her own words, space. It pays two loops, the room (C1) and
the treaty stall (C5).

**What doesn't.** The petition is ch 6's "stack of paper", but the narration never says so. After a click and the 22-second
George III chunk, it's about 1:15 since the setup, so the loop only closes for viewers who make the link themselves. The model
pays loops by name.

> **4. NEW VO NEEDED** · ch 8, add after n 40.56 ("… on 556 pages."), before "The treaty never got the votes it needed."
>
> *Current:* "In 1897, Native Hawaiians signed petitions against annexation, and one petition alone gathered 21,269 names, on
> 556 pages. The treaty never got the votes it needed."
>
> *Proposed:* "… gathered 21,269 names, on 556 pages. **That was the stack of paper.** The treaty never got the votes it
> needed."
>
> Why: it closes C5's loop out loud, in six words, after a long sentence (rule 9). It's a callback, not a joke, so it keeps
> the quiet chapter's no-humor rule. Ch 6's "partly because" already carries the history: the petitions were presented to the
> Senate in December 1897, and the treaty never reached two-thirds.

### C8 · Back to the Question · 1:25 + end screen · ch 9

- **Opens:** "So let's go back to the question. Was this a betrayal of American ideals, or an expression of them?" (ch9 n
  0.48–5.86)
- **Answer:** "So, betrayal or expression? [beat] In Hawaiʻi, the answer is both. Everything was done in the name of American
  ideals. Except the asking." (n 61.98–71.18), over the window bookend (joins 64–65)
- **Closes:** "… with a ship that blew up in Havana, Cuba. Or with a newspaper." (n 71.36–81.66). A hard cut to the *Maine*
  tease (join 66), then the end screen.
- **Verdict:** keep. It's the model's ending frame, with the Ledger row spoken and a reversal over the opening image.
- **Minor:** the Pearl Harbor sentence "A base that far from home … 'projects its power.'" (n 47.54–55.20, 7.7 s) delays the
  answer. It's a definition sitting between the evidence and the verdict. An **optional cut, no new VO**, unless the term is
  on the unit's vocab list. "… its name would be the most famous in American military history: Pearl Harbor." is a strong
  enough line to go straight to the 1993 apology.

---

## 5. Options Ellis might prefer (each still fits 8 tracks)

| Option | What changes | Track count | Trade-off |
|---|---|---|---|
| **A (proposed)** | One new click inside ch 6. Ch 7 stays a standalone chunk. | 8 chunks, 8 tracks | Two clicks 22 s apart around ch 7. Acceptable for a recurring signature segment. |
| **B** | Also split C3 at "It belonged to a queen." (ch4 n 115.66): C3a "The Pitch Meeting" (about 2:00) and C3b "The Preacher and the Scientist" (about 1:00). To stay at 8 tracks, **fold ch 7 into Under Protest** (no click between them). | 9 clicks, 8 chunks of music | Every chunk then fits the model's 1–2 minutes. But ch 7 loses its own music identity, and C3b would need a pickup line (for example "The last two pitches weren't about what America could get. They were about why it had the right.", another NEW VO). |
| **C** | Keep today's 7 chunks (no new click) | 7 | Ch 5 + ch 6 stays one 3:53 chunk, with one track for both the sugar boom and the coup. Not recommended. |

---

## 6. Summary of NEW VO lines

| # | Chunk | Where | Line | Type |
|---|---|---|---|---|
| 1 | C3 | ch 4, after n 171.36 | "These pitches came from different men in different decades, and nobody ever put them in one room. [beat] But they all fit one place." | added |
| 2 | C4 | ch 5, after n 15.84 | "But the men who most wanted Hawaiʻi to become American didn't live in Washington. [beat] They lived in Honolulu." | added |
| 3 | C5 | ch 6 n 90.58–94.84 | "In January 1893, the planters acted, and they gave themselves a name: the Committee of Safety." | changed (they › the planters) |
| 4 | C7 | ch 8, after n 40.56 | "That was the stack of paper." | added |

Still to record and **not** counted here: the two subscribe lines in `BRAND_BEATS.md` (the mid-video plug at the end of C5,
and the end-screen thank-you). Together the four lines add about 13 s.

**After re-recording:** regenerate the `words.json` for ch 4, 5, 6 and 8. Move the ch 6 split to the new start of "In January
1893". Shift every later ch 4 / ch 5 / ch 6 / ch 8 `at` in `EDL.recut.json` by the inserted length. Check that the new C4 line's
"Honolulu" lands on the harbor-wide frame of the dive.
