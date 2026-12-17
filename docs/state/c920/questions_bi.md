# Chain 920, Part BI: twenty questions (q1161 to q1180), written before any table was opened for them (17 December 2026, about 01:50 UTC)

The next twenty, in the way of Parts A to BH: questions a reader of December, the holidays and the turn of the year might ask. Each was written down before any of its tables was opened.

**Which tables.**
- Each table is public in `docs/licenses.md` (its verdict column).
- No table's data was read before this file was committed. What was read:
  - `coverage.csv`'s spans and row counts;
  - `runs/c920/least_used_bi.out`: each public table's count of earlier questions, Part BH's included.
- Tables the ERW computes from forecasts or models, its own indexes of attention, and its internal lists are left out. Of the public tables never asked, only such tables are left.
- Every table below was asked once before.

**Each question names its span.** The span comes from the newest year, quarter or month that `coverage.csv` gives for its table (round Y48's lesson).

**Checked against the 1,160 questions before them,** by subject and by table (round Y51's lesson). The sources were `runs/c920/all_q_from_csv.txt` and `all_q_titles.txt`, searched by each table's name. Each question below takes an angle its table's earlier question did not.

| Question | Subject | The earlier question it differs from |
|---|---|---|
| q1161 | the grids where a cold day adds more than a hot one | q461 asked each degree colder, for the country |
| q1162 | the months wind and solar farms run hardest and least | q444 asked coal plants |
| q1163 | the months California throws away the most solar | q627 asked the hour of the day |
| q1164 | Alaska's electricity from oil, against 2001 | q402 asked the darkest month against midsummer |
| q1165 | the months Canada sends the US the most gas | q505 asked against ten years ago |
| q1166 | the states where homes pay time-of-use prices | q348 asked how many homes |
| q1167 | the states that can cut the most peak with demand response | q375 asked the homes and their savings |
| q1168 | businesses' net-metered capacity against homes' | q501 asked homes against five years ago; q112 (another table) by state |
| q1169 | the size of a home solar system | q374 asked its cost a watt |
| q1170 | how much less gas a British home burns than in 2005, by region | q521 asked where the most |
| q1171 | the gas into and out of LNG peak-shaving tanks | q517 asked how much is kept |
| q1172 | how many coal mines, and the ten largest's share | q429 asked the single largest |
| q1173 | the states whose plants pay the most and least for coal | q405 asked the mine price against the delivered |
| q1174 | how long a hydropower dam takes to win a new licence | q412 asked how many need one |
| q1175 | the transit agencies that use the most electricity | q360 asked the share of city buses' energy |
| q1176 | the year Britain's electricity was cleanest | q492 asked against America |
| q1177 | the EU countries least and most dependent on imported energy | q491 asked Europe in total |
| q1178 | Kenya's electricity sold, and to whom | q507 asked geothermal |
| q1179 | Fiji's electricity made, and from diesel and oil | q620 asked water |
| q1180 | Liechtenstein's use, and its own solar | q638 asked its own share |

## BI1. Winter on the grid

- **q1161.** In which of America's grids did a cold winter day add more electricity use than a hot summer day, in 2025? (`eia930_demand_weather`)
- **q1162.** In which month of 2025 did America's wind farms run hardest, and its solar farms least, and how hard did each run in December 2025? (`eia_capacity_factors_monthly`)
- **q1163.** In which month of the year does California throw away the most solar power, and how much did it throw away in the months of 2026 held (to October), against the same months of 2019? (`caiso_curtailment_profile`)
- **q1164.** How much of Alaska's electricity came from oil in 2021, against 2001, and in which month of 2021 the most? (`aedg_alaska_generation_monthly`)
- **q1165.** In which months of 2025 did Canada send the US the most and the least natural gas, and how much more in winter than in summer? (`cer_gas_trade`)

## BI2. Homes, meters and bills

- **q1166.** In which states did the most homes pay time-of-use prices for electricity in 2025, and how many homes in all, against 2020? (`eia861_dynamic_pricing`)
- **q1167.** Which states' utilities could cut the most peak demand with demand response in 2025, and how much in all, against 2015? (`eia861_demand_response`)
- **q1168.** How much net-metered capacity did America's businesses have in 2025, against its homes, and which grew faster since 2015? (`eia861_net_metering`)
- **q1169.** How large was the typical home solar system installed in America in 2024, against 2010, and in which state the largest? (`lbnl_tracking_the_sun`)
- **q1170.** How much less gas did a home in each region of Great Britain burn in 2024 than in 2005? (`desnz_gb_regional_gas_consumption_annual`)

## BI3. Fuel, mines, dams and buses

- **q1171.** How much natural gas went into and came out of America's LNG peak-shaving tanks in 2024, against the most of any year since 1969? (`eia_lng_storage_annual`)
- **q1172.** How many of America's coal mines produced coal in 2024, against 2001, and how much of all the coal did the ten largest produce? (`eia_coal_mine_production_annual`)
- **q1173.** In which states did power plants pay the most and the least for delivered coal in 2025, and how much did the US price change since 2000? (`eia_coal_delivered_price_annual`)
- **q1174.** Among America's hydropower dams relicensed from 2001 to 2025, how long did a new licence take, from application to issue? (`ornl_hydropower_relicensing`)
- **q1175.** Which of America's transit agencies used the most electricity in 2025, and how much did all of them use, against 2022? (`ntd_transit_energy_annual`)

## BI4. Abroad

- **q1176.** In which year from 1996 to 2025 was Britain's electricity cleanest per kilowatt-hour, and how much cleaner than in 2012? (`desnz_uk_co2_intensity_annual`)
- **q1177.** Which EU countries depended least and most on energy from abroad in 2024, against 1990? (`eurostat_import_dependency_annual`)
- **q1178.** How much electricity did Kenya sell in the year to June 2025, against the year to June 2023, and to which kinds of customers? (`epra_kenya_electricity_annual`)
- **q1179.** How much more electricity did Fiji make in 2024 than in 2011, and how much of it came from diesel and oil? (`fbos_fiji_electricity_annual`)
- **q1180.** How much electricity did Liechtenstein use in 2025, against 1985, and how much of what it made came from the sun? (`asli_liechtenstein_electricity_annual`)
