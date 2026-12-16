# Chain 920, Part AT: twenty questions (q861 to q880), written before any table was opened for them (16 December 2026, 19:33 UTC)

The next twenty, in the way of Parts A to AS. They are questions a reader of December, the holidays and the turn of the year might ask, written down before any of their tables was opened.

**Which tables.** Every public table held to November or December 2026 has now been used at least once (`runs/c920/fresh_at.py`, which reads coverage, the licenses and every answer file). So these questions take the tables used once, none of them by Parts AP to AS. The one exception is `eia_fuel_spot_prices`: q868 asks the question round Y43's readers raised against Y35 and the round could not check, the price of gas.

**Three groups:**
- this December on the grid;
- November in its run of years;
- what the tables say of 2027.

**Checked against the 860 before them** (`runs/c920/all_q_titles.txt`). q869 asks round Y43's T10 fault (October to November is the season) of the whole run of Novembers. q866 asks T1's fault (which reactors, and how far down) from another publisher's table.

**Licenses.** Every table named below has the ERW verdict public in `docs/licenses.md`, read before this record. The tables themselves were not read.

**Rules carried from earlier rounds:**
- **Since round Y29:** every part column of a table is listed whole before a figure is defined, and the months each year holds are listed before a span of years is compared.
- **Since round Y40:** a comparison of months gives the figure per day beside the month's total.
- **Since round Y41:** "this December" is set against the same calendar days of December 2025, and the last day held is named.
- **Since round Y42:** a share is taken only over the days that hold both its parts.
- **New since round Y43:**
  - a price is named wholesale or retail;
  - an extreme picked from many is given beside the typical one;
  - a rise from a small base gives both amounts, not only the ratio.

## AT1. This December on the grid

- **q861.** How close did California's grid come to running short of power in the first half of December 2026, against the same days of 2025? (`caiso_reliability_daily`)
- **q862.** Which big grid leaned most on power from outside its own plants in the first half of December 2026, against the same days of 2025? (`eia930_ba_supply_hourly`)
- **q863.** Which grid's next-day forecast of its demand was furthest off in the first half of December 2026, against the same days of 2025? (`eia930_forecast_error_daily`)
- **q864.** Which pair of regions traded the most power with each other in the first half of December 2026, against the same days of 2025? (`eia930_region_pair_hourly`)
- **q865.** Where did the price at a power plant's own node fall furthest below its hub in the first half of December 2026? (`node_basis_daily`)
- **q866.** How many of America's reactors were running below full power on the latest day held, against the same day of 2025, and which were down? (`nrc_reactor_status`)
- **q867.** Which grid sent the most power to one neighbour in the first half of December 2026, against the same days of 2025? (`eia930_daily_interchange`)
- **q868.** What did natural gas cost at Henry Hub in the first days of December 2026, against the same days of 2025? (`eia_fuel_spot_prices`)

## AT2. November in its run of years

- **q869.** How large was Texas's evening price premium in November 2026, against every November held? (`ercot_peak_premium_monthly`)
- **q870.** How many hours of November 2026 were "shoulder" hours, against every November held? (`shoulder_hours_monthly`)
- **q871.** How many hours did transmission limits bind in November 2026, against every November held? (`constraints_binding_monthly`)
- **q872.** What could a battery have earned in November 2026, against every November held? (`battery_stack_monthly`)
- **q873.** Which grid's power plants gave off the most carbon dioxide for each MWh in November 2026, against November 2025? (`eia930_more_emissions`)
- **q874.** Did attention to electricity prices rise in the weeks before Thanksgiving 2026, against the same weeks of 2025? (`attention_index_weekly`)

## AT3. What the tables say of 2027

- **q875.** What does EIA expect natural gas and power to cost in 2027, against 2026? (`eia_steo_forecasts`)
- **q876.** Which region's reserve margin is forecast thinnest for the coming year? (`eia411_capacity_margins_annual`)
- **q877.** How many miles of new transmission does ERCOT expect to finish in 2027, against 2026? (`ercot_transmission_projects`)
- **q878.** How much new natural gas pipeline capacity is due to enter service in 2027, against 2026? (`eia_gas_pipeline_projects`)
- **q879.** What does it cost to borrow for ten years at the end of 2026, the rate that power projects are priced against, against the end of 2025? (`frb_treasury_yields`)
- **q880.** How much did the listed utilities spend on new plant and wires in the latest quarter held, against the same quarter a year before? (`equity_fundamentals_quarterly`)
