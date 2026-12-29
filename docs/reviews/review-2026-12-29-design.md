# Three designs, for Samuel's review of 29 December 2026

Energy Research Warehouse (ERW), chain 1001. Everything is on the branch `wip/c1001-front`. **Nothing is landed and no visitor sees any of it.** Each page below needs one word from you.

## The decisions, in order

| # | Decision | Answer with |
|---|---|---|
| 1 | The front page (`/design/front`, 48 passes, finished) | **land**, **change**, or **drop** |
| 2 | The Grid (`/design/grid`, 10 passes) | **land**, **change**, or **drop** |
| 3 | The price board (`/design/board`, 10 passes, its last) | **land**, **change**, or **drop** |
| 4 | If the front page lands before the other two: its "Continued: The grid" and its price links go to main's `/grid` and `/board` until those land | **yes** or **no** |
| 5 | The three pages follow your spec of 24 December (`docs/design/front_spec.md`), not `docs/brand.md` of 12 October. If any lands, does the spec become the site's design document? | **yes**, or **these pages only** |
| 6 | The new head and its nine links (Prices, The grid, Datacenters, Storage, Policy, Research, Forecast, Data, About) replace main's six menus on every page | **yes**, **these pages only**, or **no** |
| 7 | The Grid shows 13 to 19 December. The last whole week is now 20 to 26 December. Reload it before it lands? | **yes** or **no** |
| 8 | The Thesis Builder look has its own page and its own questions (link at the foot) | read it there |

Where an answer is "change", one line on what is enough.

What a landing still needs, whatever you pick: the whole site's type check, test suite and build (not run on this machine, which may not build); a step in the daily run that rebuilds each page's data file (today each is built by hand from main's files); and rule 8's before and after snapshot.

## 1. The front page

| | Main today (`/`) | The design, pass 48 |
|---|---|---|
| 1440 | <a href="design-2026-12-24/stills/main_front_1440_top.jpg"><img src="design-2026-12-24/stills/main_front_1440_top.jpg" width="430" alt="Main's home page at 1440: a title, nine price boxes, three of them reading license needed, and today's chart"></a> | <a href="design-2026-12-24/stills/front_p48_1440_top.jpg"><img src="design-2026-12-24/stills/front_p48_1440_top.jpg" width="430" alt="The design at 1440: a newspaper's front page, the lead story of California's imports beside a map of power between regions"></a> |
| 390 | <a href="design-2026-12-24/stills/main_front_390_top.jpg"><img src="design-2026-12-24/stills/main_front_390_top.jpg" width="220" alt="Main's home page on a phone"></a> | <a href="design-2026-12-24/stills/front_p48_390_top.jpg"><img src="design-2026-12-24/stills/front_p48_390_top.jpg" width="220" alt="The design on a phone"></a> |

The whole page: main at [1440](design-2026-12-24/stills/main_front_1440.jpg) and [390](design-2026-12-24/stills/main_front_390.jpg); the design at [1440](design-2026-12-24/stills/p48_1440.jpg) and [390](design-2026-12-24/stills/p48_390.jpg). Every pass: [`front_passes.md`](design-2026-12-24/front_passes.md).

What changed, and why:

1. **A front page with one story, where main has a title and nine boxes.** The lead is found in the week's data (California imported 19% of its power, with little from the Northwest) and stands beside a map of power between regions that plays the week hour by hour. Why: your word of 22 and 23 December that the home pages looked amateurish, and your spec of 24 December for a newspaper of record.
2. **No box says "license needed".** Main gives three of its nine boxes to prices it may not show. The design says once, under its price board, which four grids have no power price and why.
3. **Every tool is in an index with a figure of its own, and the page says who it is for.** Main's first screen names no reader and links to one tool.

Its last readers (pass 48): the graphics editor would run it; the venture partner would send it on. They are Claude agents in those roles, not people.

**The question: land it, change what, or drop it?**

## 2. The Grid

| | Main today (`/grid`) | The design, pass 10 |
|---|---|---|
| 1440 | <a href="design-2026-12-24/stills/main_grid_1440_top.jpg"><img src="design-2026-12-24/stills/main_grid_1440_top.jpg" width="430" alt="Main's grid page at 1440: one hour's demand in large figures, a bar chart of that hour's mix and an Ask box"></a> | <a href="design-2026-12-24/stills/grid_p10_1440_top.jpg"><img src="design-2026-12-24/stills/grid_p10_1440_top.jpg" width="430" alt="The design at 1440: a headline on California's imports, the country's mix as one bar, a map of flows and a table of regions"></a> |
| 390 | <a href="design-2026-12-24/stills/main_grid_390_top.jpg"><img src="design-2026-12-24/stills/main_grid_390_top.jpg" width="220" alt="Main's grid page on a phone"></a> | <a href="design-2026-12-24/stills/grid_p10_390_top.jpg"><img src="design-2026-12-24/stills/grid_p10_390_top.jpg" width="220" alt="The design on a phone"></a> |

The whole page: main at [1440](design-2026-12-24/stills/main_grid_1440.jpg) and [390](design-2026-12-24/stills/main_grid_390.jpg); the design at [1440](design-2026-12-24/stills/grid_p10_1440.jpg) and [390](design-2026-12-24/stills/grid_p10_390.jpg). Every pass: [`grid_passes.md`](design-2026-12-24/grid_passes.md).

What changed, and why:

1. **A week with a finding, where main has one hour.** Main opens on a single hour's demand (495,811 MW) and that hour's mix. The design opens on what the last whole week showed: who made power, who used it and who sent it to whom. Why: one hour answers no question a reader brings.
2. **The regions are on one map and in one table.** Main shows one grid at a time behind eight tabs. The design draws the flows between all thirteen regions, playable hour by hour, with each region's make, use, change on 2025 and net sent in a row.
3. **It says where the operators' reports disagree.** California's reported use counts its batteries' charging; two neighbors report 0.8 and 1.9 GW for the same border. The design prints both and says so. Main prints the reported figures bare.

Its last readers (pass 10): the graphics editor would not run it yet; the trader would keep it open and not yet send it on. Both named the same first fault, which is decision 7: the week is ten days old. What else they named is under "After pass 10" in the pass log and is not mended.

**The question: land it, change what, or drop it?**

## 3. The price board

| | Main today (`/board`) | The design, pass 10 |
|---|---|---|
| 1440 | <a href="design-2026-12-24/stills/main_board_1440_top.jpg"><img src="design-2026-12-24/stills/main_board_1440_top.jpg" width="430" alt="Main's price board at 1440: twelve tiles of prices, a strip of eight more and a list of links to closed groups"></a> | <a href="design-2026-12-24/stills/board_p10_1440_top.jpg"><img src="design-2026-12-24/stills/board_p10_1440_top.jpg" width="430" alt="The design at 1440: a headline on oil and gas, two charts and the week's moves ranked"></a> |
| 390 | <a href="design-2026-12-24/stills/main_board_390_top.jpg"><img src="design-2026-12-24/stills/main_board_390_top.jpg" width="220" alt="Main's price board on a phone"></a> | <a href="design-2026-12-24/stills/board_p10_390_top.jpg"><img src="design-2026-12-24/stills/board_p10_390_top.jpg" width="220" alt="The design on a phone"></a> |

The whole page: main at [1440](design-2026-12-24/stills/main_board_1440.jpg) and [390](design-2026-12-24/stills/main_board_390.jpg); the design at [1440](design-2026-12-24/stills/board_p10_1440.jpg) and [390](design-2026-12-24/stills/board_p10_390.jpg). Every pass: [`board_passes.md`](design-2026-12-24/board_passes.md).

What changed, and why:

1. **One story at the top and the week's moves ranked, where main has twelve tiles of equal weight.** The design leads with what moved (oil up 12% in a week from its lowest since July, gas down 18%) and ranks eight fuels by their week. Why: a board should say what happened before it lists everything.
2. **All 1,114 prices are on the page in ruled tables by subject.** Power, oil, gas, the pump, state by state, and the world. Main keeps most rows in closed groups behind a list of links. In the design any price is a button that opens its history, its date and its source at the foot of the window.
3. **The states are a map.** Seventeen prices by state (electricity, gas, heating, plant fuel) are one grid of squares, darker the more a state pays, where main has long monthly tables.

Its last readers whose answers are in (pass 9): the graphics editor would run it once three faults were fixed; the trader would send it on as a dated, sourced reference and open it weekly, not keep it open on a desk. Both checked the sums and found them to agree but for a cent in the differences. Pass 10, the board's last, mended what they named (the holiday named, "same day" for a repeated price, the count of old prices at the top, differences as the printed prices subtracted, the small power charts as seven-day means). Pass 10's readers are reading now; their answers go under "After pass 10: read, not mended" in the pass log and nothing more is mended.

**The question: land it, change what, or drop it?**

## The Thesis Builder look

Its review page is on another branch, `wip/c1002-thesis-look`: [review-2026-12-24-thesis-look.md](https://github.com/SamuelEnrique/erw/blob/wip/c1002-thesis-look/docs/reviews/review-2026-12-24-thesis-look.md). It covers the landing page, three theses and fifteen tool pages in the front page's look, with stills. Chain 1002 closed at your word on 25 December with its full build not passed; that page says what is left.

## Also to know

- The fuller account of the Grid and the board, with what is known to be wrong and the questions on the data, is [review-2026-12-25-grid-board.md](review-2026-12-25-grid-board.md).
- Main's pictures were taken on 29 December from the live site as the internal view shows it (`docs/state/c1001/tools/main_view.mjs`); a visitor sees the in-review page at all three addresses.
- The front page's stills are of 24 December, when it was finished; its figures are of that week. The Grid's are of 13 to 19 December. The board's are of 28 December.
- The readers named throughout are Claude agents given only pictures. Nobody outside has seen these pages.

Last true: 29 December 2026, 09:57 UTC.
