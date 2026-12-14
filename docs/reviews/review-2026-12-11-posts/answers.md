# Chain 880, part B: every answer, as the six answering subagents wrote it

Each group's scripts (two routes a figure) are on branch wip/c880-research under runs/c880/answers/<group>/. Copied here unchanged.

## Group g1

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

## Group g2

Q5. The drive home in gasoline, this Christmas against last
status: answered
finding: Fifteen gallons of regular cost $51.96 in the week of 7 December 2026, $7.86 more than the same week last year.
numbers: US regular, week of 7 Dec 2026: 3.464 USD/gal, 15 gal = 51.96 USD; week of 8 Dec 2025: 2.940 USD/gal, 15 gal = 44.10 USD; difference 7.86 USD (+17.8%). Newest week held: 2026-12-07.
tables: eia_retail_fuel_prices, entity eia:EMM_EPMR_PTE_NUS_DPG (U.S. Regular All Formulations Retail Gasoline Prices), variable retail_price
route 1: pandas (fuel.py): newest row 2026-12-07 3.464; reading nearest 364 days earlier 2025-12-08 2.94; 15 x each = 51.96 and 44.10
route 2: grep of the two raw rows (route2.sh) gives 3.464 and 2.94; awk arithmetic 51.96, 44.10, 7.86, 17.82%: agree
comparison: the same week of December 2025, from the same table (44.10 USD a tank)
chart idea: x = week of the year, y = USD for 15 gallons, one line for 2025 and one for 2026, 2026 ending at 7 December
careful: this is early December, not Christmas week (EIA's next readings, 14 and 21 December, are not published yet); prices were falling fast (down 17% since October), so Christmas week may be lower; a national average hides wide state differences; nominal dollars
surprise, your own honest view, 1 to 5: 2
license: eia_retail_fuel_prices: public (sources.csv, eia:petroleum/pri/gnd); verdict EIA "may be public", credit "Source: U.S. Energy Information Administration" with the date

Q6. Is gasoline cheaper this Christmas week than any since the pandemic?
status: answered
finding: No: early-December gasoline, $3.46 a gallon, is the dearest early-December price in the table, which goes back to 1990.
numbers: US regular, reading nearest 7 December each year: 2019-12-09 2.561; 2020-12-07 2.156; 2021-12-06 3.341; 2022-12-05 3.390; 2023-12-04 3.231; 2024-12-09 3.008; 2025-12-08 2.940; 2026-12-07 3.464 (USD/gal). 2026 is 0.074 above the next highest of 2019 to 2025 (2022) and 1.308 above the lowest (2020). Newest week held: 2026-12-07.
tables: eia_retail_fuel_prices, entity eia:EMM_EPMR_PTE_NUS_DPG, variable retail_price
route 1: pandas (fuel.py): the weekly reading nearest 7 December in each year 1990 to 2026; 2026's 3.464 is the highest of all 37 (next: 2022 3.39, 2012-12-10 3.349)
route 2: awk over every raw reading dated 1 to 13 December in every year (route2.sh): highest 2026-12-07 3.464, then 2012-12-03 3.394, 2022-12-05 3.39: agree (2026 highest under either rule)
comparison: the same week of each December 2019 to 2025, from the same table (listed above)
chart idea: x = year 2019 to 2026, y = USD per gallon in the first week of December, one bar a year, 2026 the tallest
careful: the question asks Christmas week but the newest week held is 7 December; nothing is said about 21 December, not yet published; nominal dollars (after inflation 2022 and 2012 may have been dearer); the table starts 20 August 1990, so "dearest" means since 1990; the price is falling week on week, so the Christmas-week answer may differ
surprise, your own honest view, 1 to 5: 4
license: eia_retail_fuel_prices: public (sources.csv); verdict EIA "may be public", credit EIA with the date

Q7. Electric or gasoline car for the drive home?
status: answered
finding: Driving 100 miles costs about $11.55 in gasoline for a Toyota RAV4 against about $5.27 in home electricity for a Tesla Model Y.
numbers: now: gasoline 3.464 USD/gal (week of 7 Dec 2026) / 30 mpg = 11.55 USD per 100 mi; electricity 181.7 USD/MWh = 18.17 cents/kWh (US residential, September 2026, newest month held) x 29 kWh/100 mi = 5.27 USD per 100 mi; gasoline 2.19 times the electricity. A year before: gasoline 2.940 (8 Dec 2025) / 30 = 9.80 USD; electricity 180.5 USD/MWh (September 2025) x 29 = 5.23 USD; gasoline 1.87 times. The electric car's cost rose 0.04 USD, the gasoline car's 1.75 USD.
tables: eia_retail_fuel_prices (eia:EMM_EPMR_PTE_NUS_DPG, retail_price); eia_retail_electricity_prices (eia:retail_price:US:RES, retail_price, USD/MWh = EIA cents/kWh x 10)
route 1: pandas (fuel.py) for the four prices; arithmetic 11.5467, 5.2693, 9.8000, 5.2345
route 2: grep of the raw rows (route2.sh): 3.464, 2.94, 181.7, 180.5; awk arithmetic gives the same four costs: agree. The car figures: two separate web searches of fueleconomy.gov returned the same ratings (30 mpg; 29 kWh/100 mi)
comparison: car ratings from fueleconomy.gov (US Department of Energy and EPA), 2025 model year: Toyota RAV4, 2.5 L 4 cyl, automatic (S8), front-wheel drive, 30 mpg combined, https://www.fueleconomy.gov/feg/Find.do?action=sbs&id=48910 ; Tesla Model Y Long Range AWD, 29 kWh/100 mi combined (117 MPGe), https://www.fueleconomy.gov/feg/Find.do?action=sbs&id=48770 ; both read on 11 December 2026 through web search results of fueleconomy.gov only: the pages themselves refused a direct read (connection reset) that day, so a person should open the two pages before posting
chart idea: x = month (2025 to 2026), y = USD per 100 miles, two lines (RAV4 on gasoline, Model Y on average home electricity)
careful: the electricity price is September (EIA's newest month) against a December gasoline week; it is the home rate, and public fast charging usually costs much more; cold weather cuts an electric car's range more than a gasoline car's; household rates differ widely by state; EPA ratings, not real driving; one model of each, both compact sport utility vehicles
surprise, your own honest view, 1 to 5: 2
license: eia_retail_fuel_prices and eia_retail_electricity_prices: public (sources.csv, eia:petroleum/pri/gnd and eia:electricity/retail-sales); verdict EIA "may be public"; fueleconomy.gov is a US government site (outside fact, cited, not held)

Q11. Heating oil in the Northeast this winter against last
status: answered (only for mid-October: the table ends 19 October 2026, read below)
finding: In mid-October, New England heating oil cost $6.11 a gallon, 77% more than the same week a year earlier ($3.45).
numbers: New England residential No. 2 heating oil, week of 19 Oct 2026: 6.112 USD/gal; week of 20 Oct 2025: 3.446 USD/gal; difference 2.666 USD (+77.4%). Newest week held: 2026-10-19 (table retrieved 22 October 2026, not refreshed since).
tables: eia_heating_fuel_prices_weekly, entity eia_heating_price:W_EPD2F_PRS_R1X_DPG (New England (PADD 1A) No. 2 Heating Oil Residential Price), variable residential_price
route 1: pandas (fuel.py): newest row 2026-10-19 6.112; reading nearest 364 days earlier 2025-10-20 3.446
route 2: grep of the two raw rows (route2.sh): 6.112 and 3.446; newest date of any row in the table 2026-10-19: agree
comparison: the same October week of 2025, from the same table; a 150-gallon fill would be about 917 USD against 517 USD (150 gallons is an illustration, not a sourced tank size: comparison not sourced)
chart idea: x = week of the heating season (October to March), y = USD per gallon, one line for winter 2025-26 and the start of 2026-27
careful: NOT this winter: the table stops at 19 October and has not been refreshed for seven weeks; gasoline fell 17% since then, so heating oil has very likely fallen too and the 77% gap may be much smaller now; do not post as "this winter" until the table is refreshed and the answer redone on December weeks
surprise, your own honest view, 1 to 5: 4
license: eia_heating_fuel_prices_weekly: public (sources.csv, eia:petroleum/pri/wfr); verdict EIA "may be public", credit "U.S. Energy Information Administration, Heating Oil and Propane Update"

Q12. Natural gas at Henry Hub this December against last
status: answered
finding: Natural gas at the main US trading hub averaged $2.88 in early December, 43% less than early December last year ($5.01).
numbers: Henry Hub spot, 1 to 8 December 2026: 6 trading days, mean 2.875 USD/MMBtu (3.14, 3.10, 2.84, 2.54, 2.54, 3.09); 1 to 8 December 2025: 6 trading days, mean 5.007 USD/MMBtu (5.08, 4.83, 4.86, 4.89, 5.19, 5.19); -42.6%. For context, 1 to 8 December 2024: 2.904. Newest day held: 2026-12-08.
tables: eia_fuel_spot_prices, entity eia:henry_hub (RNGWHHD), variable spot_price
route 1: pandas (fuel.py): means 2.8750 and 5.0067, sums 17.250 and 30.040
route 2: grep of the twelve raw rows and awk sums (route2.sh): 17.250 / 6 = 2.8750, 30.040 / 6 = 5.0067: agree
comparison: the same days of December 2025, from the same table
chart idea: x = day of December, y = USD per million Btu, one line for 2025 and one for 2026
careful: six trading days only; Henry Hub is the wholesale price, and a household gas bill is mostly delivery charges, so bills will not fall 43%; December 2025 was lifted by cold weather; daily prices jump (2.54 to 3.09 in one day)
surprise, your own honest view, 1 to 5: 3
license: eia_fuel_spot_prices: public (sources.csv, eia:natural-gas/pri/fut); verdict EIA "may be public" (EIA notes items others contributed, such as NYMEX futures, are their owners'; this is the spot series, which the ERW's retired_tables note records as EIA's own)

Q21. Average price of a gallon of regular, 2026 against 2025
status: answered
finding: Regular gasoline averaged $3.85 a gallon in 2026 through early December, 74 cents (24%) more than the same weeks of 2025.
numbers: mean of the first 49 weekly readings of each year: 2026 (5 Jan to 7 Dec) 3.8544 USD/gal; 2025 (6 Jan to 8 Dec) 3.1127 USD/gal; +0.7417 (+23.8%). Full year 2025 (52 weeks): 3.0975. Newest week held: 2026-12-07.
tables: eia_retail_fuel_prices, entity eia:EMM_EPMR_PTE_NUS_DPG, variable retail_price
route 1: pandas (fuel.py): sums 188.867 and 152.522 over 49 weeks each
route 2: awk over the raw rows, first 49 rows of each year (route2.sh): n=49, sums 188.867 and 152.522, means 3.8544 and 3.1127: agree
comparison: the same 49 weeks of 2025 (and, for scale, 2022 averaged 4.00 over its first 49 weeks, the highest since 2019)
chart idea: x = week of the year, y = USD per gallon, one line a year for 2025 and 2026
careful: three weeks of 2026 are not yet published and prices are falling, so the full-year 2026 average will end a little lower; nominal dollars; a national average
surprise, your own honest view, 1 to 5: 3
license: eia_retail_fuel_prices: public (sources.csv); verdict EIA "may be public"

Q22. Average Henry Hub price, 2026 against 2025
status: answered
finding: Natural gas at the main US hub averaged $3.39 from January to early December 2026, 3% below the same span of 2025.
numbers: Henry Hub spot, 1 January to 8 December: 2026, 236 trading days, mean 3.3861 USD/MMBtu; 2025, 232 trading days, mean 3.4897 USD/MMBtu; -2.97%. Full year 2025: 3.5186 (247 days). Newest day held: 2026-12-08.
tables: eia_fuel_spot_prices, entity eia:henry_hub, variable spot_price
route 1: pandas (fuel.py): sums 799.110 and 809.600
route 2: awk over the raw rows (route2.sh): n=236 sum 799.110 mean 3.3861; n=232 sum 809.600 mean 3.4897: agree
comparison: the same span of 2025, from the same table (2024's same span: 2.13; 2022's: 6.49)
chart idea: x = day of the year, y = USD per million Btu, one line for 2025 and one for 2026
careful: a near tie (3%) that the last three weeks could change; 2025 has four fewer trading days in the span (November 2025 holds 17 days against 20 to 22 in other months); an average of trading days, not volume-weighted; wholesale price, not a household bill
surprise, your own honest view, 1 to 5: 2
license: eia_fuel_spot_prices: public (sources.csv); verdict EIA "may be public"

Q29. How often has regular gasoline fallen about 16% in four weeks?
status: answered
finding: Since 1990, US gasoline fell as fast as this autumn's 15.6% in four weeks only five other times: 2005, 2006, 2008, 2014 and 2020.
numbers: EIA's own four-week fall this autumn: 4.153 (2 Nov 2026) to 3.505 (30 Nov 2026), -15.6% (the news figure of 16% is AAA's). Earlier episodes of -15.6% or deeper, each with its deepest four weeks: 10 Oct to 7 Nov 2005, 2.848 to 2.376, -16.6%; 28 Aug to 25 Sep 2006, 2.845 to 2.378, -16.4%; 6 Oct to 3 Nov 2008, 3.484 to 2.400, -31.1% (ten weeks in a row at -15.6% or worse, Sep to Dec 2008); 8 Dec 2014 to 5 Jan 2015, 2.679 to 2.214, -17.4%; 9 Mar to 6 Apr 2020, 2.375 to 1.924, -19.0%. 1,881 four-week spans compared, 20 August 1990 to 7 December 2026. At a -16% line exactly, the same five episodes and not 2026.
tables: eia_retail_fuel_prices, entity eia:EMM_EPMR_PTE_NUS_DPG, variable retail_price
route 1: pandas (fuel.py): price against the reading exactly 28 days before; 1,881 spans; 19 weeks at -15.6% or deeper before 2026, grouped into 5 episodes of consecutive weeks
route 2: awk by row offset of four, skipping the four rows after the one break in the weekly rows (3 Dec 1990 to 21 Jan 1991) (route2_q29.sh): 1,881 spans, 20 weeks at -15.6% or deeper (the same 19 plus 30 Nov 2026), same dates and percentages: agree
comparison: every four-week span in the table since 1990 (listed above)
chart idea: x = date 1990 to 2026, y = four-week percent change in the price of regular, a line at -15.6% with the six dips below it marked
careful: 2026's fall followed a rise to 4.478 in late September (table), so it partly undoes a spike; the earlier falls' causes are not in the table and were not checked, so do not name them without a source; the count depends on the line chosen (at -15% the earlier episodes are still the same five, only 2005 and 2006 run a week longer); weekly readings, not daily
surprise, your own honest view, 1 to 5: 4
license: eia_retail_fuel_prices: public (sources.csv); verdict EIA "may be public"

## Group g3

Q1. What does it cost to run Christmas lights for a month?
status: answered
finding: One 100-bulb LED string left on day and night for a month costs about 95 cents at the US household price, not adjusted for inflation.
numbers: assumption 7 W per set of 100 LED mini lights (DOE, below); on 24 hours a day for 31 days = 5.208 kWh. US household price September 2026 (newest month held) 18.17 cents/kWh, not adjusted for inflation: USD 0.95 for the month. Dearest state Hawaii 48.31 cents/kWh: USD 2.52. Cheapest state Nevada 13.25 cents/kWh: USD 0.69 (Tennessee 13.29 and Louisiana 13.33 are close behind). For 6 hours a night instead (our choice of hours, not sourced): USD 0.24 US, 0.63 Hawaii, 0.17 Nevada. Newest date used 2026-09-01 (September 2026).
tables: eia_retail_electricity_prices, entity eia:retail_price:<state>:RES and eia:retail_price:US:RES, variable retail_price (USD/MWh), month 2026-09; 51 entities compared (50 states and DC; census divisions excluded).
route 1: pandas on the RES extract (analysis.py, misc.py): US 181.7 USD/MWh, max HI 483.1, min NV 132.5; cost 0.946, 2.516, 0.690 USD.
route 2: awk on the raw table rows (route2.awk): US 181.7, max HI 483.1, min NV 132.5, agree; arithmetic by hand 7 x 24 x 31 = 5,208 Wh x 0.1817 = 0.946 USD, agree.
comparison: the average US home's whole monthly electricity bill, USD 159.80 (October 2025 to September 2026, Q14, from eia_retail_sales_monthly and eia_retail_electricity_prices): one string is about 0.6% of it. Wattage source: US Department of Energy, Office of Nuclear Energy, "INFOGRAPHIC: How Many Holiday Lights Can a Nuclear Reactor Power?", 23 December 2025, https://www.energy.gov/ne/articles/infographic-how-many-holiday-lights-can-nuclear-reactor-power ("A set of LED mini lights can use up to 7 watts of power", 100-count set), read 11 December 2026.
chart idea: bars, one per string count (1, 5, 20 strings) and three prices (Hawaii, US, Nevada); height is dollars a month.
careful: the price is September's; December household prices run a little different by season. 7 W is DOE's upper figure for an LED set; old incandescent strings draw several times more (not sourced here, so not computed). Round the clock is an upper bound on hours. Price is the average revenue per kWh, which includes fixed charges spread over use, so the true extra cost of one more kWh may differ.
surprise, your own honest view, 1 to 5: 3
license: eia_retail_electricity_prices: public (EIA, public domain; verdict "may be public"; credit "Source: U.S. Energy Information Administration"). DOE page: US government work.

Q13. Did the US average household electricity price rise again in 2026, and for how many years in a row?
status: answered
finding: The US household price rose for an eighth straight year in 2026 (January to September), to 18.19 cents a kilowatt-hour, not adjusted for inflation.
numbers: US residential price, January to September of each year, sales-weighted (revenue over sales), cents/kWh, not adjusted for inflation: 2018 12.92, 2019 13.07, 2020 13.14, 2021 13.58, 2022 14.92, 2023 15.97, 2024 16.41, 2025 17.14, 2026 18.19 (+6.1% on 2025; +40.8% on 2018). Every year 2019 to 2026 above the year before: 8 rises in a row. Falls in the table's record: 2002, 2010, 2016, 2018. Table goes back to January 2001. Newest date used 2026-09-01.
tables: eia_retail_electricity_prices (eia:retail_price:US:RES, retail_price) and eia_retail_sales_monthly (eia:retail_sales:US:RES, retail_sales, MWh) as weights.
route 1: pandas (analysis.py): weighted Jan to Sep for 2001 to 2026, 2026 = 181.86 USD/MWh, 2025 = 171.39, streak 8; the plain mean of the nine monthly prices gives the same streak (2026 182.21, 2025 171.48).
route 2: awk on the raw rows of both tables (route2.awk): every year identical to two decimals (2026 181.86, 2025 171.39), agree.
comparison: the reader's memory of the bill; a price index would be the fair one and the warehouse holds none (stated, not computed). EIA's own December 2026 outlook says residential prices averaged 18 cents in 2026, "a 5.3% increase from last year" (https://www.eia.gov/outlooks/steo/pdf/steo_full.pdf, page 11 of the report, read 11 December 2026).
chart idea: one bar a year 2001 to 2026, height the January to September price; the last eight bars each step up.
careful: dollars of the day, not adjusted for inflation; part of the rise is general inflation. Same nine months each year because 2026 ends in September; a full calendar year could differ slightly (full 2025 is 17.24). The streak is for this January to September measure; 2018 was a hair below 2017 (12.916 against 12.941), so a different span could move where the streak starts.
surprise, your own honest view, 1 to 5: 2
license: eia_retail_electricity_prices and eia_retail_sales_monthly: public (EIA, public domain; verdict "may be public").

Q14. What did the average US home pay a month for electricity in the newest twelve months held against the twelve before?
status: answered
finding: The average US home paid USD 160 a month for electricity in the year to September 2026, USD 11 more, not adjusted for inflation.
numbers: October 2025 to September 2026: USD 159.80 a month per residential customer; October 2024 to September 2025: USD 148.59; +USD 11.21 a month (+7.5%), about USD 134 more over the year, not adjusted for inflation. Use per home 885 kWh a month against 872 (+1.6%); price 18.05 against 17.04 cents/kWh (+5.9%). Residential revenue USD 278.8 billion against 257.4 billion; mean customers 145.4 million against 144.3 million. Newest date used 2026-09-01.
tables: eia_retail_electricity_prices (eia:retail_price:US:RES), eia_retail_sales_monthly (eia:retail_sales:US:RES, eia:customers:US:RES).
route 1: pandas (analysis.py): revenue = price x sales summed over 12 months, over mean customers, over 12: 159.80 and 148.59; mean of the 12 monthly revenue-per-customer figures: 159.76 and 148.53.
route 2: awk on the raw rows (route2.awk): 159.80 and 148.59, revenue 278,770,884,635 and 257,374,390,164 USD, agree.
comparison: the reader's own bill; the rise splits into price (+5.9%) and use per home (+1.6%), both from the same tables.
chart idea: two bars (the two twelve-month windows), each split into kWh used and price; or one line of the monthly bill per home, October 2024 to September 2026.
careful: revenue is rebuilt as price times sales; EIA's published price is rounded to 0.01 cents, so revenue here can differ from EIA's own revenue by a fraction of a percent (EIA's revenue is not held). A customer is an account, not a household. Weather moves use (a hotter summer or colder winter raises the bill without any price change). Not adjusted for inflation.
surprise, your own honest view, 1 to 5: 2
license: eia_retail_electricity_prices and eia_retail_sales_monthly: public (EIA, public domain; verdict "may be public").

Q15. In which state did the household price rise most over the newest twelve months held against the twelve before, and where did it fall?
status: answered
finding: Household power rose most in Washington, DC (18%) and New Hampshire (13%); it fell in Connecticut (9%) and was flat in Nevada, not adjusted for inflation.
numbers: October 2025 to September 2026 against October 2024 to September 2025, sales-weighted, cents/kWh, not adjusted for inflation: DC 20.86 to 24.65 (+18.2%); New Hampshire 23.88 to 27.06 (+13.3%); Pennsylvania +11.9%; Maryland +11.7%; Washington +11.7%; Ohio +11.5%; Virginia +11.4%; Hawaii +11.1%. Fell: Connecticut 29.94 to 27.19 (-9.2%); Nevada 13.47 to 13.44 (-0.2%). US 17.04 to 18.05 (+5.9%). 47 of the 49 places compared rose. Colorado and New Mexico left out: Colorado lacks May 2026 sales, New Mexico lacks March to June 2026 sales in the table. Newest date used 2026-09-01.
tables: eia_retail_electricity_prices (eia:retail_price:<state>:RES), eia_retail_sales_monthly (eia:retail_sales:<state>:RES).
route 1: pandas (analysis.py, q15_state_change.csv): DC +18.165%, NH +13.300%, CT -9.164%, NV -0.185%.
route 2: awk on the raw rows (route2.awk): DC +18.165, NH +13.300, CT -9.164, NV -0.185, CO and NM flagged missing, agree.
comparison: each state against the US average rise, +5.9% (same tables).
chart idea: a map or a sorted bar of each state's percent change, with a line at the US +5.9%.
careful: Connecticut's monthly price fell from mid 2025 (about 30 cents to about 24 to 27 cents in June to September 2026); a change in how charges are billed or a state policy could be behind it, and this table does not show why. DC is a city, not a state. Not adjusted for inflation. Two states missing months are left out, not filled.
surprise, your own honest view, 1 to 5: 3
license: eia_retail_electricity_prices and eia_retail_sales_monthly: public (EIA, public domain; verdict "may be public").

Q27. What was the US average household price five years before the newest year held, against now and against EIA's forecast of 19 cents for 2027?
status: answered
finding: Household power cost 13.6 cents a kilowatt-hour in 2021 and 18.2 cents in 2026, a third more; the government forecasts 18.7 for 2027, not inflation-adjusted.
numbers: January to September 2021: 13.58 cents/kWh; January to September 2026: 18.19 cents/kWh (+33.9%); not adjusted for inflation. Full year 2021: 13.66; full year 2025: 17.24. EIA December 2026 outlook, Table 7c, US residential: 2025 17.24, 2026 18.15, 2027 18.66 cents/kWh (the text rounds 2027 to "19 cents"); 2027 forecast against full 2021: +36.6%. Newest date used 2026-09-01.
tables: eia_retail_electricity_prices (eia:retail_price:US:RES), eia_retail_sales_monthly (eia:retail_sales:US:RES) as weights.
route 1: pandas (analysis.py): 135.79 and 181.86 USD/MWh January to September; full 2021 136.58.
route 2: awk on the raw rows (route2.awk): 135.79 and 181.86, agree. The table's full 2025 (17.24) also matches EIA's own Table 7c 2025 figure (17.24), a third check.
comparison: EIA, Short-Term Energy Outlook, December 2026, https://www.eia.gov/outlooks/steo/pdf/steo_full.pdf, read 11 December 2026: page 4 of the PDF, text "We forecast residential electricity prices will average 18 cents per kilowatthour (kWh) in 2026 and rise to 19 cents/kWh in 2027"; Table 7c (Cents per Kilowatthour), Residential sector, United States average, Year 2027: 18.66.
chart idea: a line of the US household price by year 2001 to 2026, with a dotted point for EIA's 2027 forecast.
careful: dollars of the day, not adjusted for inflation (EIA's outlook notes real prices fell 0.3% a year from 2011 to 2021). 2026 is January to September only. "19 cents" is EIA's rounding of 18.66.
surprise, your own honest view, 1 to 5: 2
license: eia_retail_electricity_prices and eia_retail_sales_monthly: public (EIA, public domain; verdict "may be public"). The outlook is an EIA publication, public domain.

Q28. Are wholesale power prices falling while household prices rise?
status: answered
finding: In California, yes: January to September, wholesale fell 14% while household prices rose 4%; in Texas both rose, not adjusted for inflation.
numbers: January to September (local time), day-ahead average, USD/MWh, not adjusted for inflation: ERCOT North Hub (Texas) 33.10 in 2025, 35.08 in 2026 (+6.0%); CAISO SP15 (Southern California) 30.93 in 2025, 26.55 in 2026 (-14.2%). Household price January to September, cents/kWh, not adjusted for inflation: US 17.14 to 18.19 (+6.1%); Texas 15.25 to 16.02 (+5.0%); California 31.21 to 32.35 (+3.6%). Each hub year complete: 273 days, 6,551 hours. Newest dates used: hub 2026-09-30, household 2026-09-01.
tables: ercot_hub_prices_daily (ercot:HB_NORTH, da_mean); ercot_all_hub_prices_history (ercot:HB_NORTH, spp_dam); iso_hub_prices_history (caiso:TH_SP15_GEN-APND, lmp_dam); eia_retail_electricity_prices and eia_retail_sales_monthly (US, TX, CA RES).
route 1: pandas (hubs.py): ERCOT mean of daily day-ahead means 33.096 and 35.082; SP15 mean of hourly day-ahead prices 30.934 and 26.546. Household: analysis.py.
route 2: awk on raw hourly rows (hubs_route2.awk): ERCOT hourly table 33.095 and 35.083; SP15 30.934 and 26.546; agree. Household TX and CA by awk on raw rows: 15.251, 16.015, 31.214, 32.351, agree.
comparison: the household price in the same state over the same nine months (same tables).
chart idea: two panels (Texas, California), each a pair of bars 2025 and 2026 for the wholesale hub and the household price, indexed to 2025 = 100.
careful: a wholesale hub is one point on one grid, not what a utility pays on average; utilities buy ahead under contracts, so household prices follow wholesale late and only in part (EIA's December outlook says the same). Most of a household price is wires, not energy. Two hubs only; a different hub or real-time prices could differ. Not adjusted for inflation.
surprise, your own honest view, 1 to 5: 4
license: ercot_hub_prices_daily (derived, public) and ercot_all_hub_prices_history: ERCOT, public, verdict "may be public" (reproduce unmodified, keep notices); iso_hub_prices_history (CAISO rows): public, verdict "may be public" (credit the California ISO; its API terms forbid "benchmarking or competitive purposes", a person should read whether a post counts); EIA tables: public domain.

Q31. In the states where most homes heat with electricity, what has the household price done this past year?
status: answered
finding: In the ten states where most homes heat with electricity, household power rose 4.4% over the past year, a bit less than the US 5.9%, not adjusted for inflation.
numbers: October 2025 to September 2026 against the twelve months before, sales-weighted, cents/kWh, not adjusted for inflation: the ten states together 14.59 to 15.23 (+4.4%); US 17.04 to 18.05 (+5.9%). By state: Arizona +1.2%, Florida +2.6%, Tennessee +3.0%, Alabama +3.5%, Texas +4.4%, North Carolina +5.7%, South Carolina +5.7%, Louisiana +5.9%, Mississippi +7.5%, Washington +11.7%. Two of the ten rose faster than the US (Washington, Mississippi). Newest date used 2026-09-01.
tables: eia_retail_electricity_prices (eia:retail_price:<state>:RES), eia_retail_sales_monthly (eia:retail_sales:<state>:RES).
route 1: pandas (misc.py): combined 14.588 to 15.232, +4.412%.
route 2: awk on the raw rows, 120 state-months each window: 14.588 to 15.232, +4.412%, agree; each state also agrees with route2.awk.
comparison: the ten states are those where electricity is the main heating fuel for over half of homes in EIA's Residential Energy Consumption Survey 2020, "Highlights for space heating fuel in U.S. homes by state, 2020" (final release March 2023), https://www.eia.gov/consumption/residential/data/2020/state/pdf/State%20Space%20Heating%20Fuels.pdf, read 11 December 2026: Florida 66%, Alabama 64%, South Carolina 64%, Louisiana 62%, North Carolina 62%, Tennessee 60%, Mississippi 56%, Washington 55%, Arizona 51%, Texas 51% (Virginia 50%, not over half, left out). Set against the US rise from the same tables.
chart idea: bars of the ten states' percent change, sorted, with a line at the US +5.9%.
careful: the heating survey is from 2020; these are mostly warm southern states, not the coldest ones, so this is not "the coldest states". Twelve months, not the winter alone; an electric-heat bill also moves with the weather, which this price does not show. Not adjusted for inflation.
surprise, your own honest view, 1 to 5: 3
license: eia_retail_electricity_prices and eia_retail_sales_monthly: public (EIA, public domain; verdict "may be public"). RECS 2020 state highlights: EIA, public domain.

Q34. Are household prices rising faster in Virginia and Ohio than in the US?
status: answered
finding: Household power rose about 11% in Virginia and Ohio over the past year, nearly twice the US 6%, not adjusted for inflation; these figures show no cause.
numbers: October 2025 to September 2026 against October 2024 to September 2025, sales-weighted, cents/kWh, not adjusted for inflation: Virginia 15.02 to 16.73 (+11.4%); Ohio 16.62 to 18.54 (+11.5%); US 17.04 to 18.05 (+5.9%). Of 49 places compared (50 states and DC, less Colorado and New Mexico for missing months), Ohio ranks 6th and Virginia 7th by rise. Newest date used 2026-09-01.
tables: eia_retail_electricity_prices (eia:retail_price:VA:RES, OH:RES, US:RES), eia_retail_sales_monthly (eia:retail_sales:<same>).
route 1: pandas (analysis.py): VA +11.427%, OH +11.509%, US +5.907%.
route 2: awk on the raw rows (route2.awk): VA +11.427, OH +11.509, US +5.907, agree.
comparison: the US average rise, +5.9%, same tables; Virginia is still below the US average price (16.73 against 18.05).
chart idea: three lines of the monthly household price, Virginia, Ohio and the US, October 2024 to September 2026.
careful: no cause is shown: these tables say where prices rose, not why. Several other states with no particular data centre story rose as fast (DC, New Hampshire, Pennsylvania, Maryland, Washington). Not adjusted for inflation.
surprise, your own honest view, 1 to 5: 3
license: eia_retail_electricity_prices and eia_retail_sales_monthly: public (EIA, public domain; verdict "may be public").

## Group g4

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

## Group g5

Q25. Hours in 2026 the Texas real-time hub price was at or below zero, against the same span of 2025
status: answered
finding: At Texas's North hub, real-time power cost zero or less for 317 hours from 1 January to 10 December 2026, against 242 hours in 2025.
numbers: North hub (HB_NORTH), real-time, 1 January to 10 December (Central operating days) each year: 2026 317.25 hours at or below 0 USD/MWh (309.0 hours strictly below 0); 2025 242.25 hours (230.25 strictly below). Up 31 percent. West hub (HB_WEST) same span: 2026 1,054.25 hours, 2025 635.5 hours. Newest whole day used: 10 December 2026 (Central); both years hold all 33,024 fifteen-minute intervals of the span for every hub. Hours = fifteen-minute intervals divided by 4.
tables: ercot_all_hub_prices_history (entity ercot:HB_NORTH and ercot:HB_WEST, variable spp_rtm, market ercot_rtm); ercot_hub_prices_daily (entity ercot:HB_NORTH, ercot:HB_WEST, variable rt_hours_below_zero)
route 1: pandas over the 15-minute rows (q25_q26.py, output q25_q26.out), local Central days 1 Jan to 10 Dec: North 2026 317.25 h at or below zero, 309.0 h below; 2025 242.25 h and 230.25 h.
route 2: awk on the raw rows of ercot_all_hub_prices_history, UTC window [YYYY-01-01T06:00Z, YYYY-12-11T06:00Z): North 2026 317.25 and 309; 2025 242.25 and 230.25; West 2026 1054.25, 2025 635.5. Also the daily table's rt_hours_below_zero summed over 344 days (strictly below zero by its method): North 2026 309, 2025 230.25; West 2026 1044.75, 2025 617. All agree.
comparison: the same span of 2025 (242.25 hours), same table. Across every year the table holds (2015 to 2026, same 1 Jan to 10 Dec span), North's 317.25 hours in 2026 is the most; 2015 had 73.5 and 2018 34.5.
chart idea: bars, one a year 2015 to 2026, hours at or below zero at the North hub from 1 January to 10 December; the bars climb after 2022.
careful: The count depends on the hub: West, where wind and solar crowd the lines, had 1,054 hours; Houston only 134. 2026's rows after 26 August are ERCOT's daily real-time reports (NP6-905-CD) appended from the live window, to be replaced by ERCOT's yearly workbook later; a revision could move a handful of intervals. "At or below zero" includes intervals at exactly 0 (8.25 hours at North in 2026); the daily table counts strictly below. Weather (windy, mild spring) drives a year's count; zero prices hit wholesale buyers, not household bills.
surprise, your own honest view, 1 to 5: 3
license: ercot_all_hub_prices_history: public (sources.csv rows ercot:NP6-785-ER and ercot:NP6-905-CD; verdict ERCOT "may be public", also for commercial use). ercot_hub_prices_daily: public (erw:ercot_hub_prices_daily, derived from ERCOT).

Q26. Texas's highest hub price this year, beside Europe's reported 15,000 euros and the household price
status: answered
finding: Texas's highest real-time hub price this year was $1.60 a kilowatt-hour, at 7:15 a.m. on 28 January, about nine times the average household's 18 cents.
numbers: Highest real-time 15-minute hub price, 1 January to 10 December 2026: 1,596.92 USD/MWh (1.597 USD/kWh), North hub (HB_NORTH), interval starting 2026-01-28T13:15Z (07:15 Central). Highest day-ahead hourly: 2,000.17 USD/MWh, West hub, 26 January 2026 05:00 Central. US residential average retail price, September 2026 (newest month held): 181.7 USD/MWh = 18.17 cents/kWh. Ratio 1,596.92 / 181.7 = 8.8. Newest whole day used: 10 December 2026.
tables: ercot_all_hub_prices_history (all six hubs, variable spp_rtm market ercot_rtm; spp_dam market ercot_dam); ercot_hub_prices_daily (variable rt_max, da_max); eia_retail_electricity_prices (entity eia:retail_price:US:RES, variable retail_price)
route 1: pandas over every 2026 row (q25_q26.py): real-time max 1,596.92, HB_NORTH, 2026-01-28T13:15Z; day-ahead max 2,000.17, HB_WEST, 2026-01-26T11:00Z.
route 2: awk max over the raw 2026 real-time rows: 1,596.92 at the same row (source NP6-785-ER); the daily table's rt_max for 2026: 1,596.92, HB_NORTH, 2026-01-28; da_max 2,000.17, HB_WEST, 2026-01-26. Household price: the table's row 181.7 USD/MWh, and EIA's Electric Power Monthly table 5.6.a (https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_6_a, released 24 November 2026, read 11 December 2026) shows 18.17 cents/kWh for September 2026. All agree.
comparison: the US household average, 18.17 cents/kWh in September 2026 (eia_retail_electricity_prices, confirmed on EIA's page above). Against Texas's own past: 2026's real-time peak is the lowest yearly peak in the table, which runs from 1 January 2015 (yearly peaks 2,050.57 in 2016 to 9,315.45 in 2021, which was February 2021's storm). The European 15,000 euros figure is NOT used: no exchange or system-operator page confirming it was found (searches 11 December 2026 found only news and analyst write-ups: dealroom.co citing Montel, Modo Energy behind a login). Those secondary reports say the 15,000 was a balancing (imbalance) price in several countries, with exchange intraday prices at the 9,999 euro cap in Germany and Belgium; it was not a day-ahead exchange price.
chart idea: one dot a year 2015 to 2026, the year's highest real-time hub price, with a flat line at the 18-cent household price; 2026's dot sits lowest.
careful: A 15-minute wholesale spike is not what households pay; the household average is a monthly retail figure including delivery. 2026 is not complete (through 10 December). The day-ahead peak (2,000.17, West hub) is higher than the real-time one; say which market. Do not set Texas beside the European figure as if both were exchange prices.
surprise, your own honest view, 1 to 5: 4
license: ercot_all_hub_prices_history and ercot_hub_prices_daily: public (ERCOT, verdict "may be public"). eia_retail_electricity_prices: public (eia:electricity/retail-sales; verdict EIA "may be public").

Q30. Power large new customers have asked Texas to connect, against Texas's highest hour of demand
status: dropped (the large-load table does not hold ERCOT's total requested; its newest snapshot, 19 June 2026, gives only approved and observed load)
finding: 
numbers: Newest snapshot held: ERCOT report of 19 June 2026: approved to energize 8,927 MW; observed simultaneous peak of those loads 3,675 MW. The table's header says the queue by status (the total asked for) is published by ERCOT only as a picture of a chart, which the warehouse does not read. The only request figure held is one sentence in the 13 March 2026 report: "recently received 137 new" requests, "approximately 140,000 MW", a batch over an unstated period, not the total queue.
tables: ercot_large_load_status (entity ercot:large_load)
route 1: read every row of the table (38 rows, 12 reports, 28 May 2025 to 19 June 2026).
route 2: the connector's patterns (warehouse/connectors/ercot_large_load_status.py lines 83 to 84) confirm new_submissions_mw is the "recently received" batch sentence, not a queue total.
comparison: not computed (question dropped).
chart idea: none.
careful: The table also stops in June 2026; ERCOT's later reports are not held. The utility-level table utility_large_load_queue_totals carries single utilities' figures in their own words (Oncor, AEP Texas), which may not be summed.
surprise, your own honest view, 1 to 5: 
license: ercot_large_load_status: public (ercot:large_load_status_update; verdict ERCOT "may be public").

Q33. How much more electricity Dominion's zone in Virginia uses than five years ago, said as homes
status: answered
finding: Dominion's Virginia zone used a third more power in January to November 2026 than in 2021: the increase equals about 3.4 million average American homes.
numbers: Mean hourly demand, PJM's Dominion Virginia Power zone, 1 January to 30 November (UTC hours): 2021 12,435.1 MW (8,014 hours held); 2026 16,583.2 MW (7,967 hours held). Increase 4,148.1 MW, 33.4 percent. As homes: 4,148.1 MW x 8,760 h = 36.34 million MWh a year; divided by 10,791 kWh a home a year = 3.37 million homes. Whole years for a check: 2025 15,401.9 MW against 2020 11,509.2 MW, increase 3,892.7 MW (about 3.16 million homes). Newest hour used: 2026-11-30T23:00Z (the table holds to 2026-12-10T04:00Z).
tables: eia930_subba_demand_hourly_2021, eia930_subba_demand_hourly_2026, eia930_subba_demand_hourly (entity eia930_subba:PJM:DOM, variable demand_mw); the 2020 and 2025 year files for the whole-year check.
route 1: grep the zone's rows from the year files and the live file (dom_rows.csv), then pandas (q33.py, output q33.out): 2021 12,435.1 MW, 2026 16,583.2 MW. The live file and the 2026 year file overlap on 1,779 hours and agree on every one. Cleaning rule: drop values at or below 0 or above 40,000 MW; it removed 2 rows (2021-10-19 02:00 and 03:00 UTC, 1.53 and 1.04 billion MW).
route 2: awk directly on the original files with the same rule, 2026 rows keyed by hour across both 2026 files: 2021 8,014 hours, 12,435.1 MW; 2026 7,967 hours, 16,583.2 MW. Agree.
comparison: an average US home's use, 10,791 kWh a year (2022), EIA, "How much electricity does an American home use?", https://www.eia.gov/tools/faqs/faq.php?id=97&t=3 (page last updated 8 January 2024), read 11 December 2026.
chart idea: one bar a year 2020 to 2026, the zone's mean demand from January to November, labelled in millions of homes above 2021's bar.
careful: The zone's demand is all customers (homes, offices, factories, data centers), not data centers alone; population growth and weather (a hot or cold year) move it too. The home figure is purchased electricity per US residential customer in 2022; Virginia homes use more than the US average, so "homes" is a scale, not a count of Virginia houses. Means are used because 49 hours of January to November 2026 are missing in EIA's data (a block on 8 March among them) against 2 in 2021; summing the hours would understate 2026. The zone is PJM's Dominion zone, not the state of Virginia.
surprise, your own honest view, 1 to 5: 4
license: eia930_subba_demand_hourly and its year files: public (eia:electricity/rto/region-sub-ba-data; verdict EIA "may be public"). Comparison: EIA, public domain.

Q35. How long a power plant waits to connect now, against twenty years ago
status: answered
finding: A US power project that started running in 2025 had waited a median 5.4 years since asking to connect, against 1.5 years in 2005.
numbers: Median months from interconnection request to operation, by year of operation, all US grids in Berkeley Lab's file: 2025 65.3 months (5.44 years, 163 projects); 2005 17.65 months (1.47 years, 64 projects). Five-year groups: 2021 to 2025 56.8 months (4.73 years, 964 projects); 2001 to 2005 21.7 months (1.81 years, 227 projects). Newest year used: 2025 (the file runs through 2025).
tables: interconnection_durations_summary (entity lbnl_durations:us, variables median_months, projects, median_months_5y, projects_5y); interconnection_durations (project rows, months_to_operation, operation_year)
route 1: the summary table's rows: 2025 65.3 (163), 2005 17.65 (64); five-year 56.8 (964) and 21.7 (227).
route 2: recomputed from the 3,098 project rows with pandas (q35.py, output q35.out): 2025 65.3 (163), 2005 17.65 (64), 2021 to 2025 56.8 (964), 2001 to 2005 21.7 (227). Agree.
comparison: the same measure twenty years earlier (2005: 1.47 years), same table. 2025's 65.3 months is the longest median of every operation year the table holds (1999 to 2025). The question's college-degree comparison: not sourced.
chart idea: one dot a year of operation 2000 to 2025, median years from request to operation, rising from about 1.5 to 5.4.
careful: Only projects that finished are counted, and only those with both dates (3,098 of 4,789 operating requests; 1,643 lack a date). The mix changed: 2005's finishers were mostly wind and gas, 2025's mostly solar and batteries. Early years are thin and the queues' old records may hold only projects that stayed in them. Time in the queue is not all waiting on the grid: permits, finance and building are in it too.
surprise, your own honest view, 1 to 5: 3
license: interconnection_durations_summary and interconnection_durations: derived from lbnl_interconnection_queue, CC BY 4.0 (sources.csv lbnl:queued_up and erw:interconnection_durations "public"; verdict Berkeley Lab "may be public"); attribute to Lawrence Berkeley National Laboratory and GridTracker.

## Group g6

Q37. The household price of electricity by state, the newest twelve months against the twelve before
status: answered
finding: The price households pay per unit of electricity rose in 48 of the 50 states; across the country it rose 6 percent, to 18.1 cents.
numbers: newest twelve whole months held October 2025 to September 2026, against October 2024 to September 2025 (newest month used 2026-09-01). October 2026 is NOT held: the table was retrieved 10 December 2026 (run 20261210T054300Z) and ends at September 2026, so the earlier builder's window (build_state_prices.py) is still the newest. US 17.05 cents/kWh before, 18.07 now, +6.0%. 50 states with a figure (none missing): 48 rose, 2 fell. Biggest rise New Hampshire 24.01 to 27.13 cents (+13.0%); biggest fall Connecticut 30.14 to 27.42 cents (-9.0%); the other fall Nevada (-0.6%). Washington DC (not a state) +18.4% (20.78 to 24.62), more than any state. Measure: the plain mean of the twelve monthly residential prices, cents per kWh as EIA printed them, not adjusted for inflation. Full table: runs/c880/answers/g6/q37_price.csv (51 rows plus US).
tables: eia_retail_electricity_prices, entities eia:retail_price:<state>:RES and eia:retail_price:US:RES, variable retail_price (USD/MWh, divided by 10 for cents/kWh)
route 1: pandas (route1.py), mean of the 12 months each window, per state; US +6.0037%, NH +12.98%, CT -9.02%. Also reproduces exactly the FIRST_ROUTE list in build_state_prices.py (chain 850) for every row.
route 2: awk on the raw rows (route2.awk, Q=37); all 52 rows agree with route 1 to 0.001 in every column (compare.py, compare.out: 0 rows differ).
comparison: the same twelve months a year before, from the same table.
chart idea: tile map of the states, each coloured by percent change; a ticker counts the US price from 17.0 to 18.1 cents as the months roll from the old window to the new.
careful: 2026 months are EIA's preliminary figures and may be revised; a plain mean of months, not weighted by how much each month sold (a sales-weighted mean cannot be made for Colorado and New Mexico, which lack 2026 sales rows, and moves Connecticut slightly); not adjusted for inflation (comparison with general inflation not sourced); a price, not a bill: a household that used less paid less even where the price rose.
a stranger without a word of the trade: mostly yes, "the price of each unit of electricity, up or down from a year ago"; "cents per kilowatt-hour" itself needs the bill in hand to mean anything.
surprise, your own honest view, 1 to 5: 2 (the rise everywhere is the belief; Connecticut falling 9% is the one surprise)
license: eia_retail_electricity_prices: public (sources.csv, source eia:electricity/retail-sales); license_verdicts.csv EIA: may be public, acknowledgment asked: "Source: U.S. Energy Information Administration" with the date.

Q38. The monthly household electricity bill by state, the newest twelve months against the twelve before
status: answered (two states lack rows, Colorado and New Mexico: under the "more than two" limit, so the map stands with them blank)
finding: The average home's electricity bill rose in 46 of the 48 states measured; nationally it went from 149 to 160 dollars a month.
numbers: October 2025 to September 2026 against October 2024 to September 2025, newest month used 2026-09-01. Bill each month = residential price (cents/kWh) x residential sales (kWh) / residential customers, then the mean of the twelve monthly bills, US dollars per home per month. US $148.53 before, $159.76 now, +7.6% (+$11.23 a month). 48 states with a figure: 46 rose, 2 fell. Biggest rise New Hampshire $150.45 to $175.13 (+16.4%, +$24.68); biggest fall Connecticut $208.99 to $191.67 (-8.3%, -$17.32); the other fall Oregon (-3.1%). DC +19.7% ($132.27 to $158.38). Highest bill now Hawaii $232. States without a figure: Colorado (no residential sales row for May 2026) and New Mexico (none for March, April, May, June 2026). Full table: runs/c880/answers/g6/q38_bill.csv (51 rows plus US; CO and NM empty).
tables: eia_retail_sales_monthly (entities eia:retail_sales:<state>:RES, MWh, and eia:customers:<state>:RES, count) and eia_retail_electricity_prices (eia:retail_price:<state>:RES). The table holds no residential revenue column, so price x sales / customers is used (EIA's price is revenue / sales, so the two are the same measure).
route 1: pandas (route1.py); US +7.5623%, NH +16.40%, CT -8.29%.
route 2: awk on the raw rows of both files (route2.awk, Q=38), its own month join and its own count of the 24 months; all 52 rows agree with route 1 to 0.001 in every column, including CO and NM empty in both (route 2 counts CO 11 of 12 new months, NM 8 of 12).
comparison: the same twelve months a year before, from the same tables; the reader's own bill.
chart idea: tile map coloured by dollars added a month; a ticker counts the US bill from $149 to $160.
careful: the bill moves with use as well as price (a hot summer or cold winter raises it; weather not removed); EIA's customer counts change how they count each January: from December 2025 to January 2026 California's count falls 6.1%, Massachusetts 4.3%, Kentucky 3.4%, Colorado 3.3%, Utah 3.2%, Tennessee 3.1%, the US 1.2%, which raises the bill per home by about as much in those months (over the twelve months the counts move less than 2% in every state but Rhode Island, +3.8%, and Connecticut and Idaho, +2.2%); 2026 months preliminary; not adjusted for inflation.
a stranger without a word of the trade: yes, "dollars a month for electricity" needs no trade word.
surprise, your own honest view, 1 to 5: 3 (a rise of about $11 a month nationally is expected; New Hampshire and DC adding about $25 a month, and Connecticut falling $17, are not)
license: eia_retail_sales_monthly and eia_retail_electricity_prices: public (sources.csv, source eia:electricity/retail-sales); license_verdicts.csv EIA: may be public, acknowledgment asked: "Source: U.S. Energy Information Administration" with the date.

Q39. The share of each state's electricity generation from wind and sun, the newest twelve months against the twelve before
status: answered (46 states, DC and the US; Alaska, Arkansas, New Hampshire and Tennessee are blank because EIA withheld some months of their wind or solar: by the Q38 limit of two this map would fail, editor's call)
finding: Wind and sun made 18.6 percent of America's electricity in the latest twelve months, up from 16.9; South Dakota and Iowa approach 60 percent.
numbers: October 2025 to September 2026 against October 2024 to September 2025; newest month held and used 2026-09-01. Share = (wind + utility-scale solar net generation over the twelve months) / (all-fuels net generation over the twelve months). US 16.91% to 18.59% (+1.67 points). 46 states with a figure: 39 rose, 7 fell (Georgia, Hawaii, Iowa, Nebraska, Nevada, Washington, West Virginia). Biggest rise Wyoming 26.44% to 33.15% (+6.71 points); biggest fall Nebraska 30.84% to 28.92% (-1.93 points). Highest now South Dakota 60.2%, Iowa 59.5%, New Mexico 55.0%, Kansas 51.1%, Oklahoma 47.3%; California 33.6% to 35.9%, Texas 31.9% to 35.1%. DC 18.3% to 24.7% (all solar, on a tiny total). Blank: Alaska (wind 20 of 24 months, solar 15 of 24), Arkansas (wind 16 of 24), New Hampshire (solar 15 of 24), Tennessee (wind 21 of 24). A state with no wind or solar row in any of the 24 months counts it as none (no wind: AL, DC, FL, GA, KY, LA, SC; no solar: ND). Full table: runs/c880/answers/g6/q39_windsun.csv (51 rows plus US, a note column).
tables: eia_state_generation_monthly, entities eia:generation:<state>:WND, :SUN and :ALL, variable net_generation (MWh). NOT state_generation_mix_monthly, the table the task named: see route 2.
route 1: first run on state_generation_mix_monthly (route1.py; kept as q39_windsun_mixtable.csv): it DIFFERED from route 2 in 95 cells across 37 rows (e.g. South Dakota change +2.37 points against +1.57, DC 22.7% against 24.7%, Alaska, Iowa, Nebraska, Utah, Vermont, North Dakota). Cause (diag39.py, diag39.out): for the months January to December 2025 the mix table keeps a stale not_itemized row from an earlier run (retrieved 2026-09-27) beside the fuel rows a later run (2026-10-22) supplied for the same month, so its total exceeds EIA's all-fuels figure: DC October 2025 total 26,313 MWh against EIA's 17,795 (not_itemized 8,517.5 kept beside natural gas 11,058.52); Alaska May 2025 722,130 against 577,434. Its wind and solar rows match EIA's exactly. Route 1 of record is therefore pandas on eia_state_generation_monthly (route1_q39.py): US +1.6731 points, WY +6.71, NE -1.93.
route 2: awk on the raw rows of eia_state_generation_monthly (route2.awk, Q=39), its own month counts; all 52 rows agree with route 1 of record to 0.001 in every column, including the four blanks (compare.py, compare.out: 0 rows differ). The mix table's wind and solar rows are a third, agreeing check of the numerator.
comparison: the same twelve months a year before, from the same table; the belief "only California runs on sun": California's 35.9% is below South Dakota, Iowa, New Mexico, Kansas and Oklahoma, all mostly wind.
chart idea: tile map coloured by share now, with a ring for the change in points; a ticker counts the US from 16.9% to 18.6%.
careful: rooftop solar (EIA's small-scale estimate) is not in the share, which understates sunny states with many rooftops (California, Arizona, Hawaii, DC); a share of what a state generates, not what it uses (Iowa and South Dakota export power, DC imports nearly all); wind varies by year with the weather; 2026 months preliminary; four states blank by withheld months; the ERW's derived mix table overstates 2025 totals (a fault to fix in the table, reported here, not used).
a stranger without a word of the trade: yes, "how much of a state's electricity came from wind and sun" needs no trade word; say the change as "percentage points" with care.
surprise, your own honest view, 1 to 5: 3 (the plains states near 60% upend the California belief; the national gain of under 2 points a year is smaller than many would guess)
license: eia_state_generation_monthly: public (sources.csv, source eia:electricity/electric-power-operational-data); license_verdicts.csv EIA: may be public, acknowledgment asked: "Source: U.S. Energy Information Administration" with the date. (state_generation_mix_monthly, public, derived, not used for the figures.)
