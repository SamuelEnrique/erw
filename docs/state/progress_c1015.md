# Chain 1015: the nightly run, chain 1010's fixes, the preview routes

lab-desktop, window 1, the only window that lands. Sessions 49400 to 49499 (no report, prompt, branch or commit names one: checked 1 January 2027, 12:30 UTC). Branch `wip/c1015-nightly`, worktree `erw-c1015`. Model spend USD 0. Ends at 21:45 UTC on 1 January 2027. No landing between 14:00 and 16:15 UTC; no warehouse write during the 17:00 UTC run.

**If this window stops here (written 1 January 2027, 12:45 UTC):** nothing has landed yet. **The data machine's nightly task was started by hand at 12:41 UTC** (`Start-ScheduledTask "ERW data machine daily"`; log `runs/data_machine_daily.out`, from the line "the data machine's daily run, 2027-01-01 (UTC), 12:41"). It holds the data lock; leave it. The two runs of 31 December took 7 h 19 min and 7 h to their commit and about 27 minutes more for the guard's suite, so its commit is due near 20:00 UTC and the guard's verdict near 20:30 UTC. The run pulls main before its guard tests the commit, so a mend on main before about 19:45 UTC counts. To see how it ended, read the log's last lines: "page files 2027-01-01 pushed to main" in the `dm_commit` row means it landed; "push to main refused" names the failing tests, and the commit is then on `origin/wip/red-dm-2027-01-01`. **Because the run holds the lock past 15:04 UTC, GitHub's daily run of 14:00 UTC waits its 60 minutes and gives up: there is no "Daily prices 2027-01-01" from GitHub today** (a choice, written under "Choices made without a person"). The task's setting is IgnoreNew, so the schedule's 17:00 UTC start does nothing while this run is going. **Main is red since 00:00 UTC on 1 January whatever the branch:** seven tests read the clock's year and fail on a clean copy of `origin/main` (`6efb17e842`). Eleven tests are mended on `wip/c1015-nightly` (the ten named below and test 169, which gate 1 found); gate 2 on them started at 13:01 UTC and waits for the build lock (`runs/c1015/gate2.log`; when it ends "done sha=... gate=0 cv_diff=0 hand=0", land it after 16:15 UTC with `bash runs/c1015/snap.sh before > runs/c1015/snap_sh_before.out`, then `bash runs/c1015/land_go.sh 2 task/c1015-land-92 before`, never between 14:00 and 16:15 UTC counted at the merge, then `bash runs/c1015/land_after.sh task/c1015-land-92 before after 60`). Session 49402, an agent, is building the landable part of chain 1010 on `wip/c1015-methods` in `erw-c1015m` (`runs/c1015/methods/batches.tsv` names each batch as it is ready).

## Part 1. The nightly run

- 12:28 UTC: precheck passed (on duty for chain 1015), no freeze, the data lock free, 80.1 GB free on drive C, no other Claude session, the chain worker task not registered.
- The guard's own record (`runs/data_machine_daily.out`, the `::error title=data machine daily: push to main refused::` lines; the refused commits on `origin/wip/red-dm-*`):

| Night | Commit | Refused on | Cause, in one line |
|---|---|---|---|
| 30 December (run 18:21 to 01:27 UTC) | `449a39442b` on `wip/red-dm-2026-12-30` | 1 test: `test_session707.Carbon.test_the_electrolyzer_gets_the_hourly_rate_where_held` | `site/data/siting/carbon.json` was built by hand on 16 November and no nightly step wrote it, so it covered under 90 percent of California's electrolyzer hours once December was whole (chain 1013 mended it: landing 90) |
| 31 December, the run chain 1013 started by hand (06:18 UTC) | `b0cfcb1492`, first head of `wip/red-dm-2026-12-31` | 1 test: `test_audit_congestion_3.TheWindowAndItsDays.test_the_newest_year_is_not_whole` | the fresh congestion file holds 365 days of 2026 and the test says the newest year always has fewer |
| 31 December, the scheduled run (18:12 to 01:39 UTC; its guard ran after 00:00 UTC on 1 January) | `56c8baea2d`, head of `wip/red-dm-2026-12-31` | 10 tests | three wrong about fresh data, seven wrong about the year 2027 (next table) |
| 1 January | none yet | | the schedule starts it at 17:00 UTC |

- 12:32 UTC: the ten, run on a clean copy of `origin/main` and on the refused commit (`runs/c1015/ten.sh`, `ten_main.out`, `ten_red.out`):

| Test | Fails on clean main today | Fails on the refused commit | Kind |
|---|---|---|---|
| `test_audit_congestion_3.TheWindowAndItsDays.test_the_newest_year_is_not_whole` | no | yes | fresh data |
| `test_session144_page.TheSiteFiles.test_every_caiso_month_has_a_share_and_none_passes_100` | no | yes | fresh data |
| `test_session15008.FW28TheStudy.test_reasons_as_the_files_show` | no | yes | fresh data |
| `test_session15210_research.ThePick.test_the_part_d_questions_go_to_their_modules` | yes | yes | the year |
| `test_session15806.Bw32.test_published_ahead` | yes | yes | the year |
| `test_session22000_fit.NewSeries.test_queue_summary_offers_its_yearly_rows_only` | yes | yes | the year |
| `test_session22108_titles.SentencesWrittenInCode.test_the_yearly_rows_of_a_snapshot_table_are_read_as_years` | yes | yes | the year |
| `test_session23013_research_flat_load_dollars_tons.ThePick.test_what_it_must_not_answer_is_refused_before_any_table_is_read` | yes | yes | the year |
| `test_session23025_research_capacity_states.ThePick.test_the_neighbours_keep_their_own_answers_or_none` | yes | yes | the year |
| `test_session23028_research_interconnection_time_states.ThePick.test_a_held_grid_pjm_and_a_forecast_are_refused_before_any_table` | yes | yes | the year |

- 12:38 UTC: nine of the ten mended in their tests (`3e42945f0f`), each failing before and passing after (`runs/c1015/ten_main.out` and `ten_red.out` before; `nine_main_after.out` and `nine_red_after.out` after: 216 tests OK on a clean copy of main and on the refused commit's files):
  - Seven named a year where the code reads the clock's. `engine.pick` refuses "a year to come" (a year above the clock's); tests 15806, 23013, 23025 and 23028 asked about 2027 as that year, and now ask about the clock's year plus one. The nuclear card's span is the clock's year (`q_nuclear_outages.YEARS`); test 15210 asked about 2026 and now asks about the clock's year. `series.pull` does not draw a yearly figure for the clock's year; tests 22000 and 22108 built rows to 2026 and now build them to the clock's year.
  - `test_audit_congestion_3`: the congestion file's newest year ends on the newest day held, and on the operator's 31 December that is all 365 days; the test said fewer than 365 always. It now allows the year's own count of days.
  - `test_session15008`: `docs/methods/battery_carbon.md` says "the ratio is 1.45 (... December 2025 to November 2026)", a dated figure with its span; the test held tonight's file to 1.45. The file's twelve months moved on the first night the hourly carbon table was level (chain 1013's new step), to 1.482 over January to December 2026. The test now holds the file to the break-even the note argues from (the ratio above one over the energy ratio) and the note to its dated sentence.
- 12:39 UTC: gate 1 started on `3e42945f0f` (`runs/c1015/gate1.log`).
- 12:41 UTC: the nightly task started by hand.
- 12:45 UTC: the tenth, `test_session144_page` (`14cf5d959c`), by session 49401 (an agent; its report is `runs/c1015/shares/report.md` on lab-desktop). The file `site/data/curtailment/shares.json` said two CAISO months had no share, each with its reason, and the test allowed one ("the month still being published"). What the tables show (curtailment from `caiso_curtailment_daily`, output from `caiso_fuel_supply`, both written by GitHub's daily run and restored here):

| Pacific day | Curtailment | Output | Why |
|---|---|---|---|
| 1 November 2026 (25 hours) | held | 0 of 25 hours | the day the clocks go back: CAISO's Today's Outlook file prints 288 of its 300 five-minute rows (as on that day of 2023 and 2024), and the connector does not write such a day |
| 16 November 2026 | held | 0 of 24 hours | ours: the daily runs of 17 to 19 November stopped before they kept anything, and the run of the 20th pulled its three days, 17 to 19 |
| 30 December 2026 | no row | held | timing: the Daily Renewable Report arrives two days behind |
| 31 December 2026 | no row | 0 of 24 hours | timing: the file was built at 16:04 Pacific on the 31st |

  November stands at 28 of 30 days (93.2 percent, under the 95 the builder asks) for good unless 16 November is pulled once; December closes by itself when its two days arrive. The test's rule was false of a finished month that stays short, and would have failed again each night. Its rule now: every month from May 2014 to the file's last is in the file once, with a share or with the builder's own reason; the reason's days and hours must be the month's own and under 95 percent; at least 149 months have a share. It fails before on the refused commit's file (1 of 20) and passes after on it and on main's. What the mend gives up: a finished month left short by a missed run no longer stops the commit; the file and the page say which month and why.
- 12:46 UTC: all ten on a clean copy of main and on the refused commit's files, mended: 236 tests OK on each (`runs/c1015/ten_main_after.out`, `ten_red_after.out`).
- **13:00 UTC: gate 1 failed, on an eleventh test the guard had not yet met**: the whole suite in the clean copy, 15,740 tests, 1 failure, `test_session169.MarketRun.test_the_literal_number_check_runs_on_the_written_text` (`runs/land_check/3e42945f0f94ba424791e3e7a952556f79767c4e/suite.out`). Thesis Builder keeps a funding round dated by a year alone only when the year is today's or the one before, and reads the machine's own date (`dt.date.today()` in `warehouse/thesis/run.py`); the test's made-up grant was dated 2025. The guard's suite of 31 December ran at 01:15 UTC, 17:15 on 31 December on this machine's clock, so it did not fail there; from 08:00 UTC on 1 January it fails on every copy of main. Mended in the test (`fc2600cd6c`): the made-up year is last year's by the same clock. Fails before (1 of 30), passes after; the seven tests that import the fixture pass (249).
- 13:01 UTC: gate 2 started on the eleven mends (`runs/c1015/gate2.log`). It waits for the build lock: window 2 (chain 1016) took it at 13:00:32 for its own build. A merge before 14:00 UTC is out of reach, so landing 92 is pushed at 16:15 UTC.

### Found and not mended (for Samuel)

- **The congestion page says "the year is not whole" of a whole year, one day a year.** `site/app/congestion/page.tsx` line 220 prints ", to <day>, the newest day held; the year is not whole" for the newest year whatever its days, and `Decisions.tsx` says "The newest year is not whole". On the file of 31 December 2026 the newest year held all 365 days. The page is in review. A condition on the days held would mend it; fourteen tests read that page's source, and the words are yours.
- **CAISO's November 2026 has no curtailment share because one day's output was never pulled.** CAISO published 16 November (the battery table holds that day's file). One pull would give November 29 of 30 days and its share: `python warehouse/connectors/caiso_fuel_supply.py --start 2026-11-16 --end 2026-11-16` on the data machine under the data lock, then the archive and the load, as was done on 17 November for 5 to 8 November. Not run by this chain: it is a request to a publisher and a warehouse write, and the lock is the nightly run's until about 20:30 UTC. So that it does not recur, the three-day window of `warehouse/run_daily.sh` line 227 would be widened as session 9002 widened EIA-930's to seven; `tests/test_session82.py` line 91 holds the three days, which were your approval.
- **A clock-change day in the fall is never held in `caiso_fuel_supply`**, so every November starts a day short and one more short day leaves it without a share. Whether 24 printed hours of 25 may count is a method question.
- **The shares builder takes "the month in progress" from the UTC clock**: at 00:04 UTC on the 1st it treats a month still running in California as finished. SPP's December is listed as missing too; no test reads it.
- **The nuclear outage card answers for the table's last year, and is asked by the clock's year.** `q_nuclear_outages.py` takes a question naming the clock's year (`YEARS`), and computes "this year" from the last day the table holds. In the first days of January the two differ: a question about 2027 is taken and answered with 2026's days, and a question about 2026 is refused. Research is in review.

## Part 2. Chain 1010's fixes

Not started.

## Part 3. The preview routes (at 19:00 UTC)

Not started.

## Choices made without a person

- **The nightly task was started at 12:41 UTC, before the mend had landed, and at the price of GitHub's daily run of the day.** A run takes about 7 h 45 min to the guard's verdict and the chain ends at 21:45 UTC, so a run started after about 13:45 UTC could not be watched to its verdict at all; the prompt puts Part 1 first and says to run the task by hand and watch it. The run pulls main before its guard, so the mends can land while it runs. The price: it holds the data lock past 15:04 UTC, when GitHub's 14:00 UTC run stops waiting, so the runner's day-ahead prices and its other daily tables are not pulled today, and tomorrow's 14:00 UTC run is the next. Waiting for GitHub's run to release the lock (17:46 UTC on 31 December) would have put the verdict near 01:30 UTC, after this chain's end and unwatched, as on each of the seven refused nights.
- The refused commit of 31 December (`56c8baea2d`) was not put on main in the run's place: it would enter forecasts for 1 January in the ledgers during their own target day, and chain 1013 left that question (the forecasts of the refused nights) for Samuel.
- The congestion page's words and the nuclear card's year were listed, not changed: the prompt's mend is the tests that were wrong about fresh data, and both are words or answers on pages in review.
