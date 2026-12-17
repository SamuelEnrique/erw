# Chain 920, Part BY: twenty questions (q1481 to q1500), written before any table's figures were opened for them (17 December 2026, about 08:20 UTC)

The next twenty, in the way of Parts A to BX: questions a reader of December, the holidays and the turn of the year might ask. Each was written down before any of its tables' figures was opened for this part.

**Which tables.**
- Each table is public in `docs/licenses.md` (its "ERW verdict" column, read for every table here before it was chosen).
- Eight questions use tables fresh to mid-December that had answered at most two questions (`runs/c920/fresh_by.out`, coverage's newest timestamps counted against every earlier part's questions). Twelve use public tables that had answered none (`runs/c920/lowuse_by.out`). Left out: tables the ERW computes from forecasts or models (the Flex Alert scorecard among them), its own indexes, its internal lists, rolling windows, and tables a model extracted from news.
- Subjects were checked against every earlier question's title (`runs/c920/all_q_titles.txt`). These are asked already and are not asked again: nuclear capacity out of service (q1044, q1226), Texas's load zones in early December (q852), states where wind and solar made half the power (q1329), solar against coal by state (q1393), gasoline against 2019 (q248), jet fuel and propane at wholesale in December (q821, q891, q920), electricity for each person by state (q204), and the forecast's misses (q1043, q1439).
- Round Y74's lessons: a record in volume asks for a share; a figure from one publisher's column is set beside a second publisher's before it is sent.

**Each table's variables, entities and span were listed before a question was written** (`runs/c920/vars_bw.py`, `vars_by1.out`, `vars_by2.out` and `vars_by3.out`, names only; the series names of SEDS, of EIA's products supplied and of EIA's international tables were read from their name column, no value):
- `eia930_ba_demand_hourly`: each balancing authority's demand and day-ahead demand forecast each hour, July 2018 to 16 December 2026, MW.
- `eia930_ba_supply_hourly`: each balancing authority's net generation and total interchange each hour, July 2018 to 15 December 2026, MW.
- `eia930_region_pair_hourly`: interchange between each pair of EIA's regions, Canada and Mexico included, each hour, July 2018 to 15 December 2026, MW.
- `ercot_rtm_price_adders`: ERCOT's real-time reserve price adders each hour (the operating reserve demand curve's and the reliability deployment adder), June 2014 to 12 December 2026, USD/MWh.
- `caiso_as_prices`: CAISO's day-ahead clearing prices for regulation up and down, spinning and non-spinning reserve, each hour, July 2023 to 16 December 2026, USD per MW-hour.
- `eia930_all_emissions`: EIA's estimate of CO2 from power generation each hour, by fuel, consumed, imported and exported, the seven ISO balancing authorities and the lower 48, July 2018 to 17 November 2026, tonnes.
- `carbon_intensity_monthly`: CO2 per MWh generated and consumed, the seven ISO balancing authorities and the lower 48, each month, July 2018 to November 2026, with the hours held.
- `ercot_wind_solar_hsl_daily`: ERCOT's wind and solar output and what they could have made (High Sustained Limit) each day, 19 September to 15 December 2026, MWh.
- `state_generation_mix_monthly`: each state's net generation by grouped source (coal, natural gas, nuclear, hydro, wind, solar and others), each month, 2001 to September 2026, MWh.
- `eia861_utility_sales`: each utility's retail sales, revenue and customers by state and sector, each year, 2015 to 2025.
- `eia_seds_state_energy`: SEDS, each state's energy consumption by source and sector, electricity and gas prices and energy expenditures, each year, 1990 to 2024.
- `census_county_population`: each county's population, the 2020 census and the estimates of 1 July 2018 to 2025.
- `eia_world_coal_annual`: coal production, consumption, imports, exports and reserves of every country and region, each year, 1980 to 2024, short tons.
- `eia_world_oil_gas_annual`: petroleum and natural gas production, consumption, imports, exports and stocks of every country and region, each year, 1973 to 2025.
- `eia_product_supplied_monthly`: petroleum products supplied, every product, the US and the five PADDs, each month, January 2017 to July 2026.
- `caiso_fuel_supply_history`: California's grid supply by source each hour, June 2018 to May 2025, MW.
- `lbnl_interconnection_queue`: Berkeley Lab's Queued Up file, one row per interconnection request to the end of 2025, with its status, dates, MW and type.
- `ercot_storage_rt_monthly`: what ERCOT's storage resources did and earned each month, by duration class, February to August 2026.
- `eia860_boilers`: EIA-860's boilers of data year 2025, with their status, years in service and planned retirement, and their primary fuels.

**Each question names its span**, from the newest year, month or day each table gives (above).

## BY1. December so far

- **q1481.** In how many of the balancing authorities EIA-930 holds was the busiest hour of 1 to 15 December 2026 higher than the busiest hour of the same days of every year from 2018? (`eia930_ba_demand_hourly`)
- **q1482.** How much power did New England take from Canada on average from 1 to 14 December 2026, against the same days of each year from 2018? (`eia930_region_pair_hourly`)
- **q1483.** How much did ERCOT's reserve price adders add on average to its real-time price from 1 to 12 December 2026, against the same days of each year from 2014? (`ercot_rtm_price_adders`)
- **q1484.** What did CAISO's day-ahead spinning reserve cost on average from 1 to 16 December 2026, against the same days of 2023, 2024 and 2025? (`caiso_as_prices`)
- **q1485.** What share of the CO2 from the lower 48's power generation came from coal from 1 January to 17 November 2026, against the same days of each year from 2019? (`eia930_all_emissions`)
- **q1486.** Which of the seven ISO grids had the lowest CO2 per MWh consumed in November 2026, and which fell the most since November 2018? (`carbon_intensity_monthly`)
- **q1487.** What share of the wind and solar power ERCOT's plants could have made from 1 to 14 December 2026 went unmade, against October and November 2026? (`ercot_wind_solar_hsl_daily`)
- **q1488.** Which balancing authorities took the largest share of the power they used from their neighbours from 1 to 14 December 2026, against the same days of 2025? (`eia930_ba_supply_hourly`, `eia930_ba_demand_hourly`)

## BY2. America and the world over the years

- **q1489.** In how many states did coal make more electricity than natural gas from January to September 2026, against the same months of 2008 and of 2016? (`state_generation_mix_monthly`)
- **q1490.** Which utility sold the most electricity to homes in 2025, and what did its homes pay on average per kWh, against 2015? (`eia861_utility_sales`)
- **q1491.** Which states spent the most and the least on energy for each resident in 2024? (`eia_seds_state_energy`, `census_county_population`)
- **q1492.** In how many states did power plants burn more natural gas than all other users together in 2024, against 2004? (`eia_seds_state_energy`)
- **q1493.** What share of the world's coal did China burn in 2024, against 2000 and 2014? (`eia_world_coal_annual`)
- **q1494.** Which countries produced the most natural gas in the newest year held, and what share of the world's did the United States produce, against 2015? (`eia_world_oil_gas_annual`)
- **q1495.** Of the petroleum products EIA lists, which grew the most in barrels a day from January to July 2026 against the same months of 2019, and which fell the most? (`eia_product_supplied_monthly`)
- **q1496.** In how many months from June 2018 to May 2025 did solar supply more of California's grid than natural gas? (`caiso_fuel_supply_history`)
- **q1497.** Of the requests that entered America's interconnection queues in 2015, what share had begun operating by the end of 2025, against those of 2010 and of 2018? (`lbnl_interconnection_queue`)
- **q1498.** Which class of ERCOT's batteries (under 2 hours, 2 to 4 hours, 4 hours and over) took in the most revenue per MW from February to August 2026? (`ercot_storage_rt_monthly`)
- **q1499.** How many of the coal-burning boilers in EIA-860's list for 2025 went into service before 1970, and which state has the most of them? (`eia860_boilers`)
- **q1500.** In how many states did a single utility serve half or more of the homes in 2025, against 2015? (`eia861_utility_sales`)
