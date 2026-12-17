# Chain 920, Part BQ: twenty questions (q1321 to q1340), written before any table was opened for them (17 December 2026, about 04:45 UTC)

The next twenty, in the way of Parts A to BP: questions a reader of December, the holidays and the turn of the year might ask. Each was written down before any of its tables was opened for this part.

**Which tables.**
- Each table is public in `docs/licenses.md` (its verdict column, read for every table before it was chosen: Part BP found three tables chosen whose verdicts were unsettled, and had to refuse them).
- No table's data was read for this part before this file was committed. What was read:
  - `coverage.csv`'s spans;
  - each public table's count of earlier questions, and every earlier question on each table chosen.
- None of the twenty tables was read for Parts BO or BP.
- Tables the ERW computes from forecasts or models, its own indexes of attention, and its internal lists are left out.
- Dropped on their span or their past: regional gasoline (q106, q293 and q1266 already ask it); reactors below full power (q866); Canada's provinces (no earlier question, but the table's newest month is July and Part BO's q1295 met the same).

**Each question names its span.** The span comes from the newest year, month, week or day that `coverage.csv` gives for its table (round Y48's lesson). Two tables hold one year only (DOE's LEAD data, 2022; EIA's household survey, 2020): their questions ask that year alone and say so.

**Checked against the 1,320 questions before them,** by table and by subject words (energy burden, heat with electricity, smart meter, hours without power, charging, than coal, access). Near ones, and how these differ: q1265 (the utility whose hours without power rose most; here, states over a line); q1228 (the kind of event that cut power to most customers; here, states with a large event); q1169 (the size of a home solar system; here, its price by state); q965 (the state that added the most gas, 2026 against 2025; here, states against 2019); q1196 (the world's share with electricity; here, countries under half); q1232 (the EU country whose smallest businesses paid most; here, countries over a line, mid-sized businesses); q1092 (the EU country that added the most charging points; here, countries over a line).

**Round Y66's lessons, applied to the choice:**
- **Counts of states or countries, with the list behind each:** every question asks "in how many", so a reader finds their own state or country in the answer.
- **A bill in dollars reaches the outsider where a price a kilowatt-hour does not:** the home questions ask about what a home spends, uses, or goes without, not a unit price.
- **Parts add up:** where a question splits a count, the answer gives every part.
- **No century baseline:** no weather question.

## BQ1. The home, state by state

- **q1321.** In how many states did low-income homes spend more than a tenth of their income on energy in 2022, in the Department of Energy's LEAD data? (`doe_lead_energy_burden`)
- **q1322.** In how many states did most homes heat with electricity in 2020, in EIA's household energy survey, against natural gas? (`eia_recs_households`)
- **q1323.** In how many states did the number of homes with natural gas service fall from 2014 to 2024? (`eia_gas_consumers_state_annual`)
- **q1324.** In how many states were most homes' electricity meters smart meters in 2024, against 2016? (`eia_meters_state_annual`)
- **q1325.** In how many states did homes use less energy in 2024 than in 2004? (`eia_seds_residential_annual`)
- **q1326.** In how many states did the average customer go without power for more than eight hours in 2025, counting major storms, against 2015? (`eia861_utility_reliability`)
- **q1327.** In how many states did a single electric emergency cut power to 50,000 customers or more in 2025, against 2016? (`doe_oe417_events`)
- **q1328.** In how many states did a home solar system cost less than $4 a watt to install in 2024, against 2014? (`lbnl_tracking_the_sun`)

## BQ2. Power and fuel, state by state

- **q1329.** In how many states did wind and solar make more than half of the electricity from January to September 2026, against the same months of 2019? (`eia_state_generation_monthly`)
- **q1330.** In how many states did power plants put out less carbon dioxide in 2024 than in 2005? (`eia_power_co2_state_annual`)
- **q1331.** In how many states were 1 GW or more of batteries in service in EIA's list of October 2026, against the end of 2020? (`eia860_storage_generators`)
- **q1332.** In how many states do 1,000 wind turbines or more stand, in the US wind turbine database of October 2026, against those standing at the end of 2010? (`uswtdb_wind_turbines`)
- **q1333.** In how many states did oil wells produce more crude oil from January to July 2026 than in the same months of 2019? (`eia_crude_production_state_monthly`)
- **q1334.** In how many states did wells produce more natural gas from January to July 2026 than in the same months of 2019? (`eia_gas_production_state_monthly`)
- **q1335.** In how many states did utilities' energy efficiency programmes save 1% or more of their electricity sales in 2024, against 2014? (`eia_energy_efficiency_state_annual`)
- **q1336.** In how many states were there 1,000 or more public charging stations for electric cars in 2025, against 2020? (`afdc_station_counts_annual`)

## BQ3. The world at the year's end

- **q1337.** In how many countries did the sun make more electricity than coal in 2024, against 2015? (`eia_world_electricity_annual`)
- **q1338.** In how many countries did fewer than half of the people have electricity in 2024, against 2000? (`wb_electricity_access_annual`)
- **q1339.** In how many European Union countries did mid-sized businesses pay more than 20 euro cents for a kilowatt-hour in 2025, against 2021? (`eurostat_nonhousehold_bands_annual`)
- **q1340.** In how many European Union countries were there 10,000 or more public charging points for electric cars in 2025, against 2020? (`eurostat_ev_recharging_annual`)
