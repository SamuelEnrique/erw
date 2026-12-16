# Chain 920, Part AM: twenty questions (q721 to q740), written before any table was opened for them (16 December 2026, 15:16 UTC)

The next twenty, in the way of Parts A to AL: questions a reader of December, the holidays and the turn of the year might ask, written down before any of their tables was opened. The tables were taken from those no question had used (`runs/c920/unused_after_al.txt`, 77 tables).

**Checked against the 720 before it** (`runs/c920/all_q_titles.txt`):
- Three were replaced before this record, as repeats:
  - which two neighbouring grids traded the most power (q480);
  - how many reactors are switched off around Christmas (q53, q103);
  - how many coal mines are still working (q353).
- Six were turned to a measure not asked before:
  - leaning on the neighbours: q216 asked which grid leans most; q721 asks December against July;
  - Christmas on the grid: q10 asked which part of the country slows most; q722 and q723 ask the grids' own sub-regions, and how the dip has changed since 2019;
  - wood pellets: q120 and q354 asked how many are made and where they go; q725 asks their price at home in winter;
  - forecasts on holidays: q481 asked the grid operators' forecast; q731 asks the ERW's own model;
  - the wait to connect: q431 asked all plants; q735 asks batteries against gas;
  - the government's outlook: q440 asked the country in 2050; q738 asks the regions by 2030.

Every table named below has the ERW verdict public in `docs/licenses.md` (the "ERW verdict" column), read before this record; the tables themselves were not.

**Rules carried from earlier rounds:**
- **As since round Y29:** every part column of a table is listed whole before a figure is defined, and the months each year holds are listed before a span of years is compared.

## MA. Winter on the wires

- **q721.** Which grid leaned most on its neighbours' power last December, and is that the same grid as in July? (`ba_supply_monthly`)
- **q722.** Which piece of a big grid empties most on Christmas Day, against the same hours of an ordinary December weekday? (`eia930_subba_demand_hourly_2024`)
- **q723.** Has the Christmas dip in those pieces of the grid grown or shrunk since 2019? (`eia930_subba_demand_hourly_2019`, `eia930_subba_demand_hourly_2024`)
- **q724.** How cold was New Year's Day 2025 in each grid region, against New Year's Day 2020? (`noaa_region_station_hourly_2025`, `noaa_region_station_hourly_2020`)

## MB. Heat for homes

- **q725.** Does the price of wood pellets for home heating rise in winter: January against July? (`eia_wood_pellets_monthly`)
- **q726.** In which state do homes buy the largest share of their gas from a supplier other than their utility? (`eia_gas_for_others_annual`)
- **q727.** Across the country, has that share of home gas grown or shrunk in ten years? (`eia_gas_for_others_annual`)

## MC. Reactors at the year's end

- **q728.** How much of the nuclear fleet's capacity was out in long outages in 2025, against 2020? (`nuclear_fleet_status`)
- **q729.** Which grid has gained the most nuclear capacity from uprates and restarts since 2015? (`nuclear_fleet_status`)

## MD. Prices and forecasts

- **q730.** How far do Texas's settlement points stray from the hub's price in December, against July? (`node_basis_summary`)
- **q731.** How far off was the ERW's own forecast of demand on Thanksgiving and Christmas Day, against ordinary days? (`predict_demand_backtest`)
- **q732.** Is the ERW's own price forecast further off in winter than in summer? (`predict_price_backtest`)
- **q733.** Which of California's transmission limits bound for the most hours last December, and at what cost a MWh? (`constraints_binding_hourly`)
- **q734.** How much energy does one question to an AI chatbot use, from the lowest published figure to the highest? (`ai_energy_published`)

## ME. What is being built

- **q735.** How long do batteries wait from asking to connect to switching on, against gas plants, and is the wait longer than five years ago? (`interconnection_durations`)
- **q736.** How many GW of batteries does California's queue expect to switch on in 2027, against solar? (`caiso_interconnection_queue`)
- **q737.** Which Texas county has the most batteries planned near ERCOT's price nodes? (`ercot_node_planned_generation`)
- **q738.** Which region does the government's 2026 outlook expect to add the most electricity use by 2030? (`eia_aeo_emm_regions`)

## MF. Small and many

- **q739.** In which state do small utilities charge homes the most for a kWh? (`eia861_short_form`)
- **q740.** Which state has the most power from small generators that are not net metered, and of what kind? (`eia861_distributed_generation`)
