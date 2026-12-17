# Chain 920, Part BT: twenty questions (q1381 to q1400), written before any table's figures were opened for them (17 December 2026, about 06:00 UTC)

The next twenty, in the way of Parts A to BS: questions a reader of December, the holidays and the turn of the year might ask. Each was written down before any of its tables' figures was opened for this part.

**Which tables.**
- Each table is public in `docs/licenses.md` (its verdict column, read for every table before it was chosen).
- Spans come from `coverage.csv`. Tables the ERW computes from forecasts or models, its own indexes of attention, its internal lists, and tables whose facts were extracted by a model from news are left out.

**Each table's variables were listed before a question was written** (Part BS's lesson: q1378 and q1379 asked the Ember table for generation by source, which it does not hold). For every table here, the header comment and the names of its variables and entities were read, and no figure:
- `eia_lng_exports_monthly` holds shipments by terminal, not by country, so the question counts terminals.
- `eurostat_electricity_monthly` holds the electricity available for use in each country (flow AIM).
- `eia_power_plant_fuel_costs` holds each state's cost per million Btu.
- `eia_capacity_factors_monthly` holds the capacity factor by energy source.
- `eia_primary_energy_monthly` holds total and renewable consumption.
- `eia_net_imports_monthly` holds net imports by partner country (a negative value is a net export).

**Each question names its span.** The span comes from the newest year, month, week or day that `coverage.csv` gives:

| Table | Newest held |
|---|---|
| storm events | July 2026 |
| state climate months | September 2026 |
| ERCOT's hub prices | 17 December 2026 |
| EIA-930's daily interchange | 15 December 2026 |
| EIA-930's hourly fuels | 16 December 2026 |
| gas use by state | July 2026 |
| retail sales | September 2026 |
| primary energy | August 2026 |
| power plants' fuel costs | September 2026 |
| fuel stocks | July 2026 |
| capacity factors and LNG | September 2026 |
| state generation | September 2026 |
| CAISO's curtailment | 12 December 2026 |
| EIA-860M | 14 December 2026 |
| the retired generators | October 2026 |
| Eurostat's monthly electricity | the newest month each country gives |
| net imports | July 2026 |

**Checked against the 1,380 questions before them by subject words, in every part.** Dropped before writing:
- heating oil and propane dearer than a year before (q90, q1141);
- gas in storage going into winter (q44, q102);
- distillate stocks (q143);
- nuclear capacity out in December (q971);
- wind and solar over half by state (q1329);
- gasoline used against 2019 (q248);
- crude oil by country of origin (q1353);
- EU gas use against 2021 (q1259);
- drought and Lake Mead (q1064, q1021);
- Henry Hub at $4 (q1354).

**Round Y69's lessons, applied to the choice:**
- **A price or a use against the year before, and the run of years where a season is compared:** q1383, q1384 and q1386 to q1388 count every winter or every January held, not one.
- **Count the large:** q1397 counts states with 100 MW or more.
- **Words the outsider can hold:** a January colder than usual, homes' gas and electricity in January, a winter storm, the price of a day's power.
- **Say when DC is counted.**

## BT1. Winter on the grid and in the weather

- **q1381.** In how many states did NOAA record a winter storm, an ice storm or a blizzard in January 2026, against January 2025? (`noaa_ncei_storm_events`)
- **q1382.** In how many of the 48 contiguous states was January 2026 colder than the 20th-century average January, against January 2025? (`noaa_climdiv_state_monthly`)
- **q1383.** On how many days of the winter of 2025 to 2026 (December to February) did power on ERCOT's hub average cost $100 a megawatt-hour or more, over the day in the real-time market, against each winter from 2015 to 2016? (`ercot_all_hub_prices_history`)
- **q1384.** At how many of the grid operators EIA reports did the operator take more electricity from its neighbours than it sent them over the winter of 2025 to 2026 (December to February), against the winter of 2019 to 2020? (`eia930_daily_total_interchange`)
- **q1385.** In how many of EIA's 13 regions of the lower 48 did coal make more electricity in January 2026 than in January 2025? (`eia930_region_fuel_hourly`)

## BT2. Homes in the cold

- **q1386.** In how many states did homes burn more natural gas in January 2026 than in any January from 2001 to 2025? (`eia_gas_consumption_state_monthly`)
- **q1387.** In how many states (DC counted) did homes buy more electricity in January 2026 than in any January from 2001 to 2025? (`eia_retail_sales_monthly`)
- **q1388.** In how many of the months from January to August 2026 did America use more energy, from every source, than in the same month of 2025, and in how many did it use more renewable energy? (`eia_primary_energy_monthly`)

## BT3. Power plants' fuel

- **q1389.** In how many states did power plants pay more for natural gas, per million Btu, in September 2026 than in September 2025? (`eia_power_plant_fuel_costs`)
- **q1390.** In how many states did power plants hold less coal at the end of July 2026 than at the end of July 2025? (`eia_power_fuel_stocks_monthly`)
- **q1391.** In how many of the months from January to September 2026 did America's nuclear plants run at 90% of their capacity or more, against the same months of 2019? (`eia_capacity_factors_monthly`)
- **q1392.** At how many of America's LNG export terminals did shipments from January to September 2026 exceed those of the same months of 2025? (`eia_lng_exports_monthly`)

## BT4. What made the electricity

- **q1393.** In how many states did solar make more electricity than coal from January to September 2026, against the same months of 2019? (`eia_state_generation_monthly`)
- **q1394.** In how many states did natural gas make half or more of the electricity from January to September 2026, against the same months of 2019? (`eia_state_generation_monthly`)
- **q1395.** On how many days from 1 January to 12 December 2026 did California's grid throw away 10,000 MWh or more of solar and wind power, against the same days of 2025? (`caiso_curtailment_daily`)

## BT5. The year's new plants and closures

- **q1396.** In how many states did more generating capacity begin operating from January to November 2026 than in all of 2025, in EIA's list of December 2026? (`eia860m_operating_generators`)
- **q1397.** In how many states are generators totalling 100 MW or more planned to begin operating in December 2026, in EIA's list of December 2026, and what share of the megawatts planned for 2026 in that list is due in December? (`eia860m_planned_generators`)
- **q1398.** In how many states did at least one coal generator retire in 2025, against 2015? (`eia860m_retired_generators_all`)

## BT6. The world

- **q1399.** In how many European Union countries was more electricity available for use in January 2026 than in January 2025? (`eurostat_electricity_monthly`)
- **q1400.** To how many countries did America send more crude oil and petroleum products than it bought from them in July 2026, against July 2010? (`eia_net_imports_monthly`)
