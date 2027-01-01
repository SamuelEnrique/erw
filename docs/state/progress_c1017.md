ready for the desk: route `/design/home` (and the pages its cards open, `/design/home/[id]`), branch `wip/c1017-home`, commit `ff286171ae` (pass 2). Passes go on until 18:30 UTC and this line is moved to each newer commit that passes the same checks: land the commit this line names when you read it, at 18:45 UTC for the last one.

# Chain 1017: the new home page as a preview at /design/home

Energy Research Warehouse (ERW). lab-desktop, window 3, 1 January 2027, sessions 49600 onward (49600 to 49699 checked free: no file or
note on origin/main names one). Worktree `C:/Users/Shared/Documents/erw-c1017`, branch `wip/c1017-home` from origin/main at
`6efb17e842`. It lands nothing; window 1 (chain 1015) lands it. Model spend USD 0. Ends 21:45 UTC.

**If this window stops here:** pass 2 is committed and pushed (`ff286171ae`), its stills, film and counts are in
`docs/state/c1017/pass-02/`, and three fresh readers were reading it when this was written (their answers are under "Passes" once they
are in; if that part is empty, they were lost and pass 2 has no reader's answer). To go on: in the worktree's `site/`,
`npm run dev -- -p 4317`, then `bash docs/state/c1017/tools/capture.sh 03` (a card's own page: add `--page <card id>`; a look that is
not a pass: add `--no-film --out <a folder outside the repository>`). After a dev server start,
`git checkout -- site/AGENTS.md site/data/policy/paused.json` (the dev server rewrites both).

**What the desk should know.** Checked at `ff286171ae`: `npx tsc --noEmit` exit 0; `tests/test_session49600_home_preview.py` (24
tests) exit 0; the site-wide tests a new page must pass (408, 469, 177, 5153, 5161, 5171, 30064, 49200, 49201, 147) exit 0. Not run
here, because two other windows share this machine's memory: the whole suite and a production build (the page has only been drawn by
the dev server). Files outside the page's own folder that the branch changes: `site/lib/release.ts` (one line, `/design/home` as
`review`), `site/scripts/check-values.mjs` (the page added to `PAGES`), `tests/test_session408.py` (one `EXEMPT` line for
`/design/home/[id]`). It replaces nothing and is in no menu.

## What was asked

The roadmap's recommendation (`docs/reviews/review-2026-12-31-design-roadmap.md` on `origin/wip/c1014-roadmap`, section 6a): version A's
first screen with version B's cards. Seven rules, in the chain's prompt: the fact of twelve words over the map playing the week, a play
control, five live tiles that are doors; cards in three sizes, the day's chart and approved findings only (never items 159 and 114);
300 words, 40 on the first screen at 1440 and 25 at 390; motion in CSS with a reduced-motion twin each; the head with the mark in ink
and the Pacific date at the left, six tabs, Ask at the right, About and Data in the foot; held grids show no price; stills at 1440 and
390 and a ten-second film after each pass.

## Decisions made without a person (each the safe reading)

1. **Items 159 and 114** are the two findings of the year-end page that rest on SPP's curtailed wind (`docs/reviews/rulings-2026-12-17.md`
   item 7; found false on the mended total, `docs/reviews/review-2026-12-24-labs.md`). The page can only ever read the approved daily
   findings (`lib/daily.ts`), which hold neither; as a second lock, no card may rest on a table matching SPP curtailment.
2. **Where the words are counted.** The roadmap's budget (section 6c) counts "words a reader sees with nothing opened, the menu and
   foot not counted". The page is measured that way, and the head's and foot's words are reported beside it. A figure counts as a word.
3. **"CSS only"** is read as: no animation library and no frame loop in script. The dots on the map, the count-up, the tile's tick, the
   card's lift, the source card and the page transition are keyframes, transitions and a view transition. The one script in the motion
   is a 140 ms timer that tells each line of the map which hour of the week it is showing; the easing between hours is CSS.
4. **The map's week** is the one the front design's files hold (20 to 26 December 2026, rebuilt by chain 1011 on 30 December): on
   1 January that is still the last whole week. The five figures are read from the live set on each render.
5. **The figures' doors**: Texas power to `/prices?tab=ercot`, natural gas to `/board`, US oil to `/supply`, US demand to `/grid`,
   batteries to `/storage`. The six tabs lead to each section's first page as the roadmap's table gives it. All are in review.
6. **The day's chart's sentence** (changed in pass 2). The record words its fact as a label ("Brent spot price, weekly mean: 87.2
   USD/bbl in the week of ..., down 6.29 from 93.49 the week before"). The card says the same figures in the same order as a sentence
   ("The Brent spot price averaged USD 87.20 a barrel in the week of 14 to 20 December, down USD 6.29 from USD 93.49 the week before"),
   money written as the approved findings write it. A fact worded any other way is shown as the record has it. The findings'
   sentences are shown as approved, none reworded; a finding is shown only if its sentence has 26 words or fewer and its chart is a
   type the page draws, newest first.
7. **The map** (changed in pass 2): it no longer lies back. It is drawn flat, seen from beside the region the fact is about.
8. **"last week"** (pass 1). The fact ends "last week" only while today (Pacific) is one to seven days after the week's last day; after
   that the two words are dropped rather than made untrue. The twelve-word limit is checked with them.
9. **Six cards, not eight, and no dates on them** (pass 2). Pass 1's readers found the cards too many and their December dates over
   facts about 2024 and 2025 odd. The date is in each card's source card and on the card's own page.
10. **The ink map is kept** against one pass 1 reader, who would have put the first screen on paper: the front design Samuel called
    right has an ink map, and cream paper under a serif is the Financial Times look he does not want.
11. **The small lines beside four figures** (pass 2) are the figure's own recent rows in the live set (Texas: three days of real-time
    prices ending in the figure itself; gas and oil: sixty days; demand: seven days). They are read so that a failed read leaves the
    line out and never fails the page; the figure's own read still fails the build if it fails. Each source card says its line's days.
12. **"N MW in" on the map** (pass 2) is the sum, for the hour showing, of the region's ties in the week file the map is drawn from
    (positive into the region), so it is the same figure the moving lines show. It is not a price, and the region's price is nowhere.
13. **The clock's hour is written "8am"** (pass 2), one word, to keep the phone's first screen at 25 words.

## The design, in short (made with frontend-design, choreograph and animate from the first pass)

- One thing to remember: the first screen is one picture in ink, the region the fact is about lit in amber with its ties moving,
  the fact set on the quiet ground to its west.
- Palette and its rule: ink `#2E2D29`, fog `#F7F3EA`, cardinal `#8C1515`, white. Amber `#F2A33A` is only power moving or a live figure,
  and only on ink; cardinal is only the one mark that matters in a picture, and only on paper.
- Type: Source Serif 4 for the fact, the figures and the cards' sentences; IBM Plex Sans for labels. No capitals as labels, no mono.
- First-screen timeline: the map is there at first paint; the fact's lines rise (0, 90, 160 ms, 700 ms each); its number counts up as
  they land (250 ms, 1 s, once); the player and the five figures follow in one wave with shrinking gaps (300 to 520 ms). Then only the
  data moves: the dots along the ties, the MW figure, the hour. No card has an entrance; the day's line draws with the scroll.
- The five figures: one ruled line on the paper under the map, each a label, a serif figure, its unit, its recent line and a footnote
  mark. On a phone a strip that slides, two in view and the third showing.
- Cards: six, in ruled columns as a newspaper sets them. The day's chart is the one ink plate (it lifts off a cardinal edge); the
  findings are drawn on the paper itself, their values set at the ends of their lines. A card opens into its own page, its picture
  and sentence travelling there (a cross-document view transition).
- The source mark is a footnote's asterisk after the figure; it opens a plain card (the browser's own popover, no script).

## Passes

### Pass 1 (commits `5094fff889` and `ae1f550b6f`), `docs/state/c1017/pass-01/`

Stills at 1440 and 390, `film.gif` and `film.mp4`, `film-frames.png`, `measure.json`. Words between head and foot: 279 at 1440 (first
screen 37), 264 at 390 (first screen 22). No sideways scroll.

Three fresh readers (an art director, an energy investor, a graphics editor). Made by a machine: "partly", all three. Would an energy
investor stay: "maybe", all three. What they shared, in the order they weighed it:

1. The map did not show the headline: New England was a small patch in a corner, the brightest dots were elsewhere, every frame of
   the film looked the same ("a screensaver").
2. The five boxed tiles were the stat row of a dashboard kit; the figures had no direction; the plus in each corner read as "add".
3. The cards were one formula (the same footer of two end labels under each), four plate colours with no rule, a scatter that looked
   random, and too many.
4. Small faults: marks standing alone, a label over the dots, a blank first frame of the film.
5. A white menu over a dark picture, and three accents with no system.
6. Phone: a two-row head, a four-line headline, a cut map, a crushed trace.

What they said worked: the serif headline as one plain fact, the ragged borders of the grid regions, the serif numerals, the waffle,
the Brent line.

### Pass 2 (commit `ff286171ae`), `docs/state/c1017/pass-02/`

What changed, each answering a number above: the map is seen from beside the fact's region, flat, that region's ties amber and heavy
and every other tie faint, with "New England, N MW in" beside it changing by the hour, and the player's line is the region's net
imports through the week (1); the five figures are one ruled line on paper with their recent lines, and the mark is a footnote's
asterisk (2, 4); six cards in ruled columns, one ink plate and the rest on paper, values at the ends of the lines, no footer row, no
dates (3); amber only on ink and cardinal only on paper (5); on the phone the fact stands above the map, the MW figure sits in the
sea, the figures are a sliding strip (6). The map is drawn at first paint (4).

Words between head and foot: 217 at 1440 (first screen 38 of 40), 203 at 390 (first screen 25 of 25). No sideways scroll.
A card's own page was looked at in a browser for the first time (`capture.sh --page chart-2026-12-31`, a look, not kept): it draws.

Readers: three fresh ones (a graphics desk's design director, a power fund's portfolio manager, a motion designer) were reading when
this was written.

## Seen and not mended

- A card page's "Publisher" for the day's chart reads "The warehouse's daily scan of its own tables": true of who made the chart, but
  a reader wants the table's publisher (EIA). The record does not carry it; a lookup in the source registry would.
- The film's GIF dulls the amber (a 256-colour palette); `film.mp4` shows the true colour.
