# D13: the 27 drafts that entered the reading list, re-done from the tables on the data machine

Chain 805, part D, third run, by the method of D9 (`runs/c805/partd/d9_report.md`). Written 2026-12-07T01:00:20Z (UTC) by `runs/c805/partd/d13_report_build.py` from `runs/c805/partd/d13_result.csv` (made 2026-12-07T00:57:02Z by `d13_run.py`; log `d13_run.out`; counts and table looks `d13_extra.out`). Internal review, nothing here is for publication. Only new files prefixed `d13_` were written, all under `runs/c805/partd/`; no `d9_` or `d4_` file was changed; no request, no model call, no git command; the tables of `C:/Users/Shared/Documents/erw/warehouse/output/` were read and never written.

The drafts: the rows of `C:/Users/Shared/Documents/erw-w2d/docs/reviews/findings-next-2026-12-07/reading_list.csv` (146 rows now) whose slug is not in `d9_result.csv`: 27. The 119 slugs of `d9_result.csv` are all still in the list (119 of 119) and were not run again. "Order" is the list's new `order`. The sentence's figures are the list's column `sentence`; today's figures are the lines each `reproduce.py` printed, kept in `runs/c805/partd/d13_work/<order>/out.txt`.

## In one screen

- **Same: 27 of 27. Moved: 0. Could not run: 0.** The tolerance is D9's. No tie of rounding had to be settled. 27 of 27 equal the script's own "# Expected" line to 6 decimals (the two events: also their "# The claim" mean).
- **Tables.** 15 distinct tables, 15 on disk, 9 over 100 MB. `d13_result.csv` has the header and columns of `d9_result.csv`: yes.
- **Tables written after the draft: 17 drafts** (orders 49, 72, 82, 83, 107, 117, 118, 122, 128, 133, 134, 135, 136, 143, 144, 145, 146). In 10 of them the figure of 2026 differs from the draft's `.csv`, on more observations; in 4 (orders 49, 83, 145, 146) the 2026 figure is the same on more observations (a highest hour or the ten highest days, not yet beaten); in 3 (orders 117, 135, 136) nothing differs. 2026 is not a full year in any draft. A full year of a draft changed in 0. The other 10 drafts rest on table files older than the draft.
- **A newer full year than the sentence's last: 0. Cannot tell: 0.** 24 sentences end in 2025, 1 in 2026 (an event of January 2026) and 2 in 2019 (orders 125, 126, see the odd things). 18 runs print 2026, the year under way, never full by the hunt's rule. One of them is worth a look: order 117 measures June to August, and all 2,208 hours of that window of 2026 are held.
- **The extract changes nothing: checked where the table can be held.** 15 drafts ran on extracts; for 9 the same copy on the whole disk tables printed the same output, character for character. Not so checked: orders 135, 136, 143, 144, 145, 146, all on `eia930_ba_demand_hourly` (1,008 MB, 7,878,046 rows). For that table the extract's row count (1,192,301) is the count an independent pass found (`d13_peek.out`).
- **Every script was read before any was run.** 27 scripts, 18 shapes, none of them a shape of the 119 (new for 27 of 27 scripts): each shape read in full, each other script by its differing lines (`d13_survey.out`). Imports `sys`, `numpy`, `pandas` only; files opened for reading; no word of a write or a request in 27 of 27.
- **Held grids.** By the list's own rule (`review.py`, `HELD_WORDS`, copied into `d13_spec.py`) no sentence or script names one (27 of 27 clean). To know: orders 122, 133 and 142 name EIA's Midwest region, whose authorities in `eia930_ba_demand_hourly` are AECI, LGEE, MISO. The list's rule does not count that region as a held grid; I followed the list and printed their figures in the files here. If the Midwest region is to be treated as MISO, those three rows need the held grid treatment. No figure of theirs is in my final message.

## The drafts

Today's figures are to 6 decimals as the script printed them. "Expected": equal to the script's own "# Expected" line at 6 decimals.

| Order | Draft | Tables | On disk | Outcome | Sentence's figures | Today's figures | Expected | Years that differ from the draft's csv | Newer full year | Full years | Table file date |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 49 | `demand/top-days-ercot-ba` | `eia930_daily_demand` | yes | same | 2025: 1,675.5; 2019: 1,418.7 (GWh a day) | 2025: 1675.518900; 2019: 1418.672500 | yes | none; same figure, other observations: 2026: 307 then, 336 today | none | 7 | 2026-12-06 |
| 72 | `demand/mean-day-ercot-ba` | `eia930_daily_demand` | yes | same | 2025: 1,339.2; 2019: 1,051.1 (GWh a day) | 2025: 1339.171978; 2019: 1051.141800 | yes | changed: 2026 | none | 7 | 2026-12-06 |
| 74 | `demand/sub-p99-pjm-sub-dom` | `eia930_subba_demand_hourly_2019` to `eia930_subba_demand_hourly_2025` (7 tables) | yes | same | 2025: 22,436; 2019: 18,003 (MW) | 2025: 22436.000000; 2019: 18003.000000 | yes | none | none | 7 | 2026-10-22 to 2026-10-23 |
| 78 | `demand/sub-mean-ercot-sub-fwes` | `eia930_subba_demand_hourly_2019` to `eia930_subba_demand_hourly_2025` (7 tables) | yes | same | 2025: 7,606; 2020: 3,682 (MW) | 2025: 7606.445915; 2020: 3682.183174 | yes | none | none | 6 | 2026-10-22 to 2026-10-23 |
| 80 | `demand/sub-p99-ercot-sub-fwes` | `eia930_subba_demand_hourly_2019` to `eia930_subba_demand_hourly_2025` (7 tables) | yes | same | 2025: 8,763; 2020: 4,337 (MW) | 2025: 8763.000000; 2020: 4337.000000 | yes | none | none | 6 | 2026-10-22 to 2026-10-23 |
| 82 | `trade/pair-flow-rp-se-car` | `eia930_region_pair_hourly` | yes | same | 2025: 1,059; 2019: 414 (MW) | 2025: 1059.343076; 2019: 414.025821 | yes | changed: 2026 | none | 7 | 2026-12-06 |
| 83 | `demand/top-days-us48` | `eia930_daily_demand` | yes | same | 2025: 14,903.8; 2019: 13,745.7 (GWh a day) | 2025: 14903.816800; 2019: 13745.666000 | yes | none; same figure, other observations: 2026: 307 then, 336 today | none | 7 | 2026-12-06 |
| 107 | `prices/lcfs-credit-price-us-ca-lcfs` | `carb_lcfs_credit_prices` | yes | same | 2025: 59.26; 2019: 191.60 (USD per tCO2) | 2025: 59.258269; 2019: 191.602692 | yes | changed: 2026 | none | 7 | 2026-12-04 |
| 108 | `demand/sub-night-share-pjm-sub-bc` | `eia930_subba_demand_hourly_2019` to `eia930_subba_demand_hourly_2025` (7 tables) | yes | same | 2025: 86.9; 2019: 84.2 (percent of the all-hours mean) | 2025: 86.883410; 2019: 84.168516 | yes | none | none | 7 | 2026-10-22 to 2026-10-23 |
| 114 | `demand/sub-night-share-pjm-sub-ce` | `eia930_subba_demand_hourly_2019` to `eia930_subba_demand_hourly_2025` (7 tables) | yes | same | 2025: 88.0; 2019: 85.4 (percent of the all-hours mean) | 2025: 87.951200; 2019: 85.397055 | yes | none | none | 7 | 2026-10-22 to 2026-10-23 |
| 117 | `trade/pair-against-summer-rp-se-car` | `eia930_region_pair_hourly` | yes | same | 2025: 7.9; 2019: 39.2 (percent of hours) | 2025: 7.880435; 2019: 39.221014 | yes | none | none | 7 | 2026-12-06 |
| 118 | `generation_pipeline/solar-midday-share-ercot-mix` | `generation_mix_hourly_profile` | yes | same | 2025: 32.4; 2019: 2.5 (percent of generation) | 2025: 32.394810; 2019: 2.542085 | yes | changed: 2026 | none | 7 | 2026-11-30 |
| 122 | `trade/pair-side-gap-rg-midw-se` | figures not printed (a held grid's area on EIA's rows) | | | | | | | | | |
| 125 | `tariffs_policy/ami-share-ami-il` | `eia_meters_state_annual` | yes | same | 2019: 92.8; 2013: 6.4 (percent of meters) | 2019: 92.821785; 2013: 6.441291 | yes | none | none | 7 | 2026-10-21 |
| 126 | `tariffs_policy/ami-share-ami-us` | `eia_meters_state_annual` | yes | same | 2019: 60.5; 2013: 38.6 (percent of meters) | 2019: 60.542903; 2013: 38.633375 | yes | none | none | 7 | 2026-10-21 |
| 128 | `generation_pipeline/solar-midday-share-caiso-mix` | `generation_mix_hourly_profile` | yes | same | 2025: 47.9; 2019: 37.0 (percent of generation) | 2025: 47.894097; 2019: 36.961051 | yes | changed: 2026 | none | 7 | 2026-11-30 |
| 132 | `markets_operations/wind-solar-cf-ercot-wind-solar-cf` | `grid_stress_yearly` | yes | same | 2025: 29.7; 2019: 32.6 (percent of capacity) | 2025: 29.711655; 2019: 32.588279 | yes | none | none | 7 | 2026-10-10 |
| 133 | `trade/pair-flow-rp-can-midw` | figures not printed (a held grid's area on EIA's rows) | | | | | | | | | |
| 134 | `demand/mean-day-us48` | `eia930_daily_demand` | yes | same | 2025: 11,776.2; 2019: 11,004.9 (GWh a day) | 2025: 11776.186321; 2019: 11004.934268 | yes | changed: 2026 | none | 7 | 2026-12-06 |
| 135 | `events/cold-2026-fla` | `eia930_ba_demand_hourly` | yes | same | 2026: 52,211 MW; 33.5 percent above the mean of the other 5 years, 2021 to 2025 (39,100 MW) | 2026: 52211.000000 MW; 33.532652 percent above the mean of the other 5 years, 2021 to 2025 (39099.800000 MW) | yes | none | none | an event | 2026-12-06 |
| 136 | `events/east-heat-2025-car` | `eia930_ba_demand_hourly` | yes | same | 2025: 44,754 MW; 10.7 percent above the mean of the other 7 years, 2019 to 2026 (40,440 MW) | 2025: 44754.000000 MW; 10.668047 percent above the mean of the other 7 years, 2019 to 2026 (40439.857143 MW) | yes | none | none | an event | 2026-12-06 |
| 139 | `weather/winter-temp-wt-sw` | `region_weather_hourly` | yes | same | 2025: 57.0; 2019: 51.7 (F) | 2025: 57.029667; 2019: 51.687958 | yes | none | none | 7 | 2026-11-18 |
| 142 | `weather/max-temp-wt-midw` | figures not printed (a held grid's area on EIA's rows) | | | | | | | | | |
| 143 | `authorities/ba-mean-mw-ba-fpl` | `eia930_ba_demand_hourly` | yes | same | 2025: 16,730; 2019: 14,640 (MW) | 2025: 16730.406735; 2019: 14640.219178 | yes | changed: 2026 | none | 7 | 2026-12-06 |
| 144 | `authorities/ba-mean-mw-ba-sc` | `eia930_ba_demand_hourly` | yes | same | 2025: 3,147; 2019: 2,453 (MW) | 2025: 3146.733447; 2019: 2452.999087 | yes | changed: 2026 | none | 7 | 2026-12-06 |
| 145 | `authorities/ba-peak-mw-ba-gcpd` | `eia930_ba_demand_hourly` | yes | same | 2025: 1,053; 2019: 846 (MW) | 2025: 1053.000000; 2019: 846.000000 | yes | none; same figure, other observations: 2026: 7688 then, 8144 today | none | 7 | 2026-12-06 |
| 146 | `authorities/ba-peak-mw-ba-srp` | `eia930_ba_demand_hourly` | yes | same | 2025: 8,784; 2019: 7,347 (MW) | 2025: 8784.000000; 2019: 7347.000000 | yes | none; same figure, other observations: 2026: 7684 then, 8135 today | none | 7 | 2026-12-06 |

## Drafts that moved

None: 0 of 27.

The 10 drafts whose 2026 figure differs from the draft's `.csv` (a year the `.csv` marks not full):

| Order | Draft | Figure then and today | Observations then and today |
|---|---|---|---|
| 72 | `demand/mean-day-ercot-ba` | 1432.064691 then, 1412.998524 today | 307 then, 336 today |
| 82 | `trade/pair-flow-rp-se-car` | 1577.978854 then, 1603.059628 today | 7661 then, 8117 today |
| 107 | `prices/lcfs-credit-price-us-ca-lcfs` | 68.610541 then, 70.384889 today | 37 then, 45 today |
| 118 | `generation_pipeline/solar-midday-share-ercot-mix` | 37.259974 then, 37.225336 today | 10 then, 11 today |
| 122 | `trade/pair-side-gap-rg-midw-se` | figures not printed (a held grid's area on EIA's rows) | |
| 128 | `generation_pipeline/solar-midday-share-caiso-mix` | 62.308020 then, 61.561868 today | 10 then, 11 today |
| 133 | `trade/pair-flow-rp-can-midw` | figures not printed (a held grid's area on EIA's rows) | |
| 134 | `demand/mean-day-us48` | 12226.299156 then, 12113.951771 today | 307 then, 336 today |
| 143 | `authorities/ba-mean-mw-ba-fpl` | 17536.330124 then, 17382.586660 today | 7685 then, 8141 today |
| 144 | `authorities/ba-mean-mw-ba-sc` | 3317.556278 then, 3300.835290 today | 7685 then, 8093 today |

## A newer full year, or cannot tell

A newer full year: 0 of 27. Cannot tell: 0.

- 24 drafts end in 2025. Of them 18 print 2026 today, not full (the year under way); 5 (orders 74, 78, 80, 108, 114, the sub-region scripts) keep years inside `2019 <= y <= 2025` and are given the tables of 2019 to 2025 only, so they print no 2026; the event of 2025 (order 136) already counts 2026 among its other years.
- Order 117 (`trade/pair-against-summer-rp-se-car`): by the draft's rule 2026 is not full, because it is the year under way. Its measure is the June to August hours only, and today's run holds all 2,208 of them for 2026 (the same count as each full year): 2026, 0.407609 percent of hours. Not counted above as a newer full year; said because the window the measure needs is complete.
- Orders 125, 126 end in 2019 and print no later year: see below.
- Order 135 is an event of 2026: no later year exists.
- 3 drafts print one observation a year (orders 125, 126, 132): the output cannot tell fullness. None printed a later year other than 2026 (order 132), so no "cannot tell" had to be written.

## Anything odd about a draft of six or seven years

Full years by the draft's own `.csv` (`full_year` = 1): seven in 23 drafts, six in 2 (orders 78, 80); the two events have no such column. Of the 25 with the column, the sentence's two years are not the first and last full year of the `.csv` in 0, and the list's `years` column equals the count of full years in 25.

1. **A first year that is not full, held before the first full year: 12 drafts.** The script prints it and the `.csv` marks it not full; the sentence starts at the next year and says "the first full year the ERW holds".

| Order | Draft | Earlier year, not full | Thinnest full year |
|---|---|---|---|
| 78 | `demand/sub-mean-ercot-sub-fwes` | 2019 (5257 observations) | 2025, 8690 of the fullest year's 8784 observations (98.9 percent) |
| 80 | `demand/sub-p99-ercot-sub-fwes` | 2019 (5257 observations) | 2025, 8690 of the fullest year's 8784 observations (98.9 percent) |
| 82 | `trade/pair-flow-rp-se-car` | 2018 (4387 observations) | 2019, 8714 of the fullest year's 8783 observations (99.2 percent) |
| 117 | `trade/pair-against-summer-rp-se-car` | 2018 (1484 observations) | 2019, 2208 of the fullest year's 2208 observations (100.0 percent) |
| 122 | `trade/pair-side-gap-rg-midw-se` | 2018 (4191 observations) | 2019, 8663 of the fullest year's 8760 observations (98.9 percent) |
| 133 | `trade/pair-flow-rp-can-midw` | 2018 (4408 observations) | 2021, 8737 of the fullest year's 8783 observations (99.5 percent) |
| 139 | `weather/winter-temp-wt-sw` | 2018 (744 observations) | 2024, 2147 of the fullest year's 2178 observations (98.6 percent) |
| 142 | `weather/max-temp-wt-midw` | 2018 (4342 observations) | 2020, 8059 of the fullest year's 8665 observations (93.0 percent) |
| 143 | `authorities/ba-mean-mw-ba-fpl` | 2018 (4364 observations) | 2023, 8736 of the fullest year's 8784 observations (99.5 percent) |
| 144 | `authorities/ba-mean-mw-ba-sc` | 2018 (4411 observations) | 2019, 8759 of the fullest year's 8784 observations (99.7 percent) |
| 145 | `authorities/ba-peak-mw-ba-gcpd` | 2018 (4409 observations) | 2019, 8760 of the fullest year's 8784 observations (99.7 percent) |
| 146 | `authorities/ba-peak-mw-ba-srp` | 2018 (3832 observations) | 2023, 8705 of the fullest year's 8784 observations (99.1 percent) |

   The two six-year drafts (orders 78, 80, the Far West sub-region of ERCOT) are six because their 2019 holds 5257 hours: under 90 percent of a year.
2. **Orders 118 and 128 (solar's midday share): the last year, 2025, rests on 11 of 12 months, and December is the one missing.** The table `generation_mix_hourly_profile` holds no 2025-12 for either grid (its header: "California's 2025-12 is not written (the month of the join: never both sources in one month)"; ERCOT's last month of 2025 is November too). 11 of 12 passes the 90 percent rule, so the `.csv` marks 2025 full. Months with a midday solar value, by year, ERCOT: 2019: 12; 2020: 12; 2021: 12; 2022: 12; 2023: 12; 2024: 12; 2025: 11 (month 12 missing); 2026: 11 (month 12 missing). CAISO: 2019: 11 (month 09 missing); 2020: 11 (month 10 missing); 2021: 12; 2022: 12; 2023: 12; 2024: 12; 2025: 11 (month 12 missing); 2026: 11 (month 12 missing). So CAISO's first year, 2019, also rests on 11 months. A mean over months that leaves out a winter month is not like for like with a 12-month year.
3. **Orders 125, 126 (advanced meters, Illinois and the United States): seven years that end in 2019, not 2025.** In `eia_meters_state_annual` the rows `advanced_meter_infrastructure` stop at 2019 (Illinois: 2019) while `all_meters` runs to 2024. The script keeps a year only when both are held, so it prints 2013 to 2019 and nothing after. The sentence says "the first year EIA's meter table holds" of 2013 and does not say that the series stops in 2019. Every year is one observation.
4. **Order 142 (the hottest hour of the year, EIA's Midwest): its full years hold as little as 93 percent of the hours.** The thinnest full year: 2020, 8059 of the fullest year's 8665 observations (93.0 percent); the sentence's first year 2019: 8526 (98.4 percent); its last year 2025: 8190 (94.5 percent). A year's highest hour can fall in the hours not held.
5. **Order 132 (wind and solar's output over capacity, ERCOT): one row a year, so the output cannot tell fullness.** The table's own count can: `grid_stress_yearly`, `hours_held` of `hours_in_year` for `iso:ercot`: 2019 8760 of 8760; 2025 8665 of 8760; 2026 6599 of 6623. The sentence says "the first year the ERW's table holds", not "the first full year".
6. **Order 135 (`events/cold-2026-fla`), an event.** Years printed: 2021, 2022, 2023, 2024, 2025, 2026. Left out by the script's rule of 90 percent of the window's hours: 2019: 231 of 264 hours; 2020: 48 of 264 hours. That is why the draft has six years. From a variant of the copy with that rule lifted (`window_hours.variant.py`, not the draft's script).
7. **Order 136 (`events/east-heat-2025-car`), an event.** Years printed: 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026. Left out by the script's rule of 90 percent of the window's hours: none. Every year the table holds for the window is printed. From a variant of the copy with that rule lifted (`window_hours.variant.py`, not the draft's script).
8. **The year under way inside a sentence.** The event of 2025 (order 136) counts 2026 among "the other 7 years held, 2019 to 2026"; its window (20 to 28 June) is complete in 2026. The event of 2026 (order 135) has 2026 as its event year; its window (23 January to 2 February) is complete.
9. **Leap years and weeks.** Where the thinnest full year is 365 of 366 days, 52 of 53 weeks or 8,760 of 8,784 hours, nothing is missing: the fullest year is a leap year or a 53-week year.

## What I did not do

- **No control for orders 135, 136, 143, 144, 145, 146.** `eia930_ba_demand_hourly` would be 7.9 million rows of text held at once. The extract's filter is the union of those six scripts' first filters, and its row count was found twice by two passes.
- **Not a second source.** Each run applies the hunt's script to the ERW's copy of a table; for 10 drafts the table file is older than the draft. No newer vintage was fetched.
- **The full-year rule is the one D9 inferred** (90 percent of the fullest year's observations, not the year under way), accepted for a draft only where it reproduces every `full_year` flag of its `.csv`: it did in every draft with such a column and differing counts.
- **Scripts read by shape**, as before: each shape in full, each other script by its differing lines.
- **No `step_or_trend`, no Stata, no `.reproduce.do` read. Memory not measured** (`psutil` is not installed); the 27 runs took 12.6 seconds in all.
- **I did not rule on the Midwest region** (the held grid point above), on whether an 11-month year is a full year for a monthly mean, or on the sentences' wording.

## Files

- `runs/c805/partd/d13_survey.py`, `d13_survey.out`: the scripts read. `d13_peek.py`, `d13_peek.out`: the list's columns and the large tables. `d13_spec.py`: the extracts' filters. `d13_extract.py`, `d13_extract.out` (261,259,342 bytes of extracts, 2026-12-07T00:53:58Z to 2026-12-07T00:54:21Z; removed after by `d13_cleanup.py`, each by its name). `d13_run.py`, `d13_run.out`. `d13_extra.py`, `d13_extra.out`. `d13_report_build.py`. `d13_dashcheck.py`.
- `runs/c805/partd/d13_result.csv`: one row a draft, the columns of `d9_result.csv`. `runs/c805/partd/d13_work/<order>/`: the script's copy and its `out.txt`; for the two events also `window_hours.variant.py` and `window_hours.out.txt`. The script's copies are byte copies (sha256 equal in 27 of 27); the draft's `.md` states the list's sentence in 27 of 27.
