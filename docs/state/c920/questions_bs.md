# Chain 920, Part BS: twenty questions (q1361 to q1380), written before any table was opened for them (17 December 2026, about 05:25 UTC)

The next twenty, in the way of Parts A to BR: questions a reader of December, the holidays and the turn of the year might ask. Each was written down before any of its tables was opened for this part.

**Which tables.**
- Each table is public in `docs/licenses.md` (its verdict column, read for every table before it was chosen).
- Spans come from `coverage.csv` and the earlier parts' explore outputs (`runs/c920/explore_*.out`), not from the tables. No table's data was read before this file was committed.
- Tables the ERW computes from forecasts or models, its own indexes of attention, its internal lists, and tables whose facts were extracted by a model from news (`large_load_public`) are left out.

**Each question names its span.** The span comes from the newest year, month, week or day that `coverage.csv` gives: the retail electricity prices to September 2026, homes' gas prices to July 2026, the regional fuel prices to the week of 7 December 2026, EIA-930's daily demand to 13 December 2026, the reliability reports 2015 to 2025, the state climate months to September 2026, the reactor days to 11 December 2026, the vehicle registrations to 2025, the world tables to 2025.

**Checked against the 1,360 questions before them by subject words, in every part.** Dropped before writing: which state's gas price rose most in a year (q1002), homes' gas at $20 (q1301), the West Coast against the Gulf (q293), Christmas Day's flows between grids (q741, q761), the forecast for Christmas Day (q769), the outage states over eight hours (q1326, H1), solar over coal by country (q1317, q1337), wind turbines by state (q1332), large loads by state (q1231, and the table is model-extracted).

**Round Y68's lessons, applied to the choice:**
- **A price line against a year before, or against a past peak, rather than a fixed nominal line over seven years:** q1361 to q1365 compare with a year before or with 2022 and 2023, so inflation does little of the work.
- **Days are days, not hours:** the holiday questions count days and say so.
- **Margins against padded counts:** the utility question counts only utilities of 100,000 customers or more.
- **Words the outsider can hold:** dollars a gallon, cents a kilowatt-hour, a full day without power, Christmas Day.
- **Say when DC is counted:** every state count says "states and DC" where DC is held.

## BS1. What homes pay, against a year before

- **q1361.** In how many states (DC counted) did homes pay a tenth or more for a kilowatt-hour of electricity in September 2026 than in September 2025? (`eia_retail_electricity_prices`)
- **q1362.** In how many states did homes pay more for natural gas from January to July 2026 than in the same months of 2022, the year of the last price spike? (`eia_gas_prices_state_monthly`)
- **q1363.** In how many states (DC counted) did homes pay less for a kilowatt-hour of electricity in September 2026 than in September 2023, in dollars as paid? (`eia_retail_electricity_prices`)
- **q1364.** In how many of EIA's regions did a gallon of regular gasoline cost less in the week of 7 December 2026 than in the same week of 2025? (`eia_regional_retail_fuel_prices`)
- **q1365.** In how many weeks of 2026 to 7 December did a gallon of regular gasoline cost Americans less than $3, against the same weeks of 2025? (`eia_regional_retail_fuel_prices`)

## BS2. The holidays and the winter on the grid

- **q1366.** At how many of the grid operators EIA reports was Christmas Day the least-used day of December, in each year from 2019 to 2025? (`eia930_daily_demand`)
- **q1367.** At how many of the grid operators EIA reports was Thanksgiving Day 2026 the least-used day of November 2026, against Thanksgiving 2025? (`eia930_daily_demand`)
- **q1368.** At how many of the grid operators EIA reports was the busiest day of the winter of 2025 to 2026 (December to February) busier than the busiest day of the summer of 2025 (June to August)? (`eia930_daily_demand`)

## BS3. Power cuts

- **q1369.** At how many utilities with 100,000 customers or more did the average customer go without power for a full day (24 hours) or more in 2024, counting major storms, against 2025? (`eia861_utility_reliability`)
- **q1370.** In how many states did the average customer lose power more than twice in 2025, counting major storms, against 2015? (`eia861_utility_reliability`)

## BS4. The weather

- **q1371.** In how many of the 48 contiguous states were January to September 2026 warmer than the 20th-century average of those months, against the same months of 2019? (`noaa_climdiv_state_monthly`)
- **q1372.** In how many of the 48 contiguous states did homes need more cooling from 1 January to 21 October 2026 than in the same days of 2025? (`noaa_cpc_degree_days_daily`)

## BS5. Plants, reactors and cars

- **q1373.** In how many states did at least one new wind turbine enter service in 2025, against 2015, in the US wind turbine database of October 2026? (`uswtdb_wind_turbines`)
- **q1374.** In how many states is there a solar farm of 100 MW or more in the US solar facilities database of October 2026, against those in service by the end of 2019? (`uspvdb_solar_facilities`)
- **q1375.** On how many days from 1 January to 11 December 2026 were 10 or more of America's reactors at zero power, against the same days of 2025? (`nrc_reactor_status`)
- **q1376.** In how many states (DC counted) did the number of fully electric cars registered at least triple from 2020 to 2025? (`afdc_vehicle_registrations_annual`)
- **q1377.** In how many states were batteries the largest part, by megawatts, of the generators that began operating from January to October 2026, in EIA's list of October 2026? (`eia860m_operating_generators`)

## BS6. The world

- **q1378.** Of the countries that made 10 TWh of electricity or more, in how many did coal make less than a tenth of it in 2025, against 2015? (`owid_ember_electricity_annual`)
- **q1379.** Of the countries that made 10 TWh of electricity or more, in how many did hydropower make half or more of it in 2025, against 2015? (`owid_ember_electricity_annual`)
- **q1380.** In how many European Union countries did homes use less electricity in 2024 than in 2010? (`eurostat_household_electricity_annual`)
