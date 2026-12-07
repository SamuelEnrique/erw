# D3: the scanner's real flags, measured on the runs of the data machine

Chain 805, part D, item D3. Written 7 December 2026 UTC. It closes the open item of `docs/reviews/analysis-model-audit-2026-11-26.md`, line 225: "The scanner's real flags: no run's `flags.json` is here; the rules are measured on simulated series only."

Everything below is read from `C:\Users\Shared\Documents\erw\runs\scanner\<day>\` (56 day folders), `C:\Users\Shared\Documents\erw\runs\findings_worker.log`, the tables of `C:\Users\Shared\Documents\erw\warehouse\output\` and the metadata beside them. Nothing there was written. Scripts and outputs are in `runs\c805\partd\` (`d3_*.py`, `d3_*.out`). No flag is called true or false here: the rates and the rows are stated.

## In one screen

- **What is held.** 56 day folders, 2026-10-11 to 2026-12-06 (none for 2026-11-11), each with `flags.json`, `suppressed.json`, `drafts.json`, `scan_summary.json`; `daily_chart.json` on 54. The log holds 42 "done: scan of" lines for 40 of those days. One scanner version throughout, 1.1.0. (`d3_days.out`)
- **The range.** Tables scanned 117 to 463; series scanned 6,813 to 48,127; flags 11 to 316; suppressed 18 to 29; drafts 5 to 11; added to the review list 19 in all (the log only), on 7 days, the last 2 on 2026-11-30. (`d3_days.out`)
- **The latest day, 2026-12-06.** 463 tables, 44,879 series scanned of 1,988,866 seen, 203 flags (202 record, 1 weekly, 0 negative, 0 spike, 0 pair of 108 pairs tested), 18 suppressed, 6 drafts, 0 added: 4.52 flags per 1,000 series scanned. (`d3_days.out`)
- **Against the audit's simulated rates, all series together.** Record: 4.50 per 1,000 against 0.7, 3.0 and 3.0 simulated (independent, persistent, fat-tailed): 6.4, 1.5 and 1.5 times, above all three. Spike: 0 against 0.0, 2.7 and 1.0: below. Weekly: 0.022 against 0.0, 1.7 and 1.7: 0.01 times, below. All rules: 4.52 against 0.7, 4.3 and 5.3: 6.5 times the independent rate, 1.05 and 0.85 times the other two, near them. The run's own `flags_expected_by_chance` says 29.6, 194.8 and 239.7 against 203 raised. (`d3_days.out`)
- **The comparison is across grains.** The audit simulated daily series. On 2026-12-06, 200 of the 203 flags are records of monthly series, and 84.4 percent of the series scanned (37,863) sit in tables whose interval is monthly. In the daily tables alone the real rate is 3 flags over 6,332 series, 0.47 per 1,000, where the audit's shares give 4.2, 27.5 and 33.8 flags: record 0.45, 0.11 and 0.11 times the simulated rates, weekly 0.09 times, spike none: below. In the monthly tables the rate is 199 over 37,863, 5.26 per 1,000, and the audit holds no monthly rate. (`d3_days.out`, `d3_summary.out`)
- **A supplementary simulation of this review, not of the audit** (the record rule on monthly series with nothing in them, the audit's three kinds, 36 cells of 3,000 series): 1.7 to 73.0 flags per 1,000 by history length and by how many months are fresh; in the cell nearest the real flags' median (114 history points, three fresh months) 11.0, 11.7 and 23.7. The real monthly rate is 0.48, 0.45 and 0.22 times those, and is above the simulated rate in 7 of the 36 cells. The copied rules give the audit's own daily shares exactly with its seed. (`d3_null_monthly.out`)
- **Persistence.** Of the 203 flags of 2026-12-06, 201 were flagged the day before, 197 on each of the last 7 days held, 192 on every day from 2026-11-08 (28 days), 10 on all 56 days. 141 of the 203 (69.5 percent) are points of July 2026, which the code keeps fresh up to the scan of 2026-12-08. A month earlier the same step is in the files: 60 flags dated June 2026 on 2026-11-07, none on 2026-11-08. New flag ids from 2026-11-08: 34 in 28 days, median 1 a day. (`d3_persist.out`, `d3_extra.out`)
- **Where the flags are.** 33 of the 463 tables carry a flag; the ten with the most carry 79.8 percent; `eia861m_utility_sales_monthly` alone 67 flags, 33.0 percent. (`d3_persist.out`)
- **Suppressed.** 18 on the latest day, all by one fault, `data_fault:eia930_ciso_generation_break`, in two tables; the same 18 keys on every one of the 56 days. (`d3_persist.out`)
- **The six drafts.** Five records and one weekly change; none is on a held grid's series; each was recomputed from its table with the rule copied from the code and each is reproduced to every stored field. (`d3_drafts.out`, `d3_reproduce.out`)
- **The daily chart.** `daily_chart.json` of 2026-12-06 ranks 36 candidates and records no choice: 25 scanner flags (the first 25 of 200 eligible, of 203 raised) and 11 watch changes. Rank 1 is the first draft (strength 552.5). One of the 25 scanner candidates has a plain name, and a Digest showed it on 2026-12-01. No Digest chart record is on disk after 2026-12-04. (`d3_drafts.out`)
- **Found on the way.** (1) Draft 3 comes from `merchant_revenue_monthly`, which `license_status.csv` marks "license needed" since 2026-10-21; its own series is ERCOT's. One more flag of the day (not a draft) is on an SPP series in `clean_energy_summary`, also "license needed", and one is on EIA's series for the MISO to SPP interchange pair: held grid, no figure here. (2) Draft 3's month is a partial month in its table. (3) The log's line and the folder's files disagree on 20 of the 40 logged days, and the worker's scan of 2026-12-05 failed with an import error while a folder for that day exists. (4) `flags_expected_by_chance` applies shares measured on daily series to a scan that is 84.4 percent monthly. Each is set out below.

## 1. Every day held

Source: `scan_summary.json` (`tables_scanned`, `series_scanned`), the lengths of `flags.json`, `suppressed.json` and `drafts.json`, `flags.json` counted by `rule`, and the log's "done" lines. Script `d3_days.py`, output `d3_days.out` and `d3_days.csv`; the table below is printed by `d3_summary.py` (`d3_summary.out`). Each summary's own counts (`flags_raised`, `flags_suppressed_by_known_faults`, `drafts`, `by_rule`) equal its files' on all 56 days. No negative flag and no pair flag was raised on any day.

"Added" exists only in the log. "Log line against the files" compares the day's last log line with what the folder holds now.

| Day | Tables scanned | Series scanned | Flags | Record | Spike | Weekly | Flags per 1,000 series | Suppressed | Drafts | Added (log) | Log line against the files |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-10-11 | 117 | 6,813 | 15 | 11 | 3 | 1 | 2.20 | 23 | 7 | 0 | differs (log: 117 tables, 6813 series, 16 flags, 25 suppressed, 7 drafts) |
| 2026-10-12 | 117 | 7,052 | 15 | 11 | 3 | 1 | 2.13 | 23 | 7 | 0 | differs (log: 117 tables, 7052 series, 16 flags, 25 suppressed, 7 drafts) |
| 2026-10-13 | 117 | 7,239 | 15 | 11 | 3 | 1 | 2.07 | 25 | 7 | 0 | differs (log: 117 tables, 7249 series, 15 flags, 25 suppressed, 7 drafts) |
| 2026-10-14 | 118 | 7,138 | 11 | 11 | 0 | 0 | 1.54 | 25 | 5 | 0 | differs (log: 118 tables, 7137 series, 12 flags, 25 suppressed, 6 drafts) |
| 2026-10-15 | 118 | 7,109 | 11 | 11 | 0 | 0 | 1.55 | 24 | 5 | 0 | same |
| 2026-10-16 | 118 | 7,113 | 11 | 11 | 0 | 0 | 1.55 | 29 | 5 | no line | no line |
| 2026-10-17 | 118 | 7,092 | 11 | 11 | 0 | 0 | 1.55 | 26 | 5 | no line | no line |
| 2026-10-18 | 118 | 7,092 | 11 | 11 | 0 | 0 | 1.55 | 24 | 5 | no line | no line |
| 2026-10-19 | 120 | 7,223 | 11 | 11 | 0 | 0 | 1.52 | 22 | 5 | 0 | differs (log: 120 tables, 7083 series, 11 flags, 22 suppressed, 5 drafts) |
| 2026-10-20 | 127 | 20,056 | 12 | 11 | 1 | 0 | 0.60 | 23 | 6 | 0 | differs (log: 123 tables, 14654 series, 11 flags, 23 suppressed, 5 drafts) |
| 2026-10-21 | 129 | 20,075 | 12 | 11 | 1 | 0 | 0.60 | 24 | 6 | 0 | same |
| 2026-10-22 | 186 | 35,626 | 176 | 171 | 1 | 4 | 4.94 | 25 | 9 | 7 | differs (log: 186 tables, 35626 series, 175 flags, 25 suppressed, 9 drafts) |
| 2026-10-23 | 230 | 39,165 | 211 | 205 | 1 | 5 | 5.39 | 24 | 10 | 4 | same |
| 2026-10-24 | 344 | 48,089 | 316 | 309 | 1 | 6 | 6.57 | 24 | 11 | 3 | differs (log: 344 tables, 48029 series, 316 flags, 24 suppressed, 11 drafts) |
| 2026-10-25 | 367 | 48,125 | 315 | 309 | 1 | 5 | 6.54 | 22 | 10 | 0 | differs (log: 364 tables, 48125 series, 315 flags, 22 suppressed, 10 drafts) |
| 2026-10-26 | 403 | 48,127 | 315 | 309 | 1 | 5 | 6.54 | 21 | 10 | 0 | differs (log: 403 tables, 48126 series, 315 flags, 21 suppressed, 10 drafts) |
| 2026-10-27 | 403 | 48,100 | 290 | 285 | 0 | 5 | 6.03 | 21 | 9 | 0 | same |
| 2026-10-28 | 403 | 47,980 | 290 | 284 | 0 | 6 | 6.04 | 21 | 10 | 1 | same |
| 2026-10-29 | 403 | 47,976 | 291 | 284 | 0 | 7 | 6.07 | 21 | 10 | 0 | same |
| 2026-10-30 | 403 | 47,948 | 289 | 284 | 0 | 5 | 6.03 | 21 | 9 | 0 | same |
| 2026-10-31 | 403 | 45,242 | 289 | 284 | 0 | 5 | 6.39 | 20 | 9 | no line | no line |
| 2026-11-01 | 403 | 44,728 | 290 | 284 | 0 | 6 | 6.48 | 22 | 10 | no line | no line |
| 2026-11-02 | 403 | 44,675 | 293 | 288 | 0 | 5 | 6.56 | 22 | 9 | no line | no line |
| 2026-11-03 | 403 | 44,662 | 292 | 287 | 0 | 5 | 6.54 | 20 | 9 | no line | no line |
| 2026-11-04 | 403 | 44,658 | 292 | 287 | 0 | 5 | 6.54 | 20 | 9 | no line | no line |
| 2026-11-05 | 403 | 44,517 | 292 | 287 | 0 | 5 | 6.56 | 20 | 9 | no line | no line |
| 2026-11-06 | 410 | 44,582 | 292 | 287 | 0 | 5 | 6.55 | 20 | 9 | 0 | differs (log: 403 tables, 44492 series, 292 flags, 20 suppressed, 9 drafts) |
| 2026-11-07 | 412 | 44,449 | 295 | 290 | 0 | 5 | 6.64 | 20 | 9 | 1 | same |
| 2026-11-08 | 412 | 41,232 | 203 | 198 | 0 | 5 | 4.92 | 18 | 9 | no line | no line |
| 2026-11-09 | 412 | 41,242 | 202 | 197 | 0 | 5 | 4.90 | 18 | 9 | no line | no line |
| 2026-11-10 | 412 | 41,081 | 198 | 197 | 0 | 1 | 4.82 | 18 | 6 | no line | no line |
| 2026-11-12 | 412 | 41,014 | 197 | 197 | 0 | 0 | 4.80 | 18 | 5 | 0 | differs (log: 412 tables, 40779 series, 197 flags, 18 suppressed, 5 drafts) |
| 2026-11-13 | 413 | 41,035 | 197 | 197 | 0 | 0 | 4.80 | 18 | 5 | 0 | differs (log: 413 tables, 40943 series, 197 flags, 18 suppressed, 5 drafts) |
| 2026-11-14 | 413 | 40,690 | 197 | 197 | 0 | 0 | 4.84 | 18 | 5 | 0 | same |
| 2026-11-15 | 413 | 40,597 | 197 | 197 | 0 | 0 | 4.85 | 18 | 5 | 0 | differs (log: 413 tables, 40592 series, 197 flags, 18 suppressed, 5 drafts) |
| 2026-11-16 | 413 | 41,324 | 198 | 198 | 0 | 0 | 4.79 | 18 | 5 | 0 | differs (log: 413 tables, 41135 series, 198 flags, 18 suppressed, 5 drafts) |
| 2026-11-17 | 416 | 41,209 | 197 | 197 | 0 | 0 | 4.78 | 18 | 5 | no line | no line |
| 2026-11-18 | 442 | 41,812 | 196 | 196 | 0 | 0 | 4.69 | 18 | 5 | no line | no line |
| 2026-11-19 | 449 | 42,264 | 198 | 198 | 0 | 0 | 4.68 | 18 | 5 | no line | no line |
| 2026-11-20 | 455 | 44,357 | 201 | 199 | 0 | 2 | 4.53 | 18 | 7 | 1 | differs (log: 455 tables, 44357 series, 200 flags, 18 suppressed, 6 drafts) |
| 2026-11-21 | 455 | 44,363 | 201 | 199 | 0 | 2 | 4.53 | 18 | 7 | 0 | differs (log: 455 tables, 44364 series, 201 flags, 18 suppressed, 7 drafts) |
| 2026-11-22 | 455 | 44,365 | 201 | 200 | 0 | 1 | 4.53 | 18 | 6 | 0 | differs (log: 455 tables, 44366 series, 202 flags, 18 suppressed, 7 drafts) |
| 2026-11-23 | 455 | 44,368 | 200 | 200 | 0 | 0 | 4.51 | 19 | 5 | 0 | same |
| 2026-11-24 | 455 | 44,363 | 200 | 200 | 0 | 0 | 4.51 | 19 | 5 | 0 | differs (log: 455 tables, 44356 series, 200 flags, 19 suppressed, 5 drafts) |
| 2026-11-25 | 455 | 44,360 | 202 | 202 | 0 | 0 | 4.55 | 19 | 5 | 0 | differs (log: 455 tables, 44361 series, 201 flags, 19 suppressed, 5 drafts) |
| 2026-11-26 | 456 | 44,339 | 203 | 203 | 0 | 0 | 4.58 | 19 | 5 | 0 | same |
| 2026-11-27 | 458 | 44,357 | 203 | 203 | 0 | 0 | 4.58 | 20 | 5 | 0 | same |
| 2026-11-28 | 460 | 44,491 | 204 | 203 | 0 | 1 | 4.58 | 20 | 6 | 0 | same |
| 2026-11-29 | 460 | 44,502 | 205 | 204 | 0 | 1 | 4.61 | 19 | 6 | 0 | same |
| 2026-11-30 | 463 | 44,692 | 202 | 199 | 1 | 2 | 4.52 | 19 | 8 | 2 | same |
| 2026-12-01 | 463 | 44,733 | 202 | 199 | 1 | 2 | 4.52 | 18 | 8 | 0 | same |
| 2026-12-02 | 463 | 44,869 | 204 | 201 | 1 | 2 | 4.55 | 19 | 8 | 0 | same |
| 2026-12-03 | 463 | 44,880 | 202 | 200 | 1 | 1 | 4.50 | 18 | 7 | 0 | same |
| 2026-12-04 | 463 | 44,884 | 201 | 200 | 0 | 1 | 4.48 | 18 | 6 | 0 | same |
| 2026-12-05 | 463 | 44,903 | 201 | 200 | 0 | 1 | 4.48 | 18 | 6 | no line | no line |
| 2026-12-06 | 463 | 44,879 | 203 | 202 | 0 | 1 | 4.52 | 18 | 6 | 0 | same |

The ranges (`d3_days.out`):

| Days | Tables scanned | Series scanned | Flags | Suppressed | Drafts | Flags per 1,000 series |
|---|---|---|---|---|---|---|
| All 56 | 117 to 463, median 412 | 6,813 to 48,127, median 44,361.5 | 11 to 316, median 201.5 | 18 to 29, median 20 | 5 to 11, median 6.5 | 0.598 to 6.637, median 4.646 |
| Under 130 tables (11 days, 2026-10-11 to 2026-10-21) | 117 to 129 | 6,813 to 20,075 | 11 to 15 | 22 to 29 | 5 to 7 | 0.598 to 2.202 |
| 400 tables or more (41 days, from 2026-10-26) | 403 to 463 | 40,597 to 48,127 | 196 to 315 | 18 to 22 | 5 to 10 | 4.476 to 6.637 |
| The last 5 held (2026-12-02 to 2026-12-06) | 463 | 44,869 to 44,903 | 201 to 204 | 18 to 19 | 6 to 8 | 4.476 to 4.547 |

- Added (the log's lines only): 7 on 2026-10-22 (log line 139), 4 on 2026-10-23 (144), 3 on 2026-10-24 (149), 1 on 2026-10-28 (169), 1 on 2026-11-07 (191), 1 on 2026-11-20 (232), 2 on 2026-11-30 (310): 19 in all. Every other logged day: 0.
- On 2026-12-06 the scan saw 1,988,866 series and scanned 44,879: 668,576 held no fresh point, 1,253,517 were too short or nearly constant, 21,728 fit no grain, 142 were a paused publisher's; 171 of the 463 tables had at least one series scanned (`scan_summary.json`; `d3_summary.out`). The 164 tables whose interval is yearly had no series scanned that day (`d3_days.out`, the grain table).

## 2. Flags by rule, per 1,000 series scanned, beside the audit's simulated rates

Source: as above; the audit's rates from `docs/reviews/analysis-model-audit-2026-11-26/a6.out.txt` (column `share_of_series_flagged`, 3,000 simulated daily series of 2,100 days a kind, one scan each). Script `d3_days.py`, output `d3_days.out`. The by-day rates of each rule are in `d3_days.out` and `d3_days.csv`.

The audit's sentence, `docs/reviews/analysis-model-audit-2026-11-26.md` line 172: "independent lognormal days 0.07 percent of series (4.5 flags across 6,797), persistent days (log AR(1), rho 0.9) 0.43 percent (29.5), fat-tailed days (t, 3 degrees of freedom) 0.53 percent (36.3), before the cap of 12 drafts a day." By rule, `a6.out.txt`: record 0.0007, 0.0030, 0.0030 (lines 3, 7, 11); spike 0.0000, 0.0027, 0.0010 (lines 4, 8, 12); weekly 0.0000, 0.0017, 0.0017 (lines 5, 9, 13); any 0.0007, 0.0043, 0.0053 (lines 6, 10, 14). A share of 0.0000 is 0 of 3,000 series. The audit did not simulate the negative rule or the pair rule.

"Near" below means a ratio between 0.8 and 1.25; it is a convention of this report.

**The latest day, 2026-12-06, all 44,879 series scanned**

| Rule | Real flags | Real, per 1,000 series scanned | Simulated per 1,000: independent, persistent, fat-tailed | Real over simulated | Against chance |
|---|---|---|---|---|---|
| Record | 202 | 4.501 | 0.7, 3.0, 3.0 | 6.43, 1.50, 1.50 | above all three |
| First negative price | 0 | 0 | not simulated | | |
| Spike | 0 | 0.000 | 0.0, 2.7, 1.0 | not defined, 0.00, 0.00 | below (the independent kind also raised none) |
| Weekly change | 1 | 0.022 | 0.0, 1.7, 1.7 | not defined, 0.01, 0.01 | below the persistent and fat-tailed rates |
| Pair's break | 0 of 108 pairs tested | 0 | not simulated | | |
| Any rule | 203 | 4.523 | 0.7, 4.3, 5.3 | 6.46, 1.05, 0.85 | above the independent rate, near the other two |

No series carries two flags on that day (`d3_persist.out`), so flags over series equals the share of series flagged, the audit's measure.

**Pooled over days**

| Days | Record per 1,000 (real over simulated) | Spike per 1,000 | Weekly per 1,000 (real over simulated) | Any per 1,000 (real over simulated) |
|---|---|---|---|---|
| All 56 (2,083,856 series-scans, 10,578 flags) | 5.009 (7.16, 1.67, 1.67) | 0.010 (20 flags) | 0.058 (not defined, 0.03, 0.03) | 5.076 (7.25, 1.18, 0.96) |
| 400 tables or more (41 days) | 5.154 (7.36, 1.72, 1.72) | 0.003 (5 flags) | 0.054 (not defined, 0.03, 0.03) | 5.210 (7.44, 1.21, 0.98) |
| The last 5 held | 4.469 (6.38, 1.49, 1.49) | 0.009 (2 flags) | 0.027 (not defined, 0.02, 0.02) | 4.505 (6.44, 1.05, 0.85) |

By day the record rate runs from 0.548 to 6.524 per 1,000, the spike rate from 0 to 0.440, the weekly rate from 0 to 0.147.

**The grain.** The audit's simulated series are daily. The flags of 2026-12-06 by their own grain (`flags.json`, `statistic`): 200 monthly records, 2 daily records, 1 weekly change of a daily series. The series scanned, by the interval `coverage.csv` gives their table (`d3_days.out`, `d3_summary.out`):

| Table interval | Tables | Series scanned | Share of the scan | Flags | Flags per 1,000 series |
|---|---|---|---|---|---|
| Monthly (P1M) | 116 | 37,863 | 84.4 percent | 199 record | 5.256 |
| Daily or sub-daily | 138 | 6,332 | 14.1 percent | 2 record, 1 weekly | 0.474 |
| Weekly | 14 | 115 | | 0 | 0 |
| Mixed intervals (10 tables with series scanned) | 10 | 569 | | 1 record | |
| Yearly, quarterly, blank and the rest | 185 | 0 | | 0 | |

The daily tables alone, the grain the audit simulated:

| Rule | Real flags over 6,332 series | Per 1,000 | Simulated per 1,000 | Real over simulated | Against chance |
|---|---|---|---|---|---|
| Record | 2 | 0.316 | 0.7, 3.0, 3.0 | 0.45, 0.11, 0.11 | below all three |
| Spike | 0 | 0.000 | 0.0, 2.7, 1.0 | not defined, 0.00, 0.00 | below |
| Weekly change | 1 | 0.158 | 0.0, 1.7, 1.7 | not defined, 0.09, 0.09 | below the persistent and fat-tailed rates |

- The audit's shares on 6,332 series give 4.2, 27.5 and 33.8 flags; 3 were raised. On the 37,863 series of monthly tables the same shares give 25.0, 164.3 and 202.2 by arithmetic, but they were measured on daily series; 199 were raised (`d3_summary.out`).
- **The run's own line.** Since 2026-11-30 each `scan_summary.json` carries `flags_expected_by_chance` (the ruling on finding 10, `findings_scanner.py` line 860, `CHANCE_SHARE` times the series scanned). On 2026-12-06: independent days 29.6, persistent days 194.8, fat-tailed days 239.7, against 203 raised: 6.86, 1.04 and 0.85 times. It multiplies shares measured on daily series by a count of series that is 84.4 percent monthly (`d3_days.out`).

## 3. Persistence

Source: `flags.json` of every day; a flag is the same when its `flag_key` is the same (rule, table and the whole series key). Counted by rule, table, entity and variable the numbers are identical on every day. "Same id" also asks for the same flagged date. Script `d3_persist.py`, output `d3_persist.out` and `d3_persist_by_day.csv` (one row a day).

**Of the 203 flags of 2026-12-06, also flagged on an earlier day**

| Earlier day or days | Also flagged (same key) | Same id (same flagged date) |
|---|---|---|
| 2026-10-11 to 2026-10-21 (each of 11 days) | 10 | 6 |
| 2026-10-22 | 95 | 91 |
| 2026-10-23 | 118 | 114 |
| 2026-10-24 to 2026-11-01 (each) | 190 | 190 |
| 2026-11-02 to 2026-11-06 (each) | 192 | 190 |
| 2026-11-07 | 193 | 191 |
| 2026-11-08 to 2026-11-18 (each) | 194 | 192 |
| 2026-11-19 | 196 | 194 |
| 2026-11-20 to 2026-11-24 (each) | 197 | 195 |
| 2026-11-25 to 2026-11-28 (each) | 198 | 196 |
| 2026-11-29 | 199 | 197 |
| 2026-11-30 | 197 | 197 |
| 2026-12-01 | 199 | 197 |
| 2026-12-02 to 2026-12-05 (each) | 201 | 199 |

**Flagged on every day of a window**

| Window | Flag keys on every day | Share of the 203 |
|---|---|---|
| All 56 days held | 10 (6 with the same flagged date throughout) | 4.9 percent |
| From 2026-10-22 (45 days) | 95 | 46.8 percent |
| The last 30 held (from 2026-11-06) | 190 | 93.6 percent |
| From 2026-11-08 (28 days) | 192 | 94.6 percent |
| The last 14 held | 195 | 96.1 percent |
| The last 7 held | 197 | 97.0 percent |
| The last 5 held | 201 | 99.0 percent |

- The 10 flagged on all 56 days are monthly records in three EIA tables: `eia_retail_electricity_prices` (3), `eia_retail_sales_monthly` (3), `eia_state_generation_monthly` (4) (`d3_summary.out`).
- Each of the 203 keys was flagged on a median of 44 of the 56 days; 190 of them on 41 days or more (`d3_persist.out`).
- **New each day.** Flag ids not seen on any earlier held day: 164 on 2026-10-22, 35 on 2026-10-23, 110 on 2026-10-24 (the days the table set grew from 129 to 344 tables), and from 2026-11-08 to 2026-12-06 between 0 and 4 a day, median 1, 34 in 28 days. On the 7 days of 463 tables: 3, 3, 4, 1, 1, 1, 4. Over all 56 days: 370 distinct flag ids, 348 distinct flag keys (`d3_persist.out`).
- **Why they stay.** The flagged points of 2026-12-06 by month: July 2026 141, August 46, September 9, October 2, November 2, and three daily points of December (`d3_persist.out`). `fresh_days` for a monthly series is 130: by the copied `settled()`, a point of July 2026 is fresh up to the scan of 2026-12-08 and not from 2026-12-09 (`d3_extra.out`). The same step a month earlier is in the files: 60 flags dated June 2026 on 2026-11-06 and on 2026-11-07, none on 2026-11-08, when the day's flags went from 295 to 203 (93 left, 60 of them dated June and 30 July). The other large step, 315 to 290 flags between 2026-10-26 and 2026-10-27, is 24 records of `eia_heating_fuel_prices_weekly` and one spike leaving (`d3_extra.out`).
- Of the day's 203 flags, 158 are highs and 45 lows. Of the 202 record flags, the margin past the record until now is 0.5 to under 1 robust standard deviation for 93, 1 to under 2 for 45, 2 to under 5 for 24, 5 to under 50 for 15, 50 or more for 6, and under 0.5 for the remaining 19. 23 record flags carry a `held_record`: a newer month of the same fresh window had already beaten the held record and the margin is measured from that month, which is the only way the code lets a margin under 0.5 through. History points of the 200 monthly records: 61 to 306, median 114 (`d3_persist.out`).

**The ten tables with the most flags on 2026-12-06** (`flags.json` `table`; series scanned from `scan_summary.json` `tables[].scanned`)

| Rank | Table | Flags | Share of the day's 203 | Cumulative | Series scanned | Flags per 1,000 series |
|---|---|---|---|---|---|---|
| 1 | `eia861m_utility_sales_monthly` | 67 | 33.0 percent | 33.0 | 5,769 | 11.61 |
| 2 | `eurostat_oil_monthly` | 25 | 12.3 percent | 45.3 | 1,882 | 13.28 |
| 3 | `onrr_revenue_monthly` | 15 | 7.4 percent | 52.7 | 1,592 | 9.42 |
| 4 | `eia_state_generation_monthly` | 12 | 5.9 percent | 58.6 | 705 | 17.02 |
| 5 | `eia_petroleum_snd_monthly` | 10 | 4.9 percent | 63.5 | 3,459 | 2.89 |
| 6 | `eurostat_gas_balance_monthly` | 7 | 3.4 percent | 67.0 | 313 | 22.36 |
| 7 | `eurostat_electricity_monthly` | 7 | 3.4 percent | 70.4 | 802 | 8.73 |
| 8 | `eia_retail_sales_monthly` | 7 | 3.4 percent | 73.9 | 612 | 11.44 |
| 9 | `eia_petroleum_exports_by_destination` | 6 | 3.0 percent | 76.8 | 648 | 9.26 |
| 10 | `eia_retail_electricity_prices` | 6 | 3.0 percent | 79.8 | 351 | 17.09 |

33 of the 463 tables scanned carry at least one flag. By the publisher prefix of the flag's `source`: EIA 125, Eurostat 47, ONRR 15, the ERW's derived tables 9, Statistics Canada 4, REE 2, EMI 1.

## 4. The flags suppressed by known faults

Source: `suppressed.json`, key `suppressed_by`. Script `d3_persist.py`, output `d3_persist.out`. No value is printed: two of the 18 are EIA's series for the MISO balancing authority (held grid).

**2026-12-06: 18 suppressed, one reason**

| Reason | Flags | Tables (rule) | Flagged months |
|---|---|---|---|
| `data_fault:eia930_ciso_generation_break` | 18 | `shoulder_hours_monthly` (record) 11; `ba_supply_monthly` (record) 7 | July 2026: 5; August 2026: 13 |

The entities: `iso:ercot` 11 (all of `shoulder_hours_monthly`), and in `ba_supply_monthly` `eia930:MISO` 2, `eia930:WWA` 2, `eia930:CISO` 1, `eia930:AZPS` 1, `eia930:ERCO` 1. These 18 keys are suppressed on every one of the 56 days.

**All 56 days**

| Reason | Flag-days | Days it appears | Distinct flag keys | Rules | Tables (flag-days) |
|---|---|---|---|---|---|
| `data_fault:eia930_ciso_generation_break` | 848 | 56 (2026-10-11 to 2026-12-06) | 25 | record 819, weekly 19, spike 10 | `shoulder_hours_monthly` 672, `ba_supply_monthly` 147, `eia930_all_emissions` 29 |
| `data_fault:eia930_interchange_impossible_pair_days` | 267 | 35 (2026-10-11 to 2026-11-15) | 14 | record 245, weekly 22 | `ba_supply_monthly` 245, `eia930_daily_interchange` 22 |
| `data_fault:eia930_daily_interchange_missing_days` | 25 | 16 (2026-10-21 to 2026-12-02) | 7 | weekly 25 | `eia930_daily_interchange` 25 |
| `data_fault:iso_realtime_price_gaps` | 7 | 7 (2026-11-23 to 2026-11-29) | 1 | pair 7 | `iso_hub_prices_history` 7 |

The only flag of the pair rule in the 56 days is the suppressed one of the last line: the pair rule raised no unsuppressed flag on any day.

## 5. The drafts of 2026-12-06

Source: `drafts.json` (6 drafts; the log's line 376 says 6 drafts, 0 added). Listing: `d3_drafts.py`, `d3_drafts.out`. Recomputation: `d3_reproduce.py`, `d3_reproduce.out`.

**How each was recomputed.** The series was read from its table in `warehouse/output` in chunks, the header's `#` lines skipped by count, only the key columns, `ts_utc`, `value`, `unit`, `source` and `geo`. Nothing of `findings_scanner.py` was imported: `grain_of`, `first_match`, `robust_sigma`, `settle_days`, `period_end`, `settled`, `history_of`, `rule_record`, `weekly_changes` and `rule_weekly` were copied into `d3_reproduce.py`, with the steps of `read_series` for one series. The copy was checked against the audit: with the audit's seed and draw order it returns the audit's record and weekly shares on all three kinds (`d3_null_monthly.out`, part 1). "Reproduced" means the flagged date, the value, the direction, the threshold, the strength, every field of `compared` and the history equal the stored ones (floats to 1e-9 relative). The scanner reads with `comment="#"`; none of the four tables holds a data line with `#`, so the two reads see the same rows.

None of the six is a series of ISO-NE, MISO, NYISO or SPP.

| # | Rule | Table | Entity, variable | Headline and sentence the scanner wrote | Value and what it is compared with | Recomputed |
|---|---|---|---|---|---|---|
| 1 | record | `onrr_revenue_monthly` | `onrr_revenue:federal:onshore:22081_red_river:other_revenues:oil_gas:oil_gas_pre_production:none`, `revenue` | RECORD LOW. "... revenue: USD -29,834 on 2026-08-01, the lowest monthly value of 127 held" | USD -29,834.4 (August 2026) against the lowest of the 127 points before, USD -1,720.17 (January 2022, stood 48 points); margin 552.53 robust standard deviations (sigma 50.88) | reproduced |
| 2 | record | `onrr_revenue_monthly` | `onrr_revenue:federal:onshore:40047_garfield:royalties:oil_gas:oil:oil`, `revenue` | RECORD HIGH. "... revenue: USD 5,461.2 on 2026-07-01, the highest monthly value of 79 held" | USD 5,461.2 (July 2026) against the highest of the 79 points before, USD 720.4 (February 2009, stood 49 points); margin 433.87 (sigma 10.93) | reproduced |
| 3 | record | `merchant_revenue_monthly` | `ercot:HB_HUBAVG`, `solar_hours` (market `ercot_rtm`, ba `erco`) | RECORD LOW. "ercot:HB_HUBAVG solar_hours (ercot_rtm), ba erco: 529.0 count on 2026-11-01, the lowest monthly value of 96 held" | 529 (November 2026) against the lowest of the 96 points before, 672 (February 2019, stood 93 points); margin 96.45 (sigma 1.4826) | reproduced |
| 4 | record | `onrr_revenue_monthly` | `onrr_revenue:federal:onshore:35015_eddy:royalties:oil_gas:oil:inlet_scrubber`, `revenue` | RECORD HIGH. "... revenue: USD 987,691 on 2026-08-01, the highest monthly value of 136 held" | USD 987,691.47 (August 2026) against the highest of the 136 points before, USD 716,219.37 (August 2023, stood 36 points); margin 89.28 (sigma 3,040.82) | reproduced |
| 5 | record | `eurostat_gas_balance_monthly` | `eurostat_gas_balance:AT`, `statistical_differences` | RECORD HIGH. "eurostat_gas_balance:AT statistical_differences: 3,937,542 MWh on 2026-09-01, the highest monthly value of 78 held" | 3,937,541.944 MWh (September 2026) against the highest of the 78 points before, 376,174.722 MWh (February 2023, stood 43 points); margin 58.18 (sigma 61,209.76) | reproduced |
| 6 | weekly | `ercot_hub_prices_daily` | `ercot:HB_BUSAVG`, `da_hours_below_zero` (market `ercot_dam`) | WEEKLY CHANGE OUTSIDE ITS FIVE-YEAR RANGE. "ercot:HB_BUSAVG da_hours_below_zero (ercot_dam): a weekly change of 1.57 count to 2026-12-04, outside its range since 2021-12-04" | Mean of the 7 days to 2026-12-04, 1.5714, minus the mean of the 7 days before, 0: 1.5714, against the range of 1,801 such changes since 2021-12-04, -1.5714 to 1.0; past the range's end by 0.5714 where 0.2571 is asked; strength 3.4564 | reproduced |

What the rows hold for each, stated and not judged (`d3_reproduce.out`, `d3_extra.out`):

- **Drafts 1, 2 and 4 (ONRR).** The rule counts points, not months. Draft 1's series holds 128 of the 193 months from its first point to its last (65 months have no row); the 127 points before the flagged one have a median of USD 8.06 and a highest of USD 60,171.88. Draft 2's series holds 80 of 283 months; its last eight points are dated July 2020, November 2020, January 2021, November 2022, May 2024, September 2025, March 2026 and July 2026. Draft 4's holds 138 of 150 months; its points of April, June and July 2026 are USD 121,363.67, 389,261.14 and 317,384.03 before August's 987,691.47. The table file was last written 2026-10-23.
- **Draft 3.** The 96 history values are all one of 672, 696, 697, 720, 721, 743 and 744 (744 on 46 months, 720 on 26). In the same table and month the entity's `hours_in_month` is 721, `peaker_hours` 673, `wind_hours` 529 and `solar_hours` 529; September and October hold 720 and 744 in each. The table's header names its ERCOT fuel input as a file retrieved 2026-11-23T18:25:16Z, and the table was built 2026-11-30T05:58:30Z. 22 days of 24 hours plus the hour of the clock change is 529. November's period ended on the 30th and the scan's settle rule (2 days) took the month as closed. The table is marked "license needed" in `license_status.csv` (see "Found on the way").
- **Draft 5.** The 78 points before have a median of -917.2 MWh and run from -307,904.7 to 376,174.7; July and August 2026 are -51,793.9 and 61,480.6. The variable is the balance's statistical difference.
- **Draft 6.** The daily value was zero on 1,804 of the last 1,825 days and above zero on 21 (highest 8). The newest 14 settled days hold 5 on 2026-11-28 and 6 on 2026-11-29 and zero on the other 12. 91.0 percent of the 1,801 weekly changes in the range are zero, so the median absolute deviation is zero and `robust_sigma` falls back to the standard deviation (0.1653). The table file was rewritten 2026-12-06T17:35:27Z, after the scan (computed 16:37:23Z); the draft is reproduced on the newer file.

The drafts' ids in earlier folders: drafts 1 and 2 are in `drafts.json` on 44 of the 56 days (first 2026-10-23), draft 4 on 43 (first 2026-10-23), draft 5 on 29 (first 2026-10-24), draft 3 on 5 (first 2026-12-02), draft 6 on 1 (`d3_drafts.out`). Whether each is still open, approved or dismissed is in the review list, which is not on this disk.

## 6. What `daily_chart.json` holds on 2026-12-06

Source: `daily_chart.json` (keys `day`, `computed_at`, `scanner_version`, `candidates`), `coverage.csv`, `license_status.csv`, `docs/digest/charts/*.json`. Script `d3_drafts.py` (output `d3_drafts.out`) and `d3_extra.py` (`d3_extra.out`). The functions `rank`, `readable`, `degenerate`, `record_jump` and the filters of `choose` were copied from `daily_chart.py`; the module was not imported.

- **The file ranks; it does not choose.** It holds 36 candidates: 25 from the scanner and 11 from the watch list (the log's line 375 says the same). The choice is made later by the Digest (`brief.py`), which writes `docs/digest/charts/<date>.json`. The newest such record on disk is 2026-12-04; there is none for 2026-12-05 or 2026-12-06.
- **From how many.** 203 flags were raised. 200 are in a table a chart may read and are not a held series by the rule of `from_flags` (left out: 2 flags of `merchant_revenue_monthly` and 1 of `clean_energy_summary`). The first 25 by the rule's rank (records and first negatives first, then strength) are the candidates; my copy of the rule gives the same 25 ids in the same order. 175 eligible flags are below the cut.
- **Rank 1** is draft 1, the ONRR Red River record low, strength 552.5288. By the Digest's own rule it cannot be the chart: its series has no plain name, and its strength is past the cap of 50. A Digest record of 2026-11-06 holds its key.
- **Through the Digest's filters.** Of the 25 scanner candidates, 24 have no plain name (every Digest record from 2026-11-30 to 2026-12-04 says "24 candidate(s) whose series has no plain name passed over"). The one that has, rank 13, wind generation in Rhode Island, was shown on 2026-12-01. Candidate 22 is EIA's MISO to SPP interchange pair: held grid, no figure. `HELD` in `daily_chart.py` names NYISO and SPP by the entity's prefix; this entity's prefix is `eia930`.
- **What the rule would reach, with two inputs missing.** Run without the day's stories and without the list of dismissed drafts (neither is on this disk for this day), my copy of `choose` finds no scanner flag left and takes the watch list's largest change not shown before: rank 3 of the 11, the US average retail electricity price, USD 148.7 per MWh in August 2026, up 7.2 from a year earlier, score 77.8 ("Of the 36 year-over-year moves before it, 8 were as large"). The two watch candidates above it (score 91.7 each) were shown on 2026-12-02 and 2026-12-04. This is not a record of what a Digest chose.
- **The audit's finding 8 on these scores.** The 11 watch scores of the day are 91.7, 91.7, 77.8, 72.2, 47.2, 44.4, 38.9, 28.6, 27.8, 19.4, 16.7. Under finding 8's assumption (each score uniform and independent when no measure moved more than usual): the largest of 11 is at or above 91.7 with probability 0.614; at least two of 11 are at or above 91.7 with probability 0.231; at least three of 11 are at or above 77.8 with probability 0.455 (`d3_extra.out`).
- **The last real choices** (`docs/digest/charts/`): 2026-11-30 watch, score 100.0; 2026-12-01 the scanner's Rhode Island record, "the strongest of the scanner's 1 flag(s) of the day that no Digest has shown (rank 12 ...)"; 2026-12-02 watch, score 91.7; 2026-12-03 watch, score 94.2; 2026-12-04 watch, score 91.7, chosen from the scan of 2026-12-03 because "the scan of 2026-12-04 was not there after 0 seconds".

## A supplementary measurement: the record rule on simulated monthly series

This section is this review's own addition. Its numbers are simulated: no warehouse data is in them, and they are not figures of the audit. Script `d3_null_monthly.py`, output `d3_null_monthly.out`.

- **Why.** The audit's rates are for daily series; 200 of the 203 real flags are records of monthly series.
- **What.** The audit's three kinds of series (the generators and parameters of `a6_scanner_null.py`) at monthly grain, through the copied `settled()` and `rule_record()`, one scan dated 2026-12-06, 3,000 series a cell. History points before the fresh window: 61, 114, 138 and 306 (the minimum, median, upper quartile and maximum of `history.points` of the 200 monthly record flags). Newest month July, September or November 2026: 1, 3 or 5 fresh months.
- **The check first.** The copied rules on the audit's own daily design with its seed return its shares exactly: record 0.0007, 0.0030, 0.0030; weekly 0.0000, 0.0017, 0.0017.

| Newest month (fresh months) | History points | Independent | Persistent | Fat-tailed |
|---|---|---|---|---|
| July (1) | 61 | 7.3 | 5.3 | 14.0 |
| July (1) | 114 | 2.7 | 3.7 | 13.0 |
| July (1) | 138 | 3.3 | 3.0 | 8.3 |
| July (1) | 306 | 2.0 | 1.7 | 2.3 |
| September (3) | 61 | 18.7 | 21.3 | 41.7 |
| September (3) | 114 | 11.0 | 11.7 | 23.7 |
| September (3) | 138 | 6.7 | 15.3 | 23.7 |
| September (3) | 306 | 6.7 | 5.7 | 16.7 |
| November (5) | 61 | 30.3 | 36.3 | 73.0 |
| November (5) | 114 | 19.3 | 29.3 | 42.0 |
| November (5) | 138 | 19.7 | 20.3 | 38.0 |
| November (5) | 306 | 10.0 | 8.3 | 17.7 |

Flags per 1,000 simulated series; the binomial standard error of a cell is 0.7 to 4.7.

- The real rate in the monthly tables, 5.256 per 1,000, is above the simulated rate in 7 of the 36 cells and at or below it in 29. Against the cell nearest the real flags' median (114 history points, three fresh months): 0.48, 0.45 and 0.22 times. Against the lowest cell (1.7) 3.15 times, against the highest (73.0) 0.07 times.
- What it does not cover: seasonal series, the real series' own lengths (the run files hold the history length of flagged series only), series with months missing, and the spike and weekly rules at monthly grain (the code applies neither to monthly series).

## Found on the way

Each is a fact of the files; none is a judgement of a flag.

1. **A draft from a table marked "license needed".** `warehouse/metadata/license_status.csv` marks `merchant_revenue_monthly` and `clean_energy_summary` "license needed" since 2026-10-21 (publishers ISO-NE, MISO, NYISO). On 2026-12-06 three flags are in those tables: two of `merchant_revenue_monthly`, both of entity `ercot:HB_HUBAVG`, one of them draft 3; one of `clean_energy_summary` on entity `iso:spp`, not a draft (held grid, no figure). The scanner reads `coverage.csv`'s license only, which the audit's finding 2 says. A fourth flag is EIA's series `eia930:MISO-SWPP` in `interchange_pair_monthly`, not a draft (held grid, no figure). (`d3_extra.out`, part B)
2. **Draft 3's month is partial in its table**: section 5.
3. **The log and the folders.** On 20 of the 40 logged days the day's last log line differs from the folder's files in tables, series, flags, suppressed or drafts (for example 2026-10-11: the log's 16 flags and 25 suppressed, the folder's 15 and 23). 16 folder days have no log line. The worker's scan of 2026-12-05 failed (log lines 342 to 367, `ImportError: cannot import name 'METHOD_PAGE' from 'findings_common'`), and the folder of 2026-12-05 holds a run computed 2026-12-05T05:38:55Z. So a folder can be written by a run the worker's log does not record, and a later run of a day replaces an earlier one's files.
4. **`flags_expected_by_chance`**: section 2. The figure printed beside a day's flags was measured on daily series and is applied to a scan whose series are 84.4 percent monthly.
5. **The audit's line numbers have moved.** Finding 10 cites `findings_scanner.py` lines 330 to 467 for the rules; in the file as it stands (identical in `erw` and in this worktree) the rules run from line 352 (`rule_record`) to line 558 (`rule_pair`).

## What could not be done

- **Added, and each draft's state.** "Added" is in the log only, for 40 of the 56 days. The review list (`public.scanner_drafts`) and the list of dismissed drafts are in the database; no network request was made, so whether a draft was approved, dismissed or is still open is not known here.
- **Which run a folder holds.** A folder records its `computed_at` and nothing of which process wrote it; where the log's line differs, the earlier run's files are gone.
- **2026-11-11.** No folder, no log line.
- **The Digest's choice for 2026-12-06.** No record on disk (the charts end 2026-12-04), and the day's stories, which order the candidates first, are not held for that day. Section 6 gives the candidates and a copy of the rule run without them, marked as such.
- **Series scanned by grain.** A run stores series scanned by table, not by grain. The split in section 2 uses the table's interval in today's `coverage.csv`; 569 series scanned are in 10 tables of mixed intervals, and one flag's own grain differs from its table's interval.
- **Flags before the repeat guards.** `flags.json` holds the flags after the repeat and lineage guards and without the suppressed ones. `scan_summary.json` `tables[].flags` counts before them and differs for 9 tables on 2026-12-06 (for example `eurostat_gas_balance_monthly` 11 against 7); the 24 repeats themselves are not kept.
- **The negative and pair rules against chance.** The audit simulated neither; both raised nothing in 56 days (the pair rule's one flag, on 7 days, was suppressed), so there is no rate to set beside one.
- **A simulated rate for each real series.** The supplementary cells are a grid, not the real series' own lengths, gaps and seasons; reading every monthly table to measure them was outside this item.
- **Held grids.** No figure of an ISO-NE, MISO, NYISO or SPP series is printed in the report or in any `d3_*.out`; the two such flags and the two such suppressed flags are counted only. `d3_extra.out` prints CAISO's and ERCOT's `solar_hours` for November 2026 and counts the other two grids' rows without printing them.
- **True or false.** No flag was judged. The recomputation shows that each draft is what the rule computes on the table, and nothing about the world.
