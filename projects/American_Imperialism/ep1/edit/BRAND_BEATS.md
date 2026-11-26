# Ep 1: channel beats and the layout pass (Nov 24)

The opening, the chapter breaks, the subscribe reminders and the end screen now follow the recent Chunk History videos
(*Paper Bombs* / Balloon War v2 is the reference; its kit is `projects/Balloon_War/v2/src/kit/`). The pieces are made by
`tools/brand_beats.py` into `renders/brand/`, and placed by `edit/EDL.json` (the version before this pass is
`edit/EDL.before_brand_pass.json`).

## The order now

cold open (ch 1 + ch 2) → **intro** (5.5 s, Chunk intro and jingle) → **title card** (5 s) → **logo snap** → ch 3 → snap →
ch 4 → snap → ch 5 → ch 6 → snap → ch 7 → snap → ch 8 → snap → ch 9 → **end screen** (20 s)

| Piece | File | How it matches the channel |
|---|---|---|
| Intro | `renders/brand/intro.mp4` | The `ChannelIntro` exactly as it plays in *Paper Bombs* (cut from its render: 166 frames from 75.20 s, jingle included, the page turn already faded out). Replaces the full 8.7 s `chunk-intro.mp4`. |
| Title card | `renders/brand/title.mp4` | `TitleCard` layout: the pitch room dimmed to 0.4 behind a dark gradient, THE PITCH MEETING on the torn orange highlighter (wipes on at frame 4 with the stamp), the teal Abril subtitle (frames 14-20), "1867 – 1898" written on in teal at frame 24. |
| Logo snap | `renders/brand/break.mp4` | `LogoBreak`'s 44-frame lead: the coral quarter springs onto the teal mark and locks with `chunk_snap.wav` at 0.3 (trimmed before its page turn). Cut from *Paper Bombs* at 161.87 s, so it is the same animation. The chapter before dips to black over 0.53 s (`fade_out`), the chapter after comes up over 0.6 s (`fade_in`). |
| Subscribe note | `renders/brand/subscribe.png` | The kit's teal `Note` "subscribe ↓", lower right (1480, 850), laid over the end of ch 6 after "a stack of paper" (`overlays` in the EDL). |
| End screen | `renders/brand/endscreen.mp4` | `EndScreen.tsx`: logo lockup turning in, THANKS FOR WATCHING, "more stories like this one", two video slots and the subscribe circle in the YouTube end-screen positions, one coral prop (a steamship off the board map), "Image credits in the description". Music: `a_newsroom` (ch 9's cue) at bed level, out over the last 3 s. |

**No snap between ch 5 and ch 6:** the map dive runs straight through that join, and a cut would halve the move.

**YouTube end-screen elements** (Studio, 1920×1080): video A at x 1120, y 175, 604×340; video B at x 1120, y 610,
604×340; subscribe at centre (380, 760), radius 150 (box 230, 610, 300×300). It starts 20 s before the end.

## Voice lines to record (not voiced yet)

The channel's two subscribe plugs are narrated. Draft lines, deadpan and literally true:

1. **Mid-video, end of ch 6, after "Partly because of a stack of paper." (about 72% in, after the climax, before the heavy
   ch 8):** "Quick favor: hit subscribe. It's free, and unlike that treaty, it doesn't need two-thirds of the Senate."
2. **Over the end screen:** "Thanks for watching. If you want more stories like this one, subscribe, and I'll see you next
   time."

Once voiced: add line 1 to ch 6's take (or as its own clip) and move the note's `at` to the word "subscribe"; put line 2
under the end screen and set `T_MORE` / `T_SUB` in `tools/brand_beats.py` to the frames of "more stories" and
"subscribe".

## Layout pass: what's still running off (from the contact-sheet audit of the cut)

The review labels (REUSED…, ROUGH CUT…) were above the safe line; they now sit inside it (`assemble.py`). The rest is
baked into the 2D desk renders and needs those generators re-run, which needs Playwright (not installed on this PC):

| Time (old cut) | Piece (generator) | Problem |
|---|---|---|
| 1:26-1:34 | Alaska cheque and map panel (`ch03_long_desk`, `desk_a.py`) | Panel cut by the top and bottom edges, shifted left |
| 1:20-1:24 | Jefferson quote (`ch03_long_desk`) | Portrait on the left safe line, block crowded left |
| 3:10-3:14 | "the Admiral / captain" note (`quote_cards_3`, `qcard.py`) | Crosses the top safe line |
| 3:42 | Pacific map + COAL meter (`07_federation`, `desk_a.py`) | Runs off the right edge |
| 4:06-4:14 | OUR COUNTRY book card (`quote_cards_3`) | Touches the top of the frame; tag past the right safe line |
| 4:46-4:54, 8:00-8:16, 9:58-10:08 | Strong, Cleveland, Liliʻuokalani quotes (`qcard.py`, QX 900 / QW 860) | Lines end on or past the right safe line |
| 5:24-5:32, 6:22-6:38 | Tariff line and McKinley Tariff layout (`12_13_tariff_ends`, `desk_a.py`) | Sacks and the "2" timeline run off the right edge |
| 9:04-9:06 | "taking away our Charters…" highlight (`declaration_pieces`) | Cut at the left edge |
| 11:26-11:32 | Public Law 103-150 page (`apology`, `desk_b.py`) | Runs off the bottom and left in the push-in |
| 11:48-11:52 | USS Maine photo, TORPEDO HOLE paper (`maine_tease`, `desk_b.py`) | Off the bottom edge |
| 7:46-7:58 | Placeholder slates (planters, Cleveland) | Unfinished scenes |

Fix in the generators: `qcard.py` should centre the portrait-plus-quote block and wrap at x ≤ 1824; the `desk_a` / `desk_b`
cameras should frame each panel inside (96, 54)-(1824, 1026), and the text probe (`desk_a.py --check`) extended to images.
