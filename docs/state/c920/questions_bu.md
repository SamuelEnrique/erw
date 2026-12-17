# Chain 920, Part BU: twenty questions (q1401 to q1420), written before any table's figures were opened for them (17 December 2026, about 06:20 UTC)

The next twenty, in the way of Parts A to BT: questions a reader of December, the holidays and the turn of the year might ask. Each was written down before any of its tables' figures was opened for this part.

**Which tables.**
- Each table is public in `docs/licenses.md` (its "ERW verdict" column, read for every table here before it was chosen).
- Spans come from `coverage.csv` and each table's own header. Tables the ERW computes from forecasts or models, its own indexes of attention, its internal lists, and tables whose facts were extracted by a model from news are left out. `rrc_lease_production_monthly` (Martin County only, flagged internal in its header) and `nrc_event_notifications` (25 rows) were looked at and left out.
- Most of these tables had answered one question in an earlier part, or none; Part BU asks of them what no earlier question counted.

**Each table's variables, entities and span were listed before a question was written** (`runs/c920/vars_bu.py`, names only, no values; Part BS's and BT's lessons):
- `usdm_drought_state_weekly`: d0 to d4 and none, percent of each of the 48 states' area, cumulative (d1 is moderate drought or worse), weekly maps to 20 October 2026.
- `wfigs_wildfires`: every fire of 1,000 acres or more discovered from 2015, its state, final acres (or the incident's size where no final acres are given), to 21 October 2026.
- `fema_disaster_declarations`: each declaration and designated area from 2015, its type (major disaster, emergency, fire management) and state, declared to 17 October 2026.
- `usgs_comcat_earthquakes_south_central`: earthquakes of magnitude 2.5 or more from 2010 in the box of Oklahoma, Kansas, Texas and New Mexico, with the place's state, to 22 October 2026.
- `usgs_streamflow_daily`: the daily mean flow at 8 gauges below large hydropower dams, 2015 to 22 October 2026.
- `noaa_uscrn_solar_monthly`: the month's average daily solar radiation at 8 NOAA reference stations near California's and Texas's solar fleets, to September 2026.
- `ercot_zone_load_hourly`: ERCOT's hourly load in its 8 weather zones and its own total, 2015 to 30 November 2026.
- `boem_ogor_lease_production_monthly`: oil and gas by federal offshore lease in the Gulf, 1996 to June 2026.
- `onrr_revenue_monthly`: what ONRR collects, by state, county, land category (onshore, offshore), revenue type (royalties among six) and commodity, 2003 to August 2026.
- `eia_world_oil_monthly`: production, consumption and stocks by country and product (57 is crude oil including lease condensate; 53 total petroleum), to July 2026.
- `wb_commodity_prices_monthly`: 15 World Bank series, of them 9 energy (crude oil average, Brent, Dubai and WTI; Australian and South African coal; natural gas in Europe and the US, and LNG in Japan), to September 2026.
- `eia_gas_trade_country_monthly`: US gas exports and imports by country and mode (pipeline, LNG by vessel), volumes and prices, 1973 to July 2026.
- `eurostat_crude_imports_monthly`: crude oil imports of 35 European countries by partner, 2016 to September 2026 (the newest month each country gives).
- `statcan_electricity_trade_monthly`: each province's deliveries to and receipts from the United States and other provinces, 2008 to July 2026.
- `statcan_electricity_generation_monthly`: generation by province, class of producer and type (hydraulic turbine among them), 2008 to July 2026.
- `interchange_pair_monthly`: the net flow between every pair of balancing authorities and of EIA's regions, each side's report and their mean, July 2018 to December 2026 (December partial).
- `hifld_transmission_lines`: lines of 230 kV and above, their voltage and status (in service, under construction, inactive), the layer of November 2026.

**Each question names its span**, from the newest month, week or day each table gives (above).

**Checked against the 1,400 questions before them by subject words, in every part.** Dropped before writing:
- strong geomagnetic storms in 2026 (q381, q1101);
- renewable fuel credits by type (q956);
- coal mines closed by state (q755, q1314, q1072);
- the Federal Reserve's index of utilities' output against every year (q996);
- the Colorado River's reservoirs above Lake Powell (q1062);
- crude oil imports by country of origin (q1353, q961).

**Round Y70's lessons, applied to the choice:**
- **Count only where the comparison bites:** q1410 and q1411 count only countries producing or using oil at size; q1402 counts fires of 10,000 acres or more.
- **One place of size:** q1404 sets Texas against Oklahoma; q1407 asks of Texas's grid zone by zone.
- **Every year, not one:** q1401 to q1404 count each year held.
- **Say which list and month:** q1420 names November 2026's layer.

## BU1. The year's weather and the land

- **q1401.** In how many of the 48 contiguous states was a tenth or more of the land in drought (moderate or worse) on the map of 20 October 2026, against the map nearest the same day of each year from 2015? (`usdm_drought_state_weekly`)
- **q1402.** In how many states did a wildfire that burned 10,000 acres or more start from 1 January to 21 October 2026, against the same days of each year from 2015? (`wfigs_wildfires`)
- **q1403.** In how many states (DC counted) did the federal government declare a major disaster from 1 January to 17 October 2026, against the same days of each year from 2015? (`fema_disaster_declarations`)
- **q1404.** In how many of the years from 2010 to 2025 did Texas record more earthquakes of magnitude 3 or more than Oklahoma, and did it from 1 January to 22 October 2026? (`usgs_comcat_earthquakes_south_central`)
- **q1405.** At how many of the 8 river gauges below large hydropower dams did the river run lower, on average, from 1 January to 21 October 2026 than the median of the same days of 2015 to 2025? (`usgs_streamflow_daily`)
- **q1406.** At how many of the 8 NOAA reference stations near California's and Texas's solar farms was the sunshine (daily solar radiation) from January to September 2026 above that of the same months of 2025? (`noaa_uscrn_solar_monthly`)

## BU2. Texas's grid

- **q1407.** In how many of ERCOT's eight weather zones was the busiest hour from January to November 2026 the highest of any year from 2015, and was ERCOT's own? (`ercot_zone_load_hourly`)

## BU3. Oil and gas, at home and abroad

- **q1408.** In how many of the months from January to June 2026 did federal leases in the Gulf produce more oil than in any month from 1996 to 2025? (`boem_ogor_lease_production_monthly`)
- **q1409.** In how many states did the federal government collect less in royalties on oil and gas from federal onshore land in the twelve months September 2025 to August 2026 than in the twelve months before? (`onrr_revenue_monthly`)
- **q1410.** Of the countries that produced 100,000 barrels a day of crude oil or more from January to July 2025, in how many was production higher from January to July 2026? (`eia_world_oil_monthly`)
- **q1411.** Of the countries that used 500,000 barrels a day of oil or more from January to July 2025, in how many was use lower from January to July 2026? (`eia_world_oil_monthly`)
- **q1412.** Of the World Bank's nine energy prices (four crude oils, two coals, three gases), how many were lower in September 2026 than in September 2025, and how many lower than in September 2022? (`wb_commodity_prices_monthly`)
- **q1413.** To how many countries did America ship LNG in the twelve months August 2025 to July 2026, against the twelve months to July 2016 and to July 2021? (`eia_gas_trade_country_monthly`)
- **q1414.** In how many of the months from January to July 2026 did America send Mexico more natural gas by pipeline than in any month before? (`eia_gas_trade_country_monthly`)
- **q1415.** In how many European Union countries did crude oil from the United States make up a tenth or more of crude oil imports from January to September 2026, against the same months of 2019? (`eurostat_crude_imports_monthly`)
- **q1416.** In how many European Union countries did any crude oil arrive from Russia from January to September 2026, against the same months of 2021? (`eurostat_crude_imports_monthly`)

## BU4. Canada's power

- **q1417.** In how many of Canada's provinces did deliveries of electricity to the United States fall from January to July 2026, against the same months of 2025? (`statcan_electricity_trade_monthly`)
- **q1418.** In how many of Canada's provinces did hydropower make less electricity from January to July 2026 than in the same months of 2025? (`statcan_electricity_generation_monthly`)

## BU5. The wires

- **q1419.** Between how many pairs of EIA's neighbouring regions did electricity flow the other way, net, from January to November 2026 than in the same months of 2019? (`interchange_pair_monthly`)
- **q1420.** How many transmission lines of 765 kV or more are under construction in the federal map of November 2026, against those in service, and how many kilometres of line is that? (`hifld_transmission_lines`)
