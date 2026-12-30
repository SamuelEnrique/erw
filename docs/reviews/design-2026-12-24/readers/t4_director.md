# T4, the design director's read of the fifteen tool pages

Read alone, 24 December 2026, from the stills in `runs/c1002/T9` only. Slice 1 of all fifteen pages at both widths; slice 2 or 3 of prices, grid, curtailment, queue, map, datacenters, batteries, generators, storage, companies and research at one width or both. Positions are pixels in the still, x then y or y alone.

## Scores

- **The desk: 7.5 out of 10.**
- **The phone: 6.5 out of 10.**
- **One score for the set: 7.**

Do they read as one paper? Down to the title row, yes, without a doubt. Below it they read as one paper with several page editors: the chart title, the button, the field label and the standfirst each have three or more settings. The phone loses a point more, because figures go out of sight there with too little said about it.

## What must not be touched

1. The masthead, the thick rule, the line of sections and its one red word (any `_1440_1`). It is the paper.
2. The serif title at one size and one place on all fifteen pages.
3. The rule system: thick for the panel, ink for a section, grey for a row. White paper, no cards, no shadows.
4. The table style: small grey heads, one ink rule, grey row rules, figures to the right in the mono. `companies_1440_1`, `queue_1440_2` and `generators_1440_2` are the model.
5. The row of ruled headline figures with the first in red (`curtailment_1440_1`, `batteries_1440_1`).
6. `ev_1440_1` as a whole: panel, two figures, three lines, one chart. It is the best page, and the sliders are the best fields in the set.
7. The hatched bar for an unfinished year (`datacenters_1440_1`, `generators_1440_1`).
8. The colophon, and the phone's black bar, which leaves the colophon clear (`map_390_3`, `companies_390_2`).
9. The companies table on the phone, cut to three columns that fit (`companies_390_1`). Every other phone table should envy it.

## Faults, worst first

### A. Faults that can mislead a reader

1. **Two grids in one red.** `storage_1440_1`, line labels at 1210, 793 and 819, and again in `storage_1440_2` at 1152 and 1178, `storage_390_1` at 866 and 892: ERCOT and ISO-NE are the same red, in the lines and in the labels. The reader cannot tell which line is which. Mend: give ISO-NE its own colour, the plum already in the palette. The frame can do it if it maps the series colours; if the tool names them, the tool.
2. **A phone table whose figures are all off the screen.** `datacenters_390_2`, "The count, last twelve months", 1187 to 1360: the label column takes the full width, its words are cut at the edge, and no figure shows at all. Mend: on the phone let the first column wrap at about 60 percent of the width. Frame alone.
3. **Figures cut through the middle.** A cut number reads as another number.
   - `prices_1440_1`, the last column at x 1305 to 1340: values stop at the edge after a digit or a point.
   - `datacenters_390_1`, 1277 to 1461: "USD 29.72 millio".
   - `batteries_390_2`, 1007 to 1201: a column of the letter U alone.
   - `generators_1440_1` at 1471 and `batteries_1440_1` at 1288: the "Price years" field cuts its own figure, "59." and half a digit in one, "8" in the other.
   Mend for the tables, frame alone: fade the last 24 px at the edge, so a cut column looks cut. Mend for the field: the tool should leave the figure out of the option's words; the frame can only set the select smaller.
4. **The chart by month is 90 px wide on the phone.** `curtailment_390_2`, 720 to 990: twelve years of months between x 76 and 166, with 200 px at the right for one label. It is a black smear. Mend: on the phone put the label above the plot and give the plot the width. Tool.
5. **Phone charts lose their unit.** `queue_390_2`: the stacked chart at 575 to 750 has "percent of the year's requests" on the desk (`queue_1440_1`, 1615) and nothing on the phone, because it scrolled off at the left. The line chart at 1187 loses "years, by year operation began" the same way. Mend: set the unit as text above the scrolling part. Tool.

### B. Faults that break the one paper

6. **The chart title has three settings, sometimes on one page.** Serif over a sans line: `queue_1440_1` at 949 and 986. Sans bold alone: `generators_1440_1` at 887, `ev_1440_1` at 687. Small sans medium: `datacenters_1440_1` at 640. `storage_1440_1` sets "The last 24 hours" in sans at 635 and `storage_1440_2` sets "Hour by hour" in serif at 1004, the same kind of chart. Mend: one rule, serif when the chart opens a section, sans bold when a serif head stands above it, at one size. Frame alone.
7. **The standfirst has four places.** Beside the title in serif (`curtailment_1440_1`, `queue_1440_1` and six more); below it, larger (`home-battery_1440_1`, `ev_1440_1`); in sans in the right column (`ask_1440_1`, 334) or under the tabs (`policy_1440_1`, 337); none on `prices_1440_1`, `grid_1440_1` and `research_1440_1`. Mend: beside the title in serif wherever the tool has one, Ask and Policy included. The frame can restyle the two games and set the sans ones in serif; moving Ask's and Policy's needs the tool.
8. **A long blank column on the desk.** `curtailment_1440_3`, `queue_1440_2` and `datacenters_1440_2`: 340 px of white at the left for the whole slice once the panel ends. `grid_1440_2` is worse: 340 px of white at the right, with the column rule at x 1000 still running down beside nothing. Mend: let the panel follow the reader (a still cannot show whether it already does), and end the grid's rule with the box it belongs to. Frame alone. Running the lower sections full width would need the tool.
9. **Red has too many jobs.** The frame keeps red for the section and the lead figure. Then `ask_1440_1` sets four links in red at 598 to 853, when every other link in the paper is ink; `prices_1440_1` draws eighteen sparklines in red; `queue_1440_1` paints every bar red, while `datacenters_1440_1` has ink bars and one red. Mend: Ask's links in ink and sparklines in ink with a red end point, frame alone. Queue's bars in ink with 2025 in red, tool.
10. **On the grid page black means two things.** `grid_1440_1`: bars for nuclear, wind, coal and hydro are all black at 768 to 928; 270 px lower the key gives black to coal alone (1197). Mend: the first chart takes the key's colours, or its lesser bars go to grey. Tool.
11. **The buttons and fields are not one family.** "Show" is 292 px wide on `datacenters_1440_1` (1164), 70 on `generators_1440_1` (1220), 62 on `companies_1440_1` (856), and has rounded corners on `research_1440_1` (676) alone. Labels over fields are bold on generators, medium on datacenters, small and grey on companies and curtailment. In `datacenters_1440_1` the typed "100" starts at x 101 and the chosen "ERCOT" at 106. `research_1440_3` at 1160 has a full box, with its label touching it, among underlined fields. Mend: one button the panel's full width, square; one label, 14 px medium ink; one inset; 8 px after the email label. Frame alone.
12. **The phone's line of sections gives no steady sign of more.** `queue_390_1`, `map_390_1`, `batteries_390_1` and `storage_390_1` put the active word hard at the left, so the sections before it might not exist. `prices_390_1` ends cleanly at both sides and looks complete at five sections. `policy_390_1` to `ev_390_1` show the stump "age". Mend: stop the scroll so part of the word before always shows, and fade both ends. Frame alone.
13. **Tabs on the phone behave three ways.** They wrap to four rows with the underline stranded in the first (`grid_390_2`, 823 to 955); they wrap to two (`grid_390_1`, 328 to 395); or a tab leaves the screen without a word: "The monitor" is on `policy_1440_1` and not on `policy_390_1`, where the method link has also come between the tabs and their rule (281). Mend: one row that scrolls, faded at the edge, and the link under the rule. Frame alone.
14. **Two kinds of scroll bar, one in the wrong place.** Phone charts have a cold grey bar, tables a warm one. The chart's bar sits under the source note, not under the chart: `datacenters_390_1` at 1110, `queue_390_2` at 326. Mend: one colour, frame alone. Under the drawing: the tool, if the note is inside the scrolling box.
15. **Small targets on the phone.** Chips are 24 px high and 4 px apart (`prices_390_2`, 684 to 762; `policy_390_1`, 554 to 1008); the "Jump to" links are 22 px line to line (`prices_390_2`, 173 to 503). Mend: 36 px chips, 8 px apart, and 32 px lines. Frame alone; Policy will grow longer, so its filters should then go behind the bar, which is the tool.

### C. Smaller, on the frame

16. **The masthead has no date.** Every `_1440_1`: from x 640 to 1340 the strip is empty. A daily paper carries its day there. Mend: the edition's date in small grey, flush right on the tagline's line. The frame can place it; the date must be a true one, of the build or of the newest data, and say which.
17. **Notes without a measure.** `storage_1440_2`, 752 to 855, runs 1,240 px wide, and `batteries_1440_2`, 1118 to 1172, 766, when other notes stop at about 490. Mend: one maximum width. Frame alone.
18. **Rules that collide.** `prices_1440_1` at 269 and 282, two grey rules 13 px apart (`prices_390_1`, 267 and 280). `generators_1440_2` at 200, an ink rule directly under a head, cutting it from its own chart. `grid_1440_1` at 371, a rule that starts in the middle of the page at x 678. Mend: drop the first of the pair, drop the rule after a head, run the grid's rule from x 100. Frame alone.

## Each page's worst

| Page | Still | Its worst | Mend | Who |
|---|---|---|---|---|
| research | `research_1440_3`, 11 to 391 | Study titles in underlined capitals, the only capitals in the paper | Sentence case, serif, as the cards on slice 1 | Frame if the capitals are a style, else the tool |
| research | `research_1440_1`, 690 to 940 | The day's chart is caught half drawn: all bars equal, India nearly nothing. A still cannot say if a reader sees it | Take the stills with motion finished; make the finished chart the default | Tool |
| ask | `ask_1440_1`, 598 to 853 | The red links of fault 9 | Ink | Frame |
| prices | `prices_1440_1`, 739 to 803 | The second strip repeats prices from the board above, and its figures sit at two heights | Align to the top, no 8 px indent; dropping the repeats is the tool's | Both |
| grid | `grid_1440_2`, x 1000 | The rule beside an empty column | End it with the box | Frame |
| curtailment | `curtailment_390_2`, 720 | The 90 px chart | Label above the plot | Tool |
| queue | `queue_390_2`, 575 and 1187 | The lost units | Unit above the scroll | Tool |
| map | `map_1440_1`, 430 to 490 | A four-line caveat comes before the summary, and that summary (526) is in sans where the other pages use serif | Serif, frame; the caveat under the map, tool | Both |
| datacenters | `datacenters_390_2`, 1187 | The table with no figure in sight | Wrap the first column | Frame |
| batteries | `batteries_1440_1`, 340 to 445 | A button wedged above the panel, then "Assumptions" twice in 50 px. The income table's first column wraps to five lines (`batteries_1440_2`, 143) | Button into the panel's foot, one heading, a 160 px first column | Column: frame. The rest: tool |
| generators | `generators_1440_1`, 220 to 280 | The title breaks after "What a", while the battery title keeps one line | A wider title column | Frame |
| storage | `storage_1440_1`, 793 and 819 | Two grids in one red | A colour of its own | See fault 1 |
| policy | `policy_390_1`, 542 to 1020 | 480 px of chips before the first action | Behind the bar "Change the choices" | Tool |
| companies | `companies_1440_1`, 340 | Two identical "i" marks side by side | One mark, one note | Tool |
| home-battery | `home-battery_1440_1`, 905 to 1105 | Eleven lines of grey text, dimmer than the paragraph after it | Ink for running text, grey for notes only | Frame |
| ev | `ev_390_1`, 280 to 390 | It says "on the left", and on the phone the fields are below | "Change any number" | Tool |

## What I would do first

Faults 1, 2 and 3, then 6 and 11. The first three are about trust in a figure. The last two are the difference between one frame and one paper, and the frame can do both alone. With those five done I would put the desk at 8.5 and the phone at 7.5; the phone goes no higher until the tools mend faults 4 and 5.
