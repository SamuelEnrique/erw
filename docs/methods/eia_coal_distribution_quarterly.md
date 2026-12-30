# Where the coal goes (EIA's Annual Coal Distribution Report)

Energy Research Warehouse (ERW), method note written in session 960 (chain 054) for a table first written on 23 October 2026.

Tables: `eia_coal_distribution_quarterly`

## Publisher and address

U.S. Energy Information Administration (EIA), Annual Coal Distribution Report (`https://www.eia.gov/coal/distribution/annual/`), its domestic distribution workbooks by origin state (`xls/o_<yy>state.xlsx`) and by destination state (`xls/d_<yy>state.xlsx`), the latest year the page links; and, since session 30103, for the quarters after that year, the Quarterly Coal Distribution Report (`https://www.eia.gov/coal/distribution/quarterly/`), its workbooks `xls/q<n>_origin.xlsx` and `xls/q<n>_destination.xlsx`, the quarters the page shows. Connector: `warehouse/connectors/eia_coal_distribution.py` (sessions 957 and 30103). EIA's robots file allows `/coal/distribution/`.

## Vintage and revision

First written from the 2024 report (final, released 19 November 2025, the workbooks last modified 30 October 2025). The connector takes the latest year the annual page links and the quarters the quarterly page shows, so a new report is taken without a change (ceiling twelve requests, the two pages and two workbooks for the year and for each quarter; `--offline` reads the saved ones).

EIA's annual report of 18 December 2026 made 2025 final and is the last: "we will no longer publish the Annual Coal Distribution Report". The quarters of 2026 come from the quarterly report, whose page says "All quarterly data are preliminary and will be updated in the Annual Coal Distribution Report"; they have `x_status` preliminary, and may stay so. On 25 December 2026 both pages gave the next release as "TBD": EIA has not said when, or whether, a third quarter of 2026 will come.

Each report holds its own year only. A quarter that neither gives any more stays as it is held, with the `retrieved_at` and `vintage` it was read with; a quarter that either still gives is today's edition whole, so a final quarter takes the place of its preliminary one. A quarterly workbook's address holds no year: the year is read inside it.

## Shape and variables

Series, a quarter: 1,207 rows for 2024, 1,124 for 2025, and 280 and 267 for the first two quarters of 2026, preliminary (2,878 as read on 25 December 2026). `entity` `eia_coal_flow:<origin>:<destination>:<consumer type>:<mode>`, slugs of EIA's words; `variable` shipments; `unit` short_ton; `ts_utc` the quarter's first day; `freq` P3M; `geo` US-<destination state>, US for EIA's U.S. rows; `x_*` the origin, destination, consumer type and mode as EIA writes them; `x_status` preliminary for a quarter of the quarterly report, empty for a final one.

- Origins: EIA's 23 coal-origin states and regions (Kentucky (East) and (West), West Virginia (Northern) and (Southern), Pennsylvania (Anthracite) and (Bituminous) and the rest), and "U.S. (All States)".
- Consumer types: Electric Power Sector, Industrial Plants Excluding Coke, Coke Plant, Commercial/Institutional. Modes: Railroad, Truck, River, Tramway and Conveyor, Tidewater Piers.
- "U.S. (All States)" rows are EIA's total level: a sum takes one level.

## Reading the workbooks

- Headings must be as read; a destination not in the map, a quarter not 1 to 4, or a flow given twice stops the run.
- The destination workbook holds the same rows in another order and must agree row for row, or the run stops.
- A quarterly workbook must hold one year and the quarter its name says, or the run stops; a quarter of a year the annual report has made final is passed over. The quarters still to come stand in the quarterly page's source inside a comment; they are not shown, and not asked for.
- Nothing is filled.

## License

Public: a work of the U.S. government (record 1 of `license_reads.csv`).

## Cross-checks (sessions 957 and 960)

- The U.S. rows sum to 393.9 million short tons, EIA's "total domestic coal distribution" for 2024; Wyoming's shipments 190.7 and Texas's receipts 45.7, as the report's highlights say.
- The electric power sector's shipments by destination state against `eia_coal_receipts_annual`'s 2024 plant receipts: within 5 percent in 29 of the 34 states above a million tons (Texas 45.5 in both; 354.6 and 351.5 million tons in all).
- Session 960, against the code and the table: the rows computed again; the header's one false line of the first write (about truncations) was removed by session 957 before its commit, and the table written again.
- Session 30103, the quarterly report beside the annual one: the same seven columns, and no origin, destination, consumer type or mode that the annual editions do not have. The U.S. rows equal the states summed in both quarters: 100.5 and 92.2 million short tons. EIA's page says the same for the second quarter: 92.2, 8.3 below the first; from Wyoming 43.2; to Texas 10.6. Of the tons of the first and second quarters of 2026, 98.9 and 98.4 percent are of flows that the final 2025 has in the same quarter (2025 on 2024: 99.4 and 98.7).
- What could not be compared: a quarter in its preliminary and its final form, flow by flow. EIA takes a year's quarterly workbooks down. One total speaks to it: EIA puts the second quarter of 2026 6.3 million short tons below the second of 2025 as it then stood, about 98.5; the final figure is 98.7.

## What it does not hold

- Years before 2024 (the report's earlier editions), and foreign distribution (exports by producing state).
- Shipments by mine or by plant (the plant receipts are `eia_coal_receipts_annual`).
