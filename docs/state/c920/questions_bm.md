# Chain 920, Part BM: twenty questions (q1241 to q1260), written before any table was opened for them (17 December 2026, about 03:25 UTC)

The next twenty, in the way of Parts A to BL: questions a reader of December, the holidays and the turn of the year might ask. Each was written down before any of its tables was opened.

**Which tables.**
- Each table is public in `docs/licenses.md` (its verdict column).
- No table's data was read before this file was committed. What was read:
  - `coverage.csv`'s spans and row counts;
  - `runs/c920/least_used_bm.out`: each public table's count of earlier questions, Part BL's included.
- Tables the ERW computes from forecasts or models, its own indexes of attention, and its internal lists are left out.
- Every table below was asked once or twice before, and every one runs into 2025 or 2026: round Y61's readers called a 2024 figure posted at the end of 2026 stale.

**Each question names its span.** The span comes from the newest year, quarter, month, week or day that `coverage.csv` gives for its table (round Y48's lesson).

**Checked against the 1,240 questions before them,** by subject and by table (round Y51's lesson). The sources were `runs/c920/all_q_from_csv.txt` and `all_q_titles.txt`, searched by each table's name. Each question below takes an angle its table's earlier questions did not.

**Round Y62's lessons, applied to the choice:** a question about a total asks which part moved it; no question sets one season against another as growth; a question across years of a register asks for the same months or the same names.

| Question | Subject | The earlier questions it differs from |
|---|---|---|
| q1241 | the states whose power plants held the most fuel oil going into winter | q385 asked coal's days; q1013 coal at the end of July |
| q1242 | the hour of the day California turned away the most solar and wind | q561 asked the year; q781 December against April |
| q1243 | Northern Ireland's electricity brought in over its links | q566 asked wind by season; q979 wind this year against last |
| q1244 | which of Hong Kong's users grew most since 2019 | q587 asked summer against winter; q994 the total |
| q1245 | New Zealand's electricity from water | q424 asked December against June; q1017 its use |
| q1246 | the part of America's power construction spending that grew most since 2019 | q115 asked this year against last; q39 data centres |
| q1247 | the largest battery in EIA's list, and its hours | q551 asked the fleet's hours; q1108 the states |
| q1248 | the state that added the most room to store gas | q483 asked the country; q502 the largest state |
| q1249 | the month of 2025 America's nuclear plants ran least | q444 asked coal; q1162 wind and solar |
| q1250 | the month of 2026 America's refineries ran hardest, against 2019 | q676 asked the regions; q1000 January to July each year |
| q1251 | the dearest and cheapest crude oil of October 2026 | q969 asked the largest fall |
| q1252 | the price of America's LNG, against a year before | q54 asked the volume; q1074 the buyers |
| q1253 | the grid region whose winter margin shrinks most | q482 asked this winter; q876 the coming year's thinnest |
| q1254 | the UK's electricity from the sun, ten years on | q633 asked all renewables; q1096 offshore wind |
| q1255 | Britain's gas brought in by ship | q581 asked winter against summer; q1097 its own fields |
| q1256 | Switzerland's nuclear electricity, against 2019 | q525 asked winter trade; q978 imports this year |
| q1257 | the Malaysian sector whose use grew fastest since 2019 | q550 asked the total; q1120 industry |
| q1258 | Peru's electricity from water, ten years on | q659 asked the month; q980 this year against last |
| q1259 | the EU country that used the most less gas than in 2021 | q524 asked winter against summer; q1018 the EU's total |
| q1260 | Germany's lignite, ten years on | q583 asked hard coal; q1036 the country that burned the most more |

## BM1. Winter, the holidays and the home

- **q1241.** Which state's power plants held the most fuel oil at the end of July 2026, against the end of July 2019? (`eia_power_fuel_stocks_monthly`)
- **q1242.** In which hour of the day did California turn away the most solar and wind power from January to October 2026, and how much against the same months of 2021? (`caiso_curtailment_intervals`)
- **q1243.** How much electricity did Northern Ireland bring in over its links from January to June 2026, against the same months of 2018? (`dfe_ni_electricity_monthly`)
- **q1244.** Which of Hong Kong's users of electricity, homes, businesses or industry, used the most more from January to August 2026 than in the same months of 2019? (`censtatd_hk_electricity`)
- **q1245.** How much of New Zealand's electricity came from water from January to September 2026, against the same months of 2015? (`emi_nz_generation_demand_monthly`)

## BM2. Plants, fuel and building

- **q1246.** How much did America spend building power plants and power lines in August 2026, against August 2019, and which part of it grew the most? (`census_c30_construction_monthly`)
- **q1247.** Which is the largest battery in EIA's list of October 2026, and how many hours can it run at full power? (`eia860_storage_generators`)
- **q1248.** Which state added the most room to store natural gas from July 2016 to July 2026? (`eia_gas_storage_capacity_monthly`)
- **q1249.** In which month of 2025 did America's nuclear plants run least hard, and how hard against their best month? (`eia_capacity_factors_monthly`)
- **q1250.** In which month from January to July 2026 did America's refineries run hardest, and how hard against the same month of 2019? (`eia_refinery_utilization_monthly`)

## BM3. Money and trade

- **q1251.** Which crude oil sold for the most a barrel in October 2026, which for the least, and how far apart were they? (`eia_crude_stream_prices`)
- **q1252.** What did America's liquefied natural gas sell for in September 2026, against September 2025? (`eia_lng_exports_monthly`)
- **q1253.** Which region of America's grid expects its winter reserve margin to shrink the most from the winter of 2025 to the newest winter forecast? (`eia411_capacity_margins_annual`)
- **q1254.** How much of the UK's electricity came from the sun in April to June 2026, against the same quarter of 2016? (`desnz_uk_renewables_quarterly`)
- **q1255.** How much gas did Britain bring in by ship as LNG in April to June 2026, against the same quarter of 2019? (`desnz_uk_gas_quarterly`)

## BM4. Abroad

- **q1256.** How much electricity did Switzerland's nuclear plants make from January to August 2026, against the same months of 2019? (`bfe_switzerland_electricity_monthly`)
- **q1257.** Which of Malaysia's sectors used the most more electricity from January to June 2026 than in the same months of 2019, in percent? (`dosm_malaysia_electricity_monthly`)
- **q1258.** How much of Peru's electricity came from water from January to June 2026, against the same months of 2016? (`bcrp_peru_electricity_monthly`)
- **q1259.** Which EU country used the most less natural gas from January to September 2026 than in the same months of 2021? (`eurostat_gas_balance_monthly`)
- **q1260.** How much lignite did Germany mine from January to September 2026, against the same months of 2016? (`eurostat_solid_fuels_monthly`)
