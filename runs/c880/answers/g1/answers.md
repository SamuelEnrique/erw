Q2. Is Christmas Day really quieter on the grid than an ordinary December Sunday?
status: answered
finding: On Christmas Day 2025 America used 19% less electricity than an early-December weekday, and still 15% less than a December Sunday.
numbers: Lower 48 demand, one Eastern day, million MWh (EIA's day). 2025: Christmas (Thursday) 9.993; weekdays 1 to 20 Dec (15 days) 12.361, Christmas -19.2%; Sundays 7, 14, 21 Dec 11.762, Christmas -15.0%. 2024: Christmas (Wednesday) 10.406; weekdays 11.754 (-11.5%); Sundays 1, 8, 15, 22 Dec 11.215 (-7.2%). 2023: Christmas (Monday) 9.610; weekdays 11.315 (-15.1%); Sundays 3, 10, 17, 24 Dec 10.159 (-5.4%). 2022: Christmas (Sunday, Winter Storm Elliott) 12.761; weekdays 11.305 (+12.9%); Sundays 10.724 (+19.0%). Also held: 2021 -14.6% / -9.7%; 2020 -2.9% / +6.7%; 2019 -16.4% / -7.5%. Newest day used 25 Dec 2025.
tables: eia930_daily_demand (entity eia930:US48, variable demand_mwh); check: eia930_ba_demand_hourly (every balancing authority, demand_mw, summed by hour then by Eastern day)
route 1: pandas on EIA's own Lower 48 daily rows: 2025 Christmas 9,992,574 MWh, -19.2% against weekdays, -15.0% against Sundays.
route 2: sum of every balancing authority's hourly demand from EIA's six-month files, Eastern day, only days with every hour of every authority held (12 of the 15 weekdays and 2 of the 3 Sundays of Dec 2025 are held). Christmas 2025 10,012,065 MWh (0.2% above route 1). On the same held days: route 2 -18.7% (weekdays) and -16.1% (Sundays) against route 1 -18.4% and -15.8%. Agree within 0.3 points. 2021 to 2024 agree to the first decimal; awk on the raw rows gives the same Christmas values (9,992,574 for 2025, 10,406,140 for 2024).
comparison: the average December Sunday before Christmas, same table: 11.762 million MWh in 2025.
chart idea: one bar per year 2019 to 2025: Christmas, the average December weekday and the average December Sunday, million MWh; the Christmas bar moves with the weather.
careful: "19% below weekdays" is right for 2025 but against a Sunday the gap is 15%, and in most years only 5% to 10%; 2025's gap is the largest held. Weather decides a lot: Christmas 2022 (a storm) was the busiest of the month, and a cold 15 December 2025 lifts the weekday average. The daily rows for December 2025 were read from EIA on 4 October 2026; the six-month file (revised November 2026) runs 0.2% to 2.1% higher on some December 2025 days, so the percentages can move by a few tenths.
surprise, your own honest view, 1 to 5: 3
license: eia930_daily_demand: public (sources.csv eia930:daily_demand); eia930_ba_demand_hourly: public (sources.csv eia:gridmonitor/sixMonthFiles); license_verdicts.csv EIA: may be public, acknowledgment asked: "Source: U.S. Energy Information Administration" with the date.

Q3. Which day of the year does America use the least electricity?
status: answered
finding: Not Christmas: in five of the last seven years America's quietest day for electricity was Easter Sunday.
numbers: lowest day of each full year, Lower 48, million MWh (EIA's Eastern day), with Christmas and New Year's Day ranks (1 = lowest of the year). 2019: Sun 21 Apr (Easter) 8.548; Christmas 25th lowest, 1 Jan 73rd. 2020: Sun 5 Apr 8.423 (early pandemic; Easter 12 Apr was 5th lowest); Christmas 231st, 1 Jan 121st. 2021: Sun 4 Apr (Easter) 8.709; Christmas 20th, 1 Jan 126th. 2022: Sun 30 Oct 9.157 (Easter 17 Apr 4th lowest); Christmas 301st (storm), 1 Jan 49th. 2023: Sun 9 Apr (Easter) 9.033; Christmas 19th, 1 Jan 9th. 2024: Sun 31 Mar (Easter) 9.190; Christmas 91st, 1 Jan 133rd. 2025: Sun 20 Apr (Easter) 9.667; Christmas 23rd, 1 Jan 94th. Every year's lowest day is a spring or autumn Sunday. Full years 2019 to 2025; every day of each held.
tables: eia930_daily_demand (eia930:US48, demand_mwh); check: eia930_ba_demand_hourly (all authorities, demand_mw); Easter dates from python dateutil.easter (Western Easter, computed, not an outside fact)
route 1: pandas, minimum and rank of each year's 365 or 366 EIA daily rows: as above.
route 2: sum of every authority's hourly demand by Eastern day (days with every hour held, 285 to 364 a year): same lowest day in 2020, 2021, 2022, 2023, 2024, 2025 (9.667 in 2025, agree); 2019's Easter Sunday is not a complete day in route 2, so 2019 was checked instead by the sum of EIA's 13 regions in the daily table (equal to the Lower 48 row on all 2,898 days). Christmas ranks agree within 3 places among the days route 2 holds (2025: 22nd, 2024: 89th, 2023: 19th).
comparison: Christmas Day of the same year: 9.993 in 2025, 3% above Easter Sunday 2025 (9.667) and 23rd lowest.
chart idea: one strip per year, every day a dot by its use, the lowest day, Easter, Christmas and New Year's Day marked; spring and autumn Sundays sink to the bottom each year.
careful: Easter falls in mild spring weather when neither heating nor cooling runs; Christmas is in winter, so it is quiet for a working day but has heating load. A warm or cold spell moves the ranks (Christmas 2022 was 301st). 2026 is not a full year (its lowest so far is Sunday 8 March, 9.645).
surprise, your own honest view, 1 to 5: 4
license: eia930_daily_demand: public; eia930_ba_demand_hourly: public; EIA verdict may be public, with the acknowledgment.

Q4. Does midnight on New Year's Eve show on the grid?
status: answered
finding: No spike at midnight: on New Year's Eve 2025 America's use kept falling, but half as fast as on an ordinary December night.
numbers: Lower 48 hourly demand, Eastern time, hour starting 23:00 to hour starting 00:00. New Year's Eve 2025 into 2026: 486.3 GW to 478.2 GW, a fall of 8.1 GW; the ordinary night two weeks before (Wed 17 to Thu 18 Dec 2025, same weekday): 482.8 to 466.6 GW, a fall of 16.2 GW. From 8 pm to 3 am Eastern: New Year's night 517.4 to 460.6 GW (-11.0%); the ordinary night 522.9 to 441.8 GW (-15.5%). Earlier years, fall into the midnight hour, New Year's Eve against the ordinary night: 2019: -11.7 against -17.3 GW; 2021: -13.2 against -18.7; 2022: -10.9 against -12.0; 2023: -9.1 against -15.1; 2024: -9.8 against -18.9. New Year's Eve 2018 and 2020 not fully held (a balancing authority missing). Newest hour used 1 Jan 2026 03:00 Eastern.
tables: eia930_ba_demand_hourly (every balancing authority, demand_mw, summed per hour)
route 1: pandas: the hourly sum of every authority, an hour kept only when every authority reporting within 7 days has a value; cleaning rules: a value below 0 or above twice the authority's 99th percentile removed (16 rows, all SEC), and a one-hour jump more than 25% and more than 5,000 MW from the median of the four hours around it removed (154 rows, for example PJM printing 224,345 MW for one hour on 13 July 2020); the 2025 figures above.
route 2: awk on the raw table rows, summing every demand_mw row of each hour: 31 Dec 2025 23:00 ET 486,342 MW, 1 Jan 00:00 ET 478,235 MW; 17 Dec 23:00 ET 482,763, 18 Dec 00:00 ET 466,601. Agree exactly.
comparison: the same hours of Wednesday 17 December 2025, two weeks earlier and the same weekday (the night one week before is Christmas Eve, not ordinary).
chart idea: two lines, 8 pm to 3 am Eastern, New Year's Eve and an ordinary December night; the ordinary night drops steeply as America goes to bed, New Year's Eve declines gently.
careful: an hour is an average, so a burst of a few minutes would not show. Midnight Eastern is 9 pm on the Pacific coast, so the country does not hit midnight at once. The two nights' weather differs (New Year's night 2025 stayed about 4% higher by 3 am, partly cold). The holiday week also lowers the evening's starting level in most years.
surprise, your own honest view, 1 to 5: 3
license: eia930_ba_demand_hourly: public (sources.csv eia:gridmonitor/sixMonthFiles); EIA verdict may be public, with the acknowledgment.

Q10. Does New Year's Day use less power than Christmas?
status: answered
finding: Usually not: in five of the last seven holiday seasons America used more electricity on New Year's Day than on Christmas.
numbers: Lower 48, one Eastern day, million MWh, New Year's Day against the Christmas just before it (always the same weekday): 2019-20: 9.889 against 9.386 (+5.4%); 2020-21: 10.217 against 10.803 (-5.4%); 2021-22: 9.946 against 9.238 (+7.7%); 2022-23: 9.389 against 12.761 (-26.4%, Christmas in Winter Storm Elliott); 2023-24: 10.655 against 9.610 (+10.9%); 2024-25: 10.627 against 10.406 (+2.1%); 2025-26: 11.460 against 9.993 (+14.7%). Newest day used 1 Jan 2026.
tables: eia930_daily_demand (eia930:US48, demand_mwh); check: eia930_ba_demand_hourly (all authorities, demand_mw, by Eastern day)
route 1: pandas on EIA's daily rows: as above.
route 2: the sum of every authority's hourly demand by Eastern day, for the pairs where both days are complete: 2021-22 +7.7%, 2022-23 -26.4%, 2023-24 +11.4%, 2024-25 +2.1%, 2025-26 +14.5%. Agree on direction in every pair and within 0.5 points; awk on the raw daily rows gives 11,459,648 MWh for 1 Jan 2026 and 9,992,574 for Christmas 2025, as route 1. The 2019-20 and 2020-21 pairs are checked only by the 13-region sum in the daily table (equal).
comparison: Christmas Day, a week earlier and the same weekday.
chart idea: paired bars per holiday season 2019-20 to 2025-26, Christmas and New Year's Day; New Year's bar is usually the taller, except in the two seasons when Christmas was very cold.
careful: one day each, so the weather on the two days decides the gap in any one year (2022's storm). Both holidays fall on the same weekday, which keeps the comparison fair. New Year's Day often opens a cold January, which adds heating.
surprise, your own honest view, 1 to 5: 3
license: eia930_daily_demand: public; eia930_ba_demand_hourly: public; EIA verdict may be public, with the acknowledgment.

Q16. When was America's busiest hour for electricity in 2026, and did it break the record?
status: answered
finding: America's busiest hour of 2026 was 5 pm Eastern on 2 July, at 753,630 megawatts, about 1% short of July 2025's record.
numbers: highest hour of each year, Lower 48 demand, hour start in Eastern time: 2018 (from 1 July only) 691,199 MW, 9 Aug 5 pm; 2019 710,116 MW, 19 Jul 5 pm; 2020 694,353 MW, 24 Aug 5 pm; 2021 719,652 MW, 12 Aug 4 pm; 2022 742,599 MW, 20 Jul 5 pm; 2023 741,816 MW, 27 Jul 5 pm; 2024 745,020 MW, 15 Jul 5 pm; 2025 760,649 MW, 29 Jul 5 pm (the highest the table holds); 2026 753,630 MW, 2 Jul 5 pm, 7,019 MW (0.9%) below the record. New highs were set in 2019, 2021, 2022, 2024 and 2025, not in 2020, 2023 or 2026. Table from 1 July 2018; newest complete hour used 3 Dec 2026 23:00 Eastern (summer 2026 fully covered).
tables: eia930_ba_demand_hourly (every balancing authority, demand_mw, summed per hour)
route 1: pandas, the highest complete hour per Eastern year after the cleaning rules of Q4 (an hour counts only when every reporting authority has a value; 16 plus 154 faulty authority-hours removed; without the second rule, a PJM fault of 13 July 2020 would have made a false record of 776,575 MW).
route 2: awk on the raw rows, every demand_mw row of the hour summed: 29 Jul 2025 21:00 UTC 760,649 MW (53 authorities); 2 Jul 2026 21:00 UTC 753,630 MW (53); 15 Jul 2024 745,020 MW. Agree exactly. EIA's own Lower 48 daily rows agree in order: 29 Jul 2025 is the busiest day the daily table holds (15.350 million MWh) and 2 Jul 2026 the second (15.289). Hours left out as incomplete were checked: none, with its missing authorities at their highest, could pass 745,000 MW except the removed PJM fault hour and the newest, nearly empty hour of the table.
comparison: the record hour, 760,649 MW at 5 pm Eastern on 29 July 2025, same table.
chart idea: one dot per year, 2018 to 2026, the year's highest hour in megawatts, with a step line for the running record; 2026 sits just under the 2025 step.
careful: peaks follow heat waves, so one hot afternoon sets them, not a trend alone. 2018 covers July to December only, and one 2018 hour with a balancing authority missing already summed 705,706 MW, so 2018's true peak was at least that. "Record" means since July 2018, not ever. EIA revises these files; the 2026 figures are from the file EIA modified on 11 December 2026.
surprise, your own honest view, 1 to 5: 3
license: eia930_ba_demand_hourly: public; eia930_daily_demand: public; EIA verdict may be public, with the acknowledgment.

Q17. Did the US use more electricity in 2026 than 2025?
status: answered
finding: From 1 January to 10 December America used 2.7% more electricity in 2026 than 2025; the extra equals about Tennessee's whole year.
numbers: Lower 48 demand, 1 January to 10 December (344 days each), EIA's Eastern days: 2026 4,159.95 million MWh; 2025 4,052.34 million MWh; difference 107.61 million MWh (107.6 terawatt hours), +2.66%. Earlier years, same span: 2019 3,792.98; 2020 3,668.68; 2021 3,790.04; 2022 3,894.97; 2023 3,849.05; 2024 3,960.77. Nine whole months alone (January to September, the daily table with no day missing): 2026 3,379.10 against 2025 3,277.03, +3.11%. Newest day used 10 Dec 2026.
tables: eia930_daily_demand (eia930:US48, demand_mwh); three days of 2026 the daily table lacks (30 Oct, 5 Nov, 6 Nov) taken from eia930_all_demand (eia930:US48, demand_mw, hourly, summed by Eastern day: 10.701, 10.926, 10.808 million MWh); comparison: eia_retail_sales_monthly (eia:retail_sales:<state>:ALL)
route 1: pandas on the daily rows plus the three filled days: +107,608,087 MWh, +2.66%.
route 2: awk on the raw daily rows: 2025 4,052,343,228 MWh over 344 days; 2026 4,127,516,312 over 341 days, plus the three filled days (32,435,003) = 4,159,951,315. Agree exactly. The 13 regions summed in the daily table equal the Lower 48 row on every day. On 102 days both hold, the hourly table's day sums match the daily table with a median difference of 0.002% (largest 0.44%), so the three filled days carry little error. Separate measure, same direction: EIA retail sales, all states and sectors, January to September, +2.39% (3,114.8 to 3,189.2 million MWh).
comparison: Tennessee's whole electricity sales in 2025, 107.05 million MWh (sum of its 12 monthly rows in eia_retail_sales_monthly, eia:retail_sales:TN:ALL); Colorado's was 56.89, so the extra is nearly two Colorados.
chart idea: one bar per year 2019 to 2026, use from 1 January to 10 December, million MWh; the bars climb from 2023 on.
careful: the years differ in weather (a hot or cold year adds use), so this growth is not all new demand such as data centres, and nothing here splits it by cause. Grid demand includes line losses, retail sales do not, so the state comparison is close, not exact. The newest days are EIA's first figures and may be revised. Three 2026 days come from EIA's hourly route rather than its daily route.
surprise, your own honest view, 1 to 5: 2
license: eia930_daily_demand: public; eia930_all_demand: public in coverage.csv, its source eia:electricity/rto/region-data is public in sources.csv, but the table's name is missing from that row's tables column (a registry gap to mend); eia_retail_sales_monthly: public (sources.csv eia:electricity/retail-sales); EIA verdict may be public, with the acknowledgment.

Q32. Is the US using more power on winter evenings than five years ago?
status: answered
finding: Early-December evenings in 2026 drew 7% more power than the same evenings of 2021, though less than in colder 2024.
numbers: Lower 48 demand, 1 to 7 December, hours starting 5, 6 and 7 pm Eastern (21 hours), average MW: 2019 474,134; 2020 475,654; 2021 467,485; 2022 484,932; 2023 479,207; 2024 523,736; 2025 only 15 of 21 hours held (the evenings of 5 and 6 December lack a balancing authority), average of those 544,845, not used for the comparison; 2026 500,622. 2026 against 2021: +33,137 MW, +7.1%. 2018 not held (a balancing authority missing every hour). Newest hour used 7 Dec 2026 7 pm Eastern.
tables: eia930_ba_demand_hourly (every authority, demand_mw, summed) for 2019 to 2025; eia930_all_demand (eia930:US48, demand_mw) for 2026, where the six-month file lacks one authority (SC) in 12 of the 21 hours
route 1: pandas: the means above (cleaning rules as in Q4).
route 2: awk on the raw rows: 2019 474,134, 2021 467,485, 2024 523,736 MW (sums of every authority's rows over the 21 hours), and 2026 500,622 MW from EIA's Lower 48 rows. Agree exactly. The two 2026 sources agree on the 9 hours both hold (largest gap 3,080 MW, 0.6%; median gap over 2,116 shared hours 0.02%).
comparison: the same week and hours five years earlier, 1 to 7 December 2021: 467,485 MW.
chart idea: one bar per year 2019 to 2026, the average early-December evening in megawatts; 2024 stands out, 2026 sits above every year before 2024.
careful: one week of evenings is ruled by the weather: a cold snap adds tens of thousands of megawatts (2024's week was higher than 2026's). The 2026 figure comes from EIA's direct Lower 48 series and earlier years from the sum of the authorities; the two agree closely where both exist. No weather adjustment was made.
surprise, your own honest view, 1 to 5: 2
license: eia930_ba_demand_hourly: public; eia930_all_demand: public in coverage.csv (source eia:electricity/rto/region-data public; table name missing from sources.csv's tables column); EIA verdict may be public, with the acknowledgment.
