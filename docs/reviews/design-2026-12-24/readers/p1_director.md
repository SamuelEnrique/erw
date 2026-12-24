# Proof notes, pass 1: the design director's read

Read cold from the stills in `stills/pass1` (seven pages, 1440 and 390 px). No code and no other document was read. Positions are pixels in the stills, `page_width_slice` first. Bar lengths quoted as "measured" were counted in the image files; everything else is read by eye.

**Verdict: not yet. 5 out of 10.** The desktop is a 6, the phone a 4. The type, the rules and three of the charts belong in a newspaper. I would hold the edition for the phone: two of its charts draw false lengths and a third prints one label over another.

## The three worst

### 1. Charts whose geometry is not true

**a. Phone, the agreements chart (unit_390_2, y 1700, to unit_390_3, y 1270).** Every row has its own scale. The bar is squeezed by the length of the value text beside it. Measured, for contracts of the same 1.0 Mt/y:

| Row | Mt/y | Bar, px |
|---|---|---|
| RWE | 1.0 | about 69 |
| Centalion | 1.0 | about 65 |
| EQT | 1.0 | about 62 |
| ConocoPhillips | 1.0 | about 55 |
| Glencore | 1.0 | about 51 |
| Expand Energy | 1.15 | about 46 |
| Petrobras, Port Arthur | 0.8 | about 55 |

The 1.15 is drawn shorter than every 1.0, and an 0.8 is drawn longer than a 1.0. The three contracts at 1.5 measure about 79, 82 and 96. The desktop version is right: all 1.0 rows measure the same.

Mend: a bar track of fixed width in every row, 240 px, zero at x 18, 4 Mt/y = 240 px. The value in its own column, 104 px, flush right at x 372. The qualifiers ("from 2030", "more", "up to") leave the number and join the grey line under the name.

**b. Phone, the fee chart (unit_390_1, y 580 to 855).** The subtitle says "one scale from zero". The first three bars run at about 12.2 px a dollar. The last, 21.00, is about 199 px, or 9.5 px a dollar. On the others' scale it would be about 256 px. The bar that carries the page's point is short by more than a fifth.

Mend: print the value above the bar, flush right on the label's line, and give the bar the full 354 px. 22.00 = 354 px, so 2.43 = 39 px.

**c. Phone, who paid (capital_390_1, y 645 to 770).** "Owners, with a published sum" and "Owners, no sum published" are printed over each other. Neither can be read. This alone stops the page.

Mend: on the phone no label hangs under a segment. Three ruled rows below the bar, each with a 12 px swatch, the name, and the figure flush right: Loans 16.55; Owners, sum published 2.61; Owners, sum not published 5.34.

**d. Both widths, the same chart's third label.** The open segment is drawn at about 5.3 and labelled "the rest of the owners' 7.95". The only number printed under the segment is not the segment's number. Print 5.34, and put 7.95 on a bracket over both owners' segments if it is wanted.

**e. Desktop, the dates chart (unknown_1440_1, y 505 to 968).** The axis runs at about 205 px a quarter through 2027 and then at about 120 px a year from 2028, with no sign of the change. A half year in 2029 is drawn at 71 px; a half year in 2027 at 410.

Mend: two panels with a 24 px white gutter at the 2027 to 2028 boundary, each with its own head in 13 px semibold: "2027, by quarter" and "2028 to 2031, by year". Close the horizontal hairlines at the gutter. Label the ticks "Jan", "Apr", "Jul", "Oct" under the first head. "Jan 2027" then "Apr" then "2028" on one line hides the break.

### 2. Color means something different in every chart, and nobody is told

- **Front page (niche_1440_1, y 235 to 500).** Plum, poppy, teal, cardinal and ink with no key. By inference they are owners. Louisiana LNG, Commonwealth, Delfin and Golden Pass are four owners and all ink, which is also "Running".
- **The agreements (unit_1440_2).** "In the seller's color", with no key. Commonwealth is plum here and ink on the front. NextDecade is ink here and plum on the front. Port Arthur is ink here and poppy on the front. Delfin is poppy here and ink on the front. Texas LNG and Delfin share poppy.
- **The capital (capital_1440_1).** Loans are ink in the top bar. In the table below the same loans are cardinal, refinancings are teal, and ink now means bank lines.
- **Who owns each plant (capital_1440_2).** Cardinal is an investment firm, teal a state company.
- **The dates (unknown_1440_1).** Cardinal is a court, teal "the world outside", plum a decision.
- **What you would have to believe.** Cardinal is the lost supply, then the unsold cargo, then the contract, then January.

A reader who learns the front page's colors is misled by the third page.

Mend: one law for the whole report, printed once under the front chart.

1. Ink: it exists, runs, or is signed.
2. Cardinal: the one thing the headline is about. Never more than one meaning in a chart.
3. Stone grey: context.
4. Open outline: not built, not closed, not published.
5. Teal, plum, poppy: only where a chart sorts by kind, always with a key. That is two charts, ownership and the dates.

Applied:

- Front: Running ink, Starting up stone, every block being built cardinal. The labels already name the plants. The Strait box becomes a dashed ink outline, so cardinal keeps one meaning.
- Agreements: all bars ink, the two QatarEnergy bars cardinal, since that is the headline. Strike "In the seller's color"; the seller is named in each row.
- Capital table: loans, notes and bank lines ink; owners' money cardinal; not closed open; outside the sums stone. In the top bar, loans ink, owners cardinal, not published open with a cardinal outline.
- Companies: running ink, being built cardinal, planned open. Today "being built" and "planned" are the same open box, on the page whose headline separates them.
- Cost by project: the eight cardinal dots become ink; cardinal only for the project the text is about.

### 3. After the front page, the report stops composing and starts listing

**The companies (companies_1440, about 3,660 px; about 7,260 px on the phone).** Sixteen entries in one form, whatever their weight. Cove Point, with one line and "size not given in the report", gets the same furniture as Cheniere. The right column (x 1020 to 1340) is empty below each bar for up to 170 px. The section heads (42 px) shout over the companies (25 px).

Mend:

1. Open with one chart across the full 1,240 px: every company on one Mt/y scale, in three groups, bar height 14 px, row 28 px, value at the bar's end. This is the headline drawn.
2. Cheniere and Venture Global as two half pages, 596 px each with a column rule between, heads at 32 px.
3. The rest as one ruled table, one row each: company, stage, Mt/y, owners, raised in the year, next. 14 px text, row about 52 px.
4. Section heads down from 42 to 20 px serif. The page falls to roughly 2,000 px.

**What you would have to believe (believe_1440).** Six identical blocks. The same two column heads are printed six times. Under columns two and three lies 90 to 190 px of nothing in every block, because the bars sit under the belief.

Mend: four columns of 274 px with 48 px gutters: belief and due date; for; against; the measure. The heads printed once, under the thick rule. Rows fall from about 290 to about 170 px and the holes close. Hang the numeral: it sits at x 100 and both lines of the belief start at x 124.

**The trends, second half (trends_1440_2, y 1080, to trends_1440_3).** The page has finished its argument at trend 5. Then two inventories arrive under 42 px headlines, larger than trends 4 and 5, which have 25 px. The page's own order of importance is upside down.

Mend: trends 4 and 5 up to 32 px. "Nine measures" and "The last twelve months" down to 25 px. The nine measures become a four-column ruled table: date, measure, what it does, where it stands ("In force", "Proposed", "Undecided"). The standing is what the reader wants and it is now buried mid-paragraph. That also closes the holes at y 1470 to 1580. The year goes in date order, or is numbered 1 to 16: "heaviest first" across three unnumbered columns reads as a mistake.

## The next five

### 4. The front chart and the front headline

- **Labels (niche_1440_1, y 232 to 500).** "Rio Grande 4 0.79", "Golden Pass 3 0.80", "CP2 phase 1 2.86". The train number runs into the value. Mend: the name in Plex Sans, a gap of 10 px, the value in Plex Mono semibold, in a right-aligned column against the bar. "Rio Grande, Train 4".
- **The fog columns.** Five full-height fog bars from zero to the step look like data. They are scaffolding. Remove them and keep the 1 px connector from step to step.
- **The width.** "Today" is 146 px wide and each year 44. In a chart whose title says "at the size of" capacity, width counts. Make every column the same width and put today's words beside the column.
- **The scale.** The grid stops at 30 while the stack passes 38. Add 40, or print the total, 38.7, on the last step.
- **The right edge.** The Strait box is the best idea on the page and sits as an afterthought at x 1270. Put it directly right of "Today", where 10 against 21 can be compared.
- **The headline.** About 54 px on the front, about 68 on every inner page. The front must carry the largest type in the report. Set it at 68 across a 640 px measure in three lines, deck beneath, and take the inner pages to 54.
- **The contracts bars, left.** One row is in percent, one says "of 30 Mt/y", two give no unit. Print a percent in all four, with the tonnes in grey. The source marks appear beside each value and again in the source line. Keep one.
- **The hole.** Under "Inside", x 100 to 895, about 170 px of white in slice 1 and 50 more in slice 2, because the glossary outruns the list. Add to each Inside line its section name as a kicker (they do not say where they lead) and set the glossary across the full width in three columns below.

### 5. Headlines, charts and sums that do not agree on the page

A copy desk would send all of these back.

- **"Two plants made 84% of the year's rise" (trends_1440_2).** The seven changes printed sum to 809.3, and 460.4 plus 232.2 is 85.6% of that. 84% only comes out if Freeport's fall is left out. Say "84% of the gains". The chart also draws yearly totals for 2019 to 2025, not the change the headline is about. Mend: seven bars of the change, sorted, two in cardinal, with the small histories beneath as context.
- **"Seven are building. Six are waiting." (companies_1440_1).** The page lists five under "Being built" and four under "Planned, stopped or undecided". Count them on the page or change the headline.
- **Where each dollar went (unit_1440_1, y 1020 to 1285).** 7.47 less the six costs is 1.66. Net income is printed as 1.69. Add the missing row, or a note on other income or rounding.
- **"Six new projects run from USD 1,000 to 1,368" (unit_1440_1).** The chart has eight rows and marks at 931 and 929. "As much per tonne as the last one" is a claim about time, and the chart is sorted by cost with no dates. Print the decision year after each name, or change the head.
- **Under construction** is 17.71 in the front's deck and 17.65 on two later pages; the front chart's blocks sum to 17.65. **In operation** is 20.71 in the deck and 21.06 in the chart beside it. If the bases differ, say so where the two meet.
- **Trends.** "Five things that moved, and one that did not", then five numbered trends, with the sixth inside the second.

### 6. The marks for sources

- In running text they are small and quiet. In captions, chart labels and source lines they are nearly the size of the words and stand higher ("Source: EIA monthly exports T1"), so grey captions look mis-set. In the ownership chart (capital_1440_2) they float about 9 px above and to the right of the plant's name, attached to nothing.
- Runs of marks: nine in one source line (unit_1440_1, y 1450), six after "Delfin" (capital_1440_2, y 862).
- The foot of the page says "a raised number is a source". They are not numbers: they are S41, T4 and a dagger. S and T are explained nowhere I can see.

Mend: one size, 10 px Plex Sans, raised 4 px, line height 0, the same everywhere, 2 px clear of the word. Three marks or more collapse to the first and a count ("S13 +8"). In charts, marks live in the source line only. The foot reads: "S, a document. T, a data table. Dagger, worked out here from the figures cited." It goes at the head of the first page as well as at every foot.

### 7. The table of financings (capital_1440_1 and _2)

- No column heads.
- The amounts cannot be compared down the column: "USD 750 million", "USD 3 billion", "USD 3.5 billion; USD 575.0 million", in proportional type, flush left. The subtitle already says USD billion.
- The bars are centred on the row while the words sit at its top, so on two- and three-line rows the bar drops 10 to 20 px below its own name.
- The bars have 255 px and the amounts about 330, of which half is empty.

Mend: heads in 12 px grey (Borrower, Terms, USD billion, Closed). Amount in Plex Mono, two decimals, flush right at x 700. Bar from x 716, 360 px for 9.9. Bar top on the name's x-height. Splits move into Terms. Dates one line, "17 Nov 2026". Give the page's real news, the cost of the money, its own chart: rates from 5.25% to 7.05% and the 13.00%, dots on one axis. It is the headline ("what the money cost") and it is not drawn.

### 8. What the trend charts leave out, and one that should go

- **Prices (trends_1440_1, y 1090 to 1630).** The best chart here lacks its cause. Draw a 1 px vertical at 28 February, "The Strait closes".
- **Exports against capacity (same slice, y 360 to 790).** The capacity steps carry no values. All eight bars are cardinal, though the story is 2025 and 2026. Ink lines across cardinal bars go muddy. Mend: bars stone, last two cardinal, step line ink with its value at each step, 2026 hatched or marked "9 months".
- **Qatar's cargoes (trends_1440_2, y 750 to 990).** Ninety-seven toy ships. They are clip art, they wrap at 18, and the comparison in the text (three a day before the war) is missing. Mend: three bars, 21, 35 and 41, with a dashed line at the pre-war month, about 90.
- **Sabine Pass (trends_1440_2, y 245).** The label 1,476.5 belongs to 2025 and sits on the taller 2024 bar. Raise it or label the end bar inside.

## Page by page

| Page | Composed or stacked | Note |
|---|---|---|
| The niche | Composed to y 1330, then stacked | Headline, deck and chart make one argument. The three stories below earn their place. Inside and the glossary are leftovers |
| The trends | Composed for five trends, then two inventories | The best page and also the one that goes on longest: about 8,850 px on the phone |
| What a plant earns | Composed | Fee, accounts, cost, buyers is a true order. "Fee against cost" is the page's key sum and has no chart, while 126 is on the page only in the deck. The fee is per MMBtu, the deck per tonne, and no line joins them |
| The capital | A strong top on a ledger | The jump from four projects and 25.15 to three projects and 16.55 needs one plain sentence |
| The companies | Stack | A directory with a good headline |
| What you would have to believe | Stack | Right content, wrong grid. The two-bar charts repeat the text beside them |
| Not known | Half | The dates chart is the page. The six essays below are not tied to it, and four of them repeat the page before. Key each to its row |

## Smaller corrections

- **Decks.** Bottom-aligned to the headline at x 943, so a hole opens above them (unknown_1440_1: 150 px). Align the deck's first line to the headline's first line.
- **The buyers' headline (unit_1440_1, y 1630).** Four short lines at 42 px in a 420 px measure, with 100 px of nothing to its right. Set it on two lines across 800 px, text beneath.
- **Stops.** Page headlines end in a full stop, trends 1, 3, 4 and 5 do not, trend 2 does, the open questions do though they are not sentences. One rule: no stop on a headline of one sentence.
- **"(section 5)", "(section 8)", "(section 3)".** The pages have names, not numbers. Print the name.
- **"The report gives no founder, headcount or founding year for any of them, so none is shown."** The workshop talking. Strike it and use the deck to say who matters. The same goes for "Rio Grande is not drawn" in the body text: it belongs in the chart's note.
- **Ownership bars.** Several segments are blank with the name in a grey line beneath (Sabine Pass, Freeport, Port Arthur Phase 2, Delfin), and Cheniere, Woodside, Delfin Midstream and Global Infrastructure Partners lack a percent inside the bar. Print every percent. The headline is about four firms, but every investment firm is cardinal. Cardinal for those four; a fourth tone for the rest.
- **Cost by project.** Gridlines run through the labels ("1,121 to 1,155 on peak"). "Sabine Pass expansion, first phase" nearly touches its bar. "Without the payment" is explained nowhere on the page.
- **Companies' bars.** Venture Global adds nameplate running to peak being built in one bar. Golden Pass has no bar though its size is given in Bcf/d and the glossary gives the conversion.
- **Agreements, desktop.** The value under the bar doubles each row's height. Put it at the bar's end. "29 September" passes the right margin by about 2 px.
- **Chart titles.** 15 px under 42 px headlines. The step is too great. 17 px semibold, subtitle 13.

## The phone

- **Order.** Good on the front: the chart follows the deck. On the companies page the bar comes last in each entry, after the detail. It should follow the name.
- **Length.** Trends about 8,850 px, capital about 7,390, companies about 7,260. The three lists should show their first five rows and open on a tap that says how many more.
- **The dates (unknown_390_1).** The time axis is gone and ten identical colored dashes remain. They look like a chart and measure nothing. Drop them and set a dated list, the date in a 96 px column, the year as a subhead, or draw a small true bar for each row on one axis.
- **Ownership (capital_390_4).** Naked bars with the names in a run-on line beneath. Order can be matched only by counting. Label the largest segment inside and give each name its swatch.
- **Prices (trends_390_2).** "Henry Hub 3.03" runs to about x 384, past the 372 margin. "The gap in September" fills its wedge edge to edge. Move the label out or cut it to "Gap 18.78".
- **The front chart (niche_390_1).** The best thing on the phone: the stair turned on its side works. The "Today" bar has no scale and the longest label sits far from the years. Print 10, 20 and 30 along the top.
- **The menu.** Cut mid-word at both edges ("e", "The cap", "ould have to believe"). A fade is not in this style; use a hairline and a "More" at the right.
- **Small multiples (trends_390_2).** Up to 90 px of white above the short bars. Common scale is right; put the change on the name's line and close the gap.

## What must not be lost

1. The two-line serif headlines that state the finding, and their size against a white page.
2. The price chart: two strong lines, two faint, the gap shaded, names at the line ends, no key.
3. The waterfall of 7.47 to 1.69 as a table with bars. Print-quality once it closes.
4. The Strait's loss drawn at the same scale as the fleet.
5. The restraint: hairlines, thick rule under the masthead, no boxes, cardinal kickers.
6. Chart titles that say what is looked at, and a source line under every chart.
7. "The answer is due" on every belief, and a page that admits what is not known.
8. Open bars for ranges and for money not closed.
