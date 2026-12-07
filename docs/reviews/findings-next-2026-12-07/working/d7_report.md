# D7: the weekly hunt's 20 patterns and their drafts, re-done on the data machine

Chain 805, part D, item D7, written 7 December 2026 UTC. It closes the open item "The weekly hunt's 20 patterns and their drafts were not re-run (their tables are on the data machine)" of `docs/reviews/analysis-model-audit-2026-11-26.md`. The hunt was not run and `hunt.py` was not imported: its last run file was read, and its arithmetic and seven of its measures were re-done with my own scripts. Every script and output is in `runs/c805/partd/` (`d7_*.py`, `d7_*.out`). The run read: `C:\Users\Shared\Documents\erw\runs\hunt\2026-12-05\hunt.json` (hunt 1.3.0, computed 2026-12-05T20:03:26Z). The tables read: `C:\Users\Shared\Documents\erw\warehouse\output\`, read only.

## In one screen

- **The run file (item 1).** 20 patterns, 137 rows: 38 are rows of a held or licensed grid and carry no figure, 3 are "no claim", 96 are tested claims, 25 pass the five tests, 2 were drafted, 0 were added to the review list (`d7_1_hunt.out`, 1a).
- **The 25 passing claims against the round's own caveats.** 8 have a q-value under 0.05 and 14 under 0.10; 13 are a step by the engine's rule and 12 a trend; 17 rest on fewer than 8 full years (3 on four, 1 on six, 13 on seven). No passing claim that is a step has q under 0.05. Two passing claims are a trend, have q under 0.05 and rest on 8 or more full years: `curtailment_share` for CAISO and `da_rt_spread` for ERCOT's West hub at night (`d7_1_hunt.out`, 1d). The Benjamini-Hochberg q-values, recomputed here over the 70 trend p-values, equal the file's (largest difference 0; `d7_1_hunt.out`, 1b).
- **"96 tested" counts 26 claims that cannot pass.** 26 of the 96 rest on two full years, where tests 2 and 4 fail by rule. Of the 70 claims with four or more full years, 25 pass: 35.7 percent (`d7_1_hunt.out`, 1d). The audit's finding 1 measured what a series with no trend passes at 7 and 11 years: 14.0 and 15.2 percent if its years are independent, 39.6 and 40.6 percent if they persist, 53.4 and 63.9 percent for a random walk (`docs/reviews/analysis-model-audit-2026-11-26.md`, section 1).
- **The claim arithmetic is right (item 2).** The rows carry no yearly values (0 of 137 hold `years` or `values`). All 96 claims agree with the numbers their own test words print (96 of 96; one rounded figure cannot decide its test). For 43 claims the yearly values were on hand (the two drafts' CSVs, and series I recomputed from the tables): 43 of 43 equal the file on every field, first, last, change, the five tests, the strength to four decimals, the trend p and the step flag with its break year. No row differs (`d7_2_claims.out`).
- **The two drafts' figures come out of the tables to the digit (item 3).** `stress_day_imports` for CAISO and ERCOT, 2019 to 2025: 14 of 14 yearly figures and their day counts equal the drafts' CSVs to 1e-9 (`d7_3a_stress.out`). A second route, hourly rows summed to days here, gives the same figures for 13 of the 14 years; CAISO's 2024 cannot be confirmed that way: none of its 18 stress days is a whole day in the hourly interchange table (`d7_3b_hourly.out`, `d7_3c_days.out`).
- **Six other patterns, one passing claim each by the fixed rule:** all six equal the file's first and last to 1e-9, with the same full years (`d7_3d_six.out`).
- **The captions state only what the figures show (item 4), with five faults of words or precision.** No word of cause, forecast or advice. But: (1) the card's third box is labelled "The three tests" and prints "5 of 3"; (2) the caption says "Checked three ways" and names three tests where five decided; (3) "a step, not a trend" is in the card's footnote and its `statistics` block only: the caption, the fact line, the title, the boxes and both pictures say nothing of it, nor of the q-value or the 96 claims; (4) ERCOT's last figure, 0.052 percent of demand, is printed "0.1", 1.92 times the figure, and the caption's "0.5", "0.1" and "A change of -0.5" do not subtract; (5) "The direction holds in 5 of the 6 full years" stands over a CAISO line whose yearly moves are 2 down and 4 up (`d7_4_captions.out`).
- **The same two drafts were built on four Saturdays and added on none.** 14, 21 and 28 November and 5 December: the same two ids, "0 draft(s) added to scanner_drafts; 2 already there or with an open draft" each time; the hunt's memory still holds 2024 as their last year (`d7_4_captions.out`, last block).

## Item 1: the run file

### The 20 patterns

Source: `hunt.json`, key `results` (one row a pattern and region), counted by `d7_1_hunt.py` (`d7_1_hunt.out`, 1a). "Claims" is the file's own word for rows (`claims`: 137). "Tested" is a row with a claim (`passed` present). A held or licensed grid's row holds its reason and no figure.

| Pattern | Module | Claims (rows) | Held or licensed grid, no figure | No claim | Tested | Passing | Drafted |
|---|---|---|---|---|---|---|---|
| spikes_against_median | batteries_lunch | 6 | 0 | 0 | 6 | 0 | 0 |
| spikes_against_median_grids | batteries_lunch_grids | 5 | 3 | 0 | 2 | 0 | 0 |
| hours_above_1000 | batteries_lunch_grids | 5 | 3 | 1 | 1 | 0 | 0 |
| gas_sets_price | gas_sets_price | 3 | 1 | 0 | 2 | 0 | 0 |
| negative_prices | negative_prices_west | 5 | 1 | 0 | 4 | 3 | 0 |
| peak_hour_evening | peak_hour_grids | 3 | 1 | 0 | 2 | 1 | 0 |
| peak_hour_midday | peak_hour_grids | 3 | 1 | 0 | 2 | 1 | 0 |
| solar_capture_rate | hunt_measures | 5 | 3 | 0 | 2 | 0 | 0 |
| evening_ramp | hunt_measures | 7 | 4 | 0 | 3 | 3 | 0 |
| battery_evening_discharge | hunt_measures | 2 | 0 | 1 | 1 | 1 | 0 |
| implied_heat_rate | hunt_measures | 8 | 0 | 0 | 8 | 2 | 0 |
| negative_hours_zones | hunt_measures | 7 | 0 | 0 | 7 | 2 | 0 |
| da_rt_spread | hunt_measures | 40 | 0 | 0 | 40 | 2 | 0 |
| scarcity_hours | hunt_measures | 1 | 0 | 0 | 1 | 1 | 0 |
| curtailment_share | hunt_measures | 2 | 1 | 0 | 1 | 1 | 0 |
| stress_day_imports | hunt_measures | 7 | 4 | 0 | 3 | 2 | 2 |
| demand_growth_weather_adjusted | hunt_measures | 7 | 4 | 0 | 3 | 3 | 0 |
| peak_hour_carbon | hunt_measures | 7 | 4 | 0 | 3 | 1 | 0 |
| wind_night_share | hunt_measures | 7 | 4 | 0 | 3 | 2 | 0 |
| record_days | hunt_measures | 7 | 4 | 1 | 2 | 0 | 0 |
| Total | | 137 | 38 | 3 | 96 | 25 | 2 |

- Of the 25 passing: 2 drafted, 22 "not new and not changed past its threshold since the last hunt", 1 never drafted because its measure ended (`scarcity_hours`) (`d7_1_hunt.out`, 1a).
- The 71 failing claims by test failed (a claim can fail several): test 5, one typical yearly move, 57; test 4, half the change without the first year, 50; test 2, the window, 46; test 1, more than one year, 26; test 3, the sample, 0 (`d7_1_hunt.out`, 1a).
- Tested claims by full years: 26 on two, 3 on four, 3 on six, 28 on seven, 36 on eleven (`d7_1_hunt.out`, 1a).

### The `multiple_comparisons` block

From `hunt.json`, printed by `d7_1_hunt.py`: `claims_tested` 96, `claims_passing` 25, `claims_with_a_trend_p` 70, `method` "Benjamini-Hochberg over each claim's straight-line trend p-value (the full years)", and the caveat "A caveat, not a test a draft had to pass." The 26 claims without a p are the 26 on two full years. A week earlier the block said 88 tested and 70 with a p: eight rows (seven of CAISO's ZP26 hub, one of `gas_sets_price` for CAISO) went from "no claim" to a claim on two full years and now count as tested, all failing; the q-values did not move (`d7_4b_rounds.out`).

### The 25 passing claims

From `hunt.json` (`p_trend`, `q_bh`, `shape.step_better`, `shape.break_year`, `years_after` + 1), printed by `d7_1_hunt.py` (`d7_1_hunt.out`, 1c).

| Pattern | Region | Full years | Strength | p_trend | q_bh | Shape by the engine's rule | Break year |
|---|---|---|---|---|---|---|---|
| battery_evening_discharge | caiso | 7 | 4.8346 | 0.04704 | 0.1497 | step | 2021 |
| curtailment_share | caiso | 11 | 11.2289 | 0.000002451 | 0.0001716 | trend | |
| da_rt_spread | ercot_HB_SOUTH_night | 11 | 2.3824 | 0.1231 | 0.2328 | trend | |
| da_rt_spread | ercot_HB_WEST_night | 11 | 3.1617 | 0.001396 | 0.01302 | trend | |
| demand_growth_weather_adjusted | caiso | 4 | 5.4636 | 0.137 | 0.2483 | step | 2024 |
| demand_growth_weather_adjusted | ercot | 4 | 2.0466 | 0.001354 | 0.01302 | trend | |
| demand_growth_weather_adjusted | pjm | 4 | 1.954 | 0.05999 | 0.175 | trend | |
| evening_ramp | caiso | 7 | 4.3635 | 0.00001099 | 0.0003847 | trend | |
| evening_ramp | ercot | 7 | 10.3386 | 0.00848 | 0.05396 | step | 2024 |
| evening_ramp | pjm | 7 | 3.7398 | 0.001488 | 0.01302 | trend | |
| implied_heat_rate | ercot_HB_HOUSTON | 11 | 1.3526 | 0.02618 | 0.1078 | step | 2023 |
| implied_heat_rate | ercot_HB_WEST | 11 | 1.4878 | 0.02554 | 0.1078 | step | 2023 |
| negative_hours_zones | ercot_LZ_NORTH | 11 | 2.376 | 0.01366 | 0.06679 | step | 2021 |
| negative_hours_zones | ercot_LZ_WEST | 11 | 3.6615 | 0.007246 | 0.05072 | step | 2020 |
| negative_prices | ercot_houston | 7 | 2.2801 | 0.0545 | 0.1659 | step | 2021 |
| negative_prices | ercot_north | 7 | 2.5932 | 0.01418 | 0.06679 | trend | |
| negative_prices | ercot_south | 7 | 3.3095 | 0.1144 | 0.2324 | step | 2021 |
| peak_hour_carbon | caiso | 7 | 3.942 | 0.009902 | 0.05776 | step | 2024 |
| peak_hour_evening | ercot | 7 | 3.3503 | 0.00002113 | 0.0004931 | trend | |
| peak_hour_midday | ercot | 7 | 3.1043 | 0.0001195 | 0.002091 | trend | |
| scarcity_hours | ercot | 11 | 2.4532 | 0.04664 | 0.1497 | step | 2024 |
| stress_day_imports (drafted) | caiso | 7 | 3.7642 | 0.01431 | 0.06679 | step | 2023 |
| stress_day_imports (drafted) | ercot | 7 | 1.871 | 0.1205 | 0.2328 | step | 2024 |
| wind_night_share | caiso | 7 | 1.0246 | 0.6699 | 0.7443 | trend | |
| wind_night_share | pjm | 6 | 2.9772 | 0.0006077 | 0.008507 | trend | |

### The counts asked for

All from `d7_1_hunt.out`, 1d.

| Of the 25 passing claims | Count |
|---|---|
| q_bh under 0.05 | 8 |
| q_bh under 0.10 | 14 |
| q_bh 0.10 or more | 11 |
| p_trend under 0.05 (before the round's correction) | 18 |
| A step by the engine's rule (`shape.step_better` true) | 13 |
| A trend by the engine's rule | 12 |
| On fewer than 8 full years (four: 3, six: 1, seven: 13) | 17 |
| On 11 full years | 8 |
| A step with q under 0.05 | 0 |
| A trend with q under 0.05 | 8 |
| A trend, q under 0.05 and 8 or more full years | 2 |

- Seven passing claims have a trend p of 0.05 or more, one of them 0.67 (`wind_night_share` for CAISO, strength 1.0246) (`d7_1_hunt.out`, 1d).
- Both drafts of 5 December: seven full years, a step, q 0.067 (CAISO) and 0.233 (ERCOT).

## Item 2: the claim arithmetic, all 137 rows

The rows do not carry yearly values: `hunt.py` writes `first`, `last`, `change`, `strength`, the tests and their words, `p_trend` and `shape` to a row, not `years` or `values` (`d7_a_keys.out`; `d7_2_claims.out`, first line: 0 rows with either key). So the full recomputation is done for the rows whose yearly values could be had, and a narrower check for the rest.

| What | Rows | Result | Where |
|---|---|---|---|
| Rows of a held or licensed grid: no figure in the file, nothing to recompute | 38 | not re-done | `d7_1_hunt.out`, 1a |
| Rows the file calls "no claim" | 3 | 1 recomputed from the tables (`record_days`, ercot: six full years, 0 record days in 2020 and in 2025, so no change): the same. 2 not recomputed | `d7_2_claims.out`, B2 |
| Part A: each claim against its own printed numbers (change is last minus first; direction; each test's pass or fail against the figures its words print; the pattern's floor; `passed` is all five; the reason names the failing tests; p and shape present by the count of years) | 96 | 96 consistent, 0 with a fault. One test cannot be decided from its rounded words (`record_days`, caiso, test 2 prints a change of "0"); it is decided in Part B, the same | `d7_2_claims.out`, Part A |
| Part B1: the two drafts from their own CSVs, in full | 2 | the same on every field of the row and of the card's numbers, chart and statistics | `d7_2_claims.out`, B1 |
| Part B2: claims on series I recomputed from the tables, in full (the two drafts among them) | 43 | 43 the same on every field, 0 differ | `d7_2_claims.out`, B2 |
| Claims with Part A only (no yearly values on hand) | 53 | see "What could not be done" | `d7_2_claims.out`, last lines |

- "In full" is: full years by my rule (not 2026, at least 0.9 of the fullest year's observations), first, last, change, direction, years on the claim's side, the five tests, the typical move (1.4826 times the median absolute change between neighbouring full years), the strength rounded to four decimals, the straight-line trend p (my own least squares and Student's t), the step-or-trend flag with its break year, levels and two criteria, and the figures the tests' words print. Written from the method note and the text of `test_claim`; nothing imported from the engine (`d7_2_claims.py`).
- The 43 by pattern: `da_rt_spread` 25 (ERCOT's five hubs, five parts of the day), `implied_heat_rate` 5, `demand_growth_weather_adjusted` 3, `evening_ramp` 3, `stress_day_imports` 3, `record_days` 2, `battery_evening_discharge` 1, `curtailment_share` 1. 14 of the 25 passing claims are among them (`d7_2_claims.out`, last lines).
- The two drafts' figures by hand (`d7_2_claims.out`, B1):

| | CAISO (`scan-hunt-b0e45172c6b7`) | ERCOT (`scan-hunt-cff83bb684c8`) |
|---|---|---|
| First, 2019 | 21.578031 | 0.538294 |
| Last, 2025 | 11.479877 | 0.051981 |
| Change | -10.098155 | -0.486313 |
| Absolute yearly moves | 0.803, 3.492, 0.320, 11.278, 2.816, 0.733 | 0.087, 0.253, 0.098, 0.304, 0.349, 0.097 |
| Typical move (1.4826 times their median) | 2.682714 | 0.259927 |
| Strength | 3.7642 | 1.871 |
| Full years after 2019 below 2019's value | 5 of 6 | 4 of 6 |
| Change from 2020 to 2025, and its share of the change | -10.900946, 107.95 percent | -0.399146, 82.08 percent |
| Change from 2019 to 2024 | -10.831179 | -0.389602 |
| Tests 1 to 5 | all pass | all pass |
| Trend p | 0.014313 | 0.120510 |
| Step or trend | step, break 2023, 20.5142 before, 10.0525 from | step, break 2024, 0.5986 before, 0.1003 from |
| Against the file | the same | the same |

## Item 3: the measures from the tables

### What the measure is, read from `hunt_measures.py`

- **Tables.** `eia930_daily_demand` (`demand_mwh`) and `eia930_daily_total_interchange` (`total_interchange_mwh`, positive for a net export). Both are EIA's own daily sums over EIA's Eastern day (the tables' headers; `d7_b_tables.out`). The measure sums no hours itself.
- **Fault rules.** A demand of zero or less is dropped; a day held twice keeps its first row; a day under a third of, or over three times, its authority's median of the year is dropped. For CAISO, ERCOT and PJM these rules drop 0 days in every year 2019 to 2026 (`d7_3a_stress.out`, column "dropped by the fault rule").
- **A day counts** when it has a demand row and an interchange row. The year is the year of the day's label, an Eastern day, not the grid's local year.
- **Stress days.** k = max(1, ceil(0.05 n)) of the n days that count, by demand: 18 or 19 days a year here.
- **The figure.** Minus the stress days' summed interchange over their summed demand, times 100. n is the days that count.
- **Full year.** Not 2026, and n at least 0.9 of the series' largest n (366, so 329.4) (`hunt.full_years`).

### The two drafts, year by year

My script `d7_3a_stress.py` (standard library only) against the drafts' CSVs. "Draft" is the CSV's `value`; the day counts equal too.

| Year | CAISO draft | CAISO mine | CAISO days, stress days | ERCOT draft | ERCOT mine | ERCOT days, stress days |
|---|---|---|---|---|---|---|
| 2019 | 21.578031 | 21.578031 | 365, 19 | 0.538294 | 0.538294 | 363, 19 |
| 2020 | 22.380822 | 22.380822 | 366, 19 | 0.451127 | 0.451127 | 366, 19 |
| 2021 | 18.889136 | 18.889136 | 363, 19 | 0.704124 | 0.704124 | 363, 19 |
| 2022 | 19.208914 | 19.208914 | 365, 19 | 0.801764 | 0.801764 | 365, 19 |
| 2023 | 7.930713 | 7.930713 | 357, 18 | 0.497937 | 0.497937 | 360, 18 |
| 2024 | 10.746853 | 10.746853 | 345, 18 | 0.148692 | 0.148692 | 365, 19 |
| 2025 | 11.479877 | 11.479877 | 361, 19 | 0.051981 | 0.051981 | 362, 19 |

- **Result: the same to the draft's printed precision, and to 1e-9, in all 14 full years** (`d7_3a_stress.out`: "same value to 1e-9 and same n: 7" of 8 rows for each draft).
- The eighth row, 2026, the year under way and not a full year: the value is the same; my day count is one more (CAISO 330 against 329, ERCOT 328 against 327). Both tables were rewritten on 6 December 2026 (17:34 and 18:07 UTC), after the hunt (`d7_3a_stress.out`, the tables' dates).
- The join loses no stress day: in every year, the days of highest demand by demand alone all have an interchange row (`d7_3a_stress.out`, last column: 0 in every year). CAISO's 2024 has 21 demand days without an interchange row, 2023 has 8.
- For comparison, the same ratio over every counted day of the year, CAISO: 25.13, 27.24, 24.90, 21.76, 13.24, 14.23, 16.07 for 2019 to 2025; ERCOT: 0.16, 0.34, 0.32, 0.37, 0.19, -0.02, 0.06 (`d7_3a_stress.out`, column "the same over every day of the year").
- The stress days: CAISO's are June to October days; ERCOT's include winter days (for example 3 February days in 2021, 2 January and 2 February days in 2025). Of ERCOT's 19 stress days, 13 were net importing days in 2024 and 14 in 2025; in 2019, 2020, 2022 and 2023 all were (`d7_3a_stress.out`, "the stress days of each full year").

### A second route: hourly rows summed to days

`d7_3b_hourly.py` and `d7_3c_days.py`, on the extracts another reader left (`d2_x_eia930_ba_demand_hourly.csv`, `demand_mw`; `d2_x_eia930_ba_supply_hourly.csv`, `total_interchange_mw`). I verified them before use: their row counts by entity and variable add to `d2_extract.out`'s kept rows (295,347 and 293,004), their columns are the tables' (`d7_b_tables.out`), and the files were read, not changed. The other two extracts were not needed.

- **How EIA's day is cut.** Summing hours by the timestamp as the hour's start, the day in Eastern clock time, equals the daily tables on 5,007 of 5,114 days (demand) and 4,972 of 4,999 days (interchange), 2019 to 2025. The other three ways tried equal on at most 1,790 days (`d7_3b_hourly.out`, step 1).
- **The measure from hourly rows.** The same to six decimals in 13 of the 14 full years. CAISO's 2024: 10.246057 from 253 whole days and 13 stress days, against the draft's 10.746853 from 345 days and 18 stress days (`d7_3b_hourly.out`, step 2).
- **Why 2024 differs.** Of CAISO's 345 counted days of 2024, the hourly table holds every hour of interchange for 251, part of the day for 27 and no hour for 67. Of that year's 18 stress days, 16 have no hourly interchange row and 2 have 3 hours of 24; the daily table holds a value for each from EIA's daily route. So the draft's 2024 figure rests on daily values that the hourly table on this disk cannot confirm. In every other year, for both grids, every stress day is a whole day in both hourly variables and the daily value equals the sum of its hours (`d7_3c_days.out`).

### Six other patterns, by the fixed rule

The rule, run by `d7_3d_six.py` on the file's keys: patterns in alphabetical order, the passing claim whose key sorts first, stop at six. It took the first six patterns that have a passing claim; `gas_sets_price` and `hours_above_1000` have none. No key of a held grid came up, so no "held grid, not re-done" line was needed. Each measure is my own code from the definition in `hunt_measures.py`; the file's `first` and `last` are the comparison, since none of the six has a draft in this run.

| Pattern, region (the key the rule took) | Tables read | Full years | First: file and mine | Last: file and mine | Result |
|---|---|---|---|---|---|
| battery_evening_discharge, caiso | `caiso_fuel_supply_history`, `caiso_fuel_supply` | 2019 to 2025 | 38.542532 | 70.803552 | same to the printed precision (and to 1e-9) |
| curtailment_share, caiso | `iso_curtailment_monthly` | 2015 to 2025 | 0.667211 | 4.532152 | same |
| da_rt_spread, ercot_HB_SOUTH_night | `ercot_all_hub_prices_history` | 2015 to 2025 | -0.375 | 0.965 | same |
| demand_growth_weather_adjusted, caiso | `eia930_demand_weather` | 2022 to 2025 | 2.048 | 4.551 | same |
| evening_ramp, caiso | `grid_stress_yearly` | 2019 to 2025 | 4472.792 | 7122.0 | same |
| implied_heat_rate, ercot_HB_HOUSTON | `ercot_all_hub_prices_history`, `eia_fuel_spot_prices` | 2015 to 2025 | 8.553007 | 9.507080 | same |

- Source: `d7_3d_six.out`, the block "Each series against the hunt file's row" and "The six chosen claims, every year". Each of the six also passes Part B2 above, so its middle years are confirmed through the trend p and the step fit.
- Reading the same tables once more gave 34 further series (ERCOT's other hubs and parts of the day, the other public regions of four patterns): 40 series set against a claim of the file, 40 the same to 1e-9 (`d7_3d_six.out`, "series set against a claim of the file").
- Two of the six are a table's own column read back (`demand_growth_weather_adjusted`, `evening_ramp`): the check confirms the read, not the table's method.
- What the yearly values show beside the tests, stated only: `da_rt_spread` for the South hub at night passes all five with yearly values of -0.38, -0.14, 0.16, 0.40, -0.22, -0.10, 0.17, 0.79, 0.15, -0.31, 0.96 USD per MWh, 2015 to 2025, a trend p of 0.123 and q of 0.233; `battery_evening_discharge` for CAISO is 38.5 and 38.3 percent in 2019 and 2020 and 68.7 to 76.0 percent from 2021 (`d7_3d_six.out`, last block).

## Item 4: the two drafts' sentences against their figures

Source for all of this section: `d7_4_captions.out` (the captions, the cards' JSON), and the four pictures read by eye.

### Does each caption say only what its figure shows

| Part | CAISO caption | ERCOT caption |
|---|---|---|
| Figure | 21.6 and 11.5, the CSV's 21.578 and 11.480 at one decimal: same | 0.5 and 0.1, the CSV's 0.538 and 0.052 at one decimal: same by rounding; the printed 0.1 is 1.92 times the figure |
| Change | -10.1, the CSV's -10.098: same; 11.5 less 21.6 is -10.1 | -0.5, the CSV's -0.486: same by rounding; but the printed 0.1 less the printed 0.5 is -0.4 |
| Unit | percent of demand | percent of demand |
| Place | CAISO | ERCOT |
| Period | 2019 and 2025 | 2019 and 2025 |
| Comparison | the last full year against the first; the three tests' figures equal the CSV's | the same; the window test prints -0.4 and -0.4 beside a change of -0.5 |
| Cause, forecast, advice | none | none |

- **Both captions state a figure, a unit, a place, two years and a comparison, and nothing else.** No word of cause, forecast or advice in caption or fact line. The footnote's one hit, "caused", is its disclaimer "it does not say what caused it".
- **Not said in either caption:** that a day is EIA's Eastern day; that the stress days are 18 or 19 days a year; the year under way's figure (CAISO 9.2 percent on 329 days, ERCOT 0.1 on 327 days in the CSV, `full_year` 0).
- **"Checked three ways before it was drafted."** The caption lists tests 1 to 3. Five tests decided the draft (the card's JSON holds five, all passed). The draft's Python mirror and Stata do-file also recompute three tests only: not test 4, not test 5, not the typical move, the strength, the trend p, the q-value or the step (`d7_a_keys.out`, the `.py` and `.do` texts).
- **The third box.** Label "The three tests", content "5 of 3 (tests passed)", on the card's JSON and on both square pictures. The second box on the square picture prints "2.7 percent of demand ...": the words "typical yearly move", which the JSON holds, are cut.
- **ERCOT's decimals.** The pattern prints one decimal. ERCOT's figures are 0.05 to 0.80 percent of demand, so the fact line, the caption, the first box and the chart's mark print "0.1" for 0.052, and the picture's dot sits at half its label.

### "A step, not a trend": what a reader is told

Both drafts are a step by the engine's flag: CAISO's break is 2023 (20.51 before, 10.05 from), ERCOT's 2024 (0.5986 before, 0.1003 from).

| Where a reader looks | What it says about the step |
|---|---|
| The card's `statistics.shape` | `step_better` true, the break year, the two levels, the two criteria |
| The card's footnote, near its end | "Its shape: a step, not a trend: the years before 2023 average 20.51 and the years from 2023 10.05, and two levels fit them better than a straight line." Then: "This hunt tested 96 claims and 25 passed its tests; this claim's q-value over the round is 0.067 (a caveat, not a test)." ERCOT's: 2024, 0.5986, 0.1003, q 0.233 |
| The page's card component (`site/components/analysis/FindingCard.tsx`, line 62, read as code, not drawn) | prints "A step, not a trend: ..." in bold when the flag is true |
| The title, the fact line under it, the three boxes, the chart's labels | nothing |
| The caption (`_caption.txt`) | nothing: not the step, not the q-value, not the 96 claims |
| The two pictures (1200 by 627 and 1080 by 1080) | nothing: title, fact line, chart, boxes on the square one, source line |

- **The fact line reads as a direction.** "11.5 percent of demand in 2025, down from 21.6 percent of demand in 2019. The direction holds in 5 of the 6 full years after 2019." In the CSV, 5 of the 6 later years lie below 2019's value; the yearly moves are 2 down and 4 up, and inside the second level both moves are up (+2.816, +0.733). ERCOT: 4 of 6 later years below 2019's value, 4 of 6 yearly moves down.
- **So the caption and the pictures, the two things prepared for posting, carry the two end years and none of the engine's own caveats;** the step and the round are in the footnote and in a line of the page.
- **The round's line.** "This hunt tested 96 claims and 25 passed" is the file's count; 26 of the 96 could not pass (item 1).

### The same two drafts, four Saturdays

| Saturday | Claims, tested, passing | Drafts built | Added to the review list | The two claims' years |
|---|---|---|---|---|
| 7 November | 143, 88, 25 | 0 | 0 | 2019 to 2024, not new |
| 14 November | 143, 88, 25 | 2, the same two ids | 0 | 2019 to 2025, "a newer last full year (2025; it was 2024)" |
| 21 November | 143, 88, 25 | 2, the same two ids | 0 | the same |
| 28 November | 143, 88, 25 | 2, the same two ids | 0 | the same |
| 5 December | 137, 96, 25 | 2, the same two ids | 0 | the same |

- Source: each day's `hunt.json` and `runs/weekly_hunt.log` ("0 draft(s) added to scanner_drafts; 2 already there or with an open draft"), read by `d7_4_captions.py`. `runs/hunt/state.json` holds `last_year` 2024 and the 2024 changes for both keys.
- The six rows fewer on 5 December are rows of two held grids in three patterns (no figure in either file) (`d7_4_captions.out`, `d7_4b_rounds.out`).
- The log's summary line says "25 pass the three tests"; five are applied.

## What could not be done

- **53 of the 96 claims have no yearly values on hand**, so only their consistency with their own printed numbers was checked (Part A). They are: 6 `spikes_against_median`, 2 `spikes_against_median_grids`, 1 `hours_above_1000`, 2 `gas_sets_price`, 4 `negative_prices`, 2 `peak_hour_evening`, 2 `peak_hour_midday`, 2 `solar_capture_rate`, 15 `da_rt_spread` of CAISO's hubs, 3 `implied_heat_rate` of CAISO's hubs, 7 `negative_hours_zones`, 1 `scarcity_hours`, 3 `peak_hour_carbon`, 3 `wind_night_share` (counts from `d7_1_hunt.out`, 1a, less the 43 of `d7_2_claims.out`).
- **11 of the 25 passing claims were not recomputed from the tables**: the fixed rule stops at six patterns. Not reached: `negative_hours_zones`, `negative_prices`, `peak_hour_carbon`, `peak_hour_evening`, `peak_hour_midday`, `scarcity_hours`, `wind_night_share` (`d7_3d_six.out`, the rule's list). Every measure recomputed here is one of `hunt_measures.py`; none of the seven patterns that read a finding's module (the two spike patterns, `hours_above_1000`, `gas_sets_price`, `negative_prices`, the two peak-hour patterns) was recomputed from the tables.
- **CAISO's 2024 figure could not be confirmed by the hourly route** (above). Whether EIA's daily values of those days are whole days cannot be read from this disk.
- **The tables are not the hunt's.** Both daily tables and the ERCOT hub history were rewritten on 6 December, after the hunt. The full years equal the hunt's to 1e-9 all the same; the tables as they stood at 20:03 UTC on 5 December were not rebuilt.
- **The review list was not read** (no network): what the two open rows there show, and for which years, is known only from the log line.
- **No Stata was run** and the drafts' own Python mirrors were not run; the do-file and mirror were read as text.
- **No page was drawn** (no browser, no build): the step line on the page is read from the component's code.
- **Held grids.** 38 rows carry no figure in the file; none was computed, and no figure of ISO-NE, MISO, NYISO or SPP is in this report or in any `d7_*` file.
- **A second slip of mine.** At the end, to confirm I had changed nothing, I ran `git status --short` once in `C:\Users\Shared\Documents\erw`, where the rules say to run no git. It is a read (it can refresh git's own index cache; it changes no tracked file, branch or commit). The modified files it listed there are that checkout's own daily work; I wrote nothing under that folder.
- **One slip of mine.** One shell call began with a stray bare `python -` on empty input (not the repository's interpreter). It read nothing, wrote nothing, hung, and was stopped; the process list afterwards showed no process of mine. The two other python processes on the machine were another session's gate and were not touched.
- **Files.** Written: `d7_*.py`, `d7_*.out`, two small series files that `d7_2_claims.py` reads (`d7_3a_series.csv`, 1,335 bytes; `d7_3d_series.csv`, 26,860 bytes) and this report. No large extract was written, so there was none to delete. `d7_hunt.py` and the `d2_x_*` files are as they were. No dash of either kind in any `d7_*` file (`d7_z_dashes.out`).
