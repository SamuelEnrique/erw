# Chain 920, Part AL: twenty questions (q701 to q720), written before any table was opened for them (16 December 2026, 14:51 UTC)

The next twenty, in the way of Parts A to AK: questions a reader of December, the holidays and the turn of the year might ask, written down before any of their tables was opened. The tables were taken from those no question had used (`runs/c920/unused_after_ak.txt`, 98 tables).

**Checked against the 700 before it** (`runs/c920/all_q_titles.txt`):
- Four were replaced before this record, as repeats:
  - how much wood pellets the country makes and where they go (q120, q354);
  - how many coal mines are still working (q353);
  - how much coal was burned on last winter's coldest day (q227);
  - how many reactors are switched off around Christmas (q53, q103).
- Four were turned to a measure not asked before:
  - last winter's coldest day: q227 asked coal and q302 the sun; q704 asks the wind;
  - Christmas on the grid: q1 to q9 asked the country's use; q705 asks which grid sent power to its neighbours;
  - batteries' offers in Texas: q687 asked the day-ahead offers by season; q710 asks the real-time offers against the day-ahead;
  - Canada: q157 and q684 asked its trade with the US; q720 asks what its wires lose.

Every table named below has the ERW verdict public in `docs/licenses.md` (the "ERW verdict" column), read before this record; the tables themselves were not.

**Rules carried from earlier rounds:**
- **As since round Y29:** every part column of a table is listed whole before a figure is defined, and the months each year holds are listed before a span of years is compared.
- **Since round Y30:** a share that falls while its parts grow says so in the same sentence. A post names the newest period the table holds and why it is the newest.
- **Since round Y31:** a ranking across places is checked under the measure a professional would use before it is offered.
- **Since round Y32:** a count that leaves out undated or unassigned rows says how many there are, in every place, before a share is said.
- **Since round Y33:** a gap in dollars across years is also given as a ratio. A post about one month or one season says how many of them the table holds.
- **Since round Y34:** a percent is never said to be within a bound it rounds across. A turn in a series that has turned before says how often. A rise in what a fleet does says how much the fleet grew.
- **Since Part AK's landing row (16 December):** an answer's CSV holds no row whose figures equal a held table's, even where a public table republishes them (q661: EIA-930's New York City hours equal NYISO's own); `warehouse/held_public.py` is run on the answers before a row.

## LA. The holiday cold

- **q701.** In the winter storm of Christmas 2022, how much power did the grids hit hardest bring in from their neighbours on the worst day, against the week before? (`eia930_event_hourly_interchange`)
- **q702.** In the cold snap at the turn of 2018, what did power cost at the hubs of the Northeast, against the rest of that winter? (`iso_hub_prices_history_2018`)
- **q703.** Which Christmas Day of those held was the coldest where Texas's grid measures its weather? (`noaa_region_station_hourly_2018` to `noaa_region_station_hourly_2026`)
- **q704.** On last winter's coldest day, how much power did the lower 48's wind give, against the week before? (`eia930_all_generation`)
- **q705.** On Christmas Day 2025, which grid sent its neighbours the most power, against an ordinary December day? (`eia930_ba_interchange_hourly_2025`)
- **q706.** Which weather station held was the coldest on New Year's Day 2026, and how cold? (`noaa_isd_hourly`)

## LB. Texas in winter

- **q707.** On the coldest day of last winter, which place on Texas's grid paid the most for power in real time, and how far above the hub? (`ercot_rtm_node_prices`)
- **q708.** On the grid's most strained days of 2026, how much did a modelled Texas battery earn, against an ordinary day? (`battery_stack_stress_daily`)
- **q709.** How much battery power was offered a day ahead in Texas on the coldest day of last winter, against an ordinary winter day? (`ercot_storage_dam_offers_daily`)
- **q710.** At what price do Texas's batteries offer their power in real time, against a day ahead, in winter? (`ercot_storage_rt_offers_monthly`)
- **q711.** Where in Texas does power cost the most more in the evening than at midday, place by place, in the winter months? (`ercot_peak_premium_node_monthly`)
- **q712.** How much of the price of power at the hubs was paid for crowded wires in December, against July? (`price_congestion_hourly`)

## LC. Grids, wires and the year ahead

- **q713.** Does California's grid declare more emergencies in winter or in summer? (`caiso_grid_emergencies`)
- **q714.** Which grid has the most batteries waiting to be built, against its gas plants? (`generator_pipeline_by_grid`)
- **q715.** How cold does the newest forecast held say the days ahead will be where the grids measure their weather, against the same days of last year? (`weather_forecast_hourly`)
- **q716.** How much colder was the first part of December 2026 than the same days of 2025 where the grids measure their weather? (`weather_obs_hourly`)
- **q717.** In which states do the most customers buy their electricity from a company other than the one that delivers it? (`eia861_delivery_only`)
- **q718.** How many miles of pipeline carry propane and the other gas liquids that heat homes in winter, and where do they run? (`eia_hgl_pipelines`)

## LD. Far from home

- **q719.** Which European country draws its energy from the fewest sources, and which from the most? (`eurostat_supply_diversity_annual`)
- **q720.** How much of Canada's electricity is lost on the way to its users, against ten years ago? (`statcan_power_disposition_annual`)
