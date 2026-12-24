# T1, the design director: do fifteen tool pages read as one paper?

Read on 24 December 2026 from the stills in `runs/c1002/T1/1440` and `runs/c1002/T1/390` alone. Slice 1 of all fifteen pages at both widths; at the desk also slice 2 or 3 of research, prices, grid, curtailment, queue, map, datacenters, batteries, generators, storage, companies and home-battery; on the phone also slice 2 or 3 of research, prices, grid, curtailment, queue, map, datacenters, batteries, generators, storage, companies and ev, and the last slice of every page but ask, whose one slice is the whole page. No earlier review and no source code was opened. Positions are in pixels from the top left of the still named. "Frame" means the frame's own style can do it; "tool" means the tool's page or chart must change. Where I say "frame", I judge from the picture, not from the code.

## Scores

| | Out of ten |
|---|---|
| The desk | 7 |
| The phone | 5.5 |
| The whole | 6 |

**Do they read as one paper?** From the top of the page to the sections line, and again at the colophon, yes, without a doubt. Between the two, they read as one paper's type and ink laid over five page plans. The desk is a paper with a loose house style. The phone is that paper before a phone editor has seen it: one page has lost its main field, and several charts open on their empty half.

## What must not be touched

1. The nameplate, its line beneath and the 3 px rule. The same place, size and weight on all fifteen (every `_1` still).
2. The sections line: fifteen names on one line at the desk, filling the measure exactly, one red word with one red bar. On the phone the current section is always brought into view (`storage_390_1`, `ev_390_1`).
3. The colophon: thick rule, small nameplate, one sentence, three links (`ask_1440_1`, `policy_1440_1`, `companies_1440_2`, `ev_390_2`). It closes every page the same way.
4. The three faces and their jobs: serif for heads and lead figures, sans for reading, mono for figures in tables.
5. One dark red on white paper, with near black ink. No tint, no shadow, no rounded card.
6. The row of figures under a thin black rule, the first in red (`curtailment_1440_1`, `batteries_1440_1`, `generators_1440_1`). This is the best thing in the frame.
7. Underlined fields in place of boxes (`companies_1440_1`, `datacenters_1440_1`) and the EV sliders (`ev_1440_1`).
8. The tables on `companies_1440_1`, `map_1440_2` and `generators_1440_2`: black rule under the head, hairlines between rows, figures flush right. These should be the pattern for the rest.
9. `ev_1440_1` as a whole. It is the most finished page of the fifteen.

## Faults of the frame, worst first

### 1. The phone's Ask page has no place to ask
`ask_390_1`, whole page. The question field, the button and the example questions are not on it. The only way in is a bar that says "Change the choices" at the foot, which nobody will read as "type your question here", and the text at y 830 says "Ask your own at the left". On the desk the field is the first thing in the rail (`ask_1440_1`, x 100, y 356).
**Mend (frame):** on Ask, leave the rail in the page, above the stored answer, and drop the bar. If the bar must stay, let it carry the rail's own heading, "Your question". The words "at the left" need the tool.

### 2. Phone charts open on their empty or older half
- `queue_390_2`, y 0 to 200: the first chart of the page shows gridlines and almost no bars, because every tall bar is off to the right. A reader sees a blank chart.
- `datacenters_390_1`, y 900 to 1105: stops at 2021. The latest year, the one drawn in red, is out of sight.
- `generators_390_1`, y 1440 to 1640: stops at 2022.
- `batteries_390_1`, y 1290 to 1590, is the right answer: every year fits.

**Mend (frame, partial):** open a scrolling chart at its right end, and give it the same edge shade the tables have. **Mend (tool, full):** draw it to the phone's width, as the batteries chart does.

### 3. A chart's scroll box swallows its caption, and the bar prints over the words
`datacenters_390_1`, y 1190: the scroll bar runs through "price files built 21 December 2026", and a second, upright bar stands at the right edge, y 850 to 1050. `queue_390_2`, y 338: through "year entered and are in no bar". `storage_390_3`, y 235: through "be newer", with the table's edge shade falling over the notes above it. This looks broken, not merely plain.
**Mend (frame if the drawing and its caption can be told apart, else tool):** scroll the drawing or the table alone, never the figure with its caption. Close the upright scroll. Give the bar 8 px of its own below the content.

### 4. Five title rows for fifteen pages
- Title left, tabs right, hairline under: `research_1440_1`, `ask_1440_1`, `grid_1440_1`.
- Title left, serif introduction at x 640, no rule: `curtailment_1440_1`, `queue_1440_1`, `companies_1440_1`.
- Tabs first, then title and introduction, no rule under: `map_1440_1`, `storage_1440_1`, `datacenters_1440_1`, `batteries_1440_1`, `generators_1440_1`. The title drops about 50 px below where the other pages have it, and is not at one height even within this group (about 8 px lower on the last three).
- Title with a larger introduction beneath it: `home-battery_1440_1`, `ev_1440_1`.
- Title with small print or boxes: `prices_1440_1` (three links and a date, breaking over two lines at x 843), `policy_1440_1` (boxed tabs under the title).

Turn from Curtailment to The map to Family EV and the headline moves each time. This is the main reason the middle of the paper does not hold.
**Mend (frame):** one title row. Title at one height on every page, introduction always at x 640 in one size, tabs always below that on one hairline. Moving tabs that stand above the title may need the tool if order in the page cannot be changed by style.

### 5. Tabs in five dresses, and a row that says the sections line again
Tabs on the rule with a black bar (`research_1440_1`, x 1221); tiny with a red bar floating above the rule (`ask_1440_1`, x 1227); mid size with a floating black bar (`grid_1440_1`, x 1182); set in 12 px from the margin (`map_1440_1`, x 112); black and white boxes (`policy_1440_1`, y 276). `datacenters_1440_1` has the sections line, a row of tabs at y 204 and a second row at y 354: three rows of navigation before the first figure. The row at y 204 ("What a datacenter pays, What a generator earns, What a battery earns") only repeats Datacenters, Generators and Batteries from the line above it. On the phone that row takes three lines of type (`datacenters_390_1`, `batteries_390_1`, `generators_390_1`, y 180 to 246).
**Mend (frame):** hide that repeated row on the three pages, and use the research form of tab everywhere, flush with the margin.

### 6. The phone offers the choices in three ways
A bar at the foot on ask, curtailment, queue, map, datacenters, batteries, generators and companies. At the top, before the finding, on research (`research_390_1`, y 327 to 600), so the news starts at y 640. After the results and with no bar on ev (`ev_390_1`, from y 1185): ten sliders that a reader is told are "on the left" and has no sign of.
**Mend (frame):** give research and ev the same bar as the other eight.

### 7. The rail and the column beside it miss each other by 8 px
Measured on the stills: the rail's thick rule and the first rule of the main column stand at y 401 and 409 on `datacenters_1440_1`, 421 and 429 on `batteries_1440_1`, 428 and 436 on `generators_1440_1`. On `research_1440_1` and `ev_1440_1` they meet. Too small to look meant and large enough to see, at the top of the page.
**Mend (frame):** take the 8 px off the top of the first section. This is the cheapest gain on the list.

### 8. Tables: two margins, two head rules, broken lines on the phone
- Margin: the first column is set in 12 px on `curtailment_1440_2`, `queue_1440_2`, `companies_1440_1` and `map_1440_2`, and flush on `grid_1440_3`, `storage_1440_1`, `policy_1440_1` and `research_1440_2`. `datacenters_1440_1` and `datacenters_1440_2` hold both on one page.
- Head rule: black on the first group, pale grey on `storage_1440_1`, `grid_1440_3`, `prices_1440_1`, the first table of `datacenters_1440_1` and the second of `policy_1440_1`.
- Phone: the hairline is missing under the first column in some rows and present in others, with no pattern (`companies_390_1`, `curtailment_390_2`, `queue_390_3`, `datacenters_390_1`, `batteries_390_2`). It reads as a printing fault.

**Mend (frame):** first cell flush left, black head rule everywhere, and the line drawn on the fixed first cell itself, so that its white ground cannot cover it.

### 9. The rail ends and leaves a blank column for the rest of the page
`curtailment_1440_2` and `_3`, `queue_1440_2`, `datacenters_1440_2`, `generators_1440_3`, `research_1440_2`: 340 px of white at the left, for thousands of pixels. The same at the right on `grid_1440_2`, where an upright rule runs the whole slice beside nothing. A paper does not pay for a column and leave it empty.
**Mend (frame):** hold the rail in view while the page scrolls where it is shorter than the screen, so the choices stay beside the results. End the upright rule on The grid where its column ends.

### 10. Rules printed twice, and rules of different lengths
- A section head between two black rules, with a second title below: "By day" (`curtailment_1440_1`, y 1109 and 1163), "Active capacity, by the year it entered" (`queue_1440_1`, y 1034 and 1087).
- `prices_1440_1`: hairline at y 269, and tile rules 13 px under it.
- `grid_1440_1`: rules end at x 676, 868 and 968 in one column, and two folds sit 12 px apart with a rule each (y 963 and 976).

**Mend (frame):** no rule on a chart that directly follows a section head; no title hairline on prices; folds take the full column and share one rule.

### 11. Buttons and choices come in too many forms
Plain words with the chosen one in bold (`curtailment_1440_1`), radios (`generators_1440_1`), black boxes (`prices_1440_1`, `policy_1440_1`), joined boxes (`batteries_1440_1`), underlined words (`grid_1440_1`). The "Show" button is full width on research and datacenters, and small on batteries, generators and companies. A button that cannot be pressed is solid grey on `ask_1440_1` and `grid_1440_1`, and outlined on `research_1440_3`.
**Mend (frame):** three forms only: words for one of many, joined boxes for two or three, one button size. Policy's wall of some thirty black boxes becomes a quiet list by taking the borders off.

### 12. Folds with four different marks
A thin plus (`datacenters_1440_1`), a black triangle, small (`research_1440_1`) or large (`queue_1440_2`, `ev_1440_1`), a red triangle in red type (`map_1440_2`, `grid_1440_1`), and no mark at all (`research_390_1`, y 1634, "The values as a table", which then does not look like something that opens).
**Mend (frame):** the plus everywhere, in ink. Red stays for the current section and the lead figure. The same goes for the red links on `ask_1440_1`, where every other page has black ones.

### 13. The measure of small print is not held
Notes run the full 1,240 px on `storage_1440_2` (y 723 to 825), with a 490 px note directly below. `batteries_1440_2` (y 1141) has one note at 770 px among others at 490.
**Mend (frame):** one greatest width for every note, table notes included.

### 14. White space that means nothing
Below a row of figures: `curtailment_1440_1` (y 830 to 896 and 1040 to 1109), `datacenters_1440_2` (y 480 to 560), `curtailment_390_1` (y 1262 to 1330), `storage_390_1` (y 605 to 670). It is wider than the space between sections, so the figures seem cut off from what they introduce.
**Mend (frame):** half the space under the row.

### 15. The boxed "i" is louder than the word it explains
`companies_1440_1`: five in the rail, two side by side at y 339. `ev_1440_1`: fifteen black boxes.
**Mend (frame):** grey border and grey letter, black when pointed at.

### 16. No date on a daily paper
The right half of the masthead is empty on every desk still, and only `prices_1440_1` says when it was built.
**Mend:** the space and the style are the frame's. The date itself must be each page's true build date, so it needs the tool.

## Each page's worst

| Page | Worst fault, and where | Mend | Who |
|---|---|---|---|
| research | `research_1440_1`, y 610 to 1000: the lead chart is caught half drawn, bars grey and 130 px of white below, under a second small nameplate, "ERW Research". On the phone (`research_390_1`) nearly the same | Rest on the finished chart until a reader presses Replay; hide the inner nameplate | Tool |
| ask | `ask_390_1`: no question field, fault 1 | Keep the rail in the page | Frame |
| prices | `prices_1440_1` from y 987 and all of `prices_1440_2`: an empty box 520 px wide runs beside the whole list, while the table next to it is cut at the year column. On the phone, 735 px of empty axes stand before the first table (`prices_390_2`, y 572 to 1307) | Hide the empty chart and let the table take the width until a row is chosen; on the phone, keep only its one line of text | Frame, if the empty state can be told by style; else tool |
| grid | `grid_1440_1`, y 320: the list of grids is set in 20 px from the margin; then ragged rules, fault 10 | Flush left, folds to full width | Frame |
| curtailment | `curtailment_1440_1` (y 1499), `curtailment_1440_2` (y 309 and 1330), `curtailment_1440_3` (y 140) and `curtailment_390_2`: dates and hours on the axis run into each other and cannot be read | Fewer labels, shorter dates | Tool |
| queue | `queue_390_2`, the blank chart, fault 2. At the desk, one figure alone on a second row (`queue_1440_1`, y 840) | Open at the right end; four figures across when there are four | Frame |
| map | `map_1440_1`: fourteen figures come before the map, which starts at y 1446. On the phone it is on slice 2, its marks too large for the drawing (`map_390_2`) | Put the map first; smaller marks on a phone | Tool |
| datacenters | `datacenters_1440_1`: three rows of navigation, fault 5 | Hide the repeated row | Frame |
| batteries | `batteries_1440_3`, from y 1248: three boxes with labels set in the middle over notes set left. The only centred type in the paper | Set left; a rule above in place of a box | Frame |
| generators | `generators_1440_1`: the title breaks as "What a / generator earns" though its column has room, and "Ask ERCOT about this view" floats between title and rail (y 402). `batteries_1440_1` has the same button | Let the title take its column; move the button to the foot of the rail | Frame for the title, tool for the button |
| storage | `storage_390_3`, y 0 to 237: the notes are inside the table's scroll box, fault 3; at the desk they run the full page, fault 13 | Hold the measure; take the notes out of the box | Frame, then tool |
| policy | `policy_390_1`, y 556 to 1034: nearly 500 px of black boxes before any news | Words without boxes, or the phone's bar | Frame |
| companies | `companies_390_1`: name, kind, segment and half a state. Every figure is off to the right, on a page ranked by a figure | On the phone, hide Kind and Segment; at the desk keep States on one line | Frame |
| home-battery | `home-battery_1440_1`, y 905 to 1113: eleven lines of running text in grey. The section heads hang in a left column, which no other page does | Set the text in ink; the hanging heads may stay | Frame |
| ev | `ev_390_1`: no sign of the sliders until y 1185, fault 6 | The bar at the foot | Frame |

## Smaller things

- `prices_390_3`, y 525, 647, 797, 1261 and 1411: the plus stands alone on a line above a long heading. Keep it beside the first line. Frame.
- `curtailment_390_2` (y 800 to 1065) and `grid_390_3` (y 605 to 910): names beside the chart take more than a third of its width, and the plot is squeezed to a strip. A coloured key already stands above it. Tool.
- `curtailment_1440_1` (y 1185 and 1244) and `grid_1440_2` (y 763 and at the right of the plot): the same key twice. Drop the upper one at the desk. Frame.
- `batteries_1440_1` (y 1344), `generators_1440_1` (y 1526) and `batteries_1440_3` (y 1314, 1538 and 1610): the chosen words are cut off in the field. Set fields at 14 px. Frame.
- `generators_1440_1`, y 1023: a hairline runs out of the words "A battery beside it". Put the rule above. Frame.
- `research_1440_3`, y 1090: the label "Your email, for the answer" touches its field, which is a full box among underlined ones. Frame.
- `research_1440_2`: titles in capitals and underlined, the only capitals in the paper. Frame if the capitals are a style, tool if they are typed.
- `research_1440_1` and `prices_1440_1` stand 7 px left of the other thirteen, with a scroll bar in the still. If a reader gets this too, the nameplate jumps between sections. Reserve the bar's width on every page. Frame, or only the way the still was taken: I cannot tell from the picture.

## If only five things are done

1. Put the question field back on the phone's Ask page (fault 1).
2. Scroll the drawing without its caption, and open it at the latest year (faults 2 and 3).
3. One title row and one form of tab, with the repeated row gone (faults 4 and 5).
4. Hide the empty box on Prices.
5. Line up the rail and the first section, and give every table one margin and one head rule (faults 7 and 8).

With these the desk is an 8 and the phone a 7. Curtailment's axis is the one fault outside the frame that I would not print with.
