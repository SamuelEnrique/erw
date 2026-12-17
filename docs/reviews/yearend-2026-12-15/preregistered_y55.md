# Round Y55, registered before any reader answers (chain 920, session 25001, 17 December 2026, about 00:18 UTC)

The batch is `batch55.md`, twelve posts. Nine come from Part BE's answers (`docs/state/c920/questions_be.md`, `answers/q1081` to `q1100`). Every post is dated between 17 and 31 December 2026, and every candidate names its span or its year in its first sentence (round Y48's ruling).
- Four are about America's energy this year and last (T1 the warm autumn on the grids, T3 the refineries' crude run, T6 energy jobs, T8 the batteries added).
- One is about America's federal land (T7 New Mexico's gas).
- Four are abroad (T4 Britain's own gas, T10 Britain's offshore wind, T11 Quebec's capacity, T12 Austria's solar).

**Every claim of the batch was checked, words as well as figures** (`runs/c920/check_batch55.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included). Beyond the figures the answers already carry, the checks cover:
- "about 4,000 barrels a day below 2018" (T3), from the two means;
- "the six sum to the change" (T6): the six national sectors' changes add to the 86,277 jobs fewer;
- "400 of it on Texas's grid" (T8), from Lydian Energy's ERCOT MW in August and October;
- "only 2021 was lower" (T4): 2026 is the second least of the 29 second quarters.

Rounding is half up throughout. The check caught one figure before any reader: 2018's crude run was 90.449% of capacity, 90.4 and not 90.5.

**Faults found before any reader** (`runs/c920/faults_be1.py`, `faults_be2.py` and their outputs):
- **Georgia's gasoline (q1084) was mended in both routes before this batch.** FHWA marks Georgia's April and May 2026 "Gas Holiday": a fuel tax suspension, under which its gallons taxed fell to 3,968,272 in April against 443,375,797 a year before (2022's suspension shows too). The first answer counted it, and America's gasoline from January to May read 2.4% below 2025; without Georgia it is 0.5% below. q1084 is not sent: half a percent is not a finding.
- **IPX Power USA (q1087) was mended in both routes before this batch.** It first appears in September with 1,292 MW, the most added by any company as printed. EIA-860M's October list of generators names its eight batteries: the three in ERCOT (480 MW) and three in CAISO (362 MW) that Intersect USA, LLC reported in August, Easley (350 MW) that IP Easley, LLC reported, and one new, Aramis I (100 MW, in operation from August 2026). The post says so; Lydian Energy's 550 MW is the most a company added. EIA-860M's October list holds 56.4 GW of batteries at net summer capacity, beside the table's 56.8 GW.
- **France's charging points (q1092) are not sent.** Eurostat's table holds no 2025 figure for Germany, Estonia, Ireland or Lithuania. Germany added 33,954 points in 2024 alone, more than France's 30,807 in 2025, so "France added the most" cannot be said from the table.
- **America's gasoline stocks (q1086) are not sent.** The monthly table's newest month is July; EIA's weekly stocks (`eia_petroleum_stocks_weekly`) agree (209,658 thousand barrels in the last week of July 2026, the least since 2012) but run to December, and a December post on July's tanks would be stale (round Y52's lesson).
- **The warm autumn (T1) agrees with NOAA's hourly table** (`noaa_grid_weather_hourly`): over the same days by UTC hour, 2026 is the warmest of eight in CAISO, ERCOT, MISO, PJM and SPP, sixth in New England and second in New York, as the daily table gives.
- **The refineries (T3) agree with EIA's monthly utilisation:** September 2025's 93.2% and September 2018's 93.5% are the highest Septembers since 2015; September 2026 is not yet held. The weeks differ by year (seven weeks in 2026, six in 2018 and 2025), and the post says "the weeks ending".
- **New Mexico (T7) agrees in direction with EIA's state gas production** (`eia_gas_production_state_monthly`): New Mexico's gross withdrawals on all land rose 14.8% from 2024 to 2025.
- **Texas's hubs (q1081) are not sent.** No quarter-hour above USD 1,000 at any hub from 1 October to 15 December 2026, but ERCOT's longer hub history (`ercot_all_hub_prices_history`) shows none in the same days of 2021 and 2025 either: an absence that is not rare.
- **Refused as asked:** q1090 (no single refineries: states given), q1091 (no sources: demand given). **In part:** q1093 (the countries' 2025 figures not held), q1094 (imports by year only), q1098 (to 2024), q1100 (states for 2025 only: T6 is the national figure, which the table holds for both years).

**The faults of rounds Y42 to Y54 were applied before writing:**
- **The span in the title:** every candidate names its days, months, quarter or year in its first sentence.
- **A ratio gives both amounts:** T1, T3, T4, T6, T7, T8, T10, T11 and T12.
- **A fall is named as a fall:** T4 "less", "below", "lower"; T6 "fewer", "lost".
- **No cause the table does not hold:** none is given for the warmth, the refineries' run, Britain's gas, the jobs, New Mexico's gas or the wind. T10 gives the capacity beside the output and draws no cause from it.
- **Checked against the kept findings' bodies as well as their titles** (round Y51's lesson):
  - q1083, the El Nino index for June to August (+1.8 C, the most since 1950), is not sent: U2 (q365) kept July to September's +2.16 C, the most of 77 seasons.
  - Y6 (q520) kept permits to drill on federal land, three in four in New Mexico; T7 is the gas produced, not permits.
  - q459 (not kept) asked Christmas Day's weather; T1 is the autumn. q144 (not kept) asked December's refinery use; T3 is early autumn's crude run. q581 (Y30, not kept) asked Britain's gas in winter; T4 is production in spring.
- **A date from an older dataset** (round Y52's lesson): q1086 checked against the weekly table and not sent (above). T11 is Statistics Canada's 2025, the newest year held; T12's table begins in 2025 and the post says so.
- **What things do, not their status or printed name** (round Y54's lesson): T8 traces IPX Power USA's batteries to the plants EIA lists under it, not the name alone.

**Faults a reader is likely to name, checked first and written into the posts:**
- **q1082:** a grid's area mean of NOAA's station readings; eight autumns is a short record, and the post says "of the eight years held".
- **q1085:** the weeks ending in the span; net input of crude, not gross input.
- **q1097:** indigenous production; demand in the same quarter.
- **q1100:** the report's six national sectors; motor vehicles are in the report's count.
- **q1089:** federal land and waters only, not all land; mixed exploratory and Native American land apart.
- **q1087:** the reporting company, often a project company; names not merged.
- **q1096:** generation, and capacity beside it.
- **q1099:** all producers, utilities and industry.
- **q1095:** two years held.

**Not sent:**
- q1083 (repeat, above); q1084, q1086, q1092, q1081 (faults or weak, above);
- q1090, q1091 (refused); q1093, q1094, q1098 (in part: last year's or older figures only);
- q1088 (Glen Canyon's water year to September 2025: its table ends there).

**The readers.** Nine fresh readers in three draws of three. Each takes one of the three personas of rounds Y8 to Y54 (investor, engineer, outsider), word for word, with `batch54.md` changed to `batch55.md` (`runs/c920/y55_<persona>.txt`). Each reads only `batch55.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q1082, the warm autumn on the grids.
  - T3: q1085, the refineries' crude run.
  - T4: q1097, Britain's gas from its own fields.
  - T6: q1100, America's energy jobs.
  - T7: q1089, New Mexico's federal gas.
  - T8: q1087, the batteries added.
  - T10: q1096, Britain's offshore wind.
  - T11: q1099, Quebec's capacity.
  - T12: q1095, Austria's solar.
- **Positive controls**, word for word as in rounds Y8 to Y54: T2 (Thanksgiving) and T9 (the queue).
- **Negative control:** T5 (eleven weeks).

**The rules, unchanged from round Y29.**
- **R0:** every reader of draw 1 stops, and none writes "cannot say".
- **R4:** the draws in which the outsider stops and nobody writes "cannot say".
- **Valid round:** Thanksgiving passes R4 in at least 2 of 3 draws, and the negative control in at most 1.
- **Kept:**
  - A candidate that survives R0 is kept for every reader.
  - Failing that, a candidate is kept for the trade when every professional stops in at least two draws and at least two pass it on.
  - R4 alone keeps nothing (rounds Y35 to Y54).
- Every fault a reader names is checked against the tables before anything is kept.
