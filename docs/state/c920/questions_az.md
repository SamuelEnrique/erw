# Chain 920, Part AZ: twenty questions (q981 to q1000), written before any table was opened for them (16 December 2026, 21:58 UTC)

The next twenty, in the way of Parts A to AY. They are questions a reader of December, the holidays and the turn of the year might ask, written down before any of their tables was opened.

**Which tables.** Each is public in `docs/licenses.md` (its verdict column), and none has `model_extracted` as its tier in `warehouse/metadata/coverage.csv`. No table's data was read before this file was committed. The `predict_*` tables (the ERW's own forecasts) were considered and left out: they are the ERW's models, not a source's own figures.

**Each question names its span**, from the newest month or day that `coverage.csv` gives for its table (round Y48's lesson). A post made from a question puts that span in its title.

**Checked against the 980 questions before them, by subject and by table** (`runs/c920/all_q_from_csv.txt` and `all_q_titles.txt`), and against the titles of the kept findings in `candidates.md`. Each subject below is new, or an earlier subject asked by a new measure:

| Question | Subject | The earlier question it differs from |
|---|---|---|
| q981 | how fast CO2 rose this year | q345 asked this December against 1990 |
| q982 | wildfires to October | q364 asked 2025 against 2020 |
| q983 | disasters declared to October | q363 asked winter storms only |
| q984 | tornadoes | q382 asked deaths in cold and heat |
| q985 | gasoline made by refineries | q970 was refused on the weekly table; q622 asked diesel against gasoline by season |
| q986 | the basin adding the most gas | q484 asked the Permian's oil |
| q987 | Texas's counties | none by county |
| q988 | federal revenue to August | q370 asked 2025 |
| q989 | Canada's gas | q530 asked its crude |
| q990 | Canada's oil pipelines by line | q554 asked the line to the Pacific and was refused |
| q991 | the European Union's crude by country of origin | q576 asked it by field |
| q992 | Germany's lignite | q546 asked hard coal and lignite together, one December |
| q993 | Sweden's reactors | q506 asked its trade |
| q994 | Hong Kong's year | q587 asked summer against winter |
| q995 | Singapore's year | q528 asked its fuels |
| q996 | the Federal Reserve's utility output index | q416 asked its seasons |
| q997 | wind turbines completed in 2025 | q372 and q373 asked their count and height |
| q998 | the European Union's sun by country | q595 asked capacity added |
| q999 | Canada's reactors | q493 asked its dams |
| q1000 | how hard America's refineries ran | q609 asked crude run in 2026 against 2019; q144 summer against December |

**Considered, and not asked,** because an earlier question or a kept finding holds the subject:
- Norway's reservoirs (q342);
- drought (q383);
- the rivers (q404);
- Lake Powell (q401) and Lake Mead (q341);
- natural gas shipped abroad (q54, q432);
- Cushing (q434);
- heating oil and propane prices (q90);
- the gas stored in salt caverns (Y8);
- Botswana's (q593) and Moldova's (q573) own power;
- Estonia's oil shale (q529);
- Peru's oil (q570);
- grid emergencies (q111, q713).

## AZ1. The air, the fires and the storms, January to the newest day held

- **q981.** By how much did the carbon dioxide in the air at Mauna Loa rise from January to September 2026, against the same months of 2025, and was that the largest rise of any year held? (`scripps_co2_mlo_monthly`)
- **q982.** How many acres burned in American wildfires from 1 January to 21 October 2026, against the same span of each year held? (`wfigs_wildfires`)
- **q983.** How many disasters did the federal government declare from 1 January to 17 October 2026, against the same span of each year held, and for what kind of event most? (`fema_disaster_declarations`)
- **q984.** How many tornadoes did NOAA record from January to July 2026, against the same months of each year held? (`noaa_ncei_storm_events`)

## AZ2. Oil, gas and money, January to the newest month held

- **q985.** How much gasoline did America's refineries make from January to July 2026, against the same months of each year held? (`eia_refinery_production_monthly`)
- **q986.** Which American basin added the most natural gas output from January to September 2026, against the same months of 2025? (`eia_basin_production_monthly`)
- **q987.** Which Texas county produced the most oil from January to July 2026, and which added the most against the same months of 2025? (`rrc_lease_production_monthly`)
- **q988.** How much did the federal government collect from oil and gas on public land and offshore from January to August 2026, against the same months of 2025? (`onrr_revenue_monthly`)
- **q989.** How much natural gas did Canada produce from January to August 2026, against the same months of each year held? (`statcan_oil_gas_supply_monthly`)
- **q990.** Which of Canada's oil pipelines carried the most more from January to June 2026 than in the same months of 2025? (`cer_pipeline_throughput`)
- **q991.** Which country sent the European Union the most more crude oil from January to September 2026, against the same months of 2025? (`eurostat_crude_imports_monthly`)

## AZ3. Power around the world, January to the newest month held

- **q992.** How much electricity did Germany make from lignite from January to September 2026, against the same months of each year held? (`smard_germany_monthly`)
- **q993.** How much electricity did Sweden's nuclear plants make from January to August 2026, against the same months of each year held? (`scb_sweden_electricity_monthly`)
- **q994.** Did Hong Kong use more electricity from January to August 2026 than in the same months of any year held? (`censtatd_hk_electricity`)
- **q995.** Did Singapore use more electricity from January to June 2026 than in the same months of any year held? (`singstat_singapore_electricity`)
- **q996.** Did America's electric and gas utilities produce more from January to September 2026 than in the same months of any year held, by the Federal Reserve's index? (`frb_utility_output_monthly`)
- **q997.** How many wind turbines were completed in the US in 2025, against each year held? (`uswtdb_wind_turbines`)
- **q998.** In which European Union country did electricity from the sun grow the most from January to August 2026, against the same months of 2025? (`eurostat_electricity_monthly`)
- **q999.** How much electricity did Canada's nuclear plants make from January to July 2026, against the same months of each year held? (`statcan_electricity_generation_monthly`)
- **q1000.** How hard did America's refineries run, as a share of their capacity, from January to July 2026, against the same months of each year held? (`eia_refinery_utilization_monthly`)
