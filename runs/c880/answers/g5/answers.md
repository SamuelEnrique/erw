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
