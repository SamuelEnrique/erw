# Chain 920, Part BR: twenty questions (q1341 to q1360), written before any table was opened for them (17 December 2026, about 05:00 UTC)

The next twenty, in the way of Parts A to BQ: questions a reader of December, the holidays and the turn of the year might ask. Each was written down before any of its tables was opened for this part.

**Which tables.**
- Each table is public in `docs/licenses.md` (its verdict column, read for every table before it was chosen).
- Every table was opened in an earlier part, and its variables and their spans were read from those parts' explore outputs (`runs/c920/explore_*.out`), not from the table: round Y67's lesson (four of Part BQ's questions fell on a variable that ended in 2019 or was not held). No table's data was read for this part before this file was committed.
- Tables the ERW computes from forecasts or models, its own indexes of attention, and its internal lists are left out.

**Each question names its span.** The span comes from the newest year, month, week or day that `coverage.csv` and the explore outputs give for its variable.

**Checked against the 1,340 questions before them by subject words, in every part** (round Y67's lesson: Parts A to Z carry no table name in the titles list, and H1 was re-found). Dropped before writing: coal plants by state (q131), propane by state (q1141, q1221), where LNG goes (q432, q1074), the weeks of cheapest gasoline (q161, q181), the lower 48's busiest day (q299: q1341 asks each grid operator instead, and q1342 the year's level, the fault that killed q299).

**Round Y67's lessons, applied to the choice:**
- **Counts of states or countries, with the list behind each;** every question asks "in how many" or "on how many days".
- **A count of countries has a floor:** the world questions count countries that made 10 TWh or more, or name the measure that sets the floor.
- **Weather-moved figures:** one question rests on the weather (q1360), and it asks against both earlier years held.
- **Parts add up:** each answer gives the count held each year beside the count over the line.

## BR1. Electricity use, state by state and grid by grid

- **q1341.** At how many of the grid operators EIA reports was the busiest day from 1 January to 13 December 2026 busier than any day from 2019 to 2025? (`eia930_daily_demand`)
- **q1342.** At how many of the grid operators EIA reports was electricity use from 1 January to 13 December 2026 a tenth or more above the same days of 2019? (`eia930_daily_demand`)
- **q1343.** In how many states did utilities sell a tenth or more electricity from January to September 2026 than in the same months of 2019? (`eia_retail_sales_monthly`)
- **q1344.** In how many states did businesses (shops, offices, data centres and the like) buy more electricity than homes from January to September 2026, against the same months of 2019? (`eia_retail_sales_monthly`)
- **q1345.** In how many states did factories pay 10 cents or more for a kilowatt-hour from January to September 2026, against the same months of 2019? (`eia_retail_electricity_prices`)
- **q1346.** In how many states did the number of homes buying electricity grow by a tenth or more from September 2019 to September 2026? (`eia_retail_sales_monthly`)

## BR2. Plants and cars, state by state

- **q1347.** In how many states was natural gas half or more of power plant capacity in 2024, against 2004? (`eia_state_capacity_annual`)
- **q1348.** In how many states did 100 MW or more of new generators begin operating from January to October 2026, in EIA's list of October 2026? (`eia860m_operating_generators`)
- **q1349.** In how many states are 1 GW or more of generators that began operating before 1970 still in service, in EIA's list of October 2026? (`eia860m_operating_generators`)
- **q1350.** In how many states was solar a tenth or more of power plant capacity in 2024, against 2019? (`eia_state_capacity_annual`)
- **q1351.** In how many states did 100,000 homes or more have net-metered systems (nearly all rooftop solar) in 2024, against 2014? (`eia_net_metering_state_annual`)
- **q1352.** In how many states did plug-in hybrids outnumber fully electric cars in 2025, against 2020? (`afdc_vehicle_registrations_annual`)

## BR3. Fuel and its price

- **q1353.** From how many countries did America import crude oil from January to September 2026, against the same months of 2019? (`eia_crude_imports_by_country`)
- **q1354.** On how many trading days from 1 January to 8 December 2026 did natural gas at Henry Hub cost $4 or more per million Btu, against the same days of 2025? (`eia_fuel_spot_prices`)
- **q1355.** On how many trading days from 1 January to 8 December 2026 did Brent crude cost less than $65 a barrel, against the same days of 2025? (`eia_fuel_spot_prices`)

## BR4. The world, and the weather

- **q1356.** In how many countries did nuclear plants make a fifth or more of the electricity in 2024, against 2004? (`eia_world_electricity_annual`)
- **q1357.** Of the countries that made 10 TWh of electricity or more, in how many did wind and solar together make a quarter or more of it in 2024, against 2015? (`eia_world_electricity_annual`)
- **q1358.** Of the countries that made 10 TWh of electricity or more in 2014, in how many did they make half as much again or more in 2024? (`eia_world_electricity_annual`)
- **q1359.** Of the countries that used 10 TWh of electricity or more, in how many did power's CO2 fall from 2015 to 2025 while the electricity used rose? (`owid_ember_electricity_annual`)
- **q1360.** In how many of the 48 contiguous states did homes need more heating from 1 January to 21 October 2026 than in the same days of 2025, and than in those of 2024? (`noaa_cpc_degree_days_daily`)
