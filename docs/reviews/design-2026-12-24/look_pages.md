# The newspaper's masthead, type and chart frame on fifteen tool pages (chain 1002, part D, 24 December 2026)

Energy Research Warehouse (ERW). Fifteen tool pages in the look of the Thesis Builder pages, as preview routes under `/design/look/`. **Nothing here
is landed and no real page is changed.** Each route calls the real page, so its figures, choices and faults are the real page's; only the
frame around it differs. The routes are in review like every other page: a visitor sees the in-review page.

What was wanted first was the masthead, the colophon and the chart frame of the branch `wip/c1001-front`. That branch was not on GitHub at any look
(every few minutes from 09:00 UTC), so they are built here from the words of the chain's prompt, in `site/components/news/News.tsx` (masthead, kicker, frame
of a drawing, colophon), `Look.tsx` and `look.css` (what a tool page needs besides). If c1001 has its own, only those three files change.

## What the look changes on every page

- The bar of six menus is a masthead: the name of the paper, one line under it, and one row of the fifteen tools with a rule above and below. On a
  phone the row slides under the finger, and the page starts about as high as before.
- Titles are in the serif at the size of a headline; the first paragraph is set as a deck. The page is 1,240 pixels wide and centered, where most tools stop at about 990.
- No tinted boxes. The inputs stand on white under a rule; fields are a line to write on.
- One meaning for a button: what is chosen, and the one thing to press, is white on ink. Red is left for the data.
- Links are ink with a rule under them, not red.
- A drawing has a rule above it, its title, what is measured, and its source under it.
- The page ends in a colophon: what the numbers are read from, and what the page is set in.

## Page by page

Each still shows the real page, the look, the real page on a phone, the look on a phone. "Ready" is the launch audit's word of 22 December.

| Page | Preview | The audit says | What the look does to it, and what it does not mend | Still |
|---|---|---|---|---|
| Should your family get an EV? | `/design/look/ev` | Ready now | The verdict and the chart of costs stand first at the width of the page. The page's words still say "a small square" and "on the left", which binds the drawing | `stills/look/ev.jpg` |
| Research | `/design/look/research` | With mends | The day's finding reads as a story with a headline. Its chart draws itself on arrival, so a still can catch it half drawn | `stills/look/research.jpg` |
| Ask | `/design/look/ask` | With mends | One field on a rule. It still cannot answer before the model key opens again | `stills/look/ask.jpg` |
| The grid | `/design/look/grid` | With mends | The figures are set in a ruled row | `stills/look/grid.jpg` |
| What a datacenter pays | `/design/look/datacenters` | With mends | The inputs lose their box. The sideways scroll of the real page on a phone is gone here (below) | `stills/look/datacenters.jpg` |
| What a battery earns | `/design/look/batteries` | With mends | The three headline figures become the largest thing after the title | `stills/look/batteries.jpg` |
| What a generator earns | `/design/look/generators` | With mends | As the battery's. Since the second pass a phone meets the answer first | `stills/look/generators.jpg` |
| Price board | `/design/look/prices` | With mends | The list of tables and licenses that opens the real page is at the foot, so prices are the first thing seen. Prices of a held grid are covered in the still, not on the page | `stills/look/prices.jpg` |
| Storage | `/design/look/storage` | With mends | Frame and type only | `stills/look/storage.jpg` |
| Curtailment | `/design/look/curtailment` | With mends | Frame and type. Since the third pass the dates no longer print over each other and a phone meets the answer first | `stills/look/curtailment.jpg` |
| The queue | `/design/look/queue` | With mends | Frame and type. Since the second pass a phone meets the answer first, and its charts open on the newest years | `stills/look/queue.jpg` |
| Policy | `/design/look/policy` | With mends | The real page opens on the one view that may not be shown. Since the second pass this preview opens on the next one, "What changed this week" | `stills/look/policy.jpg` |
| Project map | `/design/look/map` | With mends | Frame and type around the same map | `stills/look/map.jpg` |
| Companies | `/design/look/companies` | With mends | The table is ruled, with no box | `stills/look/companies.jpg` |
| The home battery game | `/design/look/home-battery` | With mends | Frame and type; the game is untouched | `stills/look/home-battery.jpg` |

## Checked

All fifteen answer 200 at 1440 and at 390, with one main heading each and nothing that scrolls the page sideways, by `runs/c1002/filmpages.sh` at 12:26 to 12:30 UTC.

## Found on the real pages while doing this

1. **`/cost-of-power` scrolls sideways on a phone.** Cause: the table a screen reader uses for the year bars is 488 pixels wide and placed from the page and not from its figure. One rule, `position: relative` on the figure, ends it.
2. On a phone the generators, curtailment and queue pages put a screen or more of choices before the first answer.
3. `/policy` opens on a view whose license is held. Opening on "What changed this week" would fill it.
4. The price board's first paragraph on a phone is 26 lines of table names.

## For Samuel

1. Is this the frame for the tools, or only for the Thesis Builder and the front page?
2. The row of fifteen tools replaces six menus that lead to more pages than these. If the look lands, the others need a home: a page of contents, or a last item, "All pages".
3. Which page goes first. My order: the EV page (ready now), the price board, the battery.

## The second, third and fourth passes (sessions 44045 to 44050, 14:26 to 15:49 UTC)

The stills in `stills/look/` are the first pass. `stills/look-latest/` holds the same four views (real page and look at the desk, real page and look on a phone) after the fourth.

**Second pass, from my own read.** On a phone each tool opens on its answer; the tool's own panel of choices opens over the page from one bar at the foot
("Change the choices"), and Escape or the bar shuts it. At the desk the title and its first paragraph share the width, so the answer stands a paragraph higher.
Checked in a browser on seven pages at both widths by `docs/state/c1002/tools/choices_check.mjs`: the bar opens the panel, the panel takes the focus and gives it back, and at
1440 there is no bar.

**Third pass, from three fresh readers of all fifteen pages** (`readers/t1_*.md`): venture partner 6.5 of 10, design director 7 at the desk and 5.5 on a phone, machine-made reader 6.
All three said the masthead reads as one paper and the pages under it as fifteen things with a skin. What was done, worst first:

1. **What a page is for is on its first screen.** The map stands before the eighteen totals (it began about 1,450 pixels down). Ask has its field back on a phone; my own bar had hidden it. The large
   figures on Curtailment and the queue stand before the paragraph. Research's finding stands before its search form. The companies list on a phone shows the megawatts it is ranked by.
2. **Nothing is drawn wrong or empty.** Dates under a chart no longer print over each other: a label that would touch the one before it is left out, and is still on hover and in the chart's table.
   A chart wider than a phone opens on its newest years. The empty chart beside the price list is not drawn until a row is chosen. Row lines in tables are whole.
3. **One form for one job.** One kind of tab, under the title, ruled in ink; one mark, a plus, on everything that opens; rules as wide as their column; a figure that stands alone is in the serif.

**Fourth pass, from three new readers** (`readers/t2_*.md`): venture partner 7 of 10, who would now open the next page on 13 of 15; design director 7 at the desk and 6 on a phone; machine-made reader 6.5.

1. **Type was printed over type** in the battery's column of choices, where three folds say their setting under their name. My own mark for a fold had caused it; mended.
2. **A phone's chart lost its scale as it slid.** The scale and the key now stay at the left while the bars move under them.
3. **Choices looked like a list.** Each has a line under it, and a thick one under what is chosen. The battery's tax form has its labels at the left over their fields, and no boxes.

Also: one red figure a page; the queue's four figures in one row; one rule and not two between a section's name and its chart; the key printed once where the drawing names its own
series; the choices stay beside the answer at the desk as the page moves; a button that waits for words is an outline and not a gray block.

**Fifth pass, from three more readers** (`readers/t3_*.md`, 16:41 to 17:02 UTC): venture partner 7 of 10; design director 7.5 at the desk and 6.5 on a phone; machine-made reader 6.5. The stills in `stills/look-latest/` were taken again after the sixth.

1. **A gray blur cut the figures at a table's edge.** It is the site's own mark for "more this way". In the look it is one upright hairline. On a phone, two tables that were sentences (Research's findings, Policy's actions) are read down and not across, and the price board shows
   each price and its day whole.
2. **The price board's rows were of two heights.** The last column, out of sight at the right, held two more lines in some rows. They stand on the row's own line.
3. **Five small things that differed from page to page.** Every table starts at the margin. The button that gets the answer is black, Ask's included. A figure of the first rank is in the serif. A list of choices has a line only under what is chosen. A rule is not doubled where one block ends and the next begins.

**Sixth pass, from two more readers** (`readers/t4_*.md`, 17:25 to 17:33 UTC): design director 7.5 at the desk and 6.5 on a phone; machine-made reader 7. The stills in `stills/look-latest/` are of this pass.

1. **Two grids were one red.** On Storage, ERCOT and ISO-NE had the same color in the lines and in their names, because the tool gives New England the color of gas and that is this look's own red. ISO-NE is plum there.
2. **A phone table showed its labels and none of its figures.** On Datacenters the first column folds, and the counts are in sight.
3. **Marks that did not look meant.** Notes under a wide table ran 200 characters to a line and now keep the width of every other note. The rule beside the grid page's column ends with the column. The price board has one rule under its title. Its small lines are ink with a red last day. A bar that slides on a phone has its track.

What the two readers left for the tools themselves, because the frame cannot reach it: Curtailment's months are 90 pixels wide on a phone; the queue's phone charts lose their unit as they slide; Research's first chart is empty until it has drawn itself; the battery and generator forms cut a price year
through its figure; and words from the workshop show on the page ("(internal)", "tag rule version 3", "license needed actions", a file's path). With those mended the director puts the pages at 8.5 at the desk and 7.5 on a phone.

## What a landing would have to do properly

The look moves some parts on the screen and leaves them where they are in the page's code, because no real page is changed here. Someone who listens to a page or moves by the
Tab key still meets the old order: the totals before the map, the paragraph before the figures, the tabs before the title. If the look lands, those five moves belong in the
pages themselves: `/map`, `/curtailment`, `/queue`, `/storage` and `/play/ev`. Two more are mended here by a script after the page is drawn, and belong in the shared chart files
(`site/components/svgchart.tsx`, `components/tool/GroupedBars.tsx`, the queue's own drawings): the labels that touch, and a wide chart on a phone that opens on its newest years and holds its scale. When a price row is chosen the list narrows to make room for the workbench; the real page keeps
that room empty on purpose so that nothing moves. Which is better is a choice for Samuel.

Still weak, and the tool's own: long first paragraphs (the queue's is eleven lines on a phone), a wall of some forty buttons on Policy, "the number on the
left" on a phone where nothing is at the left, and Research's lead chart, which draws itself on arrival.

## The front page's own head and foot (sessions 44102 and 44104, 25 December 2026)

Chain 1001's front reached GitHub after the passes above, so the frame built from the prompt's words is gone. All fifteen pages now carry the front's masthead and colophon as they stand at its pass 48:

- One edition strip (place and day, tables and rows, "Every number has a source"), the paper's name in cardinal between two ears, a thick and a thin rule, and nine sections. Under them stands a line of the tools in that section, so every one of the fifteen is reached from its section and no page lists all fifteen.
- The right ear asks the warehouse a question, as on the front. On a phone it stands under the name.
- The foot is the fog band and the red card, from edge to edge. On a phone with a bar of choices, the red card runs under the bar; there was a white strip.
- Same faces, sizes and rules as the front. The counts in the strip are the front's own file (`site/data/design1001/count.json`).

One still a page, desk beside phone: `../design-2026-12-25/stills/tools/`. The page's own figures and faults are the real page's, as before: Research's first chart is still empty until it draws itself, and Policy's week still says "0 actions" where its rows are held.
