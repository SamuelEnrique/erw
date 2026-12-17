# Chain 920, Part BX: twenty questions (q1461 to q1480), written before any table's figures were opened for them (17 December 2026, about 07:45 UTC)

The next twenty, in the way of Parts A to BW: questions a reader of December, the holidays and the turn of the year might ask. Each was written down before any of its tables' figures was opened for this part.

**Which tables.**
- Each table is public in `docs/licenses.md` (its "ERW verdict" column, read for every table here before it was chosen).
- Eight are fresh to mid-December and had answered at most two questions (`warehouse/metadata/coverage.csv`'s newest timestamps, counted against every earlier part's questions); the rest had answered one question or none (`runs/c920/lowuse_bv.out`). Tables the ERW computes from forecasts or models, its own indexes, its internal lists, rolling windows of two days, and tables a model extracted from news are left out.
- Subjects were checked against every earlier question's title (`runs/c920/all_q_titles.txt`): nuclear capacity out of service (q1044, q1226), each grid's peak against its capacity (q603), the fastest-growing metro area (q756), the month SPP held back the most wind in 2026 (q929) and generators retired in 2025 and 2026 (Y77) are asked already and are not asked again.
- Round Y73's near miss is retested by a question of its own (q1467): California's battery output set beside the batteries in service.

**Each table's variables, entities and span were listed before a question was written** (`runs/c920/vars_bw.py`, `vars_bx1.out` and `vars_bx2.out`, names only; two tables print a few sample values in their descriptive columns, and no question asks for those):
- `ercot_hub_prices_daily`: each ERCOT hub's daily day-ahead and real-time prices (mean, peak, off-peak, highs, lows, hours below zero and above $200), 2015 to 16 December 2026.
- `caiso_fuel_supply`: California's grid supply by source each hour (imports, natural gas, batteries, solar, wind and others), 1 June 2025 to 16 December 2026, MW.
- `spp_curtailment_daily`: wind and solar curtailed in SPP's areas by day, March 2014 to 15 December 2026, MWh.
- `storage_daily_cycle`: batteries' energy charged and discharged each day and the peak hours, ERCOT, ISO-NE, MISO, SPP, CAISO and the lower 48, November 2024 to 15 December 2026.
- `generation_outages_hourly`: generation out of service each hour as SPP and CAISO publish it, by fuel and by forced or planned, October 2016 to 17 December 2026, MW.
- `weather_obs_hourly`: the temperature and wind each hour at one airport per ISO (Boston, Dallas-Fort Worth, Los Angeles, LaGuardia, Oklahoma City, Indianapolis, Philadelphia), 21 September to 16 December 2026.
- `storage_capacity`: every battery generator in EIA-860M's newest list, operating, planned or retired, with its state, balancing authority, nameplate MW and operating year.
- `node_basis_daily`: each ERCOT settlement point's daily mean price against the hub average, with its resource class (solar, wind, storage, gas and others); real time 28 September to 15 December 2026.
- `subregion_demand_growth`: each EIA-930 sub-region's average and peak demand a year, 2019 to 2026, with the hours used.
- `iso_queue_snapshot_summary`: CAISO's, ERCOT's and SPP's interconnection queues: MW entered, completed and withdrawn by year, from their own snapshots of October 2026.
- `interconnection_durations_summary`: Berkeley Lab's months from interconnection request to operation by grid and year of operation, to 2025.
- `epa_avert_co2_rates_annual`: EPA AVERT's CO2 avoided per MWh by region, year and resource (utility solar, onshore wind, efficiency and others), 2017 to 2023.
- `epa_avert_marginal_co2_hourly`: the marginal CO2 rate of each hour of 2023, Texas and California.
- `eia_coal_distribution_quarterly`: coal shipped within the US by origin, destination state, consuming sector and mode, the quarters of 2024, short tons.
- `census_cbp_construction_annual`: employment, payroll and establishments of nonresidential building construction (NAICS 2362) and specialty trade contractors (238) by state, 2012 to 2023.
- `lbnl_hybrid_ppa_prices`: Berkeley Lab's solar-plus-battery PPAs, one row each, with the battery's adder to the price and the dates signed.
- `doe_grip_selections`: the projects DOE selected in the first two rounds of its Grid Resilience and Innovation Partnerships, with federal dollars and states.
- `eia_coal_price_rank_annual`: the average sales price of coal by state or region and rank (bituminous, subbituminous, lignite, anthracite, total), 2001 to 2024, USD a short ton.

**Each question names its span**, from the newest year, month or day each table gives (above).

## BX1. December so far

- **q1461.** What did day-ahead power cost on average at ERCOT's hub average from 1 to 15 December 2026, against the same days of each year from 2015? (`ercot_hub_prices_daily`)
- **q1462.** How much of California's grid supply came from imports from 1 to 15 December 2026, against the same days of 2025? (`caiso_fuel_supply`)
- **q1463.** How much wind power did SPP's grid curtail from 1 to 14 December 2026, against the same days of each year from 2014? (`spp_curtailment_daily`)
- **q1464.** How much energy did ERCOT's batteries discharge from 1 to 14 December 2026, against the same days of 2024 and 2025? (`storage_daily_cycle`)
- **q1465.** How much generation was out of service on average in SPP and in CAISO from 1 to 15 December 2026, against the same days of each year held? (`generation_outages_hourly`)
- **q1466.** Which of the seven airports had the coldest hour from 1 to 15 December 2026, and how many hours did each spend below freezing? (`weather_obs_hourly`)
- **q1467.** How many MW of batteries were operating in CAISO's area in EIA-860M's newest list, against those operating by the end of 2024 and of 2025? (`storage_capacity`)
- **q1468.** Which kind of ERCOT resource, solar, wind, storage or gas, earned the lowest real-time price against the hub average from 28 September to 15 December 2026? (`node_basis_daily`)

## BX2. America's grid over the years

- **q1469.** In how many of EIA's sub-regions did average demand grow 10% or more from 2019 to 2025, and which grew the most? (`subregion_demand_growth`)
- **q1470.** In which year did the most MW withdraw from the CAISO, ERCOT and SPP queues, and how much withdrew in 2025? (`iso_queue_snapshot_summary`)
- **q1471.** How many months did projects that began operating in 2025 take from interconnection request to operation, against those of 2015, grid by grid? (`interconnection_durations_summary`)
- **q1472.** In which region did utility-scale solar avoid the most CO2 per MWh in 2023, against 2017? (`epa_avert_co2_rates_annual`)
- **q1473.** In which hour of the day was the marginal CO2 rate lowest in 2023, in Texas and in California? (`epa_avert_marginal_co2_hourly`)
- **q1474.** What share of the coal shipped to America's power plants in 2024 went by railroad, and which origin shipped the most? (`eia_coal_distribution_quarterly`)
- **q1475.** In how many states did employment in nonresidential building construction grow 25% or more from 2012 to 2023, and where the most? (`census_cbp_construction_annual`)
- **q1476.** What did the battery add, per MWh of solar, to the price of solar-plus-battery PPAs signed from 2022, against those signed before? (`lbnl_hybrid_ppa_prices`)
- **q1477.** On how many hours from June to November 2026 did batteries supply more of California's grid than natural gas, against the same months of 2025? (`caiso_fuel_supply`)
- **q1478.** Which states got the most federal money in DOE's first two rounds of grid resilience and innovation grants, and how much in all? (`doe_grip_selections`)
- **q1479.** How did the price of lignite, subbituminous and bituminous coal change from 2014 to 2024? (`eia_coal_price_rank_annual`)
- **q1480.** On how many days from 1 to 15 December 2026 did America's batteries (the lower 48) discharge more than on any day of the same span of 2025? (`storage_daily_cycle`)
