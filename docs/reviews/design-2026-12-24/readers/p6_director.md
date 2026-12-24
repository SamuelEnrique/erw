# Pass 6, the design director

Read: all 16 desk stills (1440 px) and all 21 phone stills (390 px), some enlarged three times. No earlier review, note or source file was opened. Positions are pixels on the still, x then y.

## The scores

- **The desk: 8.0 out of ten.** It reads as one newspaper: one masthead, one grid edge, one red. It loses its points where a drawing does not say its headline (four pages) and on a few plain slips.
- **The phone: 7.5 out of ten.** Most drawings were redrawn for the width, not shrunk. It loses its points on three labels that collide or lose their figures, one bar that leaves the column, and a control that says something untrue.
- **Together: 7.8.**

Page by page, desk then phone:

| Page | Desk | Phone | In one line |
|---|---|---|---|
| The niche | 8.5 | 8.5 | The best drawing in the report; its second headline starts in the middle of a thought |
| What you would have to believe | 7.5 | 7.0 | A fine table, but the two beliefs in the headline are not marked, and one bar leaves the page |
| The trends | 8.5 | 7.0 | The gap chart is front-page work; the phone's export chart loses half its figures |
| What a plant earns | 7.5 | 7.5 | Two very good drawings; the lead one proves a different sentence from the headline |
| The capital | 7.5 | 8.0 | The lead bar is a blank slab; the ownership bars are clear |
| The companies | 7.0 | 6.5 | The second headline is about five firms the reader meets 900 px later |
| Not known | 8.0 | 8.0 | A clean calendar; the question in the headline is not on it |

## What must not be touched

1. The niche waterfall, `niche_1440_1` (100 to 1340, 455 to 1045), and its own phone form, `niche_390_1` (710 to 1235). One scale, and I measured it: the Strait's block, EIA's 1.5 and each year's block hold to it. The phone version is a redrawing, not a reduction.
2. The gap chart, `trends_1440_1` (100 to 1310, 425 to 940). The shaded gap and the 18.78 set inside it are the one picture an investor will remember.
3. The fee chart whose widths are shares of the year, `unit_1440_1` (633 to 1340, 985 to 1300). The thin red spike says "1%, and dear" without a word.
4. The rates chart, `capital_1440_1` (100 to 1340, 825 to 1157). A cluster, then one red dot far to the right. The drawing says its headline exactly.
5. The masthead, the two rules, the serif headlines, and the use of one red.
6. An outline for what is forecast, planned or not closed. It holds on nearly every page.
7. The phone's page bar, name at left and "All 9 pages" at right, on every `_390_1` still.

## Faults, worst first

### High

1. **A bar leaves the page.** `believe_1440_1`, belief 3, (1060 to 1353, 890): the right margin is 1340, and the outlined end from 21 to 22 hangs 13 px outside it, past every rule. `believe_390_2` (18 to 388, 100): the same bar runs to the glass, past the 372 px column. It looks like a break. Mend: scale the pair to 22.00, not 21.00.

2. **The headline's two beliefs are not marked.** `believe_1440_1`: "two of them can be judged by the middle of 2027". They are 2 and 5, and nothing in the table says so. The due date, which is the headline's whole subject, is the smallest text in its cell, gives "Due:" a line of its own, and looks the same on all six rows (y 533, 725, 944, 1168, 1410, 1634). The phone, `believe_390_1` and `_2`, is the same. Mend: run the date on after "Due:", and set it bold red on 2 and 5 only.

3. **The companies page draws its headline last.** `companies_1440_1`: "Five newcomers are building, and have shipped nothing yet" at y 552 is followed by seven firms that do ship. The first newcomer is at y 1558, and four of the five are on the next still. Mend: put the group "Being built" first, directly under the headline.

4. **The phone's control says something untrue.** `companies_390_2` (y 1453): "Show the other 14 companies". All 16 companies have already been listed, with their names and bars. What is missing is their notes. Mend: "Show the notes on the other 14 companies".

5. **Two labels run together on the phone.** `unit_390_1` (92 to 325, 1678 to 1694): the labels under neighbouring bars have no gap, so it reads "Cheniere's Venture Global, the 99% of" and "assumption, 2026 it had sold". Mend: shorten the middle label to "Cheniere, unsold", or drop the third label one line.

6. **The phone's export chart loses the figures its headline needs.** `trends_390_2` (y 73): only 4.99, 11.93, 15.09 and 17.34 are printed, the last three about 4 px apart, so they read as one string. "Exports stood still for two years" needs 2023 beside 2024, and 2023 has no figure. Mend: one decimal on all eight bars (11.9, 11.9, 15.1, 17.3), which fits the 38 px step.

7. **The lead drawing of "What a plant earns" proves another sentence.** `unit_1440_1`: the headline says how a plant is paid. The drawing says the fees take until the eleventh year to equal the cost. That is the better finding, and it sits in a 13 px caption at (749, 635). Mend: make it the headline, with "before running costs, interest and tax" kept in the standfirst.

### Middle

8. **Blank slabs under the two shortest headlines.** `capital_1440_1` (100 to 938, 413 to 475): an 838 px red block with nothing in it, and "Loans, 68%" in small type below. `companies_1440_1` (100 to 1340, 324 to 386): three blank blocks, small labels, and no mark for the 70% that is the headline. The report does this well elsewhere: 18.78 on `niche_1440_1`, Plaquemines on `trends_1440_2`. Mend: names and figures inside the blocks, as on those two; on the companies page add a bracket over the first two reading 70.3%.

9. **A figure is cut by the edge of its block.** `trends_1440_2` (1311 to 1339, 312): "19.6" fills its cell and the 6 touches the end. The four gray cells also carry no names, and white on that gray is about 3.3 to 1 by my reading of the picture. Mend: take the four figures out. The caption gives their sum and the small charts below give each one.

10. **The second headline on the front page starts mid-thought.** `niche_1440_1` (y 1231) and `niche_390_1` (y 2128): "None of the 18.78 reached a plant that had sold its cargoes". The reader has not met 18.78, has no unit for it, and finds it only in the drawing below. Mend: "Of the USD 25.49 Europe paid, 18.78 never reached a plant that had sold its cargoes".

11. **"More than doubled" has no starting figure.** `trends_1440_1` (240, 700): the chart labels 25.49 and 28.42 but not the 11.19 of February. The headline cannot be checked on the drawing. Mend: a dot and "11.19" at February on Europe's line, and the same on `trends_390_1`.

12. **The question in the headline is not in the drawing.** `unknown_1440_1` (y 490 to 880): seven of the nine rows fall in 2027, as promised, but "what unsold LNG will earn" has no row, and it is the only lead drawing with no red. The standfirst then calls it "That one", a sentence away from what it names. Mend: a last row in red, "What unsold LNG earns: no date before 2029", and the full name in the standfirst.

13. **"Four firms, two plants or more" is left for the reader to count.** `capital_1440_2` (y 1332) and `capital_1440_3`: red says "one of the four" but not which, so the reader has to tally names across eight bars. The heading "The seven plants, with Port Arthur in its two phases" (y 1612) does not say seven of what. Mend: head the group "The seven plants the four hold parts of", and put one line under it: KKR, Cameron and Port Arthur; Blackstone, Sabine Pass, Elba Island and Port Arthur; Brookfield, Sabine Pass and Cove Point; Global Infrastructure Partners, Rio Grande and Delfin.

14. **2027 outshouts the headline on the front drawing.** `niche_1440_1` (700 to 800, 640 to 748): the headline is that most comes after 2027, and the tallest red block is 2027. All five years are the same red, so only the thin bracket at y 710 carries the point. Mend: leave the shapes, and set "9.83" at the size of "21.06".

15. **The investor's box sits between the front drawing and its source.** `niche_1440_1`: the grid is at y 835 to 1062, the drawing's source line at y 1090. The line reads as the source of the grid. Mend: move the source line above the grid, or the grid below the source line.

16. **The financings table has no headline of its own.** `capital_1440_1` (y 1258) to `capital_1440_2` (y 1230): nearly 1,700 px of table under a headline about interest rates. Its title is 17 px sans, smaller than the serif group heads beneath it (y 1368, 1595). Mend: a full rule and a serif headline at section size.

17. **Folded financings have dead-looking lines on the phone.** `capital_390_2`: "and 6 more, 8.55" (y 537), "and 1 more, 0.75" (y 900), "and 1 more, 0.121" (y 1559) look like notes, and the one control is at y 2004. Mend: where one row is hidden, show it; make "and 6 more" itself the control.

18. **An empty row.** `companies_1440_1` (y 1412) and `companies_390_2` (y 20): Cove Point has no bar and no words where the bar should be. On the phone the row is a name and "Private". The reason is in a footnote far below. Mend: write "no size found" in the bar's place, as Lake Charles has "suspended".

19. **Two figures touch on the phone's lead chart.** `trends_390_1` (232 to 358, 671): the September label "25.49" runs into the note beside it and reads "25.49 down about". Mend: cut the note on the chart to "Europe 28.42"; the front page gives the fall.

### Low

20. `companies_1440_1` (y 513 to 691): headline, rule, title, note, group head and rule within 180 px, with "Running or starting up" tight under the note. Mend: drop the rule at y 588 and give the group head 24 px more above.
21. `unit_1440_2` (y 512 to 625): a four-line headline in a 370 px measure, with most of the row empty beside it. Mend: let it run to two lines.
22. `trends_1440_2` (633 to 958, 106 to 181): the text beside the Plaquemines headline is 325 px wide; the same slot on `unit_1440_2` is 546 px. Mend: one measure for that slot.
23. `trends_1440_2`: the paired charts stand on different floors, 1347 at left and 1365 at right. Mend: one baseline.
24. `capital_1440_1` (1328, 492 to 511): "Owners, not broken down 5.34" ends 12 px short of the bar it labels. Mend: align to 1340.
25. `capital_1440_1` (y 1368) and `capital_1440_2` (y 428, 657): the dagger floats clear of 25.15, 5.00 and 2.61 but sits tight on 15.125. Mend: let the mark follow the figure.
26. Bad breaks. `trends_1440_3` (y 201): "RM26-" over "2-001". `trends_1440_2` (y 1597): "17" over "February 2026". `capital_1440_2` (y 237): "17" over "November 2026". `trends_1440_3` (y 932) and `trends_390_4` (y 640): "and" alone on a line. Mend: hold dates and docket numbers together.
27. `niche_1440_1` (y 891 to 953): the raised source marks push the lines apart unevenly, and in the source notes (y 1090 to 1129) the marks are nearly as large as the text. Mend: give the marks no line height, and one step smaller in notes.
28. Mixed figures. "CP2, 29" on `companies_1440_1` (y 914) sets a plant's name in the figure face. "21.00 to 22.00" is all in the figure face on `niche_1440_1` (y 1627) but has a sans "to" on `believe_1440_1` (y 871). Mend: the figure face for figures only.
29. `niche_1440_2` (y 566 to 595): the headline is three plants being built; the fourth bar, Cheniere's running plants, is drawn the same black. Mend: gray for Cheniere.
30. `capital_1440_3` (1106 to 1340, 152): Elba Island's blank box has room for "Not named 25.5%", as Calcasieu Pass has at y 601. Mend: write it inside and drop the key.
31. `trends_390_1` (y 1990): the key says "Capacity running", not baseload, and its second entry starts in lower case. Mend: "Baseload running", "With trains starting up".
32. `trends_390_3` (y 930) to `trends_390_4` (y 65): nine orders run open for about 1,300 px, while the shorter events after them are folded. Mend: fold the orders after four.
33. `niche_390_3` (y 1290): "Next" is at the left on this page and at the right on the others. Mend: one side.
34. `niche_1440_2` (y 955): "them" alone on a third line. Mend: balance the line breaks.

## If only five are mended

1, 2, 3, 4 and 6. With 5 they would take the phone to about 8.3. With 7, 8 and 12 the desk would reach about 8.7.

## What I could not check

- No figure was checked against a source. I checked only that figures agree with each other and with the drawn lengths. Those I measured did; the bar in fault 1 is the right length on the wrong scale for its column.
- What the controls, source marks and page menu do when pressed; hover, focus and motion.
- What the folded parts hold on the phone.
- Widths between 390 and 1440 px, and wider.
- The pages Sources and Full text, which have no stills here.
- Exact colours: the contrast in fault 9 is read from a compressed picture.
- The joins between stills: text cut at the edge of a still was taken as the camera's cut, not the page's.
