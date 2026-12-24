# Pass 1, the Impeccable critique and a by-hand "Hallmark" audit: the LNG report's seven composed pages

DEGRADED: single-context (applied by hand by one reader, as the brief asked: no detector, no browser, no server, no second assessor).

What was read: the stills of pass 1 at 1440 and 390 (all but the last slivers `companies_1440_3`, `companies_390_5`, `capital_390_5`, `unknown_390_3`), and `news.css`, `News.tsx`, `Drawings.tsx`, `Rows.tsx`, `Pages.tsx`, `PaperShell.tsx`, `page.tsx`. Bar lengths were measured in pixels on the stills; contrast ratios were computed from the hex values in `news.css:9-17`. Everything about the keyboard, the screen reader and the source card is read from the code and was not exercised. The pages Sources and Full text have no stills and were read in code only.

Line numbers are those of commit `54679bc883`. The files under site/ were being changed by another session while this was written, so a line may have moved and a fault may already be mended: check each against the working copy.

## 1. Design health score

| # | Heuristic | Score | Key issue |
|---|---|---|---|
| 1 | Visibility of system status | 3 | The current page is clear; a page turned from the foot moves no focus and announces nothing |
| 2 | Match with the real world | 3 | Plain words and a glossary; the lead's figures and the drawing's figures differ with no word on why |
| 3 | User control and freedom | 3 | Back returns to the sentence left; the source card cannot be dismissed or pointed into |
| 4 | Consistency and standards | 2 | Each color means something else on each page |
| 5 | Error prevention | n/a | A page to read: no input, no action to get wrong |
| 6 | Recognition rather than recall | 2 | Colors with no key on two drawings; contents links that look like plain headlines |
| 7 | Flexibility and efficiency | 3 | Arrow keys, Home and End, an address for every page and source |
| 8 | Aesthetic and minimalist design | 3 | Restrained and clean; one module repeated too often |
| 9 | Error recovery | n/a | No error state exists on these pages |
| 10 | Help and documentation | 3 | "Words used here", the dagger line at each foot |
| **Total** | | **22/32 (69%)** | **Acceptable, one point under Good** |

Audit health score (audit.md):

| # | Dimension | Score | Key finding |
|---|---|---|---|
| 1 | Accessibility | 2 | Kind shown by color alone; five drawings give a screen reader no value; focus lost on a page turn |
| 2 | Performance | 3 | Light by its code. Not measured. Each drawing is first drawn at 1240, 800 or 560 px, then redrawn at the real width |
| 3 | Theming | 3 | Tokens throughout; `#fff` and `#DAD4C6` are written by hand; one light theme, by intent |
| 4 | Responsive | 2 | The layout holds at 390 px, but two drawings are out of scale and one has labels printed over each other |
| 5 | Implementation integrity | 2 | A product-specific system, with several verified faults: false bars, unstyled figures, colors with no fixed meaning |
| **Total** | | **12/20** | **Acceptable** |

Cognitive load: 2 of 8 checks fail, moderate. Minimal choices: nine tabs in one strip. Working memory: the meaning of a color must be relearned on each page.

## 2. Design specificity

**It is authored, not interchangeable.** The staircase of capacity standing on today's fleet, the shaded gap between the dock and Europe, one ship for one cargo, the open bar for what is not closed: each could only belong to this report. Paper, ink, rules and optical-size serif are carried through with discipline. There is no card, pill, shadow, gradient or icon.

What still reads as made by a machine is in the writing of the headlines, the repetition of one module, and color used as a palette and not as a code (section 6).

**The biggest opportunity:** make the drawings true on the phone, then make color mean one thing.

## 3. What works

1. **The front of The niche** (1440). The headline, the lead and the drawing are one argument, and the dashed "over 10" at the same scale answers the reader's next question.
2. **The price drawing.** Two strong lines, two quiet ones, names at the line ends, the gap named inside itself. The best drawing in the report.
3. **Honesty as design.** "Owners, no sum published" as an open part, "size not given in the report", open bars for money not closed.

## 4. P0

Marked P0 because the drawing cannot be read, or says something false, in a product whose promise is the number.

**P0-1. On the phone the agreements' bars are not on one scale.** `news.css:221-222`, with `Rows.tsx:143`.
Each row is its own grid with an `auto` second column, and the bar is a percent of what the figure beside it leaves over. Measured at 390 px, pixels for one Mt/y: Expand 40, Glencore 51, Enel 53, Hanwha 55, TotalEnergies 64, RWE 69. Three agreements of 1.5 Mt/y are 79, 82 and 96 px long. At 1440 px every row measured is 48, so the desktop is right.
Mend: at 899 px and under give the bar its own full row, `.np .sale > div { grid-column: 1 / -1; grid-row: 3; }`, the buyer and the date on row 1, the figure on row 2.

**P0-2. On the phone the longest fee is drawn short.** `Rows.tsx:45-48`.
The bars are flex items that may shrink, beside a label that may not wrap. At 390 px the first three rows run at 12.2 to 12.4 px a dollar; the 21.00 bar runs at 9.5 (199 px where it should be about 257). The page's main contrast, 21 against 6.46, is drawn as 2.5 to 1 and is 3.25 to 1. The desktop is right (27.4 to 27.6).
Mend: under 900 px put the figure on the name's line above the bar, let the bar have the full width, and set `flexShrink: 0` on both parts, as `Deals` already does (`Rows.tsx:103`).

**P0-3. On the phone two owners' labels print over each other.** `Rows.tsx:80-85`; still `capital_390_1`.
"Owners, with a published sum" and "Owners, no sum published" overlap in 38 px and cannot be read. This is the drawing the page's headline rests on.
Mend: under 900 px draw the bar alone, and under it three ruled rows, each with a swatch of its part, its name and its figure at the right.

A test for all three: for each drawing, bar pixels divided by value must agree between rows within 2 percent, at 390, 768 and 1440 px.

## 5. P1

**P1-1. Figures inside the drawings lost their type, and run into the names.** `news.css:110-111`; used at `Drawings.tsx:35, 44, 78, 83, 85, 154, 190`.
The rules are `.plate svg text.n` and `text.g`, but these figures are `<tspan className="n g">`, so neither rule reaches them. They are drawn in the sans, in ink, at the weight of the name: "Golden Pass 3 0.80", "Rio Grande 5 0.79", "CP2 phase 1 2.86". The eye reads 30.80.
Mend: `.np .plate svg .n { ... }` and `.np .plate svg .g { ... }`, and a gap of `dx="6"` before the figure. The mono is wider: check the 2028 label again, "Corpus Christi 0.61, Rio Grande 3 0.79", which already lies across the 30 line.

**P1-2. Color has no fixed meaning.** `Drawings.tsx:22`, `Pages.tsx:104`, `Rows.tsx:23`, `Rows.tsx:113-116`, `Rows.tsx:214`.

| Color | The niche | What a plant earns | The capital | Not known |
|---|---|---|---|---|
| Cardinal | Corpus Christi | Cheniere; the last 1%; net income | Loans that built; an investment firm | A court |
| Teal | CP2 | Venture Global | Notes for older debt; a state's company | The world outside |
| Plum | Rio Grande | Commonwealth | Owners' money | A decision to build |
| Poppy | Port Arthur | Texas LNG and Delfin | not used | not used |
| Ink | Running; also Golden Pass, Louisiana, Commonwealth, Delfin | Woodside, NextDecade and Port Arthur | Bank lines; the operator | A US plant |

The unit line of the agreements says "In the seller's color", which is false: ink stands for three sellers and poppy for two, and there is no key. In the hero, plants not yet built wear the ink of "Running". `news.css:5` states the right rule, cardinal for the one series a chart is about, and the drawings do not keep it.
Mend: ink for what exists, an open or quiet bar for what is not built or not closed, cardinal for the one thing the headline names, and no other color unless a key stands beside it. In the agreements draw every bar in ink and QatarEnergy's two in cardinal: that is the headline. In the hero draw all that is being built in one color.

**P1-3. Kind is told by color alone.** WCAG 1.4.1 (A). `Rows.tsx:122, 127` (owners), `Rows.tsx:218, 223` (calendar).
Whether an owner is a fund, a state company or the operator, and whether a date is a court's or a plant's, is only in the fill. The fills are close in lightness: ink on cardinal 1.47 to 1, cardinal on teal 1.24, ink on plum 1.09.
Mend: write the kind in the words, "Blackstone and Brookfield, funds, 41.5%"; in the calendar put the kind as a grey word after the date.

**P1-4. The calendar changes scale and does not say so.** `Rows.tsx:209-213, 219`.
2027 takes 66 percent of the width and the 3.5 years after it 34, so a month of 2027 is about 6.8 times as wide as a month of 2029. "First half of 2027" is about 404 px; "Mid to late 2029", the same length of time, is about 71 px. The reason is in a code comment, not on the page.
Mend: a double rule at the turn of 2028, with "2027, by month" and "2028 to 2031, by year, narrower" over the two parts; or draw 2027 alone and list the two later dates under it.

**P1-5. The lead and the hero drawing give different totals, with no word.** `Pages.tsx:37-38` and the page's words.
The lead: 17.71 Bcf/d under construction against 20.71 in operation. The drawing beside it: blocks that add to 17.65 on a base of 14.27 + 6.79 = 21.06. Later pages say 17.65. The first are permits and the second peak capacity, but a reader who adds sees an error.
Mend: use the drawing's basis in the lead, or add one clause to the source line saying why the two differ. The title says "Every US plant" while its own source line says the Sabine Pass expansion is not drawn: write "Every plant in EIA's file".

**P1-6. The terminals' drawing does not show its headline.** `Drawings.tsx:167-175`.
"Two plants made 84% of the year's rise" is about 2026. The bars end in 2025. The cardinal bars and the large cardinal figure therefore color years they are not about, and Plaquemines' +460.4 is nowhere in its picture. The label 1,476.5 also touches the taller bar beside it.
Mend: draw January to September 2025 against the same months of 2026 for each terminal, or one ranked bar of the seven changes; put the end label above the tallest bar of its row.

**P1-7. Turning the page from its foot loses the focus.** WCAG 2.4.3 (A). `PaperShell.tsx:21-34, 70`.
"Next: The trends" hides the panel it stands in, so the focused link disappears. For a page address `getElementById(hash)` finds nothing (the panels are `panel-trends`), so focus goes to nothing and a screen reader is told nothing. The links of "Inside" (`Pages.tsx:45`) do the same.
Mend: when a link inside a panel opens a page, focus that panel's `h1` (`tabIndex={-1}`, `preventScroll`), and set `document.title` to the page's label.

**P1-8. The source card fails hover and focus rules.** WCAG 1.4.13 (AA). `news.css:130`, `PaperShell.tsx:43-49, 59, 75`, `Rows.tsx:15`.
It cannot be pointed into (`pointer-events: none`), Escape does not close it, and the mark has no `aria-describedby`, so a screen reader hears "Source S18" and not the line. The dagger is a plain span: no keyboard or touch opens its card.
Mend: close on Escape; keep the card open while the pointer is in it; give it an `id` and point the mark to it. The dagger's meaning is in the foot, so it needs only visually hidden text, "worked out".

**P1-9. Five drawings give a screen reader no figure, and the price drawing is silent.** WCAG 1.1.1 (A). `Drawings.tsx:51, 65` (Fleet), `:112` (Volume), `:171` (Terminals), `:203` (Share), `:220` (Cost); `:141-156` (Gap).
`role="img"` hides the text inside, and the label is only a title. In Gap the arrow keys move a reading that is not a live region over an `aria-hidden` drawing: a keyboard and screen-reader user presses keys and hears nothing. `Ships` (`:188`) does it right: its label holds the values.
Mend: under each drawing a visually hidden table from the same rows; in Gap make `.read` a `role="status"` region that is always in the page.

## 6. The Hallmark audit: tells of machine-made design

**The three worst**

1. **The headline cadence.** Eight of the 25 headlines (the beliefs not counted) are the same short-sentence snap: "Most of it is already sold." "Before the war it was three." "The seller at the dock does not see it." "The price at the American dock stayed home." "Who put up the third is mostly not published." "Seven are building. Six are waiting." "The record is split on every one." "These are the dates on which somebody will." Five of the seven page banners do it. Seven more are counts: Five things, Two plants, Nine measures, Twenty-three financings, Four investment firms, Two companies, Six things. A newspaper prints one of these a week.
   Mend: at most one snap and one count in the report. Say the finding in one sentence with a verb: "Loans paid 68% of the three projects whose cost is known".
2. **One module, over and over.** Kicker, serif head, sans text, black rule, bold chart title, grey unit line, bars, grey source line. The same split header (`cols c-57`) opens five sections (`Pages.tsx:65, 72, 116, 131, 135`). Six beliefs are the same block six times. Grids of three carry the stories, the rules, the beliefs, the year and what was left out. About 14 of the 17 drawings are horizontal or vertical bars.
   Mend: let weight follow importance. One belief large and five short; the rules as a dated list with the two that matter set bigger; the 23 financings as a table with one drawing over it.
3. **Color as a palette.** Five hues are handed out so that things differ, not so that they mean (P1-2). Seen across the pages this is the clearest sign that nobody chose.

**The other tells, checked**

| Tell | Verdict |
|---|---|
| Kicker over everything | Present. Every story has one, and page kickers repeat the tab just pressed and often the headline: tab "The companies", kicker "The companies", head "Two companies". Drop the page kickers, or make them say what the tab does not |
| Legends far from what they name | Present in owners and calendar: a key at the top of a drawing of 14 and of 10 rows. On the phone it scrolls away. The Companies page explains its bars once, in 13 px grey under the lead (`Pages.tsx:147`), for 16 profiles |
| Straight quotes | Present: 69 straight apostrophes and no curly one in the pages' words, at up to 42 px ("The world's price"). In Source Serif this is the first thing a type person sees. Mend in `inline()` or in the data |
| Default chart forms | The price, the cargoes, the staircase and the cost dots are not default. The rest are bars |
| Equal type weights | No. The scale is clear: 68, 42, 25, 19, 16, 14, 13 |
| Centered everything, badges, pills, cards, shadows, gradients | None |
| Full stop or none | Inconsistent. Page banners and front stories end with a stop, stories on the other pages do not, open questions and beliefs do |

## 7. Craft, P2 and P3

**P2**
- **Marks sit at one height for every size of text.** `news.css:61` raises a 12 px mark by 0.38 of itself, 4.6 px, whether the words are 13 or 21 px. In the lead it hangs at mid-letter, in a source line it floats over the line. Set the offset by context (`.deck .mark`, `.note .mark`, `.plate-src .mark`).
- **In the owners' list the marks are raised twice.** `Rows.tsx:125` puts `<T>`, which makes a `.mark`, inside another `.mark`. Drop the outer span.
- **The columns do not share a grid.** The second column begins at x = 527, 529, 535, 545 and 645 on different bands, since gutters of 36, 40 and 48 px meet tracks in `fr` (`news.css:72-78, 151, 156, 193`). On The niche the hero begins at 535 and the story under it at 529. Use one grid of 12 tracks with one gutter and place by `grid-column`.
- **Money is not aligned.** `Rows.tsx:104`: "USD 9.75 billion", "about USD 3.55 billion", "USD 750 million" run ragged in the sans, though the unit line already says USD billion. Set a right-aligned mono figure in one unit, with the words after it. The group total (`Rows.tsx:97`) stands over the dates, not over the amounts, and carries no unit.
- **Bars drift from their row.** `news.css:144` centers the bar while the words align at the first line; in rows of three lines it falls beside nothing. Align it to the first line.
- **Quiet and poppy are under 3 to 1 on white** (2.54 and 2.72; WCAG 1.4.11). The bars carry printed values. The Asia and Henry Hub lines (`Drawings.tsx:135`) carry only their end. Draw those two in `--grey`, 5.63.
- **Bars made of backgrounds vanish in forced colors and usually in print.** All of `Rows.tsx`. Add `forced-color-adjust: none` and `print-color-adjust: exact` to the bars.
- **Group names are not headings.** `Rows.tsx:96` (six groups of financings), `Rows.tsx:196` (for and against), `Pages.tsx:44, 47` (Inside, Words used here) are paragraphs. Make them `h3` or `h2`. The financings, agreements and owners are tables drawn as `div`s: give them table roles or real tables.
- **The sticky strip can cover the focus.** WCAG 2.4.11. `news.css:94`: a strip of about 48 px over links 12 px high, and no scroll padding. Add `html:has(.np) { scroll-padding-top: 60px; }`.
- **No way past the masthead, no banner landmark.** `news.css:40` hides the site's header and with it the "Skip to content" link; `page.tsx:63` is a `div`. Make it a `header` and give the page its own skip link. The cost is small, since the tab strip is one stop.
- **Links that do not look like links.** The six lines of "Inside" and "Next" (`news.css:127, 210`) have no underline, arrow or page name. In "(section 5)" only the digit is a link, underlined at 1.63 to 1 (`Rows.tsx:11`). Name the page before each line of "Inside", and link "section 5" whole.
- **Line length.** The open questions run to about 86 characters (`Pages.tsx:179`), and source lines may reach 92ch at 13 px (`news.css:107`). Hold both to 68ch.
- **"The last twelve months, heaviest first"** leads each item with a bold date in no order of date, and nothing shows the weight. Lead with the event, date after; or order by date.
- **The price drawing at 390 px.** "Henry Hub 3.03" passes the page's margin by 12 px, and "11.19" lies on the Europe line (`Drawings.tsx:130, 152`). Raise R to 104 when small.
- **Marks as touch targets.** "S6" is about 14 px wide, and runs of up to nine marks sit 3 px apart (`news.css:62`). The inline exception of 2.5.8 covers them; a thumb does not. In source lines give them 6 px between and 24 px of height.

**P3**
- Widows: "is due." ends the lead of the beliefs, "uses." and "went." end items of what was left out, and a mark often hangs alone with its word ("expansion S80 S69 S64 S66 S10"). `text-wrap: pretty` does not save narrow columns.
- White space with no purpose: under "Inside" at 1440 px (about 380 px), and under short lists for and against.
- On the phone the hero's unit line says "Beside it"; the lost supply is drawn below.
- Income bars of 0.01 and 0.07 are near a hairline: true, and worth keeping.

## 8. Contrast, computed

| Pair | Ratio | Needed | |
|---|---|---|---|
| Ink on white | 13.78 | 4.5 | pass |
| Cardinal on white | 9.40 | 4.5 | pass |
| Grey on white | 5.63 | 4.5 | pass |
| Grey on fog (a lit source line) | 5.08 | 4.5 | pass |
| White on teal | 7.59 | 4.5 | pass |
| White on grey ("Starting up", 12 px) | 5.63 | 4.5 | pass |
| Ink on the buyers' beige | 9.33 | 4.5 | pass |
| Quiet on white, bars and lines | 2.54 | 3 | fail |
| Poppy on white, bars | 2.72 | 3 | fail |
| Beige `#DAD4C6` on white, owners' parts | 1.48 | 3 | fail, no outline |
| Hairline on white, link underline | 1.63 | 3 | weak cue |
| Ink line over a cardinal bar (Volume) | 1.47 | 3 | fail: the capacity line is lost where it crosses a bar, which is where it matters |

For the last: give the line a 1.5 px white casing, or draw the bars in quiet and the line in ink (`Drawings.tsx:113-117`).

Every text pair passes AA. Focus outline: 2 px of ink on white, clear (`news.css:47`). Motion: none in these files, so reduced motion has nothing to stop. Heading order: one `h1` a page, then `h2` and `h3`, no level skipped.

## 9. Two readers

**Sam, screen reader and keyboard.** Moves through the tabs well. Opens The trends and hears "US LNG exports by year, against the capacity of the trains, image" with no figure. Presses the arrow keys in the price drawing as its label says to, and hears nothing. Follows "Next" and loses the focus. The Full text page has real tables with captions, and nothing tells Sam so.

**Casey, on a phone.** Opens The capital from a message: the first drawing has two labels printed over each other. Opens What a plant earns: the 21-dollar bar is short and the agreements' bars disagree. Of nine tabs two or three show, and on The companies the strip happens to end at a whole word, so nothing says there is more.

## 10. Questions to consider

- If only one drawing a page could stay, which would it be, and does the page's headline say what it shows?
- What would the hero look like in ink, one grey and cardinal only?
- Would a night editor pass five banners of the same rhythm in one section?

## 11. Order of work

1. P0-1, P0-2, P0-3, with the scale test at three widths.
2. P1-1 (two selectors), P1-2 with P1-3 and P1-4 (one decision about color, then the calendar's break).
3. P1-5 and P1-6 (the words and the terminals' drawing).
4. P1-7, P1-8, P1-9 (the keyboard and the screen reader).
5. The headlines; the curly quotes; the marks' height; the grid.

Questions skipped: the brief for this read allowed none. No snapshot was stored, no PRODUCT.md, DESIGN.md or .impeccable folder was written, and nothing under site/ was changed.
