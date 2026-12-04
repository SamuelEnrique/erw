# The brand read of every page a reviewer reaches

Chain 810 (the laptop's, continued in desktop window 2 from 18:16 UTC), session 12602, part C. Read on 4 December
2026 from 18:47 UTC on a local build of `wip/c810-research` (main with Research's branch), signed in as a reviewer, at
1280 and 390 px, never production. Samuel's words: "still very Claude-looking and not that pretty". The rules are
`docs/brand.md` as it stands; this document adds none.

## How it was read

Each page's computed styles were read in headless Chrome (`runs/c810w2/brandcheck.mjs` on the window's folder),
one check a rule, and a full screenshot was kept for the rules a style cannot show. A check's examples were then read
by eye: three checks proved false and are left out of the table (below it).

## The checklist (one line a rule, from `docs/brand.md`)

1. Three families: Source Serif 4 for display, IBM Plex Sans for text, IBM Plex Mono for figures in tables (section 1).
2. Six sizes, 36, 24, 20, 16, 14 and 12 px; nothing smaller than 12 (section 1, the scale).
3. Cardinal has three jobs: a link, a control in its active state, a chart's highlighted series (section 2).
4. No colored header band on a table; one dark rule under its header (sections 4 and 5).
5. Figures in a table right-aligned, in mono (section 5).
6. Charts: direct labels, no legend box, no frame, the source line under each (section 6).
7. A paragraph of notes runs at most 68 characters a line, `max-width: 68ch` (section 1).
8. No grey running text that explains: the captions grey is for captions, notes, sources and axis text (section 2;
   the chain's checklist: "no visible grey explanatory text").
9. Sentence case labels, no capitals by style, no letter-spacing (section 1).
10. No gradient, no shadow, no rounded box; corners square, the mark's radius alone (section 3).
11. Up and down never green and red (section 2).

## Pages by rules (counts of elements, 1280 px; window 1 is chain 800, window 2 chain 805)

| Page | Window | under 12 px | off the six sizes | cardinal, a fourth job | capitals by style | grey running text | over 76 letters a line | rounded box | shadow | figure not right-aligned | figure not mono | green text | legend box | Overflow at 390 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `/start` | 1 | 4 | 5 |  |  |  |  |  |  |  |  |  |  | no |
| `/grid?view=network` | 1 | 3 | 3 | 4 |  | 13 | 1 |  |  |  |  |  |  | no |
| `/grid?view=mix` | 1 |  |  | 4 |  | 16 | 1 |  |  |  |  |  |  | no |
| `/grid?view=clean` | 1 |  |  | 4 |  | 16 | 2 |  |  |  |  |  |  | no |
| `/grid?view=gravity` | 1 | 2 | 2 | 4 |  | 16 | 3 |  |  |  |  |  |  | no |
| `/grid/ercot` | 1 |  |  | 6 |  | 33 | 5 | 2 |  |  | 8 |  |  | no |
| `/cost-of-power` | 1 | 21 | 21 | 2 |  | 15 | 1 |  |  | 5 | 5 |  |  | no |
| `/cost-of-power?view=allgrids` | 1 | 3 | 3 |  |  |  | 2 |  |  |  |  |  |  | no |
| `/ask` | 2 | 1 | 1 |  |  |  |  |  |  |  |  |  |  | no |
| `/thesis` | 2 |  | 5 |  |  | 1 |  |  |  |  |  |  |  | no |
| `/about` | 2 | 46 | 46 | 5 | 3 |  |  |  |  | 9 |  |  |  | no |
| `/data` | 2 | 4 | 167 | 16 |  | 6 | 3 |  |  |  |  |  |  | no |
| `/terms` | 2 |  | 5 |  |  | 1 | 4 |  |  |  |  |  |  | no |
| `/research` (after its fixes) | 810 |  |  | 8 |  | 32 | 4 |  |  |  |  |  |  | no |

Read with it:

- **Over 76 letters a line is not yet a breach.** `68ch` is 68 widths of the figure 0; IBM Plex Sans averages about 82
  letters in that width. Every paragraph the check found sits inside a `68ch` box, so each keeps the rule as written.
  Whether the rule should count letters is chain 805's open question 5 for Samuel.
- **Checks that proved false:** headings in title case (every example is a proper name: utilities, publishers,
  "Energy Research Warehouse"); a missing dark rule under a table's header (the rule is drawn on the header's row,
  `site/app/tokens.css` line 317, not on its cells); gradients (the fade at the edge of a table that scrolls, which
  section 5 asks for, and the fade of a folded code block).
- **No page overflows at 390 px, none colors up and down green and red, none has a shadow or a legend box.**
- The capitals on `/about` are a publisher's own column names (`INTERVALSTARTTIME_GMT`), shown as the file has them.

## The breaches, a row for each page's owner

The screenshots are in `runs/c810w2/brand1/` on the window's folder (not in git; the six below are copied beside this
file). One line a breach: page, rule, fix.

### Window 1 (chain 800): Grid, Datacenters, All grids, `/start`, the shared tool page

| # | Page | Rule | The fix in one line |
|---|---|---|---|
| B1 | every tool page (`/start`, `/grid`, `/cost-of-power`, All grids, `/ask`, `/about`, `/data`) | nothing under 12 px | the "i" tip button of `components/tool/ToolPage.tsx` is 10 px: 12 px (window 1 has taken this row) |
| B2 | `/start` | six sizes; the lead is 16 px | the lead paragraph is 18 px: `text-base` |
| B3 | the four `/grid` views and `/grid/ercot` | cardinal's three jobs | a disclosure's summary ("Decisions on this page", the Ask examples) is drawn in cardinal at rest: ink, with its marker |
| B4 | the four `/grid` views, `/grid/ercot`, `/cost-of-power` | no grey running text that explains | 13 to 33 paragraphs a page in the captions grey explain a figure ("Net export, MW: the sum of a grid's reporting ties...", "Every circle is EIA-930's net generation..."): ink, or folded under one "How it is computed" |
| B5 | `/grid/ercot` | corners square | two badges (`span.ml-1`) with a 4 px radius: square |
| B6 | `/grid/ercot`, `/cost-of-power` | figures in a table right-aligned in mono | 8 figures in IBM Plex Sans on `/grid/ercot` (the "720" column) and 5 left-aligned in sans on `/cost-of-power`: mono, right |
| B7 | `/cost-of-power` | nothing under 12 px | 21 elements at 10 px beside the tips, besides B1: 12 px |
| B8 | All grids | nothing under 12 px | 3 elements at 10 px (the header tips of the large-load table): 12 px |
| B9 | `/start` | every number traces to its source, and one figure is one figure | "Tables 114" against `/about`'s 107 public tables: count as `/about` does (`site/lib/about.ts`, `open()`) |

### Window 2 (chain 805): Ask, Thesis, About, Data, Terms

| # | Page | Rule | The fix in one line |
|---|---|---|---|
| W1 | `/about` | nothing under 12 px | the publishers' sample tables at 11 px: 12 px |
| W2 | `/about` | cardinal's three jobs | the five step labels ("1. Read" to "5. Serve") in cardinal: ink |
| W3 | `/about` | figures right-aligned | the sample tables' figures sit left: right-aligned |
| W4 | `/thesis` | six sizes | the five showcase titles at 18 px: 20 px, the section size |
| W5 | `/data` | six sizes | inline code at 12.3 and 17.5 px: 12 or 14 px |
| W6 | `/data` | cardinal's three jobs | "model-extracted" (16 times, a `strong`) in cardinal: ink |
| W7 | `/terms` | six sizes | the five summary points at 18 px: 16 px (the words of `/terms` are Samuel's and do not change) |

Rows W1 to W4 and W6 are mended on `wip/c805-brand` (`ce3678e12`, chain 805, session 12409); W5 is left (inline code takes
0.875 of its line by the site's tokens, which are window 1's); W7 waits for Samuel.

### Chain 810: Research, fixed on its branch (row 19, `85a02f188`)

| # | Rule | What it was | Done |
|---|---|---|---|
| R1 | the internal view's controls are the internal view's | "Use in Roundup" on every library card for a reviewer, who met a refusal on pressing it | drawn in the internal view only |
| R2 | nothing under 12 px | 43 elements at 10 and 11 px on the library card (labels, notes, the axis line, "Shown as") | 12 px |
| R3 | six sizes | the callouts' figures at 18 px | 20 px |
| R4 | no capitals by style, no letter-spacing | the callouts' labels in capitals with letter-spacing | sentence case |
| R5 | house style (`docs/voice.md`) | "data center", "$49.7B" and "$19.33" in two daily findings | "datacenter", USD before the figure |
| R6 | no link leads nowhere | "The days before it" in the page index with that section not drawn | the link only when the section is |
| R7 | a chart marks its one figure | the grid of 100 squares drew its one figure at 12 px, the size of a label: the site sets all chart text to 12 px (`app/tokens.css`, `.brand-a svg[role="img"] text`), which beats the chart's own size; the stills in `research-queue.md`, drawn without the site's styles, showed it large | 20 px, inline, on that one figure (part D, `c31ec280f`); the rest of the chart text stays 12 px |

Left on Research, for Samuel (below): the cards' titles in capitals, the summaries in cardinal, the motion.

![Research's library card before its fixes, as a reviewer saw it](brand-read/research-card-before.png)
![Research's library card after its fixes](brand-read/research-card-after.png)

## Beyond the rules: what makes a page read as machine-made

Research first (the one page this chain may change); the other pages follow in the next pass of this file.

**Research.**

1. **Every library card is the same stack, and most of it is boxes.** A kicker, a title in capitals, an italic line, a
   switch of forms, the chart, notes in italics, three bordered callout boxes, downloads, a source, "Method". Change:
   drop the three boxes; the two figures a callout states are written on the chart, at their bars, in the brand's
   direct labels, and the third goes into the card's sentence.
2. **A legend row above the chart** ("ERCOT CAISO SPP" in their colors) where section 6 asks for direct labels.
   Change: each series named at its last bar, in its color; the row goes.
3. **Even spacing with no emphasis.** The day's finding, the cards and the library sit at one rhythm, each section
   the same weight under the same rule. Change: the day's finding stays full width and alone above the fold; the days
   before it become a strip of small last frames; the library's eight cards fold to their titles with one open.

These are proposals for Samuel's ruling, not built; the day's frame itself already keeps them (one chart, direct
labels, the source under it, no box).

**`/start` (window 1).** [The page at 1280 px](brand-read/start-1280.png).

1. **Six cards alike in a grid of three by two**, each a title, a line, "Try this" and three numbered steps: the
   reader sees a form, not six tools. Change: one picture a tool (its own chart, as a reviewer will see it) and one
   line, the steps behind the picture's link.
2. **Four boxed counts open the page** (tables, rows, publishers, newest refresh), each with an "i" tip: figures about
   the warehouse before any figure from it. Change: one sentence under the title, and the first thing below it today's
   finding from Research once Samuel approves one.
3. **Every card the same weight.** Change: the Grid and Datacenters, the two tools of the pitch, wide; the other four
   smaller beneath.

**The Grid tool, Mix view (window 1).** [The page at 1280 px](brand-read/grid-mix-1280.png).

1. **A paragraph of table names and licenses in grey mono under the title** ("Tables read, with their licenses:
   caiso_battery_storage public; ..."): the first thing a reviewer reads is a machine's list. Change: under one "Tables
   and licenses" fold at the foot of the page.
2. **Rows of boxed buttons**: four grids and fourteen EIA regions, each a bordered box. Change: the four grids as the
   tabs they are; the regions as one select.
3. **Three figures, then a grey paragraph under each, then a side panel of grey paragraphs** (Ask, stored answers): the
   same rhythm everywhere and little emphasis. Change: the headline sentence alone in ink, the three figures without
   their paragraphs (their words in the hover card), the side panel's notes under one fold.

**Datacenters, Your load (window 1).** [The page at 1280 px](brand-read/cost-of-power-1280.png).

1. **Every bar of the year chart is cardinal**, so none is highlighted (cardinal's job is the one series a chart
   marks). Change: the bars ink, the last full year cardinal.
2. **A key in the corner** ("Flat load", "Incomplete year") where section 6 asks for direct labels. Change: "2026, to
   date" written on the hatched bar; the key goes.
3. **The three figures under the headline repeat the headline's sentence**, each with a grey paragraph. Change: the
   sentence and the chart carry them; the three boxes go, or keep only the bad month, which the sentence does not
   give.

**One figure two pages give differently.** `/start` says 114 tables; `/about` says 107. `/about` counts the tables a
reader may see (chain 805 removed the licensed-only ones on 4 December); `/start` counts the whole catalogue. Change:
`/start` counts as `/about` does (row B9 for window 1).

**Datacenters, All grids (window 1).** [The page at 1280 px](brand-read/allgrids-1280.png).

1. **Four lines of instructions above the table** ("Choose A and B under...", "Sorted by grid, then name..."): the
   page explains its controls before it shows a figure. Change: the sort and the count in the table's header; the A and
   B note inside its fold.
2. **Every figure carries a dotted underline** (each opens a tip), so the table reads as a form of hover targets.
   Change: one "i" a column in the header; the figures plain.
3. **Rows about 100 px tall with a code before each price** ("da 34.11 rt 33.16"). Change: day-ahead and real-time as
   two columns with their own headers; rows at the 32 to 36 px section 5 asks for.

**Thesis Builder (window 2).** [The page at 1280 px](brand-read/thesis-1280.png).

1. **Seven numbered boxes for "How a run works"**: a diagram of the machine before the work it makes. Change: one
   line under the title ("Scope, trends, capital, policy, risks, incumbents, timing, each cited"), the seven behind the
   method note.
2. **Five report cards in bordered boxes, each the same three lines.** Change: a plain list ruled between rows, the
   niche in serif, its line of counts beside it.
3. **Three suggestion buttons in boxes under the field.** Change: written as links in one line ("Try: geothermal
   mapping, methane leak detection, interconnection study software").

**About (window 2).** [The page at 1280 px](brand-read/about-1280.png).

1. **The whole page sits inside a bordered frame**, and inside it boxed counts, boxed tables and boxed table names:
   boxes within a box. Change: the frame goes; the counts as one sentence.
2. **The "After" table is edged in cardinal**, a fourth job for cardinal (a box's edge). Change: the edge ink, the
   table told from the three above by its place and its title.
3. **The five steps of "How data gets in" in five equal columns.** Change: one numbered list, or one line with the
   five verbs, as the Thesis change above.

**Data and methods (window 2).** [The page at 1280 px](brand-read/data-1280.png).

1. **It opens on a table of 207 publishers in alphabetical order**, most with no table a reader can open (the Tables
   column is empty for most rows, and some rows are internal sources). Change: the method notes and the tools' tables
   first; the publishers whose tables are public next, as `/about` counts them; the rest folded.
2. **One weight everywhere**: reports, licenses and dates all 12 px grey, so nothing leads. Change: the publisher in
   ink, the report in grey, the license only where it is not public.
3. **The page index is six cardinal links on one line** above a rule, the same as every tool. Change: none alone; it
   follows the decision on Research's index.

The Grid's other views share the Mix view's three; `/ask` (a field and its starters) and `/terms` (Samuel's words) read
as plain pages and have no proposal.

## For Samuel's ruling (defaults hold if you say nothing)

1. Research's library cards keep their titles in capitals (`docs/voice.md` models them on your thesis panel, "PEAK
   PREMIUM"), against section 1's "no capitals by style". Keep the capitals? Default: yes.
2. Research's day frame moves (your rule for the posts, 26 November, and this chain's file), against section 3's "No
   motion". Keep the motion on Research alone? Default: yes.
3. A disclosure's summary in cardinal (Research's "Method", Grid's "Decisions on this page"): a fourth job, or a link?
   Default: a link, so it stays cardinal and rows B3 and Research's summaries wait.
4. Build the three changes above on Research for you to see? Default: no, until you have looked at the day's frame.
