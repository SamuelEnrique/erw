# Designer's brief: power for AI datacenters that does not wait for the grid

Chain 998, 24 December 2026. The report is the last version named in `docs/state/progress_c998.md` (`docs/state/c998/agent/aipower/aipower_vN.md`). One visual a part, each from one file in `docs/state/c998/charts/`. Nothing here is built, and nothing under `site/` was changed.

**What the reader should leave with:** the same gas plant is cheap for a lab and dear for a landlord, and the wait for the grid decides which of them buys it.

## The visuals, in the report's order

| Part | The one visual | What it must show at a glance | Data file | Form |
|---|---|---|---|---|
| 1. The niche on one page | **One plant, three sums** | 10 to 20 months of rent, 2.7 to 3.8 months of computing sales, 3.2 to 5.3 years of the owner's operating profit | `aipower_2026_three_sums.csv` | three range bars on one axis of months; the owner's row converted to months and told in years beside it |
| 2. The wait | **How long power takes, on site and from the grid** | months on site at small sites, one to three years at large new ones, 22.6 months for Oncor's median | `aipower_2026_waits.csv` | range bars, two groups; measured solid, targets outlined; the clock written on each row |
| 3. The cost | **The ladder of a megawatt's price** | USD 0.6 million buys the engines, 5.7 a whole fuel cell plant | `aipower_2026_cost.csv` | dots or short bars grouped by what the price buys, in that order; "at most" as an open mark |
| 4. The contracts | **What the buyer signed for, against the grid's date** | 5 to 20 years; Bryant Ranch's 15 against a grid that may come in 2029 | the table of section 4 in the report (no chart file: terms are words) | a table set well; not a chart |
| 5. Where the capital went | **Equity in young companies, by round** | five of seventeen rounds took three quarters of the money | `aipower_2026_capital.csv`, only the rows whose `kind` is "Equity in young companies" | sorted bars; signed, first closing and partly older sums hatched and out of any total |
| 5.1. Who funds it | **Investors against companies** | NVIDIA in nine, two firms in six | `aipower_2026_investors.csv` | a dot grid, investors down, companies across; the 20 with three or more |
| 6. The startups | **The cards themselves** | what each does, where it stands and when, and one hard question | the tables of section 6 | six groups of cards or rows; no logos without leave; a dash stays a dash |
| 7. Incumbents and buyers | **Four states of a megawatt** | contracted is several times what runs | `aipower_2026_states.csv` | one small panel a firm, four bars in each; never a sum across states or firms |
| 8. Permits | **Every Texas turbine permit since 2024, by days waited** | two clouds that do not touch: 32 standard at 2 to 44 days, 15 of major source review at 189 to 883; four case by case lie across, at 18 to 293 | `aipower_2026_texas_permits.csv`, rows whose `state` is "issued" | a strip of dots, one a permit, by `route`; medians marked 19.5 and 328 |
| 9. For and against | **What a backer would have to believe** | the two cases side by side, each with its figure | the table of section 9 | two columns of equal weight; no color of approval |
| 10. What is not known | **The dates that will settle it** | what is learned when, 28 December 2026 to April 2028 | the table of section 10 | a plain dated list |

## If only three are drawn

The three sums, the Texas permits, the price ladder, in that order. Two of the three readers of version 1 asked for the ladder as a chart; one of them also for the months of rent, the other for the waits. The permits are new since, and the simplest picture: 51 dots, one a permit.

## Files kept for the text, not for a chart

`aipower_2026_promises.csv` (ten promises: a table reads better), `aipower_2026_states_allow.csv` (law in words), `aipower_2026_earns.csv` (behind the three sums and the dearer plants), `aipower_2026_batchzero.csv` and `aipower_2026_texas_approved.csv` (Texas' line: small, if used at all, and never one stacked on the other),
`aipower_2026_grid_wait.csv` (a plant's wait and not a load's: say so on the chart), `aipower_2026_fuel_cells.csv` (a reader called its history of no use to the case).

## What may not be drawn or said

1. **No total across the four states**, across firms, or across equity, debt and orders. The files' first lines say so.
2. **No race.** The clocks in the waits start in different places. The words "different clocks" stand on the chart, not only in a note.
3. **The permits are of turbines for any use**, on a list that is not complete and is of 7 October 2026. The title says "gas turbine plants", never "datacenters". The pause after 29 July 2026 is shown as a gap with no cause given.
4. **The lab's bar rests on one seller's revenue**, CoreWeave's, and is the least the plant could cost in months. The owner's bar rests on Solaris' own estimate. Both are named on the chart.
5. **No battery headline**: no title or trend about batteries, by the course's rule.
6. **No price of a grid other than ERCOT's or CAISO's**, and no advice: never "buy", "opportunity" or "winner".

## House style

`docs/brand.md` rules: white page, Source Serif 4 for titles, IBM Plex Sans for text, IBM Plex Mono for figures in tables only, nothing under 12 px, 68 characters a line for notes. Cardinal `#8C1515` marks one series a chart and no more: the lab's row in the three sums, the standard permits in the strip, the whole fuel cell plant on the ladder. Ink and greys do the rest; measured against
planned is told by solid against outline, never by color alone. The chart's title is its finding in one sentence; below it one line with what is measured and its unit; at the foot the source, the day it was read and one limit. At 390 px wide the names go above their bars.

Each file opens with `#` lines: a title, the script that wrote it, and the address behind each source number. Print the addresses as links in the chart's source line.
