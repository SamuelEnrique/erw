# Chain 1013: the drive, the nightly run, and what chain 1011's merge brought

lab-desktop, one window, the only one that lands. Sessions 49300 on. Branch `wip/c1013-drive`, worktree `erw-c1013`. Model spend USD 0.
Samuel's word of 30 December 2026, 21:50 Pacific: free the desktop's drive, get the nightly data run landing again, and take off main what chain 1011's merge brought that should not be there. Ends at 13:00 UTC on 31 December.

**If this window stops here (written 31 December, 06:25 UTC):** Part 1 is partly done: drive C went from 4.39 GB free to 54.6 GB (48 worktrees removed, 34 GB of old run files deleted; the list is below). Still to do in Part 1: the eight worktrees with work not on origin (push each to `wip/handoff-desktop-<name>` after `held_public`, then remove), npm's and pip's caches, and the kept folders under `runs/kept_c1013`. **Part 2: the data machine's nightly task was started by hand at 06:18 UTC** (`Start-ScheduledTask "ERW data machine daily"`; its log is `runs/data_machine_daily.out`, last night's took seven hours). If it is still running, leave it; it holds the data lock. If its last lines say "push to main refused", read which tests failed: last night's one failure was `test_session707.Carbon.test_the_electrolyzer_gets_the_hourly_rate_where_held` (California's hub), not yet traced. Part 3 is not started: nothing of chain 985's drafts has been taken off main.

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

**What this means for the 120 GB mark:** everything the chain may delete, taken whole, is about 130 GB by its files; the three folders it may not touch (`warehouse/raw`, `warehouse/archive`, `warehouse/output`) are 233 GB of the 410. The mark is reached only by deleting things that tracked records point to (see "Kept, and why").

### Removed

| When (UTC) | What | Free after |
|---|---|---|
| 06:02 | Before anything | 4.39 GB |
| 06:12 | 6,666 files of the main checkout's `runs/`, 34.06 GB by their sizes, from 249 chain and session folders (`runs/c1013/runs_plan.tsv` names each file; the largest shares: `s373_before` 4.03 GB, `c760/spp_south_back` and trials 3.70, `c501` 3.37, `c215` 0.79, `s549` 0.78, `c701` 0.78, `s452_before` 0.74, `c119` 0.69). The rule a file had to meet is under "The rule used in `runs/`" | 32.81 GB |
| 06:17 | 48 worktrees with `git worktree remove`, then `git worktree prune` (`runs/c1013/wt_go.out` has each one's head, size and free space after): `erw-w2` 8.40 GB, `erw-w2-predict` 7.56, `erw-w3` 4.67, `erw-c997` 4.62, `erw-c970b` 3.37, `erw-c970` 3.13, `erw-c998` 3.03, `erw-c996` 2.71, `erw-c980` 2.19, `erw-c810` 2.17, `erw-c975` 1.89, `erw-w4` 1.35, `erw-c900n` 0.57, `erw-c840` 0.53, `erw-w2-docs` 0.30, `erw-c870-docs` 0.28, `erw-posts` 0.13, `erw-c925f` 0.11, and thirty under 0.1 GB each (`erw-c760m`, `erw-c790x`, `erw-c800-b3`, `erw-c800-gate`, `erw-c810m`, `erw-c820a`, `erw-land4` to `erw-land8`, the eight `erw-s141*`, `erw-w-9901`, `erw-w2-ask`, `erw-w2-c906`, `erw-w2-links`, `erw-w2-tsite`, `erw-w2d`, `erw-w2h`, `erw-w2q`, `erw-w3-4100`, `erw-w3-chk`, `erw-w3-row`). 19.9 GB of their run folders were moved, not deleted (below) | 57.92 GB |
| 06:20 | This chain's own worktree checked out (3.3 GB) | 54.59 GB |

Each of the 48 was checked twice (`runs/c1013/wt_check.py`, then again by `runs/c1013/wt_remove.py` at the moment of removal): its head is held by a branch on origin, `git status` shows no changed path and no untracked path that git does not ignore, no stash entry was made on its branch, and no merge or rebase was in progress. Two of them (`erw-c840`, `erw-c970`) had `site/node_modules` as a junction into the main checkout's; each junction was unlinked first, and the main checkout's `site/node_modules` still holds its 333 entries. Their local branches were left in the repository.

### The rule used in `runs/`

A file of the main checkout's `runs/` went only if all four held: it sat in a chain's or session's own folder (`c<number>`, `s<number>`, `session<number>`, `chain_*`, `wt_saved`; not this night's chains, and not the folders the code reads: `refresh`, `archive_restore`, `snapshots`, `land_check`, `precheck`, `predict_cache`, `predict_out`, `license_reads`, the daily run's logs); it was last written before 16 December 2026; no tracked file of the code, the sources, the methods, the metadata or the queue, and no header of a table in `warehouse/output`, names it or a folder above it; and it was 64 KB or larger. Small old files (scripts, notes, logs: 1.52 GB) stay, because later chains run earlier chains' scripts by name.

### Kept, and why

- **27.33 GB of old run files that a tracked record cites.** The two largest: `runs/c760/spp_south_2018/raw` (11 GB) and `runs/c401/hub2018/raw` (11 GB) are the raw files of SPP's South and North hub prices from July 2018 to July 2023. The table `iso_hub_prices_history_2018` names the first in its header as its raw files, and `docs/methods/hub_prices_history_2018.md` names both. They are the only saved copy of what SPP answered. The rest are source documents the large-load tariff records name (`runs/c401/tariffs`, `runs/c501/ai/raw` and the like). **For Samuel:** 22 GB would be freed by deleting the two SPP captures; SPP's archive can be asked again, but the table's header would then name files that are gone.
- **19.9 GB moved from the removed worktrees to `runs/kept_c1013/<worktree>/`**: every folder of a worktree's `runs/` that held a file written on or after 16 December (the prompt's own line for `runs/`), or that a tracked file cites and the main checkout did not hold (`erw-w2-predict/runs/c730` 6.95 GB, `erw-w3/runs/c740` 3.11 GB, `erw-w2/runs/c805` 1.16 GB), and `erw-w2/runs/deep` (the deep hunt's run files of 19 November, the only copy). The old, uncited files inside these are still to be thinned by the same four-part rule.
- `runs/license_reads` (1.80 GB): the saved pages the license verdicts were read from.
- `erw_aside_c790`: the copies of the two held deals tables.
- `donorgrids`, `w2-art`, `scv-private`, `erw-w3-work`, the `c906_*` files: not `erw-*` checkouts or not this chain's to judge.

## Part 2. The nightly run

- 06:03: the precheck passed (the machine is on duty for chain 1013), no freeze, the data lock and the build lock free, no other Claude session on the machine. Sessions 49300 to 49399: no report, prompt, branch or commit names one.
- 06:05: last night's run (30 December, started 18:21 UTC after GitHub's run released the lock, ended 01:27 UTC) was refused again by its push guard, on **one** test: `test_session707.Carbon.test_the_electrolyzer_gets_the_hourly_rate_where_held` ("unexpectedly None : caiso:TH_SP15_GEN-APND": the grid's hourly carbon intensity no longer covers 90 percent of the hours California's hub runs an electrolyzer). The three tests chain 1011 mended passed. Its push of the refused commit `449a39442b` to `wip/red-dm-2026-12-30` had also failed ("Failed to connect to github.com:443"), so the night's commit was on no branch; it was pushed there at 06:06 UTC as the guard meant it to be.
- 06:18: with 57.9 GB free, the nightly task was started by hand: `Start-ScheduledTask "ERW data machine daily"`, the same command the schedule runs (`warehouse/lock.py run --task 'data machine daily' --wait 240 -- bash warehouse/run_data_machine.sh`). Its first lines: "the data machine's daily run, 2026-12-31 (UTC), 06:18".

## Part 3. What the merge brought

Not started.

## Choices made without a person

- The 120 GB mark was read as the point to stop at, not as a quota to meet by any means: a file that a tracked record cites as its source was kept though the prompt's date rule allowed it to go.
- Free space is given in Windows' GB, as chain 1011's file did.
- A worktree's run folders written since 16 December were moved into the main checkout's `runs/kept_c1013` before the worktree was removed. The prompt lets a qualifying worktree go whole; its own line for `runs/` keeps what was written since 16 December, and the two were read together.
- The refused commit of 30 December was pushed to its `wip/red-dm` branch by hand, without a `held_public` run of this chain's own: it is the nightly run's commit, the run's own `held_public` step had passed on it, and the push is the one the guard itself makes.
- The nightly run was started through its scheduled task and not by typing its command, so that it runs exactly as it does each night and outside this window's memory guard.
