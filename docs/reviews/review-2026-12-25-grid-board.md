# The Grid and the price board: for Samuel

Final version, 29 December 2026 (the first was of 26 December, with the grid at nine passes and the board at six). Each page has its ten passes; the last line says when this page was last true. Both pages work, pass their checks and are pushed to `wip/c1001-front`. Nothing has landed and no visitor sees them. What you decide is on one page: [review-2026-12-29-design.md](review-2026-12-29-design.md).

| | The Grid | The price board |
|---|---|---|
| Address, on a local server | `/design/grid` | `/design/board` |
| Passes done | 10 of 10 | 10 of 10 |
| Last graphics editor: would you run it? | No, not yet (pass 10) | Yes, once the Power section is corrected (pass 10) |
| Last trader: would you keep it? | Keep it open, yes; send it on, not yet (pass 10) | Would send it on, not keep it open: "a sound dated record", "not a live board" (pass 10) |
| Stills | `design-2026-12-24/stills/grid_p10_1440.jpg`, `grid_p10_390.jpg` | `design-2026-12-24/stills/board_p10_1440.jpg`, `board_p10_390.jpg` |
| Every pass, with what is left to mend | `design-2026-12-24/grid_passes.md` | `design-2026-12-24/board_passes.md` |

The readers are Claude agents in those roles, given only pictures. Nobody outside has seen these pages.

## What the first version called wrong, and where it stands

1. **Grid, the country's batteries** (one region set off against another). Mended in pass 10: each region's giving and taking is added hour by hour. The country gave 5.6 GW and took 5.6, where it showed 1.9 taken.
2. **Grid, California's batteries** (2.9 given, 1.9 taken). Mended in pass 10: 2.2 and 2.2, the rest of the band counted as other plants, level at 1.0 GW, and the assumption is stated in note 4. The headline says "up to 25%" (was 26%); use without charging is 28.8 GW (was 29.1).
3. **Board, the phone's hub table** (two days side by side). Mended in pass 7, and a trial now fails the page if a pair is of two days.
4. **Board, labels** ("Price" over Treasury yields, "Dollars a thousand"). Mended in pass 7.

## Known to be wrong or misleading now

The grid, none of it mended (it has its ten passes):

1. **Its week is ten days old.** The page is dated 29 December and shows 13 to 19 December; 20 to 26 December is the last whole week. All three of its last readers named this first.
2. **California's use has two meanings on one page.** The table and the map card use the reported 31.0 GW; the panel's "highest use 33.9" leaves charging out; "Its use each year" still draws the reported figures (9% growth) beside words that say 2%.
3. **Two estimates are stated as fact.** Batteries are shown giving exactly what they take, so with no losses, and the headline's "8.4 gigawatts, 25%" is the "other" band less a level 1.0 GW. Note 4 says so; the figures themselves do not.
4. **The regions add up to about 3 GW more than the Lower 48**, also in an hour when every region reports (Wednesday noon: 517.0 made and 526.1 used against 514.1 and 522.8). Note 3 blames the Carolinas' missing hours, which cannot be all of it.
5. **"Set their record" means since July 2018**, where these reports begin.

The board:

6. **Its power story claims more than it compares.** "Of three grids, power cost most in Northern California and least on the southern Plains" ($44.93 against $5.63) compares one hub a grid; Texas's West hub, in the table under it, was at $4.21 that day. Two of pass 10's readers named it. And the day is Christmas Day: 25 December is the newest day every hub holds (since pass 10 the story names the holiday). For 28 December the file has three hubs only, and they stand in small print.
7. **A difference's history can stand a cent from the difference printed.** Since pass 10 a difference in a table is the two printed prices subtracted ($27.88 less $23.42 is $4.46); the history it opens is the series, taken before rounding ($4.47). The line under the hub table says so.
8. **"Average of three $102.30"** stands beside Brent $116.80, Dubai $93.30 and WTI $96.90, whose mean is $102.33. The figure is the publisher's own.
9. **What its last readers named and no pass has mended** is listed under "Not mended" at the end of pass 10 in the pass log: chiefly holes under three tables, one mould for five sections and twenty tables, and old months (September, July) and a summer of 2025 beside daily prices.

## For Samuel's ruling

1. **The live `/grid` page draws too much nuclear power in the Southwest.** It gives 60.4 TWh for 2019. Palo Verde, the only nuclear plant there, is rated at 4,003 MW in winter and makes about 31 TWh in a full year. The figure is as EIA publishes it. The new page leaves that year out and says why. Should the live page do the same?
2. **California's reported use counts its batteries' charging.** In the hours they charge hard, its reports miss by about what they take; in idle hours they nearly balance. Growth since 2019 is about 2% without charging, by pass 10's count, not the 9% reported. The live page carries the reported figures. Should it say so?
3. **Disputed borders.** For the Mid-Atlantic and the Midwest, one side reports 0.8 GW for the week and the other 1.9. The new page prints both. Keep that?
4. **The opening story of the grid.** The page leads with the week (California took in 5.9 GW). An editor would lead with the yearly fall in what the Southwest sends California, from 4.8 GW in 2019 to 2.8 so far in 2026. Which?
5. **One day a table, or each hub's newest day?** Readers have asked for each in turn. Pass 8 gave every hub its newest day-ahead price (25 or 28 December), and its readers found the story's figures in no row; pass 9 went back to the newest day every hub holds, which is days older for some. Which?
6. **How a price shows that it can be pressed.** A dotted line under every price looked machine-made to one designer; with none, an editor said nothing looked pressable. Now: a dotted line on a phone, an underline on pointing at a desk, and one sentence under the title. Keep that?
7. **Main's board file holds a difference without its price.** In the file of 28 December, California's ZP26 and the Plains' South hub end day-ahead at 25 December, while their real time and their "day-ahead less real time" run to 27 December. The new page prints a difference only where it can print both prices. Should the board's builder do the same, or is the day-ahead row behind?

## Gaps in the warehouse that the pages show

Read again in main's board file of 28 December unless a line says otherwise.

- **Weather:** the daily file on this machine ended on 27 September 2026 when the grid page was built (not read again), so the 8% to 11% fall in the East's use against last year is not explained.
- **Heating prices by state** stop at 19 October, though EIA's survey runs from October to March.
- **Monthly world prices** stop at September; gas by state at July. Gas storage is of 18 December.
- **EIA's daily spot prices and Treasury yields** stop at 22 December in a file built on 28 December.
- **Reserve prices** stop at 30 October for Texas and 3 October for the Plains. Texas's summer peaks are of 2025.
- **Day-ahead prices for 28 December** are held for three hubs of ten; two hubs (ZP26, the Plains' South) stop at 25 December.
- **25 December has no on-peak price** (a holiday), so "On and off the peak" is of 24 December.
- **Peak and off-peak, heat rate and coal margin** are held for three hubs only. There are no local gas hubs and no forwards.
- **Canada to New England** nets to almost nothing in 2026 by New England's reports. Check that against the new line from Quebec.
- **To check:** a dip in Mont Belvieu propane in late October; a 24.3% weekly rise in Los Angeles diesel; the grade of the lithium price; which hours count as on-peak, local or UTC (Texas's off-peak was dearer than its on-peak on 24 December, $38.76 against $22.44 day-ahead and $30.27 against $19.99 in real time); NP15's battery spread far under ZP26's; a reader's recollection that the Mid-Atlantic grid's all-time peak is above the 162.6 GW these reports give since July 2018.

## Also to know

- The grid shows the week of 13 to 19 December, the same as the front page. The board's prices are of main's file of 28 December (passes 1 to 7 used the file of 25 December).
- Prices from New York, New England, the Midwest and the Mid-Atlantic grids are not shown. Their demand, generation and flows are EIA's and are.
- The whole site's type check and build were not run on this machine: only the pages' own files were checked (the whole site's type check ran out of memory here on 29 December). A landing must run both.
- Each page's data file is built by hand from main's files (`docs/state/c1001/tools/grid_data.py`, `board_all.py`). A landing needs a step in the daily run that builds them.
- A red "1 Issue" badge in earlier pictures was the dev server's own, not the pages'. The pictures now leave it out.

Last true: 29 December 2026, 10:01 UTC.
