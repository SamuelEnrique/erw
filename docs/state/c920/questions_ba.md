# Chain 920, Part BA: twenty questions (q1001 to q1020), written before any table was opened for them (16 December 2026, 22:25 UTC)

The next twenty, in the way of Parts A to AZ. They are questions a reader of December, the holidays and the turn of the year might ask, written down before any of their tables was opened.

**Which tables.** Each is public in `docs/licenses.md` (its verdict column), and none has `model_extracted` as its tier in `warehouse/metadata/coverage.csv`. No table's data was read before this file was committed: only `coverage.csv`'s spans and row counts (`runs/c920/least_used_ba.py`, `least_used_ba.txt`). The tables were chosen from those the 1,000 questions before used least, many of them never. The `predict_*` tables (the ERW's own forecasts) were considered and left out: they are the ERW's models, not a source's own figures.

**Each question names its span**, from the newest month or day that `coverage.csv` gives for its table (round Y48's lesson). A post made from a question puts that span in its title.

**Checked against the 1,000 questions before them, by subject and by table** (`runs/c920/all_q_from_csv.txt` and `all_q_titles.txt`), and against the titles of the kept findings in `candidates.md`. Each subject below is new, or an earlier subject asked by a new measure:

| Question | Subject | The earlier question it differs from |
|---|---|---|
| q1001 | gas in storage by state | q44 and q102 asked the country's total going into winter |
| q1002 | what homes pay for gas, by state | q308 asked businesses against homes; q290 a January bill |
| q1003 | gas to Mexico by pipeline, to July | q158 asked pipeline against ship, one year |
| q1004 | gas from federal land and offshore | q485 asked the share of oil and gas; q988 the money |
| q1005 | the heat in a cubic foot of gas | none |
| q1006 | crude imports by company | none by company; q961 asked Canada's share |
| q1007 | the largest offshore lease | q489 asked the Gulf's total against ten years before |
| q1008 | all the oil the country used | q167 asked the reserve in days of use |
| q1009 | crude pipelines between regions, the route that grew most | q518 asked one route against ten years before |
| q1010 | how heavy and sour the crude refined | none |
| q1011 | refineries' crude intake by region | q1000 asked utilization for the whole country |
| q1012 | petroleum exports by destination | q963 asked propane only |
| q1013 | coal held at power plants | q803 asked coal received in a year |
| q1014 | coal power by grid | q312 asked Texas's batteries against its coal |
| q1015 | generators retired in 2025 | q922 asked 2026 by state, from the monthly list |
| q1016 | large loads switched on in Texas | q391 and q580 asked what was requested, not what was switched on |
| q1017 | New Zealand's use of power | q424 asked December against June; q975 its hydro |
| q1018 | the European Union's gas use | q433 asked Russia's share of imports |
| q1019 | southeast Europe's sun by country | q998 asked the European Union's members; Serbia's coal (q613) |
| q1020 | the UK's major power stations by fuel | q657 asked solar added by region |

**Considered, and not asked,** because an earlier question or a kept finding holds the subject:
- Lake Mead and Lake Powell (q341, q401);
- natural gas shipped abroad (q54, q432);
- Cushing (q434);
- heating oil and propane prices (q90);
- grid emergencies and ERCOT's notices (q111, q713);
- the most solar in an hour (q893);
- Texas's weather zones (q830);
- ERCOT's reserves (q900);
- agreements to connect to the grid (q470, q629);
- the EU's crude by field (q576);
- Malaysia's use of power (q550);
- jet fuel (q107, q146, q210, q319).

## BA1. Oil and gas at home, January to the newest month held

- **q1001.** Which state held the most more natural gas in underground storage at the end of July 2026 than at the end of July 2025? (`eia_gas_storage_state_monthly`)
- **q1002.** In which state did the price homes pay for natural gas rise the most from January to July 2026, against the same months of 2025? (`eia_gas_prices_state_monthly`)
- **q1003.** How much natural gas did the US send to Mexico by pipeline from January to July 2026, against the same months of each year held? (`eia_gas_trade_country_monthly`)
- **q1004.** How much natural gas came from federal land and offshore leases from January to July 2026, against the same months of each year held? (`onrr_production_monthly`)
- **q1005.** How much heat did a cubic foot of America's natural gas carry from January to July 2026, against the same months of each year held? (`eia_gas_heat_content_monthly`)
- **q1006.** Which company brought the most crude oil into the US from January to July 2026, and which brought the most more than in the same months of 2025? (`eia_crude_imports_detail_monthly`)
- **q1007.** Which offshore lease produced the most oil from January to June 2026, and what share of all federal offshore oil was that? (`boem_ogor_lease_production_monthly`)
- **q1008.** How much oil of all kinds did the US use from January to July 2026, against the same months of each year held? (`eia_petroleum_snd_monthly`)
- **q1009.** Which route between US regions carried the most more crude oil by pipeline from January to September 2026 than in the same months of 2025? (`eia_padd_crude_pipeline_flows`)
- **q1010.** How heavy and how sour was the crude oil America's refineries ran from January to July 2026, against the same months of each year held? (`eia_crude_quality_monthly`)
- **q1011.** Which region's refineries took in the most more crude oil from January to July 2026 than in the same months of 2025? (`eia_refinery_inputs_monthly`)
- **q1012.** Which country took the most more American crude oil and fuels from January to July 2026 than in the same months of 2025? (`eia_petroleum_exports_by_destination`)

## BA2. Power in America, to the newest month or list held

- **q1013.** How much coal did America's power plants hold at the end of July 2026, against the end of July of each year held? (`eia_power_fuel_stocks_monthly`)
- **q1014.** Which American grid made the most more electricity from coal from January to September 2026 than in the same months of 2025? (`ba_supply_monthly`)
- **q1015.** How many megawatts of American generators were retired in 2025, against each year held, and which fuel lost the most? (`eia860m_retired_generators_all`)
- **q1016.** How many gigawatts of large new users, such as data centres, had Texas's grid connected and switched on by June 2026, the newest month held, against the first month held? (`ercot_large_load_status`)

## BA3. Power and gas abroad, January to the newest month or day held

- **q1017.** How much electricity did New Zealand use from January to September 2026, against the same months of each year held? (`emi_nz_generation_demand_monthly`)
- **q1018.** How much natural gas did the European Union use from January 2026 to the newest month its total holds, against the same months of each year held? (`eurostat_gas_balance_monthly`)
- **q1019.** Which country of southeast Europe made the most more electricity from the sun from 1 January to 22 October 2026 than in the same span of 2025? (`energy_charts_southeast_europe_daily`)
- **q1020.** In the UK's list of major power stations of October 2026, which fuel holds the most capacity, and how many coal stations are left? (`desnz_uk_power_stations`)
