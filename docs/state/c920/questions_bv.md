# Chain 920, Part BV: twenty questions (q1421 to q1440), written before any table's figures were opened for them (17 December 2026, about 07:00 UTC)

The next twenty, in the way of Parts A to BU: questions a reader of December, the holidays and the turn of the year might ask. Each was written down before any of its tables' figures was opened for this part.

**Which tables.**
- Each table is public in `docs/licenses.md` (its "ERW verdict" column, read for every table here before it was chosen).
- Most had answered one question in an earlier part (`runs/c920/lowuse_bv.out` lists the public tables used once or never); four are fresh to mid-December and answer for the year's last weeks. Tables the ERW computes from forecasts or models, its own indexes, its internal lists, and tables a model extracted from news are left out.
- Subjects were checked against every earlier question's title (`runs/c920/all_q_titles.txt`): Christmas and New Year on the grid (59 questions), weekly gas storage, the furthest-off forecast day, gasoline by region, time-of-use homes and the delivered price of coal are asked already and are not asked again.

**Each table's variables, entities and span were listed before a question was written** (`runs/c920/vars_bv.py`, names only, no values; Round Y71's lesson: the span read from the table itself as well as from coverage):
- `eurostat_electricity_trade_annual`: imports and exports of electricity by partner (TOTAL every partner), 39 European countries and the EU aggregates, 2010 to 2024, MWh.
- `eurostat_fossil_share_annual`: the share of fossil fuels in gross available energy, 39 areas, 1990 to 2024, percent.
- `eurostat_hard_coal_imports_annual`: hard coal imports by partner (TOTAL every partner), 2010 to 2024, tonnes.
- `eurostat_electricity_capacity_annual`: net capacity by fuel group (SIEC codes: CF combustible fuels, RA420 solar photovoltaic among them) and operator (TOTAL among them), 1990 to 2024, MW.
- `eurostat_electrification_rate_annual`: electricity's share of final energy consumption (FC_E) and of each sector's, 1990 to 2023, percent.
- `eurostat_industry_electricity_annual`: industry's electricity use by NACE activity, 34 areas, 2017 to 2024, MWh; zeros for unreported splits not written.
- `eia_state_source_disposition_annual`: each state's supply and disposition of electricity, net_interstate_trade among 21 lines, 1990 to 2024, MWh.
- `eia_seds_industrial_annual`: the industrial sector's consumption by source, expenditures and average price (TEICD, all energy, USD a million Btu), by state, 1990 to 2024.
- `eia_coal_prices_annual`: the average sales price of coal by producing state or region and market type (open market, captive, total), 2001 to 2024, USD a short ton; withheld figures have no row.
- `eia_state_to_state_capacity`: each pipeline's capacity at each state border it crosses (states, Canada's provinces and Mexico among the ends), 1990 to 2025, bcf a day.
- `eia861_short_form`: the small utilities filing EIA's short form, their sales, revenue and customers, and whether they offer net metering, demand-side programs or time-based rates, 2015 to 2025 (no 2019 file).
- `interconnection_agreements_by_grid`: projects and MW with a signed interconnection agreement, by grid (seven ISOs, the West, the Southeast, the US) and fuel, by year of agreement to 2025.
- `desnz_regional_renewable_capacity_annual`: renewable capacity at 31 December by UK region and nation and technology, 2003 to 2025, MW.
- `statcan_energy_balance_annual`: Canada's supply and demand of energy by province, fuel and line (residential among 46), 1995 to 2024, MWh.
- `region_weather_hourly`: each EIA region's temperature by hour, its stations weighted by county population, July 2018 to 7 November 2026.
- `eia930_daily_demand`: each balancing authority's and region's demand by day, 2019 to 15 December 2026, MWh.
- `eia930_forecast_error_daily`: each balancing authority's and region's day-ahead demand forecast against the demand that came, the day's mean absolute miss in percent, July 2018 to 14 December 2026.
- `eia930_region_fuel_hourly`: each region's net generation by source (coal, gas, nuclear, wind, solar, hydro, storage, other), July 2018 to 16 December 2026, MW.

**Each question names its span**, from the newest year, month or day each table gives (above).

## BV1. Europe's energy, the newest year

- **q1421.** In how many of the 27 European Union countries did imports of electricity exceed exports in 2024, against 2014? (`eurostat_electricity_trade_annual`)
- **q1422.** In how many of the 27 European Union countries were fossil fuels less than half of the energy available in 2024, against 2014 and 1994? (`eurostat_fossil_share_annual`)
- **q1423.** In how many European Union countries did hard coal from the United States make up a tenth or more of hard coal imports in 2024, against 2014? (`eurostat_hard_coal_imports_annual`)
- **q1424.** In how many European Union countries did any hard coal arrive from Russia in 2024, against 2021? (`eurostat_hard_coal_imports_annual`)
- **q1425.** In how many European Union countries was solar capacity larger than the capacity of fuel-burning power plants in 2024, against 2019? (`eurostat_electricity_capacity_annual`)
- **q1426.** In how many European Union countries was electricity a quarter or more of all the energy end users consumed in 2023, against 2013? (`eurostat_electrification_rate_annual`)
- **q1427.** In how many European Union countries did industry use less electricity in 2024 than in 2019? (`eurostat_industry_electricity_annual`)

## BV2. America's states, the newest year

- **q1428.** In how many states did more electricity come in from other states than go out to them in 2024, against 2014 and 2004? (`eia_state_source_disposition_annual`)
- **q1429.** In how many states did industry pay more for its energy, per million Btu, in 2024 than in 2014, and than in 2022? (`eia_seds_industrial_annual`)
- **q1430.** In how many coal-producing states was coal's average sales price higher in 2024 than in 2014? (`eia_coal_prices_annual`)
- **q1431.** Into how many states could more natural gas flow by pipeline from other states in 2025 than in 2015? (`eia_state_to_state_capacity`)
- **q1432.** At how many border crossings could natural gas flow by pipeline from the United States into Mexico in 2025, against 2015, and with how much capacity? (`eia_state_to_state_capacity`)
- **q1433.** Of the small utilities filing EIA's short form, how many offered a time-based rate in 2025, against 2015? (`eia861_short_form`)
- **q1434.** In how many of America's grids did batteries sign more megawatts of interconnection agreements in 2025 than solar did, against 2020? (`interconnection_agreements_by_grid`)

## BV3. Neighbours

- **q1435.** In how many of the UK's regions and nations did renewable capacity at least double from the end of 2015 to the end of 2025? (`desnz_regional_renewable_capacity_annual`)
- **q1436.** In how many of Canada's provinces did homes use less natural gas in 2024 than in 2014? (`statcan_energy_balance_annual`)

## BV4. The grid this autumn and this December

- **q1437.** In how many of EIA's 13 regions was October 2026 warmer than every October from 2018 to 2025? (`region_weather_hourly`)
- **q1438.** In how many of EIA's 13 regions was electricity demand from 1 to 14 December 2026 higher than in the same days of 2025, and of 2019? (`eia930_daily_demand`)
- **q1439.** In how many of EIA's 13 regions did the day-ahead demand forecast miss by 5% or more on at least one day from 1 to 14 December 2026, against the same days of 2025? (`eia930_forecast_error_daily`)
- **q1440.** In how many of EIA's 13 regions did wind make more electricity than coal from 1 to 15 December 2026, against the same days of 2019? (`eia930_region_fuel_hourly`)
