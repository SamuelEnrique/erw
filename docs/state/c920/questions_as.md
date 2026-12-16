# Chain 920, Part AS: twenty questions (q841 to q860), written before any table was opened for them (16 December 2026, 19:10 UTC)

The next twenty, in the way of Parts A to AR. They are questions a reader of December, the holidays and the turn of the year might ask, written down before any of their tables was opened.

**Which tables.** Those only one question had used, none of them by Parts AP to AR (`runs/c920/used_once_after_aq.txt`, less Part AR's twenty). Coverage says each is held to December 2026, as round Y41 asked; one, `ercot_peak_premium_node_monthly`, holds October and November 2026 only.

**Checked against the 840 before it** (`runs/c920/all_q_titles.txt`). The day-ahead questions so far asked months of 2026 or single days; q845 and q846 ask the same December days of two years. The queue questions so far asked what is waiting; q853 to q855 ask what entered in 2026.

**Licenses.** Every table named below has the ERW verdict public in `docs/licenses.md` (the "ERW verdict" column), read before this record. The tables themselves were not read.

**Rules carried from earlier rounds:**
- **Since round Y29:** every part column of a table is listed whole before a figure is defined, and the months each year holds are listed before a span of years is compared.
- **Since round Y40:** a comparison of months gives the figure per day beside the month's total.
- **Since round Y41:** "this December" is set against the same calendar days of December 2025, and the last day held is named.
- **New since round Y42:** a share is taken only over the days that hold both its parts, and the days are counted.

## AS1. The grid this December

- **q841.** Which fuel made the most of the lower 48's electricity in the first two weeks of December 2026, and how did its share compare with September's? (`eia930_all_generation`)
- **q842.** Which place on Texas's grid paid the most for power in real time in the first half of December 2026, and how far above the hub? (`ercot_rtm_node_prices`)
- **q843.** Which hub paid the most for crowded wires in the first half of December 2026, against the same days of 2025? (`price_congestion_hourly`)
- **q844.** Which transmission limit bound for the most hours in the first half of December 2026? (`constraints_binding_hourly`)
- **q845.** How much power did California buy a day ahead in the first half of December 2026, against the same days of 2025? (`caiso_dam_cleared_energy`)
- **q846.** How much power did the central plains grid buy a day ahead in the first half of December 2026, against the same days of 2025? (`spp_dam_cleared_energy`)
- **q847.** How far off was California's next-day forecast of its solar power in the first half of December 2026, against the same days of 2025? (`caiso_wind_solar_forecast`)
- **q848.** How far off was Texas's forecast of its wind power in the first half of December 2026? (`ercot_wind_solar_forecast`)
- **q849.** Which part of California's grid used the most more power in the first half of December 2026 than in the same days of 2025? (`caiso_area_load_hourly`)
- **q850.** Which piece of a big grid used the most more power in the first days of December 2026 than in the same days of 2025? (`eia930_subba_demand_hourly`)
- **q851.** How much carbon dioxide did the lower 48's power plants give off in the first two weeks of December 2026, against the same days of 2025? (`eia930_all_emissions`)
- **q852.** Which of Texas's load zones paid the most for power in real time in the first days of December 2026, against the same days of 2025? (`ercot_zone_prices_history`)

## AS2. What entered the queues in 2026

- **q853.** How many MW of batteries, solar, wind and gas asked to connect to Texas's grid in 2026, against 2025? (`ercot_interconnection_queue`)
- **q854.** How many MW of each kind asked to connect to the central plains grid in 2026, against 2025? (`spp_interconnection_queue`)
- **q855.** How many MW of each kind asked to connect to California's grid in 2026, against 2025? (`caiso_interconnection_queue`)

## AS3. The week before Christmas

- **q856.** How cold is the coldest hour forecast for the coming days at the airports beside each grid? (`weather_forecast_hourly`)
- **q857.** How much of the nuclear fleet's capacity was out in the first half of December 2026, against the same days of 2025? (`eia_nuclear_outages_generator_daily`)
- **q858.** Which place on Texas's grid had the largest evening price premium in November 2026, against October? (`ercot_peak_premium_node_monthly`)
- **q859.** Which grid brought in the most power from its neighbours in the first half of December 2026, against the same days of 2025? (`eia930_daily_total_interchange`)
- **q860.** In the darkest, calmest hour of December 2026 so far, how much wind and solar power could Texas's grid have made, against December 2025? (`ercot_wind_solar_hsl_hourly`)
