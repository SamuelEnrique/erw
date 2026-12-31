# Chain 1013: the drive, the nightly run, and what chain 1011's merge brought

lab-desktop, one window, the only one that lands. Sessions 49300 on. Branch `wip/c1013-drive`, worktree `erw-c1013`. Model spend USD 0.
Samuel's word of 30 December 2026, 21:50 Pacific: free the desktop's drive, get the nightly data run landing again, and take off main what chain 1011's merge brought that should not be there. Ends at 13:00 UTC on 31 December.

**If this window stops here (written 31 December, 06:47 UTC):** Part 1 is done but for three things: drive C went from 4.39 GB free to 75.7 GB (55 worktrees removed, 48 GB of old run files and browser profiles deleted; the list is below), and it will not reach 120 GB under the prompt's rules (see "What this means for the 120 GB mark"). Left in Part 1: npm's cache (`npm cache clean --force`, 2.3 GB, after the last gate) and this chain's own worktrees (`erw-c1013`, `erw-c1013b`: remove once their branches are pushed). **`erw-c940` stays and its branch must not be pushed** (see "Kept, and why"). **Part 2: the data machine's nightly task was started by hand at 06:18 UTC** (`Start-ScheduledTask "ERW data machine daily"`; its log is `runs/data_machine_daily.out`, last night's took seven hours, so it should end near 13:25 UTC). If it is still running, leave it; it holds the data lock, and GitHub's 14:00 UTC run waits 60 minutes for that lock: if the nightly run still holds it at 15:04 UTC, GitHub's run of the day gives up. The one test that refused last night's commit (`test_session707`) is traced and mended on this branch (Part 2 below); **tonight's commit passes it only if this branch has landed before the run reaches its commit.** If the run's last lines say "push to main refused", read which tests failed and whether the landing had merged by then; the regular 17:00 UTC run is the next try. **Part 3 is being prepared, not landed:** session 49301 is taking the 134 drafts and their stills off a branch, `wip/c1013-drafts-off` in `erw-c1013b` (`runs/c1013/part3/report.md`); nothing has changed on main. To land it: merge that branch into `wip/c1013-drive`, then the gate (`powershell -NoProfile -File runs/c1013/start_gate.ps1 1 5113 4`, log `runs/c1013/gate1.log`), a before read (`bash runs/c1013/snap2.sh before`), `bash runs/c1013/land_go.sh 1 task/c1013-land-90 before`, then `SNAP=snap2.sh bash runs/c1013/land_after.sh task/c1013-land-90 before after`. No landing between 14:00 and 16:15 UTC.

## Part 1. Drive C

Free space is Windows' own figure (`(Get-PSDrive C).Free`, GB of 2^30 bytes). Folder sizes are the sum of their files' bytes in GB of 10^9, junctions not followed, a compressed file counted whole (`runs/c1013/sizes.py`, `runs/c1013/sizes_before.tsv`).

**Before, 31 December 06:02 UTC: 4.39 GB free, 471.46 GB used.**

The twenty largest folders directly under `C:/Users/Shared/Documents` (which held 409.9 GB in 1,917,762 files):

| Folder | GB | Files | Newest write (UTC) |
|---|---|---|---|
| `erw` (the main checkout) | 320.53 | 599,263 | 31 Dec |
| `erw-w2` | 9.02 | 91,547 | 26 Dec |
| `erw-w2-predict` | 8.12 | 3,367 | 28 Nov |
| `donorgrids` | 5.13 | 27,069 | 13 Nov |
| `erw-c1012` | 5.11 | 93,353 | 30 Dec |
| `erw-w3` | 5.02 | 32,938 | 24 Dec |
| `erw-c997` | 4.96 | 52,950 | 26 Dec |
| `erw-c1003` | 4.72 | 51,569 | 26 Dec |
| `erw-security-2026-12-25` | 3.79 | 132,291 | 26 Dec |
| `erw-c970b` | 3.61 | 50,319 | 26 Dec |
| `erw-c1010` | 3.51 | 82,631 | 29 Dec |
| `erw-c998` | 3.26 | 64,521 | 24 Dec |
| `erw-c940` | 2.99 | 51,603 | 18 Dec |
| `erw-c995` | 2.95 | 50,428 | 22 Dec |
| `erw-c996` | 2.91 | 54,385 | 29 Dec |
| `erw-c970` | 2.86 | 50,933 | 25 Dec |
| `erw-c980` | 2.35 | 38,706 | 23 Dec |
| `erw-c810` | 2.33 | 6,339 | 4 Dec |
| `erw-c975` | 2.03 | 40,169 | 24 Dec |
| `erw-c975-code` | 1.77 | 93,148 | 22 Dec |

Inside the main checkout, the largest: `warehouse/raw` 117.13 GB, `runs` 78.56 GB (404,831 files), `warehouse/archive` 67.33 GB, `warehouse/output` 48.55 GB, `.git` 4.00 GB, `docs` 2.72 GB. Inside `runs`: `c760` 15.55, `c401` 11.82, `refresh` 4.13, `s373_before` 4.03, `c501` 3.86, `land_check` 3.02, `license_reads` 1.80, `predict_cache` 1.43, `predict_out` 1.43, `c101` 1.38, `wt_saved` 1.34, `snapshots` 1.10.

**What this means for the 120 GB mark:** it is not reached, and cannot be under the prompt's rules without deleting what tracked records point to. The three folders the chain may not touch (`warehouse/raw` 117 GB, `warehouse/archive` 67 GB, `warehouse/output` 49 GB) are 233 GB of the 410; about 61 GB of the drive is outside `C:/Users/Shared/Documents` altogether. When this chain's own worktrees are gone the drive will stand near 90 GB free. **For Samuel, what would take it past 120 GB, each a choice of yours:** the two SPP raw captures in `runs/` (22 GB, see "Kept, and why"); `warehouse/archive` (67 GB: the months of every table, which `ARCHITECTURE.md` section 1a says are also in the Supabase bucket `erw-archive`; whether every file here is in the bucket was not checked); the 11.4 GB under `runs/kept_c1013` written since 16 December by the thesis chains (975, 980, 997, 998, 1003); `donorgrids` (5.1 GB, not an ERW folder).

### Removed

| When (UTC) | What | Free after |
|---|---|---|
| 06:02 | Before anything | 4.39 GB |
| 06:12 | 6,666 files of the main checkout's `runs/`, 34.06 GB by their sizes, from 249 chain and session folders (`runs/c1013/runs_plan.tsv` names each file; the largest shares: `s373_before` 4.03 GB, `c760/spp_south_back` and trials 3.70, `c501` 3.37, `c215` 0.79, `s549` 0.78, `c701` 0.78, `s452_before` 0.74, `c119` 0.69). The rule a file had to meet is under "The rule used in `runs/`" | 32.81 GB |
| 06:17 | 48 worktrees with `git worktree remove`, then `git worktree prune` (`runs/c1013/wt_go.out` has each one's head, size and free space after): `erw-w2` 8.40 GB, `erw-w2-predict` 7.56, `erw-w3` 4.67, `erw-c997` 4.62, `erw-c970b` 3.37, `erw-c970` 3.13, `erw-c998` 3.03, `erw-c996` 2.71, `erw-c980` 2.19, `erw-c810` 2.17, `erw-c975` 1.89, `erw-w4` 1.35, `erw-c900n` 0.57, `erw-c840` 0.53, `erw-w2-docs` 0.30, `erw-c870-docs` 0.28, `erw-posts` 0.13, `erw-c925f` 0.11, and thirty under 0.1 GB each (`erw-c760m`, `erw-c790x`, `erw-c800-b3`, `erw-c800-gate`, `erw-c810m`, `erw-c820a`, `erw-land4` to `erw-land8`, the eight `erw-s141*`, `erw-w-9901`, `erw-w2-ask`, `erw-w2-c906`, `erw-w2-links`, `erw-w2-tsite`, `erw-w2d`, `erw-w2h`, `erw-w2q`, `erw-w3-4100`, `erw-w3-chk`, `erw-w3-row`). 19.9 GB of their run folders were moved, not deleted (below) | 57.92 GB |
| 06:20 | This chain's own worktree checked out (3.3 GB) | 54.59 GB |
| 06:25 | Four more worktrees, after what kept them from meeting the rule was put right: `erw-alt` 1.18 GB, `erw-c800-lookb` 1.54, `erw-c800-w2` 1.50 (each had only files a site build rewrites: `site/data/policy/paused.json` with no difference in content, and in `erw-alt` the block `next dev` adds to `site/AGENTS.md`, which that file itself says not to commit; restored with `git checkout --`), and `erw-c1003` 4.33 (three table copies lay untracked in its root, `bt.parquet`, `dem.parquet`, `fe.parquet` of 25 December; moved to `runs/kept_c1013/erw-c1003/root_untracked`) | 57.59 GB |
| 06:27 | `erw-c760b` 1.41 GB and `erw-c760h` 1.46: each held one uncommitted line of `replication/problem_sets/country_inputs.csv` (a path into a public page file, the figure the same). Committed and pushed to `wip/handoff-desktop-erw-c760b` (`b8ff78ca7c`) and `wip/handoff-desktop-erw-c760h` (`a20423c51d`), then removed | 60.58 GB |
| 06:28 | `erw-c995` 2.74 GB: its branch was one commit ahead of origin and three agent reports lay untracked (`docs/state/c995/agent/dac_agent.md`, `pellets_agent5.md`, `smr_agent2.md`). Committed, `held_public` on the files it would push (12 public files read, nothing new, exit 0), pushed to `wip/handoff-desktop-erw-c995` (`aca0f3311a`), then removed | 63.08 GB |
| 06:29 | The kept run folders thinned by the rule below: 7,091 files, 12.18 GB (old backtest outputs of chain 730, 7.46 GB; browser profiles of chain 740's stills, 3.0 GB; chain 805's, 1.16 GB). Chain 740's own documents (`probe`, `reads`, `eia`) were left whole and the folder was put at `runs/c740` in the main checkout, where the code's citations ("`runs/c740/probe/probe.csv` on lab-desktop") look for it | 72.88 GB |
| 06:30 | pip's cache (`pip cache purge`, 2,026 folders, 485 MB); four table copies of October in `runs/` itself that nothing cites (`s309_emissions_before.csv` 1.10 GB, `s376_node_basis_daily_before.csv`, `s376_ercot_node_prices_hourly_before.csv`, `s309_storage_before.csv`); nine empty folders beside the checkout | 73.92 GB |
| 06:31 | 259 browser profiles left under `runs/` by earlier chains' stills and films (1.87 GB; `runs/c1013/browser_plan2.tsv`; none of this night's chains') | 75.71 GB |

Each of the 48 was checked twice (`runs/c1013/wt_check.py`, then again by `runs/c1013/wt_remove.py` at the moment of removal): its head is held by a branch on origin, `git status` shows no changed path and no untracked path that git does not ignore, no stash entry was made on its branch, and no merge or rebase was in progress. Two of them (`erw-c840`, `erw-c970`) had `site/node_modules` as a junction into the main checkout's; each junction was unlinked first, and the main checkout's `site/node_modules` still holds its 333 entries. Their local branches were left in the repository.

### The rule used in `runs/`

A file of the main checkout's `runs/` went only if all four held: it sat in a chain's or session's own folder (`c<number>`, `s<number>`, `session<number>`, `chain_*`, `wt_saved`; not this night's chains, and not the folders the code reads: `refresh`, `archive_restore`, `snapshots`, `land_check`, `precheck`, `predict_cache`, `predict_out`, `license_reads`, the daily run's logs); it was last written before 16 December 2026; no tracked file of the code, the sources, the methods, the metadata or the queue, and no header of a table in `warehouse/output`, names it or a folder above it; and it was 64 KB or larger. Small old files (scripts, notes, logs: 1.52 GB) stay, because later chains run earlier chains' scripts by name.

### Kept, and why

- **27.33 GB of old run files that a tracked record cites.** The two largest: `runs/c760/spp_south_2018/raw` (11 GB) and `runs/c401/hub2018/raw` (11 GB) are the raw files of SPP's South and North hub prices from July 2018 to July 2023. The table `iso_hub_prices_history_2018` names the first in its header as its raw files, and `docs/methods/hub_prices_history_2018.md` names both. They are the only saved copy of what SPP answered. The rest are source documents the large-load tariff records name (`runs/c401/tariffs`, `runs/c501/ai/raw` and the like). **For Samuel:** 22 GB would be freed by deleting the two SPP captures; SPP's archive can be asked again, but the table's header would then name files that are gone.
- **19.9 GB moved from the removed worktrees to `runs/kept_c1013/<worktree>/`**: every folder of a worktree's `runs/` that held a file written on or after 16 December (the prompt's own line for `runs/`), or that a tracked file cites and the main checkout did not hold (`erw-w2-predict/runs/c730` 6.95 GB, `erw-w3/runs/c740` 3.11 GB, `erw-w2/runs/c805` 1.16 GB), and `erw-w2/runs/deep` (the deep hunt's run files of 19 November, the only copy). The old, uncited files inside these are still to be thinned by the same four-part rule.
- `runs/license_reads` (1.80 GB): the saved pages the license verdicts were read from.
- `erw_aside_c790`: the copies of the two held deals tables.
- **`erw-c940` (3.0 GB), and nothing of it pushed.** Its branch `wip/c940-large-load` has 1,140 commits on no remote, so by the prompt it may go only after a push. Both held-figures checks pass on a clean copy of its head, with the branch's own lists and again with main's lists of today (`runs/c1013/held_c940.log`, `held_c940_strict.log`: exit 0, nothing new). But those checks read the head's files, not the history, and the branch's own progress file says why it was never pushed: "C940-104 landed ... one commit from this branch's tree, so main's history holds none of Part E's internal files." A push of the branch would publish every earlier commit, the ones the landing desk refused among them. Beyond what landed, the head holds 18 lines in four files (two lines of `docs/state/progress_c940.md`, three test logs). **For Samuel:** say whether the worktree may go with its branch left in the local repository only.
- `erw-c975-code` (1.77 GB, 93,148 files, 22 December): not a git checkout; the thesis chain's working copies of its runs. Left.
- `donorgrids`, `w2-art`, `scv-private`, `erw-w3-work`, the `c906_*` files: not `erw-*` checkouts or not this chain's to judge.

## Part 2. The nightly run

- 06:03: the precheck passed (the machine is on duty for chain 1013), no freeze, the data lock and the build lock free, no other Claude session on the machine. Sessions 49300 to 49399: no report, prompt, branch or commit names one.
- 06:05: last night's run (30 December, started 18:21 UTC after GitHub's run released the lock, ended 01:27 UTC) was refused again by its push guard, on **one** test: `test_session707.Carbon.test_the_electrolyzer_gets_the_hourly_rate_where_held` ("unexpectedly None : caiso:TH_SP15_GEN-APND": the grid's hourly carbon intensity no longer covers 90 percent of the hours California's hub runs an electrolyzer). The three tests chain 1011 mended passed. Its push of the refused commit `449a39442b` to `wip/red-dm-2026-12-30` had also failed ("Failed to connect to github.com:443"), so the night's commit was on no branch; it was pushed there at 06:06 UTC as the guard meant it to be.
- 06:18: with 57.9 GB free, the nightly task was started by hand: `Start-ScheduledTask "ERW data machine daily"`, the same command the schedule runs (`warehouse/lock.py run --task 'data machine daily' --wait 240 -- bash warehouse/run_data_machine.sh`). Its first lines: "the data machine's daily run, 2026-12-31 (UTC), 06:18".

- 06:38: session 49302 (an agent, read-only in the main checkout) handed back why that one test failed (`runs/c1013/t707/report.md`). **The cause is not the drive.** `site/data/siting/carbon.json` holds, under `hourly`, each grid's hourly carbon intensity; a session built it by hand on 16 November (California's hours to 12 November) and no nightly step has written it since. The price window it must cover moves each night. On 30 December California's December became a whole month, the window became January to December 2026, and the file covered 4,266 of the 4,807 hours an electrolyzer runs there: 88.7 percent, under the 90 the tab asks, so the tab fell back to the annual rate and the test, rightly, failed. Tonight's run would have been refused on it again.
  - A second fault behind it: the table the file is built from, `carbon_intensity_hourly`, has stood still on this machine since 2 December (to 29 November). It was rebuilt here from the archive that day with more rows than GitHub's run writes; the sync calls a table with more rows and an older last hour "diverged" and leaves it, every night. Redivis's copy reaches 28 December. `dm_battery_carbon` reads the same file.
  - **The mend, on this branch (`4fc99b1ead`), lands with Part 3:** `siting_page.py --carbon-hourly` writes that one key from the table and refuses a table older than the file (it also carries every year from 2025 on: the years were fixed at 2025 and 2026 and would have failed again near 30 January 2027); two nightly steps, `dm_carbon_table` (this one table brought level with Redivis each night) and `dm_siting_carbon`, with the file in the nightly commit and test 707 as its group's test; five tests. The file itself is levelled here from this machine's table as it stands: California 4,402 of 4,807 hours, 91.6 percent, so the test passes on last night's page files (17 tests OK). `held_public` on `site/data/siting`: nothing new, exit 0. From the first night that runs the new steps the file follows the table to within about three days.
  - The running script is the one bash opened at 06:18, so tonight's run does not have the two new steps. Its commit passes test 707 only if this landing is on main before the run reaches its commit (the run pulls main first, and the levelled file comes with the pull). The regular 17:00 UTC run is the first with the new steps.
- Last night's other failed steps (none stops a commit): `dm_subba`: EIA's API answered HTTP 504 three times, that night only. `dm_seller_hybrid`, failing since 28 December: the full drive left two folders of empty California workbooks under `warehouse/raw/eia930_emissions` and the step took the newest file by name; it now passes over a file of no bytes (same commit, two tests). The week's download does not run again before Monday 4 January, because its marker `dm_weekly_2026-W53.done` was written though the step failed: until then the hybrid file is built from the workbook of 22 December. `dm_test_hybrid` failed only because its step had.
- **The forecasts of the refused nights are not entered in the ledger.** The ledger's rule (`docs/methods/predict.md` lines 102 and 290 to 296; `warehouse/predict/run.py` lines 12 to 14): "every forecast as made on its day, appended and never rewritten"; a past day drawn from the ledger "is the one a reader saw"; tomorrow's forecast is appended "only if the ledger holds no forecast for that place and day". The only way in is the run's own append on the day; these never reached main, no reader saw them, and nothing in the rule lets a session add a day that is over. **For Samuel:** 738 place-day forecasts (17,708 hourly rows) for target days 27 to 31 December are on `wip/red-dm-2026-12-26` to `-30` and not in main's ledgers: demand 314 place-days, wind and solar 374, price 30, price hubs 20. The list, 25 lines by ledger, branch and target day, is `runs/c1013/t707/forecasts_not_on_main.csv` on lab-desktop and in the report beside it. Every one was made before its target day, and four of the five nights are in the archive with their vintage, should you rule that they count.
- Two things session 49302 found and this chain did not mend: ERCOT's hub average lacks day-ahead prices for 7 and 8 November 2026, so its twelve-month window on the All grids tab stays at November 2025 to October 2026; and the sync's "diverged" rule may be holding other tables still the same way (`scripts/sync.py --check` over every table would list them).

## Part 3. What the merge brought

Not started.

## Choices made without a person

- The 120 GB mark was read as the point to stop at, not as a quota to meet by any means: a file that a tracked record cites as its source was kept though the prompt's date rule allowed it to go.
- Free space is given in Windows' GB, as chain 1011's file did.
- A worktree's run folders written since 16 December were moved into the main checkout's `runs/kept_c1013` before the worktree was removed. The prompt lets a qualifying worktree go whole; its own line for `runs/` keeps what was written since 16 December, and the two were read together.
- The refused commit of 30 December was pushed to its `wip/red-dm` branch by hand, without a `held_public` run of this chain's own: it is the nightly run's commit, the run's own `held_public` step had passed on it, and the push is the one the guard itself makes.
- The nightly run was started through its scheduled task and not by typing its command, so that it runs exactly as it does each night and outside this window's memory guard.
