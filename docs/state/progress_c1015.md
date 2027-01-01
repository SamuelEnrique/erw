# Chain 1015: the nightly run, chain 1010's fixes, the preview routes

lab-desktop, window 1, the only window that lands. Sessions 49400 to 49499 (no report, prompt, branch or commit names one: checked 1 January 2027, 12:30 UTC). Branch `wip/c1015-nightly`, worktree `erw-c1015`. Model spend USD 0. Ends at 21:45 UTC on 1 January 2027. No landing between 14:00 and 16:15 UTC; no warehouse write during the 17:00 UTC run.

**If this window stops here (written 1 January 2027, 12:55 UTC):** nothing has landed yet. Part 1's causes are found (below) and the mend is being written on `wip/c1015-nightly`. **Main is red since 00:00 UTC on 1 January whatever the branch:** seven tests read the clock's year and fail on a clean copy of `origin/main` (`6efb17e842`), so no landing gate passes and GitHub's own daily push guard will refuse today's commit until they are mended. The next step is to finish the mend of the ten tests named below, run the whole suite in a clean copy, gate it with `scripts/land_check.py` from the main checkout and push it to a `task/` branch after 16:15 UTC with rule 8's snapshot pair. The data machine's nightly task has not been started by this chain; the schedule starts it at 17:00 UTC.

## Part 1. The nightly run

- 12:28 UTC: precheck passed (on duty for chain 1015), no freeze, the data lock free, 80.1 GB free on drive C, no other Claude session, the chain worker task not registered.
- The guard's own record (`runs/data_machine_daily.out`, the `::error title=data machine daily: push to main refused::` lines; the refused commits on `origin/wip/red-dm-*`):

| Night | Commit | Refused on | Cause, in one line |
|---|---|---|---|
| 30 December (run 18:21 to 01:27 UTC) | `449a39442b` on `wip/red-dm-2026-12-30` | 1 test: `test_session707.Carbon.test_the_electrolyzer_gets_the_hourly_rate_where_held` | `site/data/siting/carbon.json` was built by hand on 16 November and no nightly step wrote it, so it covered under 90 percent of California's electrolyzer hours once December was whole (chain 1013 mended it: landing 90) |
| 31 December, the run chain 1013 started by hand (06:18 UTC) | `b0cfcb1492`, first head of `wip/red-dm-2026-12-31` | 1 test: `test_audit_congestion_3.TheWindowAndItsDays.test_the_newest_year_is_not_whole` | the fresh congestion file holds 365 days of 2026 and the test says the newest year always has fewer |
| 31 December, the scheduled run (18:12 to 01:39 UTC; its guard ran after 00:00 UTC on 1 January) | `56c8baea2d`, head of `wip/red-dm-2026-12-31` | 10 tests | three wrong about fresh data, seven wrong about the year 2027 (next table) |
| 1 January | none yet | | the schedule starts it at 17:00 UTC |

- 12:45 UTC: the ten, run on a clean copy of `origin/main` and on the refused commit (`runs/c1015/ten.sh`, `ten_main.out`, `ten_red.out`):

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

## Part 2. Chain 1010's fixes

Not started.

## Part 3. The preview routes (at 19:00 UTC)

Not started.

## Choices made without a person

- None yet.
