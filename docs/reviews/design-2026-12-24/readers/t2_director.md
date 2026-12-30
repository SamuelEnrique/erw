# Fifteen tool pages in the newspaper look: the design director's read

Read alone, from the stills in `runs/c1002/T6`. Slice 1 of all fifteen pages at both widths; slice 2 at the desk of prices, batteries, generators, datacenters, curtailment, queue, grid, storage, map, home-battery, companies and research; slice 3 of batteries, generators, curtailment and datacenters; on the phone slice 2 of thirteen pages (not research or home-battery), batteries 3, storage 3, and the foot of every page. Positions are pixels in the still, x then y.

## Scores

- **Desk: 7 out of 10.** One paper from the masthead to the first rule, and again at the colophon. Between them the title row, the chart heads and the figures are still set by several hands, and long pages run beside an empty column.
- **Phone: 6 out of 10.** The head and the type hold. The charts do not: on Queue and Generators they open with the value axis off the screen, and on Datacenters with the earlier years hidden.

Do they read as one paper? Yes at the head and foot of the page. Not yet in the middle.

## What must not be touched

1. The masthead, its thick rule and the thin rule under the sections. Identical on all fifteen, and the best thing here.
2. The sections line at the desk: fifteen names on one line, flush at both ends, the current one in red with a red bar.
3. The three faces and their jobs: serif for heads and lead figures, sans for reading, mono for table figures.
4. Red kept mainly for the lead figure, the marked bar and the current section (`datacenters_1440_1`, `grid_1440_1`).
5. White paper, no cards, no shadows. The rule is the only furniture.
6. The thick rule over the choices column against the thin rule over the content (`queue_1440_1`, y 460).
7. The figure row under thin rules (`curtailment_1440_1`, y 382 to 720).
8. Fields as a single line under the value (`companies_1440_1`) and the square slider handles (`ev_1440_1`).
9. The colophon, at both widths.
10. Companies on the phone: three columns, no sideways scroll. It is the model for the other tables.

## Faults of the frame, worst first

**1. Phone charts open with the value axis off the screen.**
Where: `queue_390_2`, all three charts (y 0 to 180, 595 to 770, 1215 to 1370): grid lines with no numbers. `generators_390_1`, y 1345 to 1550: the first visible bar is cut at the left edge, and the years before it are hidden with no sign on that side. `generators_390_2`, y 800 to 990: the same, and the names of the two bar colors are gone too.
`datacenters_390_1`, y 820 to 1010, prints its values on the bars but hides the years before 2020.
Why it is worst: a chart without a scale is a picture. A reader cannot take one value from the queue charts.
Mend, frame alone: below 480 px let these charts fit the column instead of scrolling. If the type then falls too small, the tool must draw a phone version, as Batteries does (`batteries_390_1`, y 1190 to 1490: nine years, axis, labels, all in the column).

**2. Text printed over text in the batteries column.**
Where: `batteries_1440_2`, x 120 to 190, y 199, 236 and 291: "Charts", "Financing" and "Sensitivity" are overprinted by their own grey summaries.
Mend, frame alone: put the summary after the name in normal flow, or on its own line, as `datacenters_1440_1` does with "Flexibility: none, a flat load" (y 786).

**3. The empty column beside long pages.**
Where: `curtailment_1440_2` and `_3`, `queue_1440_2`, `datacenters_1440_2` and `_3`, `batteries_1440_3`, `generators_1440_3`: x 100 to 392 is blank for the whole slice. `grid_1440_2` is the mirror: x 1000 to 1340 is blank, with a rule running down beside nothing.
Mend, frame alone: keep the choices column in view as the page scrolls where it fits the window. On Grid, end the vertical rule where the Ask column ends. The better page, sections going to full width once the column ends, needs the tools' markup changed.

**4. The title row has four layouts.**
Where: standfirst at the right, x 640 (`curtailment`, `queue`, `map`, `datacenters`, `batteries`, `generators`, `storage`, `companies`, all `_1440_1`); standfirst under the title and in larger type (`home-battery_1440_1`, `ev_1440_1`, y 279); small links at the right with a bar between them (`prices_1440_1`, y 234); nothing at the right (`research`, `ask`, `grid`, `policy`). On `ask` (y 335) and `policy` (y 337) the introduction is in sans below the tabs.
Mend, frame alone for `home-battery` and `ev`: use the x 640 position and size. `ask` and `policy` need the tool to hand its introduction to the title row.

**5. Chart heads come in four forms.**
Where: serif head, second rule, then a bold sans title (`curtailment_1440_1`, y 1073 to 1148; `queue_1440_1`, y 1016 to 1090; `generators_1440_2`, y 148 to 221); bold sans alone (`storage_1440_1`, y 635; `batteries_1440_1`, y 801); serif alone (`grid_1440_2`, y 760); small sans (`datacenters_1440_1`, y 640). The Chart and Table switch sits on the title line in `batteries_1440_1` (y 803) and on a line of its own in `curtailment_1440_1` (y 1185) and `storage_1440_1` (y 673).
Mend, frame alone: one chart title size; drop the second rule when a chart title follows a section head directly; put the switch on the title line. Moving the legend to make room for it may need the tool.

**6. Phone tables cut figures in half.**
Where: `datacenters_390_1`, y 1277 to 1461 ("millio"); `batteries_390_2`, y 93 to 640; `storage_390_2`, y 143 to 330 and 1414 to 1580; `prices_390_2`, y 1160 to 1315, where the words saying why a row is empty are cut.
A figure cut by a fade can be read as a smaller figure. That is a matter of trust, not of taste.
Mend, frame alone: on the phone, smaller cell padding and column widths that end on a whole column. Which columns to drop, as Companies does, is the tool's choice.

**7. The scroll bar is parted from what it scrolls.**
Where: `queue_390_2`, y 336, and `datacenters_390_1`, y 1110: the bar lies under the caption, against the next section's rule, and reads as a heavy rule. `storage_390_3`, y 0 to 290: the notes are inside the scrolling box, so the edge fade runs down over the prose.
Mend: the scroll belongs on the drawing or the table only, with captions and notes outside it. The frame can do it where the drawing has its own box; otherwise the tool must move the caption out.

**8. The same kind of figure is set in different faces.**
Where: serif bold in most places. Sans regular in `storage_1440_1` (y 1204), `grid_1440_1` (y 1297) and `home-battery_1440_2` (y 1482), where the figures also sit in boxes no other page's figures have. On Storage the same operating total appears in serif red at y 478 and in sans at y 1204.
Mend, frame alone: serif bold for every figure tile, and thin top rules in place of the two boxes.

**9. Table text does not line up with its heading.**
Where: `datacenters_1440_1` starts its table at x 440, and `datacenters_1440_2` starts its tables at x 452 under heads at x 440. `companies_1440_1`, `queue_1440_2`, `curtailment_1440_2` and `generators_1440_2` are at 452; `storage_1440_1` and `policy_1440_1` are flush. The right edge is flush everywhere, so the indent looks like a slip.
Mend, frame alone: no left padding on the first column, at either width.

**10. On the Research phone page the bar covers the colophon's links.**
Where: `research_390_9`, y 302: "Data and methods", "Terms" and "Privacy" are clipped by the bar. `curtailment_390_9`, `map_390_3` and `companies_390_2` leave the right space.
Mend, frame alone: give Research the same space at the foot.

**11. The main button is drawn five ways.**
Where: "Show" fills the column in `research_1440_1` and `datacenters_1440_1`; is a small block in `companies_1440_1`, `batteries_1440_1` and `generators_1440_1`; is an outline in `grid_1440_2` (y 465). "Ask" is a grey block in `ask_1440_1` and `grid_1440_1`, which reads as switched off beside the black ones. It may be off until a question is typed.
Mend, frame alone: in a choices column the main button is black and fills the column; elsewhere it is black and small.

**12. The phone's sections line is cut mid-letter.**
Where: `ask_390_1` ("rch"), `grid_390_1` ("ces"), `policy_390_1` ("age"), y 129. The cut does tell the reader the line moves, but at the left it reads as a misprint.
Mend, frame alone: a short fade at whichever end has more, or stop the scroll at the start of a name.

**13. Large gaps after figure rows and charts.**
Where: `datacenters_1440_2`, y 425 to 505 and 1565 to 1640; `curtailment_1440_1`, y 1540 to 1620; `storage_1440_1`, y 545 to 612; `storage_390_1`, y 620 to 688. Other sections are about 45 px apart, so the page seems to stop and start.
Mend, frame alone: one space before a section rule, and no bottom margin on the last item in a section.

## Each page's worst

| Page | Worst fault, and where | Mend | Who |
|---|---|---|---|
| research | Library titles in capitals, bold and underlined, `research_1440_2` y 1264 on, and again in `research_1440_6`. They shout beside the serif heads above them. | Set the titles in the serif, no underline until pointed at. The capitals are in the text itself. | Frame for the face, tool for the capitals |
| ask | Four red underlined questions, `ask_1440_1` y 598 to 853, outweigh the question box. No other page has red links in quantity. | Ink links, as elsewhere. | Frame |
| prices | Row heights differ in one table, `prices_1440_1` y 1137 to 1404: some rows are twice as tall as their neighbors with the same one line of content. Also at `prices_390_2` y 848 to 1115. | One row height. If a hidden line holds the space, the tool must drop it. | Frame first, then tool |
| grid | The vertical rule beside an empty column, `grid_1440_2` x 1000. | Fault 3. | Frame |
| curtailment | Every series is named twice, in the legend and again inside the chart: `curtailment_1440_1` y 1148 and 1208, `_2` y 1030 and 1091. On the phone the monthly chart is about 90 px wide with blank paper beside it, `curtailment_390_2` y 860 to 1070. | Hide the frame's legend where the chart names its series. Phone: move the end label above the drawing. | Frame, then tool |
| queue | The fourth figure sits alone on a second row, `queue_1440_1` y 673 to 800, with two thirds of the row blank. | Four figures: two by two, or four across. | Frame |
| map | Three texts in three sizes before the map, `map_1440_1` y 209, 430 and 527. On the phone the map starts at y 960, `map_390_1`. | Move the note at y 430 below the map. | Tool |
| datacenters | The first table on the phone, `datacenters_390_1` y 1232 to 1700: a narrow bold first column runs to seven lines a row. | Regular weight, a wider first column, the note column dropped. | Frame, then tool |
| batteries | The overprinted names, fault 2. Next, field labels centered over left-set fields, `batteries_1440_3` y 1253 to 1621. | Labels at the left, fields the full width of their box. | Frame |
| generators | The cut first bar on the phone, fault 1. Next, the choices column runs past the first slice at the desk, `generators_1440_1` y 1255 to 1700, in small grey notes. | Fold the notes under each field. | Tool |
| storage | One figure alone in a full-width row, `storage_1440_1` y 420 to 545, repeated as the first figure of "The fleet" at y 1204. | Set the opening figure beside the chart. | Tool |
| policy | A wall of outlined buttons, `policy_1440_1` y 542 to 660 and `policy_390_1` y 594 to 1048, before any content. On the phone the third tab drops below the active tab's bar, y 283. | Plain words with the chosen one bold, as Curtailment's choices do. Let the tabs scroll sideways in one line. | Frame |
| companies | The States column breaks to two lines in most rows, `companies_1440_1` y 480 on, so the rows are uneven. | A wider States column on one line, taken from the Company column's padding. | Frame |
| home-battery | The right third is blank from y 840 down in `home-battery_1440_1`, and the text is one long small column. | Set the rules in two columns at the desk. | Frame |
| ev | On the phone the choices come after the results with no bar to reach them, `ev_390_1` y 1186, while the standfirst says the numbers are "on the left". | Give this page the "Change the choices" bar. The words are the tool's. | Frame, then tool |

## Seen, and not counted as faults

- `research_1440_1` and `research_390_1` show the coal chart with its bars partly drawn. There is a Replay button, so I take it as caught in motion. The still should be retaken after the drawing ends. The blank space under the bars (desk y 950 to 1070) should be judged then.
- The Research stills at the desk show a page scroll bar and the whole page sits 7 px left of the other fourteen. This may be the way the still was taken. If it is real, the masthead moves when a reader comes to Research, and the frame should reserve the scroll bar's space on every page.

## If only three things are done

1. Phone charts that keep their axis (fault 1).
2. The overprinted names on Batteries (fault 2).
3. One chart head and one title row on every page (faults 4 and 5). This is what would take the desk from 7 to 8.
