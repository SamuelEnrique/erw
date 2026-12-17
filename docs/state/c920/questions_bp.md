# Chain 920, Part BP: twenty questions (q1301 to q1320), written before any table was opened for them (17 December 2026, about 04:20 UTC)

The next twenty, in the way of Parts A to BO: questions a reader of December, the holidays and the turn of the year might ask. Each was written down before any of its tables was opened for this part.

**Which tables.**
- Each table is public in `docs/licenses.md` (its verdict column).
- No table's data was read for this part before this file was committed. What was read:
  - `coverage.csv`'s spans and row counts;
  - each public table's count of earlier questions, and every earlier question on each table chosen (round Y65's lesson: q266 was missed when only the newest six were listed).
- Two tables were read for Part BO (`noaa_climdiv_state_monthly`, `eurostat_electricity_monthly`), so their columns were known; their questions here ask what Part BO did not.
- Tables the ERW computes from forecasts or models, its own indexes of attention, and its internal lists are left out. One derived table is used (`scarcity_hours_by_grid`, prices the ERW counts from the grids' own).
- One table first chosen was dropped on its span: Eurostat's gas imports by origin end in 2020.

**Each question names its span.** The span comes from the newest year, month, week or day that `coverage.csv` gives for its table (round Y48's lesson).

**Checked against the 1,300 questions before them,** by table (every earlier question on it) and by subject words (20 cents, than coal, than wind, euro, regional gasoline, West Coast, New York City, propane, businesses, century). Dropped before writing: regional gasoline (q106, q293), the first half of December by region (q909), Europe's gas from Russia (q433), homes against businesses by state (q203), the age of hydropower dams (q396).

**Round Y65's lessons, applied to the choice:**
- **Counts of states or countries, with the list behind each:** seventeen of the twenty ask "in how many" or "at how many" states, countries or hubs, so a reader finds her own state or country in the answer and no post names one state.
- **A level is checked against its run:** each count question asks for a base year, and the answers carry every year between.
- **Dollars as paid draw "inflation":** the price questions ask for a count over a line, not a seven-year percentage.
- **A long baseline:** the weather questions ask against NOAA's 20th-century average, not the 27 years the table holds.

## BP1. The home's bills, state by state

- **q1301.** In how many states did homes pay $20 or more for a thousand cubic feet of natural gas from January to July 2026, against the same months of 2019? (`eia_gas_prices_state_monthly`)
- **q1302.** In how many of the 48 contiguous states was the average home's electricity bill $150 a month or more from January to September 2026, against the same months of 2019? (`eia_retail_sales_monthly eia_retail_electricity_prices`)
- **q1303.** How many of America's utilities serving 100,000 homes or more charged homes 25 cents or more for a kilowatt-hour from January to July 2026, against the same months of 2019? (`eia861m_utility_sales_monthly`)
- **q1304.** In how many states did businesses pay 15 cents or more for a kilowatt-hour in September 2026, against September 2019? (`eia_retail_electricity_prices`)
- **q1305.** In how many states did homes burn more natural gas from January to July 2026 than in the same months of 2019? (`eia_gas_consumption_state_monthly`)

## BP2. The weather and the car

- **q1306.** In how many of the 48 contiguous states were January to September 2026 warmer than NOAA's 20th-century average for those months, and by how much across the lower 48? (`noaa_climdiv_state_monthly`)
- **q1307.** In how many of the 48 contiguous states were January to September 2026 drier than NOAA's 20th-century average for those months? (`noaa_climdiv_state_monthly`)
- **q1308.** In how many states was at least one registered vehicle in fifty battery-electric in 2025, against 2020? (`afdc_vehicle_registrations_annual`)
- **q1309.** At how many of New York City's busiest hours from 1 to 11 December of each year from 2019 did the city use more electricity than at its busiest hour of 1 to 11 December 2026? (`nyiso_zone_load_hourly`)
- **q1310.** For how many hours from 1 January to 22 October 2026 did Ontario use more than 20,000 MW, against the same days of 2025? (`ieso_ontario_demand_hourly`)

## BP3. Plants, state by state

- **q1311.** In how many states was wind or solar the largest kind of generating capacity in 2024, against 2014? (`eia_state_capacity_annual`)
- **q1312.** In how many states are batteries the largest kind of capacity planned to start running in 2027, in EIA's list of September 2026? (`generator_pipeline_by_grid`)
- **q1313.** In how many states did homes have more than 1 GW of net-metered solar in 2024, against 2019? (`eia_net_metering_state_annual`)
- **q1314.** In how many states was coal mined in 2024, against 2001, and which states stopped? (`eia_coal_production_annual`)

## BP4. Prices and the world at the year's end

- **q1315.** At how many of the grid hubs held did day-ahead power average more than $50 a MWh from 1 to 14 December 2026, against 1 to 14 November 2026? (`iso_dam_hub_prices`)
- **q1316.** Which grid's prices spent the most hours in scarcity from January to November 2026, against the same months of 2024 and 2025? (`scarcity_hours_by_grid`)
- **q1317.** In how many countries did the sun make more electricity than coal in 2025, against 2019? (`owid_ember_electricity_annual`)
- **q1318.** In how many European Union countries did homes pay 30 euro cents or more for a kilowatt-hour in 2024, against 2019? (`eurostat_household_electricity_annual`)
- **q1319.** In how many European Union countries did the sun make more electricity than the wind from January to August 2026, against the same months of 2019? (`eurostat_electricity_monthly`)
- **q1320.** In how many European Union countries were electricity imports larger than exports from January to August 2026, against the same months of 2019? (`eurostat_electricity_monthly`)
