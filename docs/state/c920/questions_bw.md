# Chain 920, Part BW: twenty questions (q1441 to q1460), written before any table's figures were opened for them (17 December 2026, about 07:25 UTC)

The next twenty, in the way of Parts A to BV: questions a reader of December, the holidays and the turn of the year might ask. Each was written down before any of its tables' figures was opened for this part.

**Which tables.**
- Each table is public in `docs/licenses.md` (its "ERW verdict" column, read for every table here before it was chosen).
- Most had answered one question or none in an earlier part (`runs/c920/lowuse_bv.out` lists the public tables used once or never); four are fresh to late autumn or mid-December. Tables the ERW computes from forecasts or models, its own indexes, its internal lists, and tables a model extracted from news are left out.
- Subjects were checked against every earlier question's title (`runs/c920/all_q_titles.txt`): the most-emitting place, transport against power, plants above a million tonnes, the plant giving off the most CO2, the hour of California's battery peak and toxic releases in general are asked already and are not asked again.

**Each table's variables, entities and span were listed before a question was written** (`runs/c920/vars_bw.py`, names only, no values; two table headers print totals, and no question asks for them):
- `eurostat_import_concentration_annual`: the import origin concentration index (0 spread over many origins, 1 one origin) by country and fuel (SIEC codes, G3000 natural gas and O4100_TOT crude oil among 43), 27 countries, 2015 to 2024.
- `eurostat_supply_diversity_annual`: the diversity index of energy supply, 27 countries, 1992 to 2024.
- `eurostat_nuclear_fuel_cycle_annual`: enrichment capacity, fresh and MOX fuel production and capacity, reprocessing, nuclear heat, 40 areas, 2009 to 2024.
- `desnz_uk_capacity_by_connection_annual`: the UK's installed capacity at year end by connection (transmission or distribution) and fuel, Great Britain, Northern Ireland and the UK, 2011 to 2025, MW.
- `desnz_uk_mpp_capacity_countries_annual`: the major power producers' de-rated capacity in England and Wales, Scotland and Northern Ireland by fuel and plant type, and each country's share, 1999 to 2025, MW.
- `egrid_subregions_annual`: eGRID2023's 27 subregions: capacity, generation, CO2, emission rates and resource mix shares, 2023 only.
- `epa_ghg_inventory_annual`: EPA's greenhouse gas inventory by economic sector, direct and with electricity's emissions distributed to its users, 1990 to 2022, tCO2e.
- `epa_ghgrp_facility_emissions`: each facility's reported emissions by segment (onshore oil and gas production by basin among them), 2015 to 2023, tCO2e.
- `eia861_operational_data`: each utility's summer and winter peak demand and its sources and dispositions of energy (energy_losses and total_disposition among them), by state, 2015 to 2025.
- `census_qss_utilities_hosting_quarterly`: revenue of the utilities (NAICS 22, 2211 electric power, 2212 gas, 2213 water) and of data processing and hosting (518), quarterly, 2003-10 to 2024-10, USD.
- `eia923_plant_fuel_annual`: each power plant's net generation and fuel consumed by fuel, 2001 to 2024.
- `epa_tri_energy_releases_annual`: the energy industries' toxic releases by facility, chemical and year (Electric Utilities among five sectors), 2015 to 2023, pounds or grams.
- `eia930_daily_total_interchange`: each balancing authority's net flow with all its neighbours by day, positive when it exports, 2019 to 15 December 2026, MWh.
- `carbon_intensity_daily`: CO2 per MWh of each of seven grids' and the lower 48's generation and demand by day, 2 July 2018 to 29 November 2026, kg a MWh.
- `caiso_battery_storage`: California's batteries' output every five minutes (positive discharge, negative charging), 24 August 2025 to 16 December 2026, MW.

**Each question names its span**, from the newest year, month or day each table gives (above).

## BW1. Europe's suppliers and its fuel

- **q1441.** In how many of the 27 European Union countries were natural gas imports concentrated on few origins (an import origin concentration index of 0.5 or more) in 2024, against 2021? (`eurostat_import_concentration_annual`)
- **q1442.** In how many European Union countries did all crude oil imports come from a single origin (an index of 1) in 2024, against 2015? (`eurostat_import_concentration_annual`)
- **q1443.** In how many of the 27 European Union countries was the energy supply more diverse in 2024 than in 2014, and which country's was the most diverse? (`eurostat_supply_diversity_annual`)
- **q1444.** How much fresh nuclear fuel did European Union countries make in 2024, against 2014, and in which countries? (`eurostat_nuclear_fuel_cycle_annual`)

## BW2. Britain

- **q1445.** How much of the UK's solar capacity was connected to the local distribution networks rather than the transmission grid at the end of 2025, and which fuel had the most capacity on the distribution networks, against 2011? (`desnz_uk_capacity_by_connection_annual`)
- **q1446.** What share of the major power producers' de-rated capacity was in Scotland in 2025, against 1999, and in which year did each country last hold coal-fired capacity? (`desnz_uk_mpp_capacity_countries_annual`)

## BW3. America's plants, emissions and utilities

- **q1447.** Which of eGRID's subregions had the highest and the lowest CO2 per MWh generated in 2023, and in how many was it above 500 kg? (`egrid_subregions_annual`)
- **q1448.** In how many of eGRID's subregions did wind and solar together make a larger share of electricity than coal in 2023? (`egrid_subregions_annual`)
- **q1449.** With electricity's emissions given to the sectors that use it, which sector's greenhouse gas fell the most from 2005 to 2022: homes, businesses, industry, transport or farming? (`epa_ghg_inventory_annual`)
- **q1450.** Which oil and gas basin's onshore production reported the most greenhouse gas in 2023, against 2015? (`epa_ghgrp_facility_emissions`)
- **q1451.** In how many states was the utilities' summed winter peak demand above their summed summer peak in 2025, against 2015? (`eia861_operational_data`)
- **q1452.** What share of the electricity America's utilities disposed of was lost in 2025, against 2015, and in which states the most? (`eia861_operational_data`)
- **q1453.** How much did America's data processing and hosting firms take in during the last quarter of 2024, against its electric power firms, and against the same quarter of 2014? (`census_qss_utilities_hosting_quarterly`)
- **q1454.** How many American power plants made electricity from coal in 2024, against 2014 and 2004? (`eia923_plant_fuel_annual`)
- **q1455.** How much mercury did America's electric utilities release in 2023, against 2015? (`epa_tri_energy_releases_annual`)
- **q1456.** How many American power plants made electricity from distillate fuel oil in 2024, and how much, against 2014? (`eia923_plant_fuel_annual`)

## BW4. The grid this autumn and this December

- **q1457.** How much electricity did California's grid (CAISO) take in from its neighbours from 1 to 14 December 2026, against the same days of each year from 2019? (`eia930_daily_total_interchange`)
- **q1458.** On how many days from 1 January to 14 December 2026 did Texas's grid (ERCOT) send out more electricity than it took in, against the same days of each year from 2019? (`eia930_daily_total_interchange`)
- **q1459.** What was the CO2 per MWh of the lower 48's generation from 1 to 29 November 2026, against the same days of each year from 2018? (`carbon_intensity_daily`)
- **q1460.** How much energy did California's batteries give to the grid from 1 September to 30 November 2026, against the same months of 2025? (`caiso_battery_storage`)
