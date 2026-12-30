# The fifteen tool pages, read by the design director

Read on 24 December 2026 from the stills in runs/c1002/T8. Slice 1 of all fifteen pages at both widths; further slices of every page that has them, at both widths, though not every slice of the long ones. No earlier review, note or source file was opened. Positions are pixels down the named still (y), and across it (x) where that helps. "Frame" means the frame's own styles can do it; "tool" means the page's own code or chart must change.

## Scores

- **The desk: 7.5 out of 10.**
- **The phone: 6.5 out of 10.**

Do they read as one paper? At the top and the foot, yes, without exception. In the middle, mostly: the same faces, rules and paper throughout, but the parts a reader compares from page to page (the title row, the figure, the table's left edge, the panel of choices, the button) are each set in three or more ways. It is one masthead over about three house styles: the figure pages (curtailment, queue, batteries, generators, datacenters), the board pages (prices, policy, the lower half of grid), and the older pages (storage, home battery, the lower half of research).

## What must not be touched

1. The masthead, the thick rule, the line of sections and the thin rule under it. All fifteen names fit one line at the desk and the red mark says where you are (every 1440 slice 1).
2. The pairing of serif headings and figures, sans for reading, mono for table figures.
3. One red figure in a row of black ones (curtailment_1440_1, y 440; queue_1440_1, y 540; generators_1440_1, y 710). It gives each page its lead.
4. The three or four figures under short black rules, with a small bold label above and a grey note below. This is the paper's best invention.
5. The tables: a black rule under the heads, hairlines between rows, no boxes, figures flush right (generators_1440_2, y 700 to 1470; curtailment_1440_2, y 420 to 880).
6. Fields as a single underline, and the EV page's square slider handles (ev_1440_1, x 100 to 450).
7. The colophon: the same on every page, quiet, and it says what the paper is.
8. The companies table on the phone, cut to three columns that fit (companies_390_1). It is the model for the other phone tables.

## Faults of the frame, worst first

1. **On the phone, wide tables are cut, not set.** datacenters_390_1, y 1170 to 1700: the first column is squeezed to about 100 pixels, one label runs to more than seven lines, and the money column is sliced through the word "million". research_390_3, y 0 to 1310: sentences are cut mid-word by the edge in every row. policy_390_1, y 1300 to 1430: a nearly empty "Status" column takes 160 pixels and pushes the document's name off the screen.
   Mend, frame: on the phone set the three prose tables (research library, policy actions, datacenter costs) as stacked rows, the label on its own line with its value or sentence below. For figure tables, hold the first column at 40 percent or more of the width and keep it in place while the rest scrolls. Choosing which columns to drop, as companies does, needs the tool.

2. **The title row has five settings.** Standfirst at the right in serif (curtailment, queue, map, datacenters, batteries, generators, storage, companies); standfirst below in larger serif (home-battery_1440_1 and ev_1440_1, y 270 to 380); standfirst below the tabs in sans (policy_1440_1, y 337); in the results column in sans (ask_1440_1, y 335); small links at the right with bars between them (prices_1440_1, y 234). The distance from title to tabs also moves: the tab words sit at y 271 on ask, 279 on grid, 281 on policy, 287 on research and 299 on datacenters.
   Mend, frame: one row, title left and standfirst right, at one size; tabs always at one fixed distance below the taller of the two. Home battery and EV need only the grid placement. Policy, ask and prices need the tool to hand their line to the title row.

3. **On the phone, tabs that wrap lose their line.** policy_390_1, y 244 to 330: the thick mark under "What changed this week" floats at y 264, "The monitor" falls below it, and the rule they should sit on is 66 pixels lower. The same in grid_390_2, y 862 to 1018, over four rows, and at the desk in grid_1440_2, y 262 to 330, over two.
   Mend, frame: tabs never wrap; they scroll sideways on one line exactly as the sections do.

4. **The panel of choices is a different panel on each page.** Small grey labels (curtailment_1440_1, queue_1440_1, companies_1440_1, map_1440_1) against bold black ones (research, datacenters, batteries, generators). Choices drawn as a stack of underlined links (queue_1440_1, y 550 to 930), as round buttons (generators_1440_1, y 466 to 634), as joined boxes (batteries_1440_1, y 927), and as tab words (grid_1440_1, y 348). The main button is black and full width (research, datacenters), black and small (batteries, generators, companies), or white (ask_1440_1, y 506; grid_1440_2, y 465).
   Mend, frame: one label style (the bold one), one button (black, full width of the panel). Set the link stacks without underlines, the chosen one bold with a mark at its left; twenty underlines in a column read as a list of articles, not a choice. Turning links into fields needs the tool.

5. **The tables do not share a left edge.** The first column is indented 12 pixels on curtailment, queue, generators, batteries, map and companies (companies_1440_1, x 452 against the rule at 440), 8 on prices, and 0 on storage, grid, policy, research and the datacenter costs. datacenters shows both within one page: datacenters_1440_1, y 1170 flush, datacenters_1440_2, y 560 indented. The indent is worse on the phone, where companies_390_1 is flush and queue_390_3 is not.
   Mend, frame: no left padding on the first cell, everywhere. This is one rule and it buys more unity than any other line in this report.

6. **Figures of the same rank are set in two faces.** The house figure is serif and bold. storage_1440_1, y 1204 sets four in light sans, and the first of them repeats the lead figure of y 478 in a second dress. The same light sans at grid_1440_1, y 1297 and home-battery_1440_2, y 1482, the last inside grey boxes that no other figure has.
   Mend, frame: the map's small figure (map_1440_2, y 112) is right for this rank; use it in all three places and drop the boxes.

7. **The bar covers the colophon's links on research.** research_390_9, y 293 to 298: "Data and methods", "Terms" and "Privacy" are cut by "Change the choices". Curtailment, queue, map, batteries, generators, datacenters and companies all leave room.
   Mend, frame: the same space at the foot of research as the others have.

8. **The EV page has choices and no bar.** ev_390_1: a panel of ten sliders begins at y 1205, a screen and a half down, and nothing on the first screen leads to them. Seven pages with the same arrangement have the bar.
   Mend, frame: give the EV page the bar. (Its standfirst also says "on the left", which is untrue on a phone; that is the tool's.)

9. **Section headings of one rank have different rules and faces.** Black rule over "The mix in the hour", grey over "US Lower 48: yesterday" (grid_1440_1, y 630 and 1089). Black over "What will it pay?", grey over "What will it cost" (datacenters_1440_1, y 347 and 1066). Some sections open in serif, others with a sans chart title under the same full black rule (storage_1440_1, y 635; batteries_1440_1, y 801; generators_1440_1, y 887; curtailment_1440_3, y 966). In generators_1440_2, y 148 to 200, one heading is caught between a grey rule and a black one 52 pixels apart.
   Mend, frame: black rule and serif for a section; no rule at all over a chart title that stands inside a section; grey only between folds and rows. Where a chart has no section heading of its own, set its title in the serif.

10. **The long pages are two thirds empty on the left.** The panel ends at y 925 in curtailment_1440_1, and slices 2 to 4 of that page run with nothing in the first 340 pixels. The same in queue_1440_2, datacenters_1440_2 and generators_1440_4.
    Mend, frame: keep the panel in view as the page scrolls. A tall still cannot show whether it already does; if it does, this fault falls. If it does not, it is the largest waste on the desk.

11. **Notes run at two widths.** Most are held to about 490 pixels. storage_1440_2, y 752 to 854 runs the full 1,240, near two hundred characters a line, in the smallest type on the page. batteries_1440_2, y 1102 to 1156 runs to about 770 beside neighbors at 490.
    Mend, frame: one measure for every note. On the phone the same storage notes sit inside the scrolling table, so its grey fade is drawn over the prose (storage_390_3, x 360, y 0 to 290); moving them out of the scroller needs the tool.

12. **The sections line on the phone opens on broken words.** "rch", "ces", "ent", "nap", "ies" at the left edge (ask, grid, queue, datacenters and generators_390_1, y 129), and cut again at the right.
    Mend, frame: rest the line so that a whole word starts at the margin, or fade both ends.

13. **The nameplate is smaller than the headline.** research_1440_1: the page's title, at y 220, is visibly larger than the paper's name, at y 46, in the same face, weight, color and margin. Two headlines stack, and the space at the right of the nameplate is bare from x 640 to 1333.
    Mend, frame: bring the page title down to the nameplate's size or a little below. A dateline at the right would do more than any other detail to make this a newspaper, if a true date can be given on every page.

14. **The phone's masthead spends a line on two words.** Every 390 slice 1, y 64 to 84: the line under the name wraps to leave "every figure" alone.
    Mend, frame: one step smaller, or leave it off the phone.

15. **The chart's switch has no fixed seat.** In the title line on batteries_1440_1, y 803; on a line of its own on curtailment_1440_1, y 1175 and storage_1440_1, y 673. On the phone it stands at the left under one title and at the right beside the next (batteries_390_1, y 1159 and 1560).
    Mend, frame: right end of the title line at the desk; right, on its own line, on the phone.

## Each page's worst

- **Research.** The lead chart is caught half drawn at both widths (research_1440_1, y 690 to 940; research_390_1, y 729 to 1002): one bar partly filled, one a sliver, six blank, and an empty band beneath down to "Replay". It may be only the moment of the still, but a front page must never be able to show it. Tool: draw it finished and animate only on "Replay". Also: its library is the only table without rules between rows (research_1440_2, y 1264 on; frame), its headings are in underlined capitals found nowhere else in the paper (same still; the lower case "proof" beside capitals in research_1440_6, y 506 suggests they are typed so; tool), and the e-mail label touches its box (research_1440_3, y 1160; frame). The page also stands 7 pixels left of the others, beside a scroll bar no other still shows (research_1440_1, x 93 against 100); check whether that is the page or the camera.
- **Ask.** The only page with red links (ask_1440_1, y 598 to 853), so four questions outshout the answer, while its one action is a white button with the smallest lettering on the page. Frame: black links, black button.
- **Prices.** Rows of two heights in one table: 31 pixels, then 63 for four rows (prices_1440_1, y 1184 to 1436), which breaks the board just where it should be tightest. Frame if it is padding, tool if a hidden line stands in the cell. Also: two rules 13 pixels apart under the title (y 269 and 282); figures in the strip at two heights because the labels are centered (y 772 and 781), and names cut with dots (y 803); "Ask the board" run on under the last group with no rule and no space (prices_1440_2, y 1320 to 1352). All frame.
- **Grid.** The upright rule at x 1000 runs from grid_1440_1, y 410 to grid_1440_3, y 897 beside a column that ends at y 990 of the first still. Frame: end the rule with the column's words. The page also carries two pages: a second title, a second row of tabs and a second set of grid choices begin at grid_1440_2, y 214 (tool).
- **Curtailment.** On the phone the monthly chart is about 90 pixels wide inside a column of 354 (curtailment_390_2, y 780 to 970), given away to two axes and a label at the right; it cannot be read. Tool: put the label above and take the full width.
- **Queue.** The axis words "percent of the year's requests" are cut by the thick black line under them (queue_1440_1, y 1615 to 1625). Tool: lift the words or the line. On the phone the scroll mark sits beneath the caption and not beneath the chart it moves (queue_390_2, y 326). Tool, or frame if the caption can be taken out of the scroller.
- **Map.** Four kinds of opening text before the map: serif standfirst, small sans note, large sans summary, panel (map_1440_1, y 209 to 615), with the note 20 pixels above the panel's rule. Frame: set the summary in the serif the other pages use for that sentence, and send the note below the map.
- **Datacenters.** The strongest page at the desk. Its worst is the phone's cost table (fault 1).
- **Batteries.** Under "Income by stream" the sub-rows are indented backwards: "Regulation" is set in and "Up" falls back to the margin (batteries_1440_1, y 1529 to 1660; batteries_390_2, y 205 to 395). Frame: indent the cell, not its first line. The tick boxes also shrink where the label is long (batteries_1440_1, y 1627 against 1655); frame: forbid them to shrink. The same with the color square at map_390_3, y 57.
- **Generators.** "Ask ERCOT about this view" is wedged 12 pixels above the panel's thick rule and belongs to neither the title nor the panel (generators_1440_1, y 347; batteries_1440_1, y 340). Frame: put it at the foot of the panel, or in the title row.
- **Storage.** The page most behind the others: one figure alone in a row built for three (storage_1440_1, y 420 to 545), the light sans figures (fault 6), notes at two widths (fault 11), and two series in one red, ERCOT and ISO-NE, in both line charts (storage_1440_1, y 737 and 836; storage_1440_2, y 1109 and 1168). The colors need the tool; the rest is frame.
- **Policy.** More than thirty boxed buttons stand before two rows of news (policy_1440_1, y 502 to 660), and on the phone they fill most of a screen (policy_390_1, y 554 to 1060). Frame: words with a mark under the chosen one, as grid does, not boxes. Folding the agencies away needs the tool.
- **Companies.** The states wrap in a narrow column and leave dots alone on a second line, so the rows jump between two heights (companies_1440_1, y 591 to 616 and 849 to 871). Frame: that column on one line. The results also open with no rule where the panel beside them has a thick one (y 331).
- **Home battery.** It is set as a manual, not a page: small sans at one size for two stills, with a grey paragraph between black ones for no reason a reader can see (home-battery_1440_1, y 905 to 1105) and the right quarter bare. Frame: black throughout, the reading size used on ask.
- **EV.** The best of the fifteen on the phone, but for the missing bar (fault 8). At the desk its figures are a size larger than on every other page (ev_1440_1, y 490). Frame: the house figure.

## The three mends I would make first

1. The table's first cell at the margin, on every page (fault 5).
2. Tabs on one line at every width, at one distance from the title (faults 2 and 3).
3. The three prose tables stacked on the phone (fault 1).

These three are the frame's alone. With them, and the figure and the button made one, I would call the desk 8.5 and the phone 7.5.
