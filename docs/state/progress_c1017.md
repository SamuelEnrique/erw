ready for the desk: route `/design/home` (and the pages its cards open, `/design/home/[id]`), branch `wip/c1017-home`, commit `22755cdc0e` (pass 8), the last pass that has its stills, its film and its readers. Land that commit, not the branch's head: pass 9 (`7128bdbacd`) is on the branch after it and passes the same checks, but a usage limit stopped this window from about 15:02 to 22:00 UTC, past the chain's end at 21:45 UTC, so pass 9 has no stills, no film and no readers and is not offered.

# Chain 1017: the new home page as a preview at /design/home

Energy Research Warehouse (ERW). lab-desktop, window 3, 1 January 2027, sessions 49600 onward (49600 to 49699 checked free: no file or
note on origin/main names one). Worktree `C:/Users/Shared/Documents/erw-c1017`, branch `wip/c1017-home` from origin/main at
`6efb17e842`. It lands nothing; window 1 (chain 1015) lands it. Model spend USD 0. Ends 21:45 UTC.

**If this window stops here:** it has stopped. The chain ended at 21:45 UTC on 1 January 2027 while this window was held by a usage
limit (about 15:02 to 22:00 UTC); nothing was built after the end, and this file and one push of the branch were the only steps
taken after it. Pass 8 is committed and pushed (`22755cdc0e`), its stills, film and counts are in `docs/state/c1017/pass-08/`, and its
three readers' answers are under "Passes". Pass 9 (`7128bdbacd`) is committed and pushed after it with no pass folder: see "Pass 9" for
what it changes and what it still owes (stills at 1440 and 390, a film, three readers). The dev server was stopped by the harness
for low memory during the pause and was not started again. To go on: in the worktree's `site/`,
`npm run dev -- -p 4317`, then `bash docs/state/c1017/tools/capture.sh 03` (a card's own page: add `--page <card id>`; a look that is
not a pass: add `--no-film --out <a folder outside the repository>`). After a dev server start,
`git checkout -- site/AGENTS.md site/data/policy/paused.json` (the dev server rewrites both).

**What the desk should know.** Checked at `22755cdc0e`: `npx tsc --noEmit` exit 0; `tests/test_session49600_home_preview.py` (24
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
14. **The five figures stand inside the ink** (pass 3), along the foot of the first screen, so the first screen is one poster and the
    page turns to paper once. One pass 2 reader asked for it; the other two liked the figures and did not speak to their ground.
15. **The fact's number is amber and no larger** (pass 3). All three pass 2 readers wanted "18%" tied to the map, two by setting it
    three or four times the size. Colour alone was chosen: amber already means this region's power, and a giant numeral over a small
    label is the stock first screen of a generated page.
16. **The fact still rises, and everything else is in place at first paint** (pass 3). Two readers, judging the film's first frame,
    wanted the fact there from the start. The rise takes 0.7 s and is the page's one entrance; the player and the figures no longer
    have one.
17. **A card's form follows its picture** (pass 3): the day's chart beside its sentence; ranked bars beside theirs; a slope led by the
    one figure it ends on, set large (the picture's own value, its small copy at the line's end not shown twice); anything else a
    picture over a sentence. The day's chart stays first, against one reader who would have led with the Northwest's flows: rule 1
    names it first, and it is the day's.
18. **The figure a picture is about is set in cardinal in its sentence** (pass 3): the one whole word of the approved sentence that
    holds the value the picture's strong mark stands on. No word is added, cut, moved or split.
19. **Batteries has no small line** (pass 3 looked): the live set holds no series of the fleet through time, only the newest list.
20. **The pictures on paper draw themselves as they come up the screen** (pass 3), tied to the scroll (CSS `animation-timeline: view()`),
    so none is seen empty and none replays. With reduced motion they are simply there.
21. **The head stays on paper with the mark in ink** (pass 4), as rule 4 asks. Two of pass 3's readers wanted it laid over the map in
    light type; that would put the mark in a light colour.
22. **One accent to a ground** (pass 4, replacing the rule of pass 2): amber on ink, cardinal on paper, each only on the thing a
    picture is about and that figure in its sentence, or, on the first screen, on what is live. All three of pass 3's readers read
    amber above and cardinal below as two sites joined; the band of ink down the sheet now carries amber a second time.
23. **The card led by one figure takes a band of ink across the whole page** (pass 4), its figure as tall as a headline can stand,
    between two paper rows set opposite ways (7 and 5 columns, then 5 and 7). The day's chart still comes first (rule 1).
24. **Only the region's own ties are on the map** (pass 4). The country's other ties, kept faint in pass 3, were read by two readers
    as leftovers of the drawing; they are not drawn.
25. **The camera is closer and Maine runs off the top** (pass 4), so the tie from the north comes in from beyond the frame. A reader
    asked for Quebec and New Brunswick to be drawn; the warehouse's map holds no ground outside the United States and none was made up.
26. **The number still counts up once** (pass 4), as rule 3 asks, against one reader who called it a stock move.
27. **One picture to a row draws with the scroll** (pass 4): the day's chart, the band's, the tall one. The line first; its last
    point and figure only when the line has arrived.
28. **Number pairs in a sentence stay on one line** (pass 4): "USD 6.29", "14 to 20 December", "362 kg" are joined by spaces that do
    not break. No word is changed.
29. **A figure's recent run leads to the figure** (pass 4): name, run, figure, mark, the run in amber and ending on a point at the
    figure's left, as the day's chart ends on its value. Batteries closes the line with no run (decision 19).
30. **The week is a curve along the foot of the map** (pass 4), about a seventh of the first screen's height, with the hour written
    at the line that travels along it. The player's separate strip is gone.
31. **The fact is there at first paint** (pass 5, replacing decision 16). Six readers over three passes judged the first frame and
    found no headline in it. Its lines no longer rise; the number still counts up once, now from the first frame.
32. **The region is lit from where its ties land** (pass 5, replacing the light around it): each tie throws amber into the region from
    its landing place, by as much as it is carrying, under a thin amber coast. Two of pass 4's readers called the glow around the
    coast the stock "highlighted region"; light that enters where the power enters means something.
33. **The five figures have no small lines** (pass 5, replacing decision 29). Readers of passes 2, 3 and 4 each called them
    unreadable, and Batteries can have none (decision 19). The figures are larger, on five equal measures, with no rules between.
34. **The sheet has four weights** (pass 5, replacing decision 23's rows): the day's chart across the whole page and off its left
    edge; three briefs on one line, each under its own rule; the band of ink; and the two-sided picture wide, to close on. Rule 1's
    three sizes are the page-wide pictures, the band and the briefs.
35. **A sentence stands in its picture's empty quarter where the figures leave one** (pass 5). `roomOf` in `page.tsx` reads it from
    the picture's own values: a line that keeps to the lower half over its left part, or a two-sided picture whose upper left is
    clear. Where it is not clear the sentence goes under or beside the picture, as before. No word moves within a sentence.
36. **Ranked bars are thin rules with the figure at the tip** (pass 5), not slabs with figures in a far column.
37. **The band's figure climbs with its line** (pass 5): as the band comes up the screen the other states' lines draw, then
    Florida's, and the figure counts from that line's first value (23) to its last (73). Tied to the scroll, once. The real figure
    holds its place for a screen reader and where less motion is asked for.
38. **Nothing is filled under a line measured from zero** (pass 5): three readers took the tint for a default.
39. **The region is inked, not lit** (pass 6, replacing decision 32). All three of pass 5's readers took the soft light for an
    effect, and two said 924 MW and 2,876 MW looked alike. Fine hatching now spreads from where each tie lands as far as its power
    reaches (12 map units and 30 more for every thousand megawatts), one tie's lines leaning one way and the other's the other, so
    where both reach the ink is crossed. A quiet hour leaves the region nearly bare.
40. **The week plays in fifteen seconds** (pass 6): 90 ms an hour, where it was 140. Pass 5's film showed a day and a half of it.
41. **The fact's number counts within its own digits** (pass 6): from 10 to 18, so the line never shifts and no frame says 0%.
    Rule 3 asks for the count, so it stays; two readers asked for none. For Samuel's ruling below.
42. **The player's button stands where the week begins** (pass 6, replacing decision 30's place): at the start of the curve it
    plays, the curve beginning beside it. The travelling line carries a grip. The headline hangs nearer the curve.
43. **The five figures are one line of type** (pass 6, replacing decision 33's five equal measures): name and figure on one
    baseline, each at its own width, thin rules between, as a paper sets its markets line; a rule draws under one on hover. On a
    phone the strip slides two at a time, none cut, with a thin bar under it that follows the strip.
44. **The briefs keep one order** (pass 6): picture, then sentence, under one rule for the three; three unequal measures; the
    pictures standing on one line, the sentences starting level; every label inside its own column.
45. **The rows a two-sided picture is not about are thin** (pass 6), and its sentence stands at its foot on the right, where the
    bars leave the sheet empty, when half its rows or more run left (`roomOf`). The page's first picture carries its sentence at
    the upper left, its last at the lower right.
46. **The week plays at a pace its figure can be read at** (pass 7, replacing decision 40's pace): 110 ms an hour, the figure and
    the hour written every third hour, a rest at the week's fullest hour and at its end, and the first start waiting for the
    fact's number to land. All three of pass 6's readers called the figure a flicker at eleven changes a second.
47. **No ring at the landings** (pass 7): one reader named it the ping every kit ships. The landing point grows with its tie.
48. **Each tie's hatching runs the way the tie arrives, and its reach has a drawn edge** (pass 7, on decision 39). The reach is
    smaller (10 map units and 22 more for every thousand megawatts), so the region is never wholly covered and the fullest hours
    still differ. One reader asked for a soft edge and one for a drawn one; a drawn arc is what a compass leaves, and the page is
    print, so drawn. One reader called the reach an invented quantity: it is a picture of megawatts, not of distance, and the
    fact's source card says what is counted.
49. **The hour's figure is paper, not amber, and the region's name is gone from beside it** (pass 7): the fact's number is the one
    amber figure on the first screen, and the headline already names the region.
50. **The week's most and least are written on its curve** (pass 7): its scale, at their own places. Not on a phone.
51. **The five figures run across the whole measure, and four can show which way they moved** (pass 7, on decision 43): a small
    triangle, told by shape, against the figure's own earlier reading (a daily price against the reading before it; an hourly
    figure against the same hour a day earlier, within forty minutes), named in the figure's source card. No mark is drawn where
    the two read the same as written (demand today: 531 GW both days) or the earlier reading is not held (Texas's real-time
    table in the live set ends some hours before the newest price). The read is an ornament: if it fails the figure still stands.
    On a phone the figures stand two to a row, the first row at the foot of the first screen and the others under it on the
    ink: the first screen may hold 25 words, so it cannot hold all five.
52. **Three briefs are one wide and two small** (pass 7, replacing decision 44's row): the one drawn over time is set wide, the
    other two beside it, one above the other, each with its sentence beside its picture. Rule 1's three sizes are now plain.
53. **The other states are named in the band, and a sentence beside a giant figure says it in ink** (pass 7): two readers took
    the nine grey lines for texture and two the figure coloured twice for a stock block. A line measured from zero says so at
    its foot (the CO2 brief).
54. **The region is a gauge** (pass 8, replacing decisions 39 and 48): fine hatching enters from the side the power comes in by
    and stops at one straight front, and the inked part of the region's area is the part of its demand that came in over its
    ties in that hour (`eia930_all_demand` beside the ties' megawatts; over the week, the fact's own 18%). Pass 7's readers
    read two hatched discs as a Venn diagram and one called their radius an invented quantity. The share is the fact's own
    quantity. Where in the region the ink lies says nothing about where the power is used, and the fact's source card says so.
55. **The hour's megawatts are written with the hour, at the travelling line** (pass 8, replacing decision 49's place): one
    instrument, not a figure adrift in the sea. The player's mark is a small glyph at the margin beside them, with no ring,
    and the curve keeps the page's margins. A rest at the week's emptiest hour too.
56. **The five figures are a set table** (pass 8, on decision 51): five equal measures on the page's margins, a slot before
    every figure for the mark of which way it moved (a triangle; a small dot where the two read the same; empty where the
    earlier reading is not held), a hairline under each figure because it is a door. On a phone five rows, name left and figure
    right, two in the first screen (25 words allow no more) and three under it on the ink. A bar for "the same" was tried and
    read as a minus sign.
57. **Three briefs stand on one ground line** (pass 8, replacing decision 52's stack): the wide one and two narrow ones, picture
    over sentence, the pictures' feet level and the sentences starting level in one size, end figures one size.
58. **The band's figure is smaller and its names are led to their lines** (pass 8, on decision 53): 152 px at most, not 252, so
    the fact's 18% is not outshouted from below; each state's name is joined to its line's true end by a hair; the names stay
    on a phone.
59. **From the accessibility review** (by hand: AccessLint's audit starts a browser it leaves running, so it was not run): the
    week's most and least say what they are to a screen reader; the slider's spoken value changes only when the written figure
    does (every third hour, not eleven times a second); each card is named by its sentence; a source card's tables are
    separated. Left as they are, with the reason: a card's link is named by its sentence and not by the figures drawn in its
    picture (the card's own page holds them); no heading under the page's one (the page has five sentences and no sections to
    name without adding words a reader sees).
60. **The map stands upright** (pass 9): the country's map is one cone, on which north leans fifteen degrees in New England; the
    picture is turned about the fact's region until north there is straight up, and the window is cut to the region and the
    places its ties set out from, so nothing of either is under the head at a desk. One of pass 8's readers, a cartographer,
    named the lean as the mark of a national map reused.
61. **The region's tone is the share, and no part of it is a place** (pass 9, replacing decision 54): hatching over the whole
    region, its lines as heavy as the part of demand that came in that hour (a line as wide as 18% of the lines' pitch inks 18%
    of the ground). All three of pass 8's readers read the moving front as geography: northern Maine, hatched first, is outside
    New England's grid.
62. **The ties are bands as wide as their megawatts, and named** (pass 9): "New York" and "Canada" where each sets out (EIA's
    week holds Canada as one neighbour). To keep the first screen at 40 words the week's least is no longer written on the curve
    (the travelling line rests there and reads it) and "US oil" is "WTI"; "Batteries" is "Battery fleet", which says the figure is
    what is built. The first screen now stands at exactly 40 words at 1440 and 25 at 390.
63. **One outline for the region** (pass 9): the country's outline is not drawn and the states' borders are left out near the
    region's own edge; the two files do not meet along a coast and drew it twice.
64. **The cards follow one thread, electricity** (pass 9, replacing "newest first" alone): an approved finding about electricity
    comes before one about oil, coal or gas as fuels, newest first within each; seven cards, not six. All three of pass 8's
    readers, and two passes before them, said the facts had no thread. Today that is the day's chart (Brent), CO2 per MWh, the
    generation mix, Florida's gas share, datacenter construction, Virginia's commercial sales and the regions' interchange;
    India's coal and the gasoline spread wait. It is a choice among his approvals, so it is also under "For Samuel's ruling".
65. **Two pairs of briefs, the band's figure at its line's end, every closing bar named** (pass 9): a wide card and a narrow one
    before the band and the same turned round after it, the two pictures of a pair one height; 73% stands at the end of
    Florida's line as 87.20 does at Brent's; all thirteen regions are named at the axis and the two figures are written without
    signs (which way a bar runs is the sign, and the first screen counts "MW in" the other way).
66. **Small ones** (pass 9): a tick at each midnight on the week's curve; the player's mark in a ring again, 36 px, under the
    fact; the fact's number dim while it counts and amber only once it is true; "Energy Research Warehouse" beside the mark in
    the foot; Texas's figure marked against the interval before it when the live set holds one within the hour.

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

Three fresh readers (a graphics desk's design director, a power fund's portfolio manager, a motion designer). Made by a machine:
"partly", all three ("the hero does not; most of what sits under it does"). Would an energy investor stay: "maybe", all three (held by
the first screen and the five figures, lost on the second screen). What they shared, in the order they weighed it:

1. Below the fold one recipe ran six times: picture, sentence, asterisk, only the size changing.
2. Twelve asterisks, each as loud as the figure it follows.
3. On the map: the flow looked the same at 924 MW as at 3,304 MW; grey lines ran under the headline and a dot sat after "imported"
   like a full stop; the hour's figure lay across Cape Cod's coast; "18%" had no tie to the map.
4. The Brent plate was a second dark slab under the dark first screen, empty for a moment as it scrolled in.
5. The small lines beside the figures were noise at 50 px, and Batteries had none.
6. Two accent systems with no visible rule; a ragged last row and dead paper above the foot.
7. The film's first frame showed a map with no headline, player or figures.
8. Two of them took the three bars of the ERW mark for a menu button on the phone (see "For Samuel's ruling").

What they said worked and is kept: the headline's face, size and three lines; the ink ground with one lit region; the player with the
week's own line; the slope chart and the two-sided bars; values at the ends of the lines with no legend or grid; the phone's order.

### Pass 3 (commit `f51aad8447`), `docs/state/c1017/pass-03/`

What changed, each answering a number above: cards in four forms by their pictures, the figure each picture is about set in cardinal
in its sentence (1); the asterisk is 7 px, grey, hung at the figure's shoulder (2); the camera is closer, only the region's own ties
move, each a band as wide as its megawatts with dashes running into the region, the region itself lit by what is coming in, the
other ties faint still lines put out behind the headline, the hour's figure in the Gulf of Maine with its unit fixed in place, and
"18%" in the region's amber (3); the day's chart is on paper beside its sentence, its last value large at the line's end, and every
picture draws with the scroll (4); the figures' lines are 84 px and the figures stand inside the ink (5); amber is now only on the
first screen and cardinal only on paper, the last row's pictures are one height and its sentences start level (6); the player and
the figures are there at first paint (7). The player's line is amber as far as the hour showing and is drawn between the week's own
least and most.

Words between head and foot: 214 at 1440 (first screen 38 of 40), 200 at 390 (first screen 24 of 25). No sideways scroll.
The first try at the capture stopped on the browser's "Screencast is already active"; the second, unchanged, ran.

Three fresh readers (a magazine's creative director, a partner at an energy investment firm, a senior designer of data-story
sites). Made by a machine: "partly", all three ("the first screen mostly does not; everything under it does"). Would an energy
investor stay: "maybe", all three (one "leaning yes for the first screen"). What they shared, in the order they weighed it:

1. Under the fold still one recipe (chart, sentence, one red figure), closing on three equal columns, nothing large, a hole under
   the second card, and "14 to / 20 December" broken across lines.
2. The map's motion too quiet: 924 MW and 2,876 MW still looked alike; about 700 by 400 px of empty ink over the headline; the week's
   curve, "the best control on the page", squeezed into 40 px.
3. The five figures as the stock row of a dashboard: small grey lines that say nothing, marks loose after them, Batteries without one.
4. Amber above and cardinal below, cut hard: "two sites joined at one line".
5. Faint stray lines on the map read as leftovers; both ties ending on one dot read as a diagram; no Canada under the northern tie.
6. Every chart drawing itself the same way; end labels showing before their lines had arrived; the CO2 chart a beige slab.
7. On the phone the hour's figure adrift in the sea; six modules marching.

What they said worked and is kept: the headline's face, size and amber 18%; the region with its state lines and two ties; the week
turning amber as it plays; the day's chart ending on its serif value; the large 73%; the two-sided bars; the date in the head; no
cards, shadows, gradients or icons.

### Pass 4 (commit `44f7badf3b`), `docs/state/c1017/pass-04/`

What changed, each answering a number above: the sheet is a paper row (the day's chart with its sentence under it, beside a table
under its own sentence, its bars let out to the chart's height), a band of ink across the page for the 73% card (the figure about
250 px tall in amber, the slope it ends beside it), and a paper row set the other way round (two cards one over the other beside the
two-sided bars let out to their height); number pairs no longer break (1, 4). The camera is a quarter closer; the region is amber from
dim to bright with light around it at a full hour; each tie is a track as wide as its megawatts with points of light, slow and far
apart in a quiet hour, quick and close in a full one; the week is a curve 116 px tall across the foot of the map, amber with an
amber ground as far as the hour, the hour written at the travelling line (2). The figures are a stock line: name, run in amber,
figure, mark tight at its shoulder, thin rules between (3). Only the region's ties are drawn, each landing at a place of its own;
Maine and the northern tie run off the top (5). One picture to a row draws, label after line; the wash under a line from zero is a
thin tint; every end value is in the serif (6). On the phone the hour's figure stands beside the region and the cards come in five
different forms (7). Mended on the way: the week's label read "20 to 26 December December" where less motion is asked for.

Words between head and foot: 217 at 1440 (first screen 38 of 40), 203 at 390 (first screen 24 of 25). No sideways scroll.

Three fresh readers (a visual-journalism desk's art director, an infrastructure fund's head of research, a typographer who
judges web awards). Made by a machine: "partly", all three, and for the first time all three put the first screen on the other
side ("the hero does not; everything below the first screen does"; "about 70% composed"). Would an energy investor stay: "maybe",
all three ("yes for the first screen, doubtful after the first scroll"). What they shared, in the order they weighed it:

1. Under the fold one chart grammar six times, in zebra bands of two columns; the first paper row "a different, cheaper site";
   the page ending on its weakest row.
2. The five figures still the stock row: lines too small to read, none on Batteries, marks loose (all three).
3. The first frame of the film: no headline, and the whole curve lit before it reset (all three).
4. The light around the region's coast a stock glow spilling into the sea (two); the Great Lakes as smudges under the headline
   (two); the power "from nowhere" (two).
5. The player's button in the hairline's path, the hour's label on it.
6. On the phone: Maine dissolving under the headline, a white strip under the first screen, the figures' strip cut mid-word.
7. Fat bars with their figures far away; the grey fill under CO2.

What they said worked and is kept: the headline and its amber 18%; the region's brightness tied to the hour's figure; points of
light on the two ties "at a rate set by data; nobody generates that"; the week's curve with its hairline, played and unplayed; the
73% against its ten lines; the asterisk; no cards, shadows, icons or gridlines.

Said once, outside what this page can change, and kept here for Samuel: a page dated 1 January that opens its second screen on
Brent for the week of 14 to 20 December reads as stale (the day's chart is whichever the daily scan chose); the five figures show
no time until their mark is opened; a grid reader expects a third tie, from New Brunswick (EIA's Form 930 gives New England two
neighbours, New York and Canada as one; the page draws what the warehouse holds).

### Pass 5 (commit `d9ae4e7a26`), `docs/state/c1017/pass-05/`

What changed, each answering a number above: the sheet in four weights, with the sentences of the first and last pictures standing
in their empty quarters, the bars as thin rules, nothing filled under CO2 (1, 7); the five figures larger on five equal measures,
no small lines, each mark tight at its figure's shoulder (2); the fact there at first paint, the number counting from the first
frame, the curve unlit until the hour reaches it (3); the region lit from its ties' landing places under a thin amber coast, no
light outside it, the ground behind the headline put out to clean ink (4); the player's button under the headline, clear of the
curve (5); on the phone the map begins under the headline, the first screen fills the screen, and the hour's figure stays beside
the region (6). In the band the figure climbs from 23 to 73 as its line draws.

Words between head and foot: 217 at 1440 (first screen 38 of 40), 204 at 390 (first screen 25 of 25). No sideways scroll.

Three fresh readers (a newspaper's graphics editor, a managing director at a private equity firm, a studio's design lead). Made
by a machine: "partly", all three. Would an energy investor stay: "maybe", all three ("yes for the first screen, no by the bottom").
What they shared, in the order they weighed it:

1. The count from 0: for a second the headline says "imported 0%", and the narrower figure shifts the line (all three).
2. The five figures still a row of equal cells; marks loose; on the phone the third cut mid-word (all three).
3. The three briefs: words then picture in one, picture then words in two; "362 kg" past its column; three rules (all three).
4. The light in the region an airbrushed effect, the same at 924 MW as at 2,876 (all three).
5. The closing picture's eleven beige bars as heavy as the two it is about (all three).
6. The player's button orphaned under the headline; nothing showing the hairline can be dragged (all three).
7. The foot of the map running into the week's curve; the unplayed week a grey mass (one).
8. The western tie "starting from nothing in the middle of New York" (one).

What they said worked and is kept: the headline's type and its amber figure; the state outlines and the points of light; the Brent
line off the sheet's edge with its 87.20; the 73% numeral with its lines ("the best thing below the first screen"); direct labels,
no legends or gridlines; two accents only; the phone's first screen.

### Pass 6 (commit `a79b827cf8`), `docs/state/c1017/pass-06/`

What changed, each answering a number above: the number counts within its own digits, 10 to 18, in 700 ms (1); the five figures
as one line of type, and on the phone two at a time with a bar that follows the strip (2); the briefs in one order under one rule,
on one line, labels inside (3); the region inked by hatching as far as each tie's power reaches, and the week in fifteen seconds
(4); thin rules for the rows the closing picture is not about, its sentence at its foot on the right (5); the button at the start
of the curve, a grip on the travelling line (6); the map faded out above the curve, the unplayed week a hairline (7); a ring where
each tie sets out (8). On a card's own page "USD 87.20" and "14 to 20 December" no longer break.

Not done, with the reason: the count is kept (rule 3); the western tie starts at New York's own place on the map, the middle of
the state, because the warehouse holds the flow between the two regions and not the lines it runs on.

Words between head and foot: 217 at 1440 (first screen 38 of 40), 201 at 390 (first screen 22 of 25). No sideways scroll. The
type check, this page's 24 tests and the site-wide set pass.

Three fresh readers (a monthly magazine's digital design director, a utilities equity analyst, a motion designer who has judged
information design). Made by a machine: "partly", all three. Would an energy investor stay: "maybe", all three. What they said
does not give it away grew: the hatching ("an engraver's choice", "no generator does this"), the Brent line, the closing bars with
their sentence in the empty corner, the headline, the hour told in Eastern time. What they shared, in the order they weighed it:

1. The hour's figure changes eleven times a second: "a slot machine" (all three). One tempo, no rest at the peak (two).
2. The five figures stop three quarters of the way across, show no direction, do not look like links; their marks float; on the
   phone two of five over a bar (all three).
3. The three briefs a template row on three baselines, and their facts an almanac's (all three on the row, two on the facts).
4. The coloured figure repeated beside its own giant numeral; the band's nine unnamed grey lines (two).
5. The ring at the landing "the radar ping every kit ships" (one); the reach's circle without an edge (one), a GIS buffer (one),
   an invented quantity that covers the whole region in the fullest hours (one).
6. The hour's figure adrift in the sea in the fact's own amber (one).
7. The week's curve without a scale; whether 18% is much or little (one).

### Pass 7 (commit `3b6cd4f206`), `docs/state/c1017/pass-07/`

What changed, each answering a number above: the week at 110 ms an hour, its figure and hour written every third hour, a rest at
the fullest hour and at the end (1); the five figures across the whole measure, a triangle for which way each moved, the marks
tight and faint, and on the phone two to a row with no bar (2); one brief wide and two small with their sentences beside them (3);
the sentence beside a giant figure in ink, the ten states named at the ends of their lines (4); no ring, the landing point growing
with its tie, each tie's hatching the way it arrives, a drawn edge, a smaller reach (5); the hour's figure in paper, the region's
name gone from beside it (6); the week's most and least written on its curve (7).

Not done, with the reason: the briefs' facts are the approved findings, newest first, and this page does not choose among them
(for Samuel below); a year-earlier week under the curve would answer "much or little" and needs a table this page does not read.

Words between head and foot: 218 at 1440 by the counter, which leaves out words not yet drawn (the ten states' names appear as
the band comes up the screen): 230 with them (first screen 38 of 40); 213 at 390 (first screen 22 of 25). No sideways scroll.
The type check, this page's 24 tests and the site-wide set pass.

Three fresh readers (a Sunday paper's art director, a hedge fund's power and gas portfolio manager, a typographer). Made by a
machine: "partly", all three. Would an energy investor stay: "maybe", all three. Praised and kept: the headline, the Brent plate,
the closing bars with their sentence in the empty quarter (two of three), the phone's first screen, no cards or shadows or icons,
the dots on the ties, the hour told in Eastern time. What they shared, in the order they weighed it:

1. The five figures set by their content and not on a grid; the triangle before the figure at a desk and after it on a phone, on
   two of five; the marks floating at different places ("dirt", "every number looks qualified"); figures that do not look like
   links; a fifth figure alone on a third row on the phone (all three).
2. The two hatched discs a Venn diagram, a mesh at the fullest hour, a shimmer on a phone (two); the radius an invented
   quantity, the ink in the north while the load is in the south, a third tie missing (one).
3. The player's ring pushing the curve off the margin (two); the curve's two labels crossed by it (two).
4. The hour's figure floating in the sea, off the headline's baseline (two).
5. The two small briefs thumbnails or widgets: three sentence sizes, two caption places, four sizes of end figure (all three).
6. The band's names apart from their lines' ends, gone on a phone; 73% far louder than the fact's 18% (two).
7. The closing bars: thick red against thin grey, eleven unnamed (one; two praised them).
8. Brent for 14 to 20 December under a 1 January date; facts an almanac holds (one; for Samuel below).

### Pass 8 (commit `22755cdc0e`), `docs/state/c1017/pass-08/`

What changed, each answering a number above: the five figures on five equal measures with a slot for the direction mark, a
hairline under each, on a phone five rows (1); the region as a gauge, one straight front and one direction of hatching, its inked
part the share of demand that came in that hour (2); the curve on the page's margins, the player's mark a small glyph beside the
hour, the curve's labels clear of it on a halo (3); the hour's megawatts with the hour at the travelling line (4); three briefs on
one ground line, one sentence size, one end-figure size (5); names led to their lines and kept on a phone, the band's figure
smaller (6). The accessibility review's mends are decision 59.

Not done, with the reason: the closing bars stay (two of three praised them); a third tie is not drawn (the week's file holds
two neighbours for New England: New York, and Canada as one); the briefs' facts are for Samuel below.

Words between head and foot: 218 at 1440 and 213 at 390 by the counter, which leaves out the ten states' names until the band
comes up the screen: 230 and 225 with them (first screen 38 of 40 at 1440, 22 of 25 at 390). No sideways scroll. The type check,
this page's 24 tests and the site-wide set pass.

Three fresh readers (a newspaper graphics desk's cartographer, an infrastructure fund's partner, an identity studio's creative
director). Made by a machine: "partly", all three. Would an energy investor stay: "maybe", all three ("for the first screen; no
after the first scroll", two of them). Praised and kept: the first screen and its scrubber with the hour and megawatts at the
travelling line, the Brent plate, the slope chart with its names led to their lines ("the best graphic on the page", two), the
closing bars' sentence in the empty quarter, the phone's first screen, no cards, shadows, gradients or icons. What they shared:

1. The hatched front reads as geography: northern Maine, hatched first, is outside New England's grid; two patches read as a
   fault; nobody can judge 18% of an irregular shape (all three).
2. The map leans (a national map reused) and its coast is drawn twice; the head cuts Maine's top and the northern tie's origin
   at a desk; the ties are hairlines whatever they carry and are not named (two to three).
3. A mark after every figure, about a dozen: "a rule being obeyed", "every number looks qualified" (all three).
4. The count shows 10% before 18%: a false sentence for a moment (all three).
5. The facts have no thread and read as an almanac: Brent, a 1987 gasoline spread, India's coal, 2022 emissions under a page
   dated today and a map of last week; one sentence mould, "against X in 2001" (all three).
6. The row of three: ragged heads, a dead hole over the two small pictures (all three); the gasoline picture's end figures are
   the gap, not the lines (two).
7. The closing picture: eleven of thirteen bars unnamed (all three); its signs run the other way from the first screen's (one).
8. The figures' strip: marks of direction on three of five, "$" where the sentences write USD, "US oil" beside Brent, "Batteries
   58.0 GW" unreadable as built or running, no hour (two to three).
9. 73% a stock big number with dead ink between it and its sentence; it belongs at the end of Florida's line (two).
10. "548" written twice at the week's least; the player's glyph small and alone; no days on a seven-day curve; grey labels of
    10 to 11 px (two).
11. The page just stops: a mark and two links in the foot; "ERW" never spelled out (all three).

### Pass 9 (commit `7128bdbacd`): committed and checked, with no pass folder

A usage limit stopped this window at about 15:02 UTC, after this pass's page was committed and its checks had passed, and held it
until 22:00 UTC, past the chain's end. So pass 9 has **no stills in the repository, no film and no readers**, and the first line
of this file does not offer it. What it changes is decisions 60 to 66, each answering a number above: the tone over the whole
region (1); the map upright, one outline, cut clear of the head, the ties as named bands (2); the number dim until it lands (4);
the cards on one thread, and so no gasoline picture (5, 6); two pairs of briefs with level heads and feet (6); every bar named
and no signs (7); "WTI", "Battery fleet", a mark for Texas when its earlier interval is held (8); 73% at its line's end (9); the
least written once, the player's ring, the days ticked (10); the warehouse's name in the foot (11). Not answered: the marks (3)
and the count itself (4) are rules 2 and 3 of this page, and "$" against USD would take the first screen over 40 words.

Checked at `7128bdbacd`: `npx tsc --noEmit` exit 0; this page's 24 tests exit 0 (the test's own pick of the cards now follows the
thread); the site-wide set exit 0. Words by the capture tool, from two looks that were not kept in the repository: 253 between
head and foot at 1440 and 249 at 390 (12 more once the band's names are drawn), 281 and 277 on the whole page with them; first
screen 40 of 40 at 1440 and 25 of 25 at 390; no sideways scroll. Seen in the first look and mended before the commit (the second look shows the mends): the closing
picture's two figures lay on their neighbours' names (now name and figure on one line); a figure with its unit was cut at a
phone's edge beside the Virginia picture (more room); the foot's name wrapped on a phone (now under the mark). Not seen by anyone
else, and not seen moving: the region's tone changing with the hour, the bands widening, the turned map on a wide screen.

To finish pass 9 (a later window): start the dev server, `bash docs/state/c1017/tools/capture.sh 09`, then
`python docs/state/c1017/tools/frames.py docs/state/c1017/pass-09`, look at all five pictures, send three fresh readers the two
questions, and only then move this file's first line to the commit that holds the pass folder.

## For Samuel's ruling

- **The ERW mark on a phone.** Two of pass 2's three readers took the mark's three bars, at the top left of a phone's screen, for a
  menu button. The mark is the brand's and rule 4 asks for it there in ink, so it is as asked. If it is to read as a mark on a phone
  it needs either more room around it or the word beside it larger; that is a ruling on the brand, not on this page.
- **The lead number's count.** Rule 3 asks that the lead number count up once. All three of pass 5's readers named the count as a
  mark of a template, because for a moment the headline states a figure that is not the fact. Since pass 6 it counts from 10 to 18
  in 700 ms, inside its own two digits, so no frame says 0% and the line does not shift; the first frame still reads 10%. The
  other choice is the figure whole from the first frame, with its amber as the only event. One line of `home.css` either way.
- **Which findings the page shows.** The cards are the day's chart and the approved findings, newest first. Readers of passes 6
  and 7 took India's coal in 2024, a gasoline spread since 1987 and CO2 to 2022 for an almanac on a page dated today. The page
  could prefer approved findings about power, gas and prices, or the newest period; that is a choice among his approvals.
  Pass 9 makes that choice for now (decision 64: electricity first), because five passes of readers asked for a thread; it is
  one regular expression in `facts.ts` (`THREAD`) and one number (`CARDS_MAX`), and his to overrule.
- **A mark after every figure.** Rule 2 asks that each figure carry a small mark that opens a source card, and the page has
  twelve. All three of pass 8's readers read them as hedges ("every number looks qualified") and as a rule being obeyed. One
  mark to a block (one for the five figures, one to a card) or marks that show when a figure is pointed at would answer them;
  neither was done, because the rule says each figure.

## Seen and not mended

- A card page's "Publisher" for the day's chart reads "The warehouse's daily scan of its own tables": true of who made the chart, but
  a reader wants the table's publisher (EIA). The record does not carry it; a lookup in the source registry would.
- The film's GIF dulls the amber (a 256-colour palette); `film.mp4` shows the true colour.
