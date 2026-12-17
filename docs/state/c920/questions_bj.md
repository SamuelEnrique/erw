# Chain 920, Part BJ: twenty questions (q1181 to q1200), written before any table was opened for them (17 December 2026, about 02:10 UTC)

The next twenty, in the way of Parts A to BI: questions a reader of December, the holidays and the turn of the year might ask. Each was written down before any of its tables was opened.

**Which tables.**
- Each table is public in `docs/licenses.md` (its verdict column).
- No table's data was read before this file was committed. What was read:
  - `coverage.csv`'s spans and row counts;
  - `runs/c920/least_used_bj.out`: each public table's count of earlier questions, Part BI's included.
- Tables the ERW computes from forecasts or models, its own indexes of attention, and its internal lists are left out.
- Every table below was asked once before.

**Each question names its span.** The span comes from the newest year, quarter or month that `coverage.csv` gives for its table (round Y48's lesson).

**Checked against the 1,180 questions before them,** by subject and by table (round Y51's lesson). The sources were `runs/c920/all_q_from_csv.txt` and `all_q_titles.txt`, searched by each table's name. Each question below takes an angle its table's earlier question did not.

| Question | Subject | The earlier question it differs from |
|---|---|---|
| q1181 | December 2025's cold in each grid's area, against the Decembers before | q682 asked the coldest hour of last winter |
| q1182 | the fuel a gas peaker burns for a kWh, against a combined-cycle plant | q417 asked all plants against twenty years ago |
| q1183 | gas combined-cycle plants against coal plants, how hard each ran | q284 asked nuclear at full power |
| q1184 | what it costs to run a nuclear plant, fuel apart | q499 asked the fuel cost |
| q1185 | Britain's pumped storage, what it put back against what it took | q594 asked batteries' growth |
| q1186 | homes whose meter is still read by hand | q113 asked the share with a smart meter |
| q1187 | the electricity utilities' efficiency programs saved, and its cost a MWh | q349 asked the spending a home |
| q1188 | new homes permitted, and how many in large buildings | q350 asked where they are built |
| q1189 | homes buying from a company other than their utility, against 2020 | q717 asked the states |
| q1190 | California's electricity from coal, against 2009 | q671 asked out of state |
| q1191 | America's uranium in the first half of 2026, against earlier first halves | q456 asked the year against the last |
| q1192 | the liquids taken out of natural gas, for each unit processed | q555 asked the states |
| q1193 | coal from surface mines against underground | q487 asked the states |
| q1194 | what it costs a year to run a wind farm | q430 asked the cost to build |
| q1195 | the gas pipelines burn to move gas | q503 asked vehicle fuel |
| q1196 | the people of the world with electricity, against 2000 | q358 asked the countries under half |
| q1197 | the EU's solar added in 2024, and where | q655 asked wind |
| q1198 | Mauritius's electricity use, against 2017 | q618 asked sugar cane |
| q1199 | Oman's electricity to homes, against industry | q617 asked its growth |
| q1200 | which neighbour sends Britain the most power | q508 asked the balance |

## BJ1. Winter and the plants

- **q1181.** In which grid's area was December 2025 colder than the Decembers of 2019 to 2024, by the month's mean temperature, and by how much? (`noaa_grid_weather_hourly`)
- **q1182.** How much more fuel did America's gas turbines (peakers) burn for each kWh in 2025 than its combined-cycle gas plants, against 2015? (`eia_heat_rates_annual`)
- **q1183.** How hard did America's combined-cycle gas plants run in 2025 against its coal plants, and in which year since 2015 did the gap open widest? (`eia_capacity_factors_annual`)
- **q1184.** What did it cost to run and maintain a nuclear plant for each MWh in 2025, fuel apart, against 2015 and against a gas plant? (`eia_power_costs_annual`)
- **q1185.** How much electricity did Britain's pumped storage put back into the grid in 2025, against the electricity it took to pump, and against 1996? (`desnz_uk_storage_annual`)

## BJ2. Homes, bills and supply

- **q1186.** How many American homes still had a meter read by hand in 2025 (neither a smart meter nor an automated one), against 2015? (`eia861_advanced_meters`)
- **q1187.** How much electricity did utilities' efficiency programs save in 2025, against 2015, and what did each MWh saved cost? (`eia861_energy_efficiency`)
- **q1188.** How many new homes were permitted in America in 2025, against 2015, and what share were in buildings of five homes or more? (`census_bps_state_annual`)
- **q1189.** How many American homes bought their electricity from a company other than their utility in 2025, and did that number grow or fall since 2020? (`eia861_delivery_only`)
- **q1190.** How much of California's electricity came from coal in 2025, against 2009? (`cec_total_system_generation_annual`)

## BJ3. Fuel, mines and plants

- **q1191.** How much uranium did America produce in the first half of 2026, against the first halves of 2015 to 2025? (`eia_uranium_production_quarterly`)
- **q1192.** How much natural gas liquid did America's processing plants take out of each unit of gas processed in 2025, against 2015? (`eia_gas_plant_processing_annual`)
- **q1193.** How much of America's coal came from surface mines in 2024, against 2001? (`eia_coal_production_annual`)
- **q1194.** What did it cost a year to run and maintain a wind farm, for each kW, in the newest year held, against 2010? (`lbnl_wind_costs`)
- **q1195.** How much natural gas did America's pipelines burn to move gas in 2025, against 2015? (`eia_gas_other_uses_state_annual`)

## BJ4. Abroad

- **q1196.** What share of the world's people had electricity in 2024, against 2000, and which country gained the most? (`wb_electricity_access_annual`)
- **q1197.** Which EU country added the most solar capacity in 2024, and how much did the EU add, against 2023? (`eurostat_renewable_capacity_annual`)
- **q1198.** How much electricity did Mauritius use in 2025, against 2017, and in which year the least? (`statsmu_mauritius_electricity_annual`)
- **q1199.** How much of Oman's electricity went to homes in 2025, against industry, and against 2023? (`ncsi_oman_electricity_annual`)
- **q1200.** Which of Britain's neighbours sent it the most electricity in 2025, and how did Norway's flow compare with 2022? (`desnz_uk_interconnector_flows_annual`)
