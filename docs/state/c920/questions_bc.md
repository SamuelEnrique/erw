# Chain 920, Part BC: twenty questions (q1041 to q1060), written before any table was opened for them (16 December 2026, about 23:16 UTC)

The next twenty, in the way of Parts A to BB. They are questions a reader of December, the holidays and the turn of the year might ask, written down before any of their tables was opened.

**Which tables.** Each is public in `docs/licenses.md` (its verdict column), and none has `model_extracted` as its tier in `warehouse/metadata/coverage.csv`. No table's data was read before this file was committed: only `coverage.csv`'s spans and row counts (`runs/c920/least_used_bc.py`, `least_used_bc.txt`). From this Part the count splits each earlier question's tables on commas and on spaces (Part BB's count, on commas alone, undercounted). Every table below was also looked up by name in `runs/c920/all_q_from_csv.txt`.

**Each question names its span**, from the newest month or day that `coverage.csv` gives for its table (round Y48's lesson). A post made from a question puts that span in its title. A day the coverage gives as the last may be partial, so a span ends the day before it.

**Checked three ways** (round Y51's lesson): against the 1,040 questions before them by subject and by table (`runs/c920/all_q_from_csv.txt` and `all_q_titles.txt`), and against the bodies of the kept findings in `candidates.md`, not their titles alone. Each subject below is new, or an earlier subject asked by a new measure:

| Question | Subject | The earlier question or finding it differs from |
|---|---|---|
| q1041 | the Northwest's federal grid's wind, the year so far | q626 asked its exports in November; q974 its water |
| q1042 | the most power California's batteries gave at one moment in 2026 | q831 asked December's evening peak; q886 December's hour |
| q1043 | the day the lower 48's next-day demand forecast was furthest off in 2026 | q436 asked holidays against ordinary days; q863 the grids in December |
| q1044 | the day of 2026 with the most nuclear capacity out of service | q103 asked Christmas against summer; q971 the first half of December |
| q1045 | the grid whose transmission limits bound the most hours in 2026 | q689 asked the single line; q871 November's hours |
| q1046 | the cities' areas that set a new highest hour in 2026 | q681 asked the coldest night's rise; q927 November's growth |
| q1047 | what power plants paid for oil in 2026 | q543 and q962 asked gas and coal |
| q1048 | EIA's forecast of US crude oil output for 2027 | q118 asked household power prices; q875 gas and power prices |
| q1049 | federal acres under oil and gas lease | q520 asked permits to drill |
| q1050 | Alberta's electricity use over the year so far | q460 and q973 asked its busiest hour |
| q1051 | Britain's quietest day of 2026 so far | q945 asked the busiest; q384 Christmas Day |
| q1052 | Portugal's power from the sun | q948 asked all renewables; q427 the days on renewables |
| q1053 | Italy's power bought from abroad | q547 asked the sun; q947 gas |
| q1054 | Belgium's power from the wind | q572 asked nuclear; q787 the Christmas week |
| q1055 | Denmark's power from the sun | q428 asked the wind's hours; q960 offshore wind |
| q1056 | the central European country whose wind grew most | q977 asked the sun; q636 Poland's coal |
| q1057 | the country that sent the EU the most more gas | q582 asked winter against summer; q802 December; q1018 use |
| q1058 | India's power from coal against ten years before | q336 asked use since 2015 (the US, China, India) |
| q1059 | Denmark's power from coal against 1990 | q612 asked imports; q314 wind |
| q1060 | the pair of US regions that traded the most power in the year so far | q864 asked the first half of December; q157 Canada |

**Considered, and not asked,** because an earlier question or a kept finding holds the subject:
- the Permian's share of US oil (the kept finding on q484) and the basins' gas (q986);
- the share of crude imported from Canada (the kept finding on q961);
- Texas's West and Far West zones (the kept finding on q830);
- time-of-use prices (the kept finding on 16.4 million homes) and demand response (q375);
- natural gas for vehicles (q503), hosting firms' revenue (q472), DOE's grid grants (q516);
- heat rates (q417), fuel costs per MWh (q499), gas processing (q555), gas between states (q541), LNG held in tanks (q517);
- coal exports (q217, q515), the largest coal mine (q429), offshore incidents (q371);
- refinery runs (q1000, q676), refinery capacity (q388), heating fuel prices (q90);
- capacity factors (q189, q284), the UK's batteries (q594), the UK's CO2 for each kWh (q492), the UK's interconnectors (a kept finding);
- geomagnetic storms (q381), Norway's reservoirs (q342), the hydropower pipeline (q496), advanced reactors (q368).

## BC1. Power in America

- **q1041.** How much electricity did the Northwest's federal grid (Bonneville) take from the wind from 1 January to 22 October 2026, against the same span of each year held? (`bpa_ba_hourly`)
- **q1042.** What was the most power California's batteries gave to the grid at one moment from 1 January to 13 December 2026, and when, against the most in 2025? (`caiso_battery_storage`)
- **q1043.** On which day from 1 January to 11 December 2026 was the lower 48's next-day forecast of its electricity use furthest off, and by how much? (`eia930_forecast_error_daily`)
- **q1044.** On which day from 1 January to 15 December 2026 was the most of America's nuclear capacity out of service, and how much, against the most on any day of 2025? (`eia_nuclear_outages_daily`)
- **q1045.** Which grid's transmission limits bound for the most hours from January to November 2026, against the same months of 2025? (`constraints_binding_monthly`)
- **q1046.** Which cities' areas used more electricity in one hour from 1 January to 27 November 2026 than in any hour of 2025, and by how much? (`eia930_subba_demand_hourly_2026`, `eia930_subba_demand_hourly_2025`)

## BC2. Fuel and federal land

- **q1047.** What did America's power plants pay for oil from January to September 2026, against the same months of 2025? (`eia_power_plant_fuel_costs`)
- **q1048.** How much crude oil does EIA's newest Short-Term Energy Outlook expect the US to produce in 2027, against 2026? (`eia_steo_forecasts`)
- **q1049.** How many acres of federal land were under oil and gas lease in the newest fiscal year held, against 2000? (`blm_oil_gas_statistics_annual`)

## BC3. Abroad

- **q1050.** How much electricity did Alberta use from 1 January to 22 October 2026, against the same span of 2025? (`aeso_alberta_load_hourly`)
- **q1051.** What was Britain's quietest day for electricity from 1 January to 22 October 2026, and how much did it use, against the quietest day of the same span of 2025? (`elexon_gb_demand_daily`)
- **q1052.** How much of Portugal's electricity came from the sun from 1 January to 21 October 2026, against the same span of 2025? (`energy_charts_portugal_power`)
- **q1053.** How much electricity did Italy bring in from abroad from 1 January to 21 October 2026, against the same span of 2025? (`energy_charts_italy_power`)
- **q1054.** How much of Belgium's electricity came from the wind from 1 January to 22 October 2026, against the same span of 2025? (`energy_charts_belgium_hourly`)
- **q1055.** How much of Denmark's electricity came from the sun from 1 January to 12 October 2026, against the same span of 2025? (`energinet_dk_production_hourly`)
- **q1056.** In which central European country did power from the wind grow the most from 1 January to 22 October 2026, against the same span of 2025? (`energy_charts_central_europe`)
- **q1057.** Which country sent the European Union the most more natural gas from January to September 2026 than in the same months of 2025? (`eurostat_gas_imports_monthly`)
- **q1058.** How much electricity did India make from coal in 2024, the newest year held, against 2014? (`eia_international_electricity_annual`)
- **q1059.** How much of Denmark's electricity came from coal in 2025, against 1990? (`dst_dk_electricity_supply_annual`)

## BC4. Trade between US regions

- **q1060.** Which pair of US regions traded the most electricity with each other from 1 January to 14 December 2026, against the same span of 2025? (`eia930_region_pair_hourly`)
