# Review, 17 December 2026: the data machine (chain 900, window 1, session 21037)

Samuel's word of 17 December, 00:40 PST, part (3): (a) the stale IEA row in Supabase's `sources`, and (b) the four
failures that kept the data machine's page files off main. This page says what was found and what changed. Items marked
**For Samuel** wait on a ruling.

**Update, 19:30 UTC 17 December:**

- **The mends landed** in landing AJ (merge `568fa96bb`, 10:23 UTC, 0 differences on the 29 pages).
- **The main checkout was brought up to that merge before 17:00 UTC.** The daily task's bash opens the run script
  before its sync pulls main, so it had to be on disk beforehand.
- **But the data machine's run of 17 December did not run.** Its task waits 60 minutes for the data lock (`--wait
  60`), and GitHub's daily of 14:00 UTC (run 50070090725) held the lock from 14:34 to after 18:00:
  - its step "Pull, validate, rebuild coverage" took 3 h 6 min (14:34 to 17:40);
  - its commit `0ea22b88e` reached main at 17:40, and the run ended in success at 18:45.
- **What the data machine's task did:** it wrote "not taken" at 18:00 and ended. `docs/machines.md` says a missed run
  is not started late, so it was not started by hand.
- **What waits for the run of 18 December, 17:00 UTC:** the mends first run there, with the weekly files rebuilt. The
  IEA prune and the live-set load (section 2) wait for that run's page files to reach main.

**For Samuel:** if GitHub's daily keeps taking that long, the data machine misses again. A longer wait would also need
the task's six-hour stop moved, so it is yours to set.

## 1. The four push-guard failures: what was wrong, and what changed

The data machine's daily run commits its page files and pushes them to main only when the whole suite passes on the
commit. Its last page files on main are those of 29 November. The runs of 12, 13, 15 and 16 December, among others,
went to `wip/red-dm-YYYY-MM-DD` branches instead. On 16 December four tests failed.

| Failure | Why the limit exists | Which side was wrong | Change |
|---|---|---|---|
| `test_predict.TheLongerBacktest` (region-cal 16 days > 7) | The weekly long backtest (`long_backtest.json`, built on Sundays) must sit within a week of the daily place files | **The data step.** The Sunday build of 13 December went to `wip/red-dm-2026-12-13` with that day's refused push. Each later run starts from main's copy, built 30 November, and does not rebuild before Sunday. So the gap grew every day | `warehouse/run_data_machine.sh` builds the weekly files on Sundays **and** on any day the copy on disk is more than 7 days old (`warehouse/predict/weekly_due.py`, with its tests in `tests/test_session21037_weekly_due.py`). Tonight's run rebuilds both files (about 85 minutes) |
| `test_predict.TheLongerPriceBacktest` (region-tex 17 > 7) | The same rule for `long_price.json` | **The data step**, for the same reason | The same change |
| `test_predict.TheFiles.test_the_places_added_follow_their_rule` (ba-sc 11 > 7) | An added authority must run to within a week of the last day the core places reach, so a build that skips it is caught | **The test.** EIA itself holds nothing later: the South Carolina Public Service Authority's (SC) demand ends at 04:00 UTC on 4 December 2026 in EIA's six-month file. Its place file runs to that day, makes no forecast and says why (`tomorrow_held`: "no data: ...") | The test accepts a gap over a week only when the place file runs to the last whole day of its own inputs and makes no forecast. A build that skips an authority still fails |
| `test_session13506_research_fv` (SPP: "went from 15 to 16") | FR17: an hour that did not change is said to have stayed | **The test.** SPP's sentence compares its one full year (2025) with 2026 to date, and the median of the year to date moves as days come in: 16 on 5 December, 15 on 16 December. The card said "stayed at 15", which matches its numbers | Every grid's sentence is held to its own numbers by FR17's rule. The pins of full years (ERCOT, CAISO) stay as they were |

Two more cases came to light when the mended tests ran against the fresh Sunday files of 13 December. Both are now in
the test with their reasons:

- The weekly file leaves the operator out, but the place file's backtest also needs the operator's screened forecast,
  which lags by a day or more. So the weekly file may run past the place file's backtest. It is now held to the last
  day the place file's own history holds the ERW methods and the outcome. On 13 December region-cal and ba-iid were one
  day past.
- region-car stops where its member SC stops (4 December). Like ba-sc, it passes the one-week rule only because its file
  makes no forecast and says so.

**Tests run:**

- The 192 tree-walking and changed test files on the branch: 2,710 passed, 98 skipped.
- The mended files against the run's page files of 16 December (`wip/red-dm-2026-12-16`): ba-sc and SPP pass. The two
  weekly-file failures remain there by design: their files are main's copy of 30 November, which tonight's run
  replaces.
- Against the files of 13 December: everything passes except one case, listed below.

**Not mended, for its owner:** on the Sunday build of 13 December, `ahead_more.json` held an hour with no value in
ba-spa's six-day forecast (`test_further_ahead_shown_only_where_it_beats_the_week_ago_hour`). That file is built on
Sundays only, so tonight's run does not touch it. It may fail again on Sunday 20 December. It is a data step
(`warehouse/predict/ahead.py --more`), and SPA's demand at or below zero in late November is the likely cause.

## 2. The stale IEA row in Supabase's `sources` (read only so far)

Read through `SUPABASE_DB_URL` at about 09:15 UTC on 17 December. Supabase holds 777 sources; `sources.csv` holds 776.

- **Only in Supabase:** one row, `IEA – International Energy Agency` (publisher IEA, report "news stories", license
  internal, tables `news_index;news_stories`, last seen 12 November 2026).
- **Only in the CSV:** none.
- **What `load.py --prune` would delete besides that row:** nothing. No row and no header row of a table outside the
  live set is in Supabase (599 such tables checked).
- **Other differences:** only `last_seen` dates, in about 20 sources. Each writer (the GitHub daily load and the data
  machine) refreshes those dates on its own day, so they differ in both directions: Supabase is ahead of main's
  `sources.csv` of 14 December, and behind the data machine's own file of 16 December. Every load rewrites them.

**Not run yet.** The loader cannot run from main today: the data machine's run of 16 December committed its metadata
(`coverage.csv`, `sources.csv`) to `wip/red-dm-2026-12-16`, not to main. Main's `coverage.csv` therefore no longer
describes the tables on disk, and the loader refuses that, as it should. The plan:

1. Land the mends above before 17:00 UTC, so tonight's run (17:00 UTC 17 December) uses them.
2. When that run ends and its page files reach main, run, under the data lock:
   - `load.py --prune`, if the comparison above still shows that one row and nothing but `last_seen` dates;
   - then the live-set load, with snapshots before and after.
3. If anything else differs then, change nothing and write it here.

**For Samuel:** the `last_seen` dates were read as the ordinary refresh, not as a difference that should stop the
prune. If you meant those too, say so and no prune will run.

## 3. Drive C during the data machine's run

Drive C loses up to 15 GB for minutes at a time while the data lock is held. On 16 December it reached 12 MB free, and
the regions step failed with `OSError: [Errno 28]` at 19:24 UTC. The page file stayed at 9,728 MB, so it is not the
cause.

The Windows Search indexer is the likely writer: between 00:12 and 00:46 UTC on 17 December, `SearchIndexer.exe` wrote
11.6 GB, while every other running process wrote under 0.02 GB. That was during the rewrite of the large backtest CSVs.

**For Samuel (administrator rights needed):** in Indexing Options, remove `C:\Users\Shared\Documents` (or at least the
erw folders) from the indexed locations, or set the Windows Search service (WSearch) to Disabled.

## 4. A public file that matches an internal table (chain 920, landing AH)

`held_public` stopped row C920-29. `docs/state/c920/answers/q1425.csv` carried Eurostat's public Belgian solar capacity
(`eurostat_electricity_capacity_annual`), and IRENA's internal `irena_capacity_annual` holds the same figures: both
take the national statistics. Germany's figures matched too. Chain 920 cut the file down to the years its answer uses,
and row C920-30 landed instead.

**For Samuel:** should a Eurostat figure that equals IRENA's internal series go on the known list
(`warehouse/metadata/held_public_known.csv`) as a class, or be trimmed each time, as now?

## 5. Windows

- **Chain 920** ends with its last row C920-31 (Part BY, its review page brought up to date), per Samuel's word.
- **Chain 940** starts in a fresh window on this machine (branch `wip/c940-large-load`) and takes chain 925 over.
  Window 1 watches its rows and lands them, and writes its internal table under the data lock when it asks.
