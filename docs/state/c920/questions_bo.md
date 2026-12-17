# Chain 920, Part BO: twenty questions (q1281 to q1300), written before any table was opened for them (17 December 2026, about 03:47 UTC)

The next twenty, in the way of Parts A to BN: questions a reader of December, the holidays and the turn of the year might ask. Each was written down before any of its tables was opened.

**Which tables.**
- Each table is public in `docs/licenses.md` (its verdict column).
- No table's data was read before this file was committed. What was read:
  - `coverage.csv`'s spans and row counts;
  - `runs/c920/least_used_bo.out`: each public table's count of earlier questions, Part BN's included.
- Tables the ERW computes from forecasts or models, its own indexes of attention, and its internal lists are left out.
- Every table below runs into 2025 or 2026.

**Each question names its span.** The span comes from the newest year, month, week or day that `coverage.csv` gives for its table (round Y48's lesson).

**Checked against the 1,280 questions before them,** by table and by subject words (average home, heating oil, distillate, Mexico, Powell, Canada's crude, Ontario, pairs of grids, weather zones, regular gasoline, cleaner, allowance, Peru, Europe's crude, Switzerland, longest, the evening and the rest), in `runs/c920/all_q_from_csv.txt`. Each question below takes an angle its table's earlier questions did not. Four first drafts were dropped as near repeats before this file: Lake Powell (q401, q1062), the reactor out longest (q924), the coldest hour of December (q840) and the pair of grids trading most (q480, q829).

**Round Y64's lessons, applied to the choice:**
- Ten of the twenty are about the reader's own home, bill, car or weather, counted for the whole country or for every state (BO1 and BO2): round Y64's outsider stopped for her own bill or state, not for another state's.
- A question about a home's use or price asks for the whole country or for every state, so no reader's state is left out.

## BO1. The home in winter

- **q1281.** In how many states did the average home use more electricity from January to September 2026 than in the same months of 2019, and where did use per home rise the most? (`eia_retail_sales_monthly`)
- **q1282.** In how many states did a kilowatt-hour cost homes 20 cents or more in September 2026, against September 2019? (`eia_retail_electricity_prices`)
- **q1283.** In the week of 19 October 2026, did a gallon of heating oil cost homes more or less than a gallon of diesel cost drivers, and how has that gap moved since 2012? (`eia_heating_fuel_prices_weekly eia_retail_fuel_prices`)
- **q1284.** How much energy did American homes use from January to August 2026, against the same months of each year from 2015? (`eia_sector_energy_consumption_monthly`)
- **q1285.** How much natural gas did American homes burn from January to July 2026, against the same months of each year from 2001? (`eia_gas_consumption_state_monthly`)

## BO2. The season, the car and the weather

- **q1286.** Of the American utilities serving 500,000 homes or more, whose homes used the most electricity each in July 2026, and whose the least? (`eia861m_utility_sales_monthly`)
- **q1287.** In how many states were January to September 2026 warmer than the same months of every year held? (`noaa_climdiv_state_monthly`)
- **q1288.** Which city's area used the most more electricity at 6 pm on 1 to 14 December 2026 than at 6 pm on 1 to 14 November 2026? (`eia930_subba_demand_hourly`)
- **q1289.** How many hybrid cars (not plug-in) were registered in America in 2025, against 2020, and against battery-electric cars? (`afdc_vehicle_registrations_annual`)
- **q1290.** Which American grid has the most power plants planned to start running in 2027, in EIA's list of September 2026, and of which kind? (`generator_pipeline_by_grid`)

## BO3. Plants, fuel and money

- **q1291.** How much crude oil did the US import from Mexico from January to September 2026, against the same months of each year held? (`eia_crude_imports_by_country`)
- **q1292.** Which American basin's oil output fell the most from January to September 2026, against the same months of 2025? (`eia_basin_production_monthly`)
- **q1293.** How much natural gas did the US take from Canada by pipeline from January to September 2026, against what it sent to Canada, and against the same months of 2019? (`eia_gas_trade_monthly`)
- **q1294.** What did a California carbon allowance sell for at the November 2026 auction, against the November auction of each year from 2019? (`carb_auction_allowance_prices`)
- **q1295.** How much crude oil did Canada export from January to August 2026, against the same months of 2019? (`statcan_oil_gas_supply_monthly`)

## BO4. Grids at home and abroad

- **q1296.** Which American grid's own generation grew the most from January to September 2026, against the same months of 2019? (`ba_supply_monthly`)
- **q1297.** How much electricity did Germany import, net, from January to September 2026, against the same months of each year held? (`smard_germany_monthly`)
- **q1298.** How much electricity did Spain send to its neighbours, net, from January to September 2026, against the same months of each year from 2020? (`ree_spain_balance_monthly`)
- **q1299.** Which European Union country made the most more electricity from nuclear from January to August 2026, against the same months of 2025? (`eurostat_electricity_monthly`)
- **q1300.** How much of Ontario's electricity came from wind from 1 January to 22 October 2026, against the same days of each year from 2020? (`ieso_generation_fuel_hourly`)
