# Chain 920, Part BK: twenty questions (q1201 to q1220), written before any table was opened for them (17 December 2026, about 02:28 UTC)

The next twenty, in the way of Parts A to BJ: questions a reader of December, the holidays and the turn of the year might ask. Each was written down before any of its tables was opened.

**Which tables.**
- Each table is public in `docs/licenses.md` (its verdict column).
- No table's data was read before this file was committed. What was read:
  - `coverage.csv`'s spans and row counts;
  - `runs/c920/least_used_bk.out`: each public table's count of earlier questions, Part BJ's included.
- Tables the ERW computes from forecasts or models, its own indexes of attention, and its internal lists are left out.
- Every table below was asked once before.

**Each question names its span.** The span comes from the newest year, quarter or month that `coverage.csv` gives for its table (round Y48's lesson). WAPA's year is its fiscal year, so q1215 names its fiscal years held, not calendar years.

**Checked against the 1,200 questions before them,** by subject and by table (round Y51's lesson). The sources were `runs/c920/all_q_from_csv.txt` and `all_q_titles.txt`, searched by each table's name. Each question below takes an angle its table's earlier question did not. Six first choices were dropped because their earlier question had asked the same thing: Britain's coal in 2025 (q379), Scotland against England (q400), the states' CO2 cuts since 2005 (q476), the December price of gas to power plants (q643), the hosting firms' takings (q472) and Kazakhstan's coal (q569).

| Question | Subject | The earlier question it differs from |
|---|---|---|
| q1201 | the EU's homes' electricity, against 2021 | q356 asked Ireland's data centres against its homes |
| q1202 | the fuel that heats America's shops and offices | q390 asked electricity a square foot |
| q1203 | the month power plants burned the most gas | q462 asked oil in the coldest month |
| q1204 | the wood and other plant fuels Britain's power stations burn | q379 asked coal |
| q1205 | batteries in the capacity Britain can count on in winter | q602 asked all of it |
| q1206 | the states where transport puts out more CO2 than electricity | q476 asked each state's cut |
| q1207 | the power plants putting out a million tonnes of CO2 or more | q355 asked the largest one |
| q1208 | the coal power plants received, and how much from Wyoming | q643 asked the price of gas |
| q1209 | the EU country making the most electricity from coal | q656 asked France's nuclear |
| q1210 | the state whose wind farms ran hardest | q479 asked new farms against old |
| q1211 | data hosting businesses and their size | q392 asked the people by state |
| q1212 | the electricity American factories use, and which industry uses most | q540 asked all energy |
| q1213 | the state receiving the most gas from other states | q541 asked the state sending the most |
| q1214 | the lithium the world mined | q397 asked America's imports |
| q1215 | the federal dams' electricity sold in the West, fiscal years | q512 asked its price |
| q1216 | Austria's electricity from water | q653 asked its trade |
| q1217 | Luxembourg's own electricity, against its most | q589 asked its imports |
| q1218 | Belgium's electricity from the sun | q611 asked its gas |
| q1219 | Åland's electricity sold, against 1980 | q660 asked the homes' share |
| q1220 | France's islands' electricity from renewables | q619 asked oil |

## BK1. Winter, heat and the home

- **q1201.** How much electricity did the EU's homes use in 2025, against 2021, and in which country did it fall the most? (`eurostat_electricity_consumption_annual`)
- **q1202.** How much of America's commercial floor space was heated mainly with natural gas in 2018, against electricity? (`eia_cbecs_commercial_buildings`)
- **q1203.** In which month of 2025 did America's power plants burn the most natural gas, and how much more than in the month with the least? (`eia923_plant_fuel_monthly`)
- **q1204.** How much wood and other plant fuel did Britain's power stations burn in 2025, against 2010? (`desnz_uk_fuel_used_generation_annual`)
- **q1205.** How much of the capacity Britain's grid could count on at the winter peak came from batteries in 2025, against 2020? (`desnz_uk_derated_capacity_annual`)

## BK2. Plants, fuel and emissions

- **q1206.** In how many states did transport put out more CO2 than electricity did in 2022, against 2005? (`eia_co2_state_annual`)
- **q1207.** How many American power plants put out a million tonnes of CO2 or more in 2023, against 2010? (`epa_ghgrp_power_co2`)
- **q1208.** How much coal did America's power plants receive in 2025, and how much of it came from Wyoming? (`eia923_fuel_receipts`)
- **q1209.** Which EU country made the most electricity from coal in 2024, and how much against 2014? (`eurostat_electricity_production_annual`)
- **q1210.** In which state did America's wind farms run hardest in 2025? (`lbnl_wind_capacity_factors`)

## BK3. Data, factories and federal power

- **q1211.** How many data hosting businesses were there in America in 2023, against 2012, and how many people did each employ on average? (`census_cbp_hosting_annual`)
- **q1212.** How much of the energy American factories used in 2022 was electricity, and which industry used the most of it? (`eia_mecs_manufacturing`)
- **q1213.** Which state received the most natural gas from other states in 2024, against 2014? (`eia_gas_interstate_annual`)
- **q1214.** How much lithium did the world mine in 2025, against 2021? (`usgs_mcs_critical_minerals`)
- **q1215.** How much electricity did the federal dams of the West (the Western Area Power Administration) sell in the newest fiscal year held, against the first? (`wapa_energy_sales_annual`)

## BK4. Abroad

- **q1216.** How much of Austria's electricity came from hydropower in 2024, against 1970? (`statat_austria_electricity_annual`)
- **q1217.** How much electricity did Luxembourg make in 2024, against the year it made the most, and from what? (`statec_lu_electricity_generation_annual`)
- **q1218.** How much of Belgium's electricity came from the sun in 2025, against 2018? (`statbel_be_electricity_production_annual`)
- **q1219.** How much electricity was sold on Åland in 2025, against 1980, and in which year the most? (`asub_aland_electricity_sales_annual`)
- **q1220.** Which of France's island territories made the largest share of its electricity from renewables in 2024, against 2018? (`edf_sei_islands_electricity_annual`)
