# Chain 920, Part AY: twenty questions (q961 to q980), written before any table was opened for them (16 December 2026, 21:45 UTC)

The next twenty, in the way of Parts A to AX. They are questions a reader of December, the holidays and the turn of the year might ask, written down before any of their tables was opened.

**Which tables.** Each is public in `docs/licenses.md` (its verdict column). No table's data was read before this file was committed. `attention_index_weekly` was considered and left out: its tier in `coverage.csv` is `model_extracted`, a measure built from news by a model, not a source's own figure.

**Each question names its span.** Round Y48's readers called "this year" stale for spans that end before December. So each question says which months it sets against the same months of 2025, from the newest month or day `warehouse/metadata/coverage.csv` gives for its table, and a post made from it puts the span in its title.

**Checked against the 960 before them, by subject and by table** (`runs/c920/all_q_from_csv.txt` and `all_q_titles.txt`), and against the titles of the kept findings in `candidates.md`. Each subject below is new, or an earlier subject asked by a new measure:
- crude oil from Canada (q232 asked whether most imports come from the Middle East);
- what power plants paid for fuel this year (q543 asked last December's gas);
- Alberta's busiest hour of 2026 (q460 asked last winter's against every winter);
- the Northwest federal grid's water power (q626 asked its trade in November);
- New Zealand's water power (q424 asked December against June);
- where America's propane goes abroad (q207 asked exports against use at home);
- Germany's coal (q546 asked last December against ten years before);
- central Europe's sun (q636 asked Poland's coal, q615 Czechia's regions);
- the country adding the most oil (q117 asked the US share);
- which part of the economy used more energy (q542 asked transport against before the pandemic);
- Switzerland's trade by month (q525 asked winter; q959 the Wednesdays);
- the state adding the most gas (q294 asked which state pumps the most);
- the reactors out of service this December (q53 asked a typical day of the year; q103 Christmas against summer).

Not asked, though considered, because an earlier question or a kept finding holds the subject:
- natural gas sent abroad by ship (q54);
- heating oil and propane prices (q90);
- the oil at Cushing (q434);
- Canada's pipeline to the Pacific (q554);
- Malaysia's growth with its data centres (q550);
- Poland's coal (q636);
- the Permian (Y5, q484);
- California's grid emergencies (Y19, q663);
- jet fuel before Christmas (q685).

## AY1. Fuel bought and sold, January to the newest month held

- **q961.** What share of the crude oil the US imported from January to September 2026 came from Canada, against the same months of each year held? (`eia_crude_imports_by_country`)
- **q962.** What did America's power plants pay for natural gas and for coal from January to September 2026, against the same months of 2025? (`eia_power_plant_fuel_costs`)
- **q963.** How much propane did the US send abroad from January to July 2026, against the same months of 2025, and to which country most? (`eia_petroleum_exports_by_destination`)
- **q964.** Which country added the most oil output from January to July 2026, against the same months of 2025? (`eia_world_oil_monthly`)
- **q965.** Which state added the most natural gas output from January to July 2026, against the same months of 2025? (`eia_gas_production_state_monthly`)
- **q966.** Did the US make more natural gas liquids from January to July 2026 than in the same months of any year held? (`eia_ngl_production_monthly`)
- **q967.** Did the US make more fuel ethanol from January to July 2026 than in the same months of 2025? (`eia_oxygenate_production_monthly`)
- **q968.** How much crude oil moved by rail from January to July 2026, against the same months of each year held? (`eia_padd_rail_barge_movements_monthly`)
- **q969.** Which crude oil's price fell the most from January to October 2026, against the same months of 2025? (`eia_crude_stream_prices`)
- **q970.** How much gasoline did America's refineries make in the weeks of 2026 held, against the same weeks of 2025? (`eia_refinery_weekly`)

## AY2. Power at home, January to the newest month held

- **q971.** How much of America's nuclear capacity was out of service, on average, from 1 to 16 December 2026, against the same days of each year held? (`eia_nuclear_outages_daily`)
- **q972.** Which part of America's economy used the most more energy from January to August 2026, against the same months of 2025? (`eia_sector_energy_consumption_monthly`)
- **q973.** What was Alberta's busiest hour from 1 January to 23 October 2026, against the same span of 2025? (`aeso_alberta_load_hourly`)
- **q974.** How much power did the Northwest's federal grid make from water from 1 January to 22 October 2026, against the same span of 2025? (`bpa_ba_hourly`)

## AY3. Power abroad, January to the newest month held

- **q975.** How much of New Zealand's electricity came from water from January to September 2026, against the same months of 2025? (`emi_nz_generation_demand_monthly`)
- **q976.** How much electricity did Germany make from coal from January to July 2026, against the same months of 2025? (`destatis_de_electricity_monthly`)
- **q977.** In which central European country did power from the sun grow the most from 1 January to 21 October 2026, against the same span of 2025? (`energy_charts_central_europe`)
- **q978.** Did Switzerland bring in more electricity than it sent out from January to August 2026, against the same months of 2025? (`bfe_switzerland_electricity_monthly`)
- **q979.** How much of Northern Ireland's electricity came from the wind from January to June 2026, against the same months of 2025? (`dfe_ni_electricity_monthly`)
- **q980.** Did Peru make more electricity from January to June 2026 than in the same months of 2025? (`bcrp_peru_electricity_monthly`)
