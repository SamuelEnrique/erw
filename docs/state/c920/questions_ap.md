# Chain 920, Part AP: twenty questions (q781 to q800), written before any table was opened for them (16 December 2026, 18:01 UTC)

The next twenty, in the way of Parts A to AO: questions a reader of December, the holidays and the turn of the year might ask, written down before any of their tables was opened. Nine of the tables are the last that no question had used (`runs/c920/unused_after_ao.txt`); the rest are tables only one question had used (`runs/c920/table_use_counts.txt`).

**Checked against the 780 before it** (`runs/c920/all_q_titles.txt`):
- Christmas Day itself is left alone: 21 questions asked it already.
- Four were turned to a measure not asked before:
  - summer Christmases: q424 asked New Zealand's December against June; q785 asks Brazil's;
  - the hub: q754 asked how many ERCOT nodes averaged below the hub in December 2025; q789 asks which node sat furthest below it over the whole year;
  - reserves: q577, q601, q683 and q692 asked what reserves cost or how much was bought; q790 asks on which day of 2025 they were cheapest;
  - the states split among companies: q774 asked utilities; q795 asks balancing authorities, the grids.

Every table named below has the ERW verdict public in `docs/licenses.md` (the "ERW verdict" column), read before this record; the tables themselves were not.

**Rules carried from earlier rounds:**
- **As since round Y29:** every part column of a table is listed whole before a figure is defined, and the months each year holds are listed before a span of years is compared.

## PA. The shortest days

- **q781.** How much solar and wind power does California throw away in December, against April? (`caiso_curtailment_intervals`)
- **q782.** On the shortest days of the year, at what hour do California's batteries send out the most power, against the longest days? (`storage_daily_cycle`)
- **q783.** In the weeks around the shortest day, how much more of Texas's power comes from the wind than from the sun, against the weeks around the longest day? (`ercot_wind_solar_output_hourly`)
- **q784.** In which month does the sun give the lower 48 states their smallest share of power, and how small is it? (`generation_mix_hourly_profile`)

## PB. Other people's Decembers

- **q785.** In Brazil, where Christmas falls in summer, do homes use more electricity in December than in June? (`epe_brazil_consumption_monthly`)
- **q786.** In Ireland, which month uses the most electricity, and how far above the year's lightest month is December? (`cso_ireland_electricity_monthly`)
- **q787.** In Belgium, how much less electricity is used in the week between Christmas and New Year than in the first week of December? (`energy_charts_belgium_hourly`)
- **q788.** In Texas, which months hold the peaks that set big users' transmission bills, and has a winter month ever held one? (`ercot_4cp_intervals`)

## PC. Markets at the year's end

- **q789.** Where in Texas did power sell furthest below the hub price over the latest year held? (`node_basis_summary`)
- **q790.** On which day of 2025 was Texas's reserve power cheapest, and was it a holiday? (`ercot_as_prices_daily`)
- **q791.** In which grid did congestion add the most to the price of power in December 2025, against its average month? (`price_congestion_monthly`)
- **q792.** How many applications to export liquefied natural gas did the Department of Energy receive in 2026, against 2025? (`doe_lng_export_applications`)
- **q793.** Which grid operator's queue of projects waiting to connect grew the most over the latest year held? (`interconnection_queue_summary`)
- **q794.** How far apart are the published estimates of what a battery earns in a year? (`battery_sourced_ranges`)

## PD. Maps, links and the ERW's own tools

- **q795.** Which state is split among the most grids (balancing authorities)? (`ba_boundaries`, `eia_county_region`)
- **q796.** In the ERW's map of the grids, which grid has the most links to others, and how many? (`grid_network_nodes`, `grid_network_links`)
- **q797.** Which state holds the most of the energy resources the ERW maps, and of which kind are most of them? (`resource_layer_features`)
- **q798.** Which energy story of the autumn did the most other stories link to? (`attention_story_links`)
- **q799.** In the ERW's forecast tool, for which grid does the temperature move demand the most? (`forecast_tool_parameters`)
- **q800.** Which state's balancing authorities cover the most counties, and which county lies in the most? (`ba_boundaries`, `eia_county_region`)
