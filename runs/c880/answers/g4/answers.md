Q8. On the shortest day of the year, how much of California's power comes from the sun, against the longest day?
status: answered
finding: On 21 December 2025 the sun gave California's main grid 18.6% of the day's power, half its 37.9% share on 21 June 2025.
numbers: 21 Dec 2025 (Pacific day): solar 97,602 MWh of 523,643 MWh supplied, 18.64%; 21 Jun 2025: solar 200,121 MWh of 528,758 MWh, 37.85%; highest solar hour 13,479 MW (21 Dec) and 17,632 MW (21 Jun). The same days a year earlier: 21 Dec 2024 16.56%, 21 Jun 2024 32.90%. Newest date used: 22 Dec 2025 07:00 UTC (end of the Pacific day 21 Dec 2025).
tables: caiso_fuel_supply (entity caiso:ISO, all thirteen *_mw variables: solar, wind, geothermal, biomass, biogas, small_hydro, coal, nuclear, natural_gas, large_hydro, batteries, imports, other); caiso_fuel_supply_history for the 2024 days.
route 1: pandas (q8_23.py): hours converted to Pacific time, solar MWh over the sum of all thirteen columns (batteries net, charging negative; imports net) for the day: 18.64% and 37.85%, 24 hours each day.
route 2: awk on the raw rows (route2_caiso.sh), UTC hours 08:00 21 Dec to 07:00 22 Dec and 07:00 21 Jun to 06:00 22 Jun, 312 rows each (24 hours x 13 columns): 97,602 / 523,643 = 18.64% and 200,121 / 528,758 = 37.85%. Agree exactly.
comparison: the longest day of the same year, 37.85%, same table; the shortest day a year before, 16.56%.
chart idea: x axis the hour of day (Pacific), y axis solar MW, two curves, 21 June and 21 December 2025; the winter curve is shorter and lower.
careful: the denominator is CAISO's supply by fuel, which is about the load CAISO serves (batteries and imports netted; leaving out battery charging and exports, the shares are 17.1% and 32.9%). Rooftop solar is not in these figures (it lowers the load instead), so the sun's real share is higher on both days. CAISO covers about four fifths of California, not the whole state. One day each: a cloudy or clear solstice moves the figure; 21 June 2025 was a Saturday with low demand.
surprise, your own honest view, 1 to 5: 3
license: caiso_fuel_supply and caiso_fuel_supply_history: public (CAISO public system data; cite "California ISO, Today's Outlook"); verdict CAISO "may be public": credit the California ISO and keep its notices.

Q9. What keeps the lights on in Texas at 6 pm on a winter evening, against a summer evening?
status: answered
finding: At 6 pm on December 2025 evenings Texas ran on gas (44%), wind (28%) and coal (14%); the sun gave nothing, against 20% on July evenings.
numbers: hour 6 to 7 pm Central, average share of net generation. December 2025 (23 of 31 evenings held): natural gas 44.1%, wind 27.6%, coal 13.8%, nuclear 9.5%, batteries 4.6%, solar 0.0%, hydro and other 0.4%; mean total 53,949 MW. July 2025 (31 of 31 evenings): natural gas 44.6%, solar 19.9%, wind 17.0%, coal 11.5%, nuclear 6.7%, batteries 0.1%, hydro and other 0.3%; mean total 74,743 MW. Newest date used: 2026-01-01 00:00 UTC (6 pm Central, 31 December 2025).
tables: eia930_region_fuel_hourly (entity eia930:TEX, variables net_generation_natural_gas_mw, _coal_mw, _nuclear_mw, _wind_mw, _solar_mw, _hydro_mw, _storage_mw, _other_mw); cross-check eia930_ba_wind_solar_hourly and eia930_ba_supply_hourly (entity eia930:ERCO, net_generation_wind_mw, net_generation_solar_mw, net_generation_mw).
route 1: pandas (q9.py): hours converted to America/Chicago, hour starting 18:00 kept, mean MW per fuel over the month, each over the mean total: shares as above.
route 2: awk on the raw rows (q9_awk.out), UTC 23:00 on 1 to 31 July and UTC 00:00 on 2 December to 1 January: every share identical to the tenth (gas 44.1 / 44.6, wind 27.6 / 17.0, coal 13.8 / 11.5, solar 0.0 / 19.9). Agree. Third check against the balancing authority tables on the same 23 December evenings: total 53,810 MW against 53,949 MW, wind share 27.70% against 27.63%; July wind 17.0% and solar 19.9% in both. Agree.
comparison: the same hour on July 2025 evenings, same table (above).
chart idea: two stacked bars (July evening, December evening) of fuel shares at 6 pm; or 24 hours of a December day as stacked areas, with the sun gone by 6 pm and wind and batteries taking its place.
careful: December rests on 23 of 31 evenings: the region table leaves out an hour when EIA's fuel figures do not add up to the grid's net generation within 5 percent (5, 6, 7, 9, 10, 11, 13 and 14 December are out); on all 30 evenings the balancing authority table holds, wind's share is 27.0%, so the gap moves wind by under a point. Wind varies greatly from one evening to the next; an average hides calm, cold evenings when gas and coal carry far more. One month of one year each. EIA-930 figures are the operators' first reports and can be revised.
surprise, your own honest view, 1 to 5: 3
license: eia930_region_fuel_hourly, eia930_ba_wind_solar_hourly, eia930_ba_supply_hourly: public (U.S. Energy Information Administration); verdict EIA "may be public", acknowledge "Source: U.S. Energy Information Administration" with the date.

Q18. How much battery storage did the US build in 2026 against 2025 (same months)?
status: answered
finding: From January to October 2026 America switched on 13,099 megawatts of batteries, 8% more than in 2025's same months, over six Hoover Dams.
numbers: batteries entering service January to October 2026: 13,099 MW nameplate, 156 units, 35,521 MWh of storage; January to October 2025: 12,179 MW, 159 units, 35,516 MWh. Growth +920 MW (+7.6%); storage energy unchanged. Inventory: EIA-860M as of October 2026 (newest operating month used: October 2026).
tables: eia860m_operating_generators (energy_source MWH, operating_year 2025 and 2026, operating_month 1 to 10, capacity_mw, energy_capacity_mwh); cross-check storage_buildout_monthly (entity us:total, battery_operating_mw).
route 1: pandas (q18_19.py): sum of capacity_mw for energy_source MWH by operating year: 12,179.0 MW (2025) and 13,099.0 MW (2026).
route 2: gawk on the raw rows (field 26 MWH, fields 33 and 34): 12,179 MW, 159 units and 13,099 MW, 156 units. Agree exactly. Third check: the fleet's growth in storage_buildout_monthly, December to October: +11,850.5 MW in 2025 (27,634.3 to 39,484.8) and +13,089.0 MW in 2026 (43,683.2 to 56,772.2); net of retirements, close to the built figures.
comparison: Hoover Dam, nameplate capacity about 2,080 MW: 13,099 MW is 6.3 Hoover Dams (2025: 5.9). Source: Bureau of Reclamation, Hoover Dam power FAQ, https://www.usbr.gov/lc/hooverdam/faqs/powerfaq.html ("The plant has a nameplate capacity of about 2,080 megawatts"), read 11 December 2026.
chart idea: bars by month, January to October, 2025 against 2026, MW of batteries entering service; or the fleet line from storage_buildout_monthly rising from 148 MW in January 2015 to 56,772 MW in October 2026.
careful: EIA-860M's newest months fill in later as owners report, so 2026 (and October above all) will likely rise in later inventories while 2025 has had a year to settle. A unit built in 2025 and retired by October 2026 is not in this inventory. Megawatts are power, not energy: a battery gives its megawatts for about two to four hours, Hoover for as long as the water lasts, so "six Hoover Dams" is about output at one moment only. Texas alone added 5,696 MW in 2026.
surprise, your own honest view, 1 to 5: 2
license: eia860m_operating_generators: public (EIA-PD); verdict EIA "may be public". storage_buildout_monthly: public (ERW derived, inherits EIA).

Q19. How much solar did the US build in 2026 against 2025, same months?
status: answered
finding: America switched on 20,539 megawatts of solar from January to October 2026, 4% less than the same months of 2025, about ten Hoover Dams.
numbers: solar entering service January to October 2026: 20,538.7 MW nameplate, 388 units; January to October 2025: 21,311.6 MW, 497 units. Change -772.9 MW (-3.6%). Inventory EIA-860M as of October 2026 (newest operating month: October 2026).
tables: eia860m_operating_generators (energy_source SUN, operating_year 2025 and 2026, operating_month 1 to 10, capacity_mw).
route 1: pandas (q18_19.py): 21,311.6 MW (2025) and 20,538.7 MW (2026).
route 2: gawk on the raw rows (field 26 SUN): 21,311.6 MW, 497 units and 20,538.7 MW, 388 units. Agree exactly.
comparison: Hoover Dam, about 2,080 MW: 20,539 MW is 9.9 Hoover Dams (2025: 10.2). Source: https://www.usbr.gov/lc/hooverdam/faqs/powerfaq.html, read 11 December 2026.
chart idea: bars by month, January to October, 2025 against 2026, MW of solar entering service (2026 was behind in February and March and ahead in April, September and October).
careful: the drop is small (under 4%) and lies within what late reports usually add: EIA-860M's newest months fill in later, so 2026 may end up level with or above 2025. Utility-scale plants of 1 MW and more only; rooftop solar is not here. Nameplate MW, not energy: solar runs a fraction of the day, so ten Hoover Dams of solar make much less than ten Hoovers' energy.
surprise, your own honest view, 1 to 5: 3
license: eia860m_operating_generators: public (EIA-PD); verdict EIA "may be public".

Q20. Did coal make more or less of America's power in 2026 than in 2025 (same months)?
status: answered
finding: Coal made 15.1% of America's power from January to September 2026, down from 16.6% in the same months of 2025.
numbers: January to September 2026: coal 522.9 million MWh of 3,468.0 million MWh, 15.08%; January to September 2025: 560.3 million MWh of 3,370.9 million MWh, 16.62%. Coal output -6.7% while all generation rose 2.9%. Earlier January to September shares: 2024 15.12%, 2023 16.20%, 2015 34.35%. Newest month used: September 2026.
tables: state_generation_mix_monthly (entity eia:US, net_generation_coal_mwh and all nine groups for the total); route 2 eia_state_generation_monthly (entity eia:generation:US:COW and eia:generation:US:ALL, net_generation).
route 1: pandas (q20_36.py): coal over the sum of all groups (which equals EIA's all-fuels total): 16.62% and 15.08%.
route 2: awk on the raw EIA rows (eia_state_generation_monthly): COW 560,330,386 / ALL 3,370,880,291 = 16.62% (2025) and 522,893,729 / 3,468,022,969 = 15.08% (2026), nine months each. Agree.
comparison: the same nine months of 2025 (16.6%) and of 2024 (15.1%), same table: 2025 was a rise for coal, and 2026 returned to 2024's level.
chart idea: x axis the years 2015 to 2026, y axis coal's January to September share, falling from 34% with a bump in 2021 and 2025.
careful: nine months, not a year: winter (December) is coal's strong season and is left out of both years alike. The newest months are EIA's early figures and are revised. Gas prices and weather drive coal's year-to-year moves more than policy does. Rooftop solar is not in EIA's all-fuels total.
surprise, your own honest view, 1 to 5: 2
license: state_generation_mix_monthly: public (ERW derived, inherits EIA); eia_state_generation_monthly: public domain (EIA); verdict EIA "may be public".

Q23. How many days in 2026 did California's renewables meet all of its demand for at least one hour, against 2025?
status: answered
finding: From January to November 2026, California's renewables matched its whole grid demand for at least an hour on 215 days, up from 182 in 2025.
numbers: Pacific days 1 January to 30 November: 2026 215 days (1,150 hours), 2025 182 days (920 hours). Days held: 330 of 334 (2026), 332 of 334 (2025). Through 10 December: 2026 218 days, 2025 182. Whole 2025: 184 days. The hours fall from 8 am to 5 pm Pacific, most at noon. Newest date used: 10 December 2026 (Pacific).
tables: caiso_fuel_supply (from June 2025) and caiso_fuel_supply_history (to May 2025), entity caiso:ISO, all thirteen *_mw variables.
route 1: pandas (q8_23.py): an hour counts when solar + wind + geothermal + biomass + biogas + small hydro is at least the sum of all thirteen supply columns (batteries and imports net, which is about the load CAISO serves); distinct Pacific days counted: 182 (2025) and 215 (2026).
route 2: awk on the raw rows of both tables (route2_caiso.sh), same rule, distinct UTC dates January to November: 182 days, 920 hours (2025) and 215 days, 1,150 hours (2026). Agree exactly (the qualifying hours fall in the Pacific daytime, when the UTC date is the Pacific date).
comparison: the same months of 2025, 182 days; whole years in the table: 2024 87 days, 2025 184, 2026 218 to date (table begins June 2018; two days in October 2019 also pass the rule, likely a data fault, and none other before 2024).
chart idea: a calendar strip of 2024, 2025 and 2026, one square a day, lit when renewables met the load for an hour; the lit band in spring widens each year.
careful: meeting the load for an hour is not running on renewables alone: gas, nuclear and imports still ran in those hours, and the surplus was exported or stored. Large hydro is left out (California's own renewables definition); counting it would add days. The load here is CAISO's (about four fifths of California) without rooftop solar, which lowers the load and so makes the test easier. Seven days are missing in the two spans together (the connector writes no day short of an interval). A wet or dry year moves the count.
surprise, your own honest view, 1 to 5: 4
license: caiso_fuel_supply and caiso_fuel_supply_history: public (cite "California ISO, Today's Outlook"); verdict CAISO "may be public": credit the California ISO and keep its notices.

Q24. How much solar and wind did California curtail in 2026 against 2025, in homes powered for a year?
status: answered
finding: California's grid threw away 5.3 million megawatt-hours of solar and wind from January to October 2026, enough for 491,000 homes for a year.
numbers: January to October 2026: solar 4,944,663 MWh + wind 353,207 MWh = 5,297,869 MWh; January to October 2025: solar 3,435,650 MWh + wind 273,501 MWh = 3,709,152 MWh; +42.8%. Homes: 490,953 (2026) against 343,726 (2025). January to November (daily table and its monthly sums only): 5,599,122 MWh in 2026 against 3,736,342 MWh in 2025 (+49.9%). Newest date used: 31 October 2026 for the headline, 30 November 2026 for the eleven months.
tables: caiso_curtailment_daily (entity caiso:ISO, curtailed_solar_mwh, curtailed_wind_mwh); caiso_curtailment_intervals (curtailed_solar_day_mwh, curtailed_wind_day_mwh, freq P1D); iso_curtailment_monthly (caiso:ISO, same variables).
route 1: awk on caiso_curtailment_daily, days 1 January to 31 October: 3,709,151.7 MWh (2025, 304 days) and 5,297,869.4 MWh (2026, 304 days).
route 2: awk on caiso_curtailment_intervals, daily rows, same days: 3,435,650.4 + 273,501.3 and 4,944,662.9 + 353,206.5 MWh, 304 days each. Agree exactly. (For January to November, iso_curtailment_monthly gives the same totals as the daily table, but it is derived from it, so November rests on one table.)
comparison: an average US home used 10,791 kWh in 2022 (EIA, "How much electricity does an American home use?", https://www.eia.gov/tools/faqs/faq.php?id=97&t=3, page last updated 8 January 2024, read 11 December 2026). 5,297,869 MWh / 10.791 MWh = 490,953 homes; the same ten months of 2025, 343,726 homes.
chart idea: bars by month, 2025 against 2026, MWh curtailed; the spring months tower, the summer months nearly empty.
careful: CAISO changed what it publishes: 2025 days come from its five-minute production and curtailment workbooks, 2026 days from its Daily Renewable Report (hourly), and the two have not been compared on the same days, so part of the rise could be the change of source. Ten months; a homes figure for ten months of waste against a full year of a home's use. The waste is energy CAISO asked plants not to make, mostly in spring middays when supply exceeds what the grid can use or export; it is not a whole state's output (CAISO covers about four fifths of California). EIA's home figure is for 2022.
surprise, your own honest view, 1 to 5: 4
license: caiso_curtailment_daily and caiso_curtailment_intervals: public (CAISO); verdict CAISO "may be public": credit the California ISO and keep its notices. iso_curtailment_monthly: public (ERW derived).

Q36. What share of US power was carbon-free (nuclear, hydro, wind, solar) in 2026 against 2025, same months?
status: answered
finding: Nuclear, water, wind and sun made 41.7% of America's power from January to September 2026, up from 40.2% in 2025's same months.
numbers: January to September 2026: 1,447.6 million MWh of 3,468.0 million MWh, 41.74% (nuclear 17.18%, wind 10.58%, solar 8.32%, hydro 5.66%); January to September 2025: 1,354.8 million MWh of 3,370.9 million MWh, 40.19% (nuclear 17.49%, wind 9.95%, solar 7.16%, hydro 5.60%). Same months of 2015: 30.27%. Newest month used: September 2026.
tables: state_generation_mix_monthly (entity eia:US, net_generation_nuclear_mwh, _hydro_mwh, _wind_mwh, _solar_mwh and all groups for the total); route 2 eia_state_generation_monthly (eia:generation:US:NUC, HYC, WND, SUN, ALL).
route 1: pandas (q20_36.py): 40.19% (2025) and 41.74% (2026).
route 2: awk on the raw EIA rows: (589,437,167 + 188,615,185 + 335,423,645 + 241,315,774) / 3,370,880,291 = 40.19% and (595,750,466 + 196,414,791 + 367,014,437 + 288,377,156) / 3,468,022,969 = 41.74%. Agree.
comparison: the same nine months of 2025, 40.2%, same table; the rise of 1.5 points is the largest year-to-year step in the January to September series since 2020 (2019 to 2020 +2.1 points), checked for 2015 to 2026 only.
chart idea: x axis the years 2015 to 2026, y axis the January to September carbon-free share, a steady climb from 30% to 42%, with solar's slice growing fastest.
careful: nine months, not a year. Geothermal and biomass are left out (as the question asks), and rooftop solar is outside EIA's total (adding it would raise the share). Pumped storage is a small negative in the total. The newest months are EIA's early figures. A wet or windy year moves hydro and wind.
surprise, your own honest view, 1 to 5: 2
license: state_generation_mix_monthly: public (ERW derived, inherits EIA); eia_state_generation_monthly: public domain (EIA); verdict EIA "may be public".
