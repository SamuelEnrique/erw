# Designer's brief: power for AI datacenters that does not wait for the grid

Chain 998, 24 December 2026, in line with version 3. The report is the last version named in `docs/state/progress_c998.md` (`docs/state/c998/agent/aipower/aipower_vN.md`); where a figure here and the report differ, the report holds. One visual a part, each from one file in `docs/state/c998/charts/`. Nothing here is built, and nothing under `site/` was changed.

**What the reader should leave with:** the same gas plant is cheap where the time it saves would be lost (chips bought and idle, a date owed) and dear where it would only be put off, so its worth hangs on who is waiting and how late the grid is.

## The visuals, in the report's order

| Part | The one visual | What it must show at a glance | Data file | Form |
|---|---|---|---|---|
| 1. The argument on one page | **One plant, and whether the time it saves is lost or only put off** | the same plant pays in 2.6 to 4.1 months of revenue where chips stand idle, and needs 7 to 11 where the contract only starts later; 13 to 32 for a landlord with no tenant; on profit after the wear of the chips, about eight years or more | `aipower_2026_three_sums.csv` | two range bars a party on one axis of months, `lost` filled and `put off` outlined; the campuses' plans as the bar, the dear case as a thin line behind; the axis broken for eight years, and said so; the owner's years in a separate small row, for he counts years and not delay |
| 2. Texas in 2027 | **The calendar** | seven dates, 12 January 2027 to April 2028; what is law, what is a bill, what is one firm's account of an intention | the first table of section 2 (no chart file: the dates are words) | a dated list on one line of time, three marks: in force, filed, said |
| 3.1 The price | **The ladder of a megawatt's price** | USD 0.6 million buys the engines, 5.7 a whole fuel cell plant | `aipower_2026_cost.csv` | dots or short bars grouped by what the price buys, in that order; "at most" as an open mark |
| 3.3 The megawatt-hour | **Engine power beside what Texas industry pays** | 74 to 87 and 103 to 115, against 72.4 in January and 71.9 in October | `aipower_2026_mwh.csv` | one range bar a plant, before gas and with it, a rule across at 72; the word "built from published costs" on the chart |
| 3.4 The returns | **What each kind of money is shown, or takes** | 18 to 20, mid to high teens, 9.85, 6.35 percent | `aipower_2026_returns.csv` | four rows, the figure large, its terms beside it: a hypothetical sample, a firm's own claim for its real spending, a signed loan, a capped share. Not bars: they measure different things |
| 4. How long it takes | **Promised and delivered** | eleven plants; two kept or beaten, three late (one of them a datacenter waiting on its permanent power), one moved and back, five not due | `aipower_2026_promises.csv` | one line a plant from the first date to the date told now; open marks for what is not yet due |
| 5. The contracts | **What holds if the buyer leaves or the grid arrives** | 5 to 20 years; most say nothing on leaving | the table of section 5 (terms are words) | a table set well; "open" in grey |
| 6. Where the capital went | **Young firms, by round** | five of twenty-one rounds took 73 percent of USD 3.9 billion | `aipower_2026_capital.csv`, only the rows whose `kind` is "Young companies"; the rounds under 150 are in section 7 | sorted bars; signed, first closing and undivided sums hatched and out of any total |
| 6. Who funds it (annex B) | **Investors against companies** | NVIDIA in at least nine; the count of those in three or more is on the page | `aipower_2026_investors.csv` | a dot grid, investors down, companies across |
| 7. The startups | **The rows themselves** | what each sells, where it stands and when, and one hard question | the three tables of section 7 | three groups; no logos without leave; a dash stays a dash |
| 8. Open problems | **Seven problems, and what would argue against a company on each** | who names it, what is sold today, what is missing, and what would leave no company in it | `aipower_2026_problems.csv` | seven cards of equal size, the reason against as large as the gap |
| 9. The makers | **Four states of a megawatt** | contracted is several times what runs | `aipower_2026_states.csv` | one small panel a firm, a bar a state; never a sum across states or firms |
| 10. Permits | **Every Texas turbine permit since 2024, by days waited** | two clouds that do not touch: 32 standard at 2 to 44 days, 15 of major source review at 189 to 883; four case by case lie across, at 18 to 293 | `aipower_2026_texas_permits.csv`, rows whose `state` is "issued" | a strip of dots, one a permit, by `route`; medians marked 19.5 and 328 |
| 11. For and against | **What a backer would have to believe, and when it is known** | the two cases side by side, each with its figure and its day | the table of section 11 | two columns of equal weight; no color of approval |
| 12. What is not known | **The dates that will settle it** | 28 December 2026 to April 2028 | the list of section 12 | may share the line of time of part 2 |

## If only three are drawn

One plant and the time it saves, the Texas permits, promised and delivered, in that order. The first is the thesis. The second is the simplest picture: 51 dots, one a permit. The third is the one readers can check for themselves next year. The price ladder comes fourth.

## Files kept for the text, not for a chart

`aipower_2026_waits.csv` (six rows whose clocks start in different places: a table reads better), `aipower_2026_states_allow.csv` (law in words), `aipower_2026_earns.csv` (behind the four parties and the dearer plants), `aipower_2026_batchzero.csv` and `aipower_2026_texas_approved.csv` (Texas' line: small, if used at all, and never one stacked on the other),
`aipower_2026_grid_wait.csv` (a plant's wait and not a load's: say so on the chart), `aipower_2026_fuel_cells.csv` (a reader called its history of no use to the case).

## What may not be drawn or said

1. **No total across the four states**, across firms, or across equity, debt and orders. The files' first lines say so.
2. **No race.** The clocks in the waits start in different places. The words "different clocks" stand on the chart, not only in a note.
3. **Lost and put off are never mixed in one bar.** The months count from the day the plant would start; the first page's 25 to 50 add 12 to 18 of building. The seller's five years are CoreWeave's own average for committed contracts. Say all three on the chart.
4. **The landlord who owes a date** rests on one illustration, in a study paid for by a firm that sells forecasts of delay, which adds that little of it is paid in cash today. All three facts stand under the bar.
5. **The seller's bars rest on one firm's quarter**, CoreWeave's, and the owner's on Solaris' own estimate. Revenue never stands without the operating income line beside it.
6. **The returns are not a spread to be earned**: a hypothetical sample, a firm's claim, a loan and a capped share.
7. **The permits are of turbines for any use**, on a list that is not complete and is of 7 October 2026. The title says "gas turbine plants", never "datacenters". The pause after 29 July 2026 is shown as a gap with no cause given.
8. **On people in office, facts only**, with whose account it is. **On ERCOT's 30 minutes**: a site must leave the grid; by the law it may run on its own plant. Never "shut down".
9. **No battery headline**: no title or trend about batteries, by the course's rule.
10. **No price of a grid other than ERCOT's or CAISO's**, and no advice: never "buy", "opportunity" or "winner".

## House style

`docs/brand.md` rules: white page, Source Serif 4 for titles, IBM Plex Sans for text, IBM Plex Mono for figures in tables only, nothing under 12 px, 68 characters a line for notes. Cardinal `#8C1515` marks one series a chart and no more: the seller of computing with idle chips in the first chart, the standard permits in the strip, the whole fuel cell plant on the ladder. Ink and greys do the rest; measured against
planned is told by solid against outline, never by color alone. The chart's title is its finding in one sentence; below it one line with what is measured and its unit; at the foot the source, the day it was read and one limit. At 390 px wide the names go above their bars.

Each file opens with `#` lines: a title, the script that wrote it, and the address behind each source number. Print the addresses as links in the chart's source line.
