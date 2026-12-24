# Designer's brief: power for AI datacenters that does not wait for the grid

Chain 998, 24 December 2026, in line with the corrected copy of version 4, the last. The report is `docs/state/c998/agent/aipower/aipower_v4_after.md`; where a figure here and the report differ, the report holds. One visual a part, each from one file in `docs/state/c998/charts/`. Nothing here is built, and nothing under `site/` was changed.

**What the reader should leave with:** a gas plant beside a datacenter is a bet on the day the grid arrives. Three things decide it: what the delay costs, who has to bear it, and what the plant is worth on that day.

## The visuals, in the report's order

| Part | The one visual | What it must show at a glance | Data file | Form |
|---|---|---|---|---|
| 1. The three questions | **How far away the grid must be, by what the plant is worth when it comes** | 25 to 50 months if nothing comes back, spare machines not counted (30 to 67 with them, said in the note); 20 to 39 at the one signed price of used turbines (a sale of never-fired machines came to about the same a megawatt); 19 to 35 at half; 15 to 25 at four fifths; and Oncor's past median of 22.6 across them all | `aipower_2026_worth.csv`, rows whose `case` is "the campuses' plans" | five range bars on one axis of months from the order, the share that comes back down the side; a thin rule at 22.6, named "Oncor's median, connections finished 2022 to 2024"; the Puerto Rico bar in cardinal, because it rests on a price paid for used machines; the dear case is left to annex A. Below it, three bars from `aipower_2026_build.csv`: 25 to 50, 37 to 56 and 55 to 74, by how long the plant takes to build |
| 2. What runs today | **Shown running, in place as backup, being built, planned** | nine entries run, most of them small; one entry can be several places; the large ones are not there yet | `aipower_2026_running.csv` | a list in four groups by `group`, megawatts as a bar where told and the word "open" where not; never a sum |
| 3.1 The delay | **One plant, and whether the time it saves is lost or only put off** | 2.6 to 4.1 months of revenue where chips stand idle, 7 to 11 where the contract only starts later; 13 to 32 for a landlord | `aipower_2026_three_sums.csv` | two range bars a row, `lost` filled and `put off` outlined; the axis broken for eight years, and said so |
| 3 and 3.2 The price | **A megawatt new, and a megawatt used** | 0.6 to 5.7 new, by what the price buys; 0.24 to 1.73 sold, used or never fired | `aipower_2026_cost.csv` and `aipower_2026_used.csv` | two short groups of dots on one axis; "at most" and "asked" as open marks; what each price buys written beside it, for a machine is not a plant |
| 3.3 The megawatt-hour | **Our sum, a signed contract, and what Texas industry pays** | before fuel: 37 to 63 for engines, 84 to 117 for Socrates South; with gas in July 59 to 87, against 71.9 | `aipower_2026_mwh.csv` | range bars in two groups, before gas and with it, never one bar across both; "our sum" and "signed" as two marks |
| 3.4 The returns | **What each kind of money is shown, or takes** | 18 to 20, mid to high teens, 9.85, 6.375 and 7.00, 6.35 percent; ProPetro's payback of four to six years in words | `aipower_2026_returns.csv` | six rows, the figure large, its terms beside it. Not bars: they measure different things |
| 4. Who bears it | **One clause, by landlord** | the date moves; it does not; left out; blacked out | `aipower_2026_clauses.csv` | a table of nine rows sorted by the second column, SB Energy's two rows side by side at the top; what is owed in words |
| 5. The contracts | **What holds if the buyer leaves or the grid arrives** | 5 to 20 years; half to all of the revenue left at Solaris; open at many | the table of section 5 (terms are words) | a table set well; "open" in grey |
| 6.1 The orders | **From the order to full running** | one and a half to four years for large orders | `aipower_2026_orders.csv` | one line an order from the day it was told to the day of full running; an open end where none is told |
| 6.2 The promises | **Promised and delivered** | twelve dates: two kept or beaten, five late, five not yet due | `aipower_2026_promises.csv` | one line a plant from the first date to the date told now; open marks for what is not yet due |
| 7. Texas | **Every Texas turbine permit since 2024, by days waited** | two clouds that do not touch: 32 standard at 2 to 44 days, 15 of major source review at 189 to 883 | `aipower_2026_texas_permits.csv`, rows whose `state` is "issued" | a strip of dots, one a permit, by `route`; medians marked 19.5 and 328. The list ends on 7 October 2026, inside the state's pause for datacenters (21 September to 16 November): say so at the foot. The dates of 2027 stay a table beside it |
| 8. The startups | **How far each has got** | seven show something running at a datacenter, thirteen elsewhere, fourteen neither | `aipower_2026_startups.csv` | six columns, one a rung, a name in each; the paying customer under the name where a page tells one; no logos without leave; no ranking inside a column |
| 9. Open problems | **Seven problems, and what would argue against a company on each** | who names it, what is sold today, what is missing, what would leave no company in it | `aipower_2026_problems.csv` | seven cards of equal size, the reason against as large as the gap |
| 10. The capital | **Young firms, by round** | five of twenty rounds took 77 percent of USD 3.4 billion, a floor: rounds whose sum no page we may read gives are not in it. The file holds ten large sums, five of them outside that count for debt or an undivided sum: say which | `aipower_2026_capital.csv`, only the rows whose `kind` is "Young companies" | sorted bars; signed, first closing and undivided sums hatched and out of any total |
| 10. Who funds it (annex B) | **Investors against companies** | NVIDIA in nine; thirteen investors in three or more | `aipower_2026_investors.csv` | a dot grid, investors down, companies across |
| 11 and 12. For, against, and the dates | **What a backer would have to believe, and the day it is known** | two cases side by side, each belief with its figure; 28 December 2026 to April 2028 | the table of section 11 and the list of section 12 | two columns of equal weight over one line of time; no color of approval |

## If only three are drawn

The first page's bars, the startups by how far each has got, and the Texas permits, in that order. The first is the thesis. The second is what no other report shows a venture reader. The third is the simplest picture: one dot a permit. Promised and delivered comes fourth: readers can check it for themselves next year.

## Files kept for the text, not for a chart

`aipower_2026_waits.csv` (its clocks start in different places), `aipower_2026_states.csv` (four states of a megawatt a firm: annex H), `aipower_2026_states_allow.csv` (law in words), `aipower_2026_earns.csv` (annex A), `aipower_2026_batchzero.csv` and `aipower_2026_texas_approved.csv` (Texas' line, never one stacked on the other), `aipower_2026_grid_wait.csv` (a plant's wait and not a load's), `aipower_2026_fuel_cells.csv`.

## What may not be drawn or said

1. **The share that comes back is a case, not a forecast.** Only one bar rests on a price paid for used machines, and that price is no market price: one public buyer in need, no move to pay, prices of 2024. By August 2026 eight of those fourteen machines were in forced outage. All of it stands under the chart.
2. **That sum is an owner's.** Who rents a plant gets nothing back when the grid comes early and owes 50 to 100 percent of the revenue left, at the one firm that files its terms.
3. **Oncor's 22.6 months** is a past median, of connections of every kind and not of datacenters.
4. **No total across states of a megawatt**, across firms, or across equity, debt and orders.
5. **"Shown running" is not "all that runs".** The title says "on the pages read". EIA's list lacks Socrates South, and why is not known.
6. **Lost and put off are never mixed in one bar.** The seller's bars rest on one firm's quarter, CoreWeave's; revenue never stands without the operating income line beside it.
7. **The clauses are of filed leases**, no sample of all; what is blacked out is drawn as blacked out, not as "no".
8. **The permits are of turbines for any use**, on a list that is not complete and is of 7 October 2026: "gas turbine plants", never "datacenters".
9. **On people in office, facts only**, with whose account it is. **On ERCOT's 30 minutes**: a site must leave the grid; by the law it may run on its own plant. Never "shut down".
10. **No battery headline**, by the course's rule. **No price of a grid other than ERCOT's or CAISO's.** No advice: never "buy", "opportunity" or "winner"; a rung says how far a firm has got, not how good it is.

11. **Only pages an automated reader may open are cited.** Many startups' own sites bar one by their terms, so a fact that stands only there is missing, not denied. No chart says "none": it says "none on the pages read".

## House style

`docs/brand.md` rules: white page, Source Serif 4 for titles, IBM Plex Sans for text, IBM Plex Mono for figures in tables only, nothing under 12 px, 68 characters a line for notes. Cardinal `#8C1515` marks one series a chart and no more: the Puerto Rico price in the first chart, the standard permits in the strip, the whole fuel cell plant on the ladder. Ink and greys do the rest; measured against
planned is told by solid against outline, never by color alone. The chart's title is its finding in one sentence; below it one line with what is measured and its unit; at the foot the source, the day it was read and one limit. At 390 px wide the names go above their bars.

Each file opens with `#` lines: a title, the script that wrote it, and the address behind each source number. Print the addresses as links in the chart's source line.
