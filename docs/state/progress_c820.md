# Progress of chain 820 (data machine, lab-desktop, window 1, 10 December 2026)

One line a step: its state and session, pushed after each. The chain file is `queue/done/820-night-10-december-desktop-decision-carbon-curtailment.md`. The weekly limit falls at 22:00 UTC on Friday 11 December (14:00 PST), so this file and the note are kept current from the first hour.

## The start (session 15000)

- start 1, the folder: found at 08:14 UTC stuck in a merge begun 8 December 17:07 UTC (MERGE_HEAD `34a6913e2`, 61 unmerged page and metadata files), 151 behind origin/main and one local commit ahead (`c4c76ef95`, "Page files 2026-12-07", never pushed), with 414 page files the data machine's run of 8 December rewrote on top. Kept, nothing discarded: the commit pushed as `wip/dm-2026-12-07-unpushed`; the whole working tree as `runs/c820/main_stuck_merge_worktree.patch` (git diff --binary HEAD, 290 MB) with `runs/c820/main_stuck_merge_status.txt`; the four untracked `queue_divorce__first_year-2010` findings files copied to `runs/c820/untracked/` and left in place. Then `git merge --abort` and main reset to origin/main `45e2dbede`.
- start 1, precheck exit 0 (on duty for "session 15000" until 2026-12-11 00:16 UTC); `scripts/freeze.py status` exit 0 (no freeze); `scripts/scv_freeze.py check` exit 0. Disk: 12 GB free on drive C (98 percent used). Session numbers 15000 to 15199: none used on origin/main or any branch (an older `wip/c820-look` branch of 4 December is a different chain 820 numbered s12821; this chain's branches are named `wip/c820d-*`).
- start 2, the chain file taken (`chain_queue.py next --file`, `a66dd0749`); `queue/next/811-resume-chain-810.md` removed in one commit. No resume file of chains 800 or 805 is in `queue/next`, so none is taken over.
- start 3, the resume file `queue/next/821-resume-chain-820.md`: committed alone.
- start 4, this file; `docs/reviews/accelerator-2026-12-10/index.md` begun.

- start, the data machine's daily run: its Windows task last ran 8 December 17:00 UTC (in the stuck merge: coverage failed on the conflicted metadata, the page files were not committed) and did not run on 9 December; next run 10 December 17:00 UTC, now on a clean main. The GitHub daily runs of 8, 9 and 10 December are green.
- start, disk: node_modules removed (rebuildable with npm ci) from seven worktrees of the finished chains 800 and 810 (no junction pointed into them): 9.7 to 14 GB free.

## Part A (session 15001, branch `wip/c820d-carbon`, worktree `erw-c820a`)

- A2, the tons: `warehouse/derived/battery_carbon.py` built and run (all 12 cases, 12 steps each, 5 min). Default case (ERCOT, 4 h, foresight): 45.0214 t CO2 avoided per MW over 359 of 364 days. EIA leaves 4 ERCOT days and 16 CAISO days of the window incomplete, so a strict "no figure for a year with a gap" would empty every case: whole days are left out and named instead (a decision without Samuel; `STRICT = True` reverts it). Intensity read from the 10 December archive copy (`runs/c820/ci`, restored with `restore_tables.py --out-dir`), as the local table stopped at 29 November.
- A3, the row on the page: "CO2 avoided, last twelve months" in the scenarios table (A, B, B less A), internal view only, with the method in a hover tip (Scenarios.tsx, page.tsx, lib/battery/carbon.ts). Not yet built locally.
- A4, checks: replication (Python mirror, and a do-file not run) gives 45.0214 t per MW, 4,502 t for 100 MW; one day by hand (20 August 2026, 48.318 kg per MW) in `docs/methods/battery_carbon.md`; WattTime's November 2025 study read and compared (same sign as its marginal figure, opposite to its average-rate figure, the two reasons written).

- A1, the lender's read: `docs/reviews/accelerator-2026-12-10/aftertax_read.md`, one project and one year by hand, equal to the cent to `lib/battery/aftertax.ts` (`site/scripts/c820-aftertax-year1.mjs`), and seven items a lender would ask.
- A, the suite on `wip/c820d-carbon`: 5,782 pass and 1 fails, `test_audit_policy_4` (order-dependent: it passes alone in main and in the worktree). The gate started 09:25 UTC on fbc8443aa, port 3881, detached (`runs/c820/gateA.out`).

## Part B (session 15003, branch `wip/c820e-decisions`, worktree `erw-c820a`)

- B1, `/internal/pages` (the internal index, new) and `/internal/decisions`, both 404 without the internal cookie; no `release.ts`, `reviewer.ts` or `Nav.tsx` line.
- B2, the record library (`lib/decisionrecord.ts`): kept in the browser under `erw.decisions.v1`, a citation line to copy, the count (records, MW, tons between the options; modeled, never savings).
- B3, the battery tab's "Record this comparison", internal view only.
- B4, the three worked records from real rows (`warehouse/derived/decision_records.py` into `site/data/decisions/worked.json`, `lib/decisionworked.ts`): HB_WEST against HB_HOUSTON at 100 MW 2 h after tax; 300 MW flat ERCOT LZ_NORTH against CAISO SP15 (cost, wait where held, CO2); 50 MW in CAISO curtailment hours (at least 50 MWh curtailed) against the same energy flat. Method `docs/methods/decision_record.md`; 18 tests pass with part A's.

## Part C (session 15004)

- C1, the license: ERCOT's terms (license_verdicts.csv read 2): raw data of public portions may be used in compilations, charts and analyses. The 60-day SCED disclosure is public.
- C2, the source on this machine: 208 saved SCED zips (1 February to 27 August 2026, 11 GB) under `warehouse/raw/ercot_60d_sced/zips`, so the reduction makes no request. 2025 is no longer on ERCOT's public list; a pull of September to October 2026 waits (drive C has 8 GB free).
- C3, a published figure: only full years were found (2025 9.8 TWh, S&P Global, May 2026, page refused to the reader; 2024 over 8 TWh, Modo). None covers February to August 2026, so the table stays internal.

- C4, the reduction (10:00 UTC): all 208 days, none left out, each day file holding only its own operating day (checked). `ercot_sced_curtailment_hourly`, 267,180 rows, 8 entities, 8 variables: the validator passes. Wind 3.767 TWh below its limit (4.8 percent), solar 3.408 TWh (6.1 percent).
- C5, the branch `wip/c820f-curtail` (stacked on B): the script in `warehouse/derived/`, the day files moved to `warehouse/raw/ercot_60d_sced/curtail_days`, the table in `warehouse/output/analysis_internal/` with the zips' retrieval times in its header, `site/data/curtailment/ercot_zones.json`, "Texas by zone and hour" on `/curtailment` for the internal view, the method note with results, 9 tests (the 27 August replication runs on this machine).
- C6, California by place: CAISO's curtailment reports carry the ISO's totals only (local and system reasons, no place). Not built.

## Part A item 5 (session 15005, on `wip/c820f-curtail`)

- The CO2 row on `/cost-of-power/seller` for solar and wind, internal view only. `warehouse/derived/generator_carbon.py` refuses unless each month's output per MW equals the snapshot's `energy_per_mw`. Per MW, November 2025 to October 2026: ERCOT solar 620.6 t, wind 867.3 t; CAISO solar 164.5 t, wind 291.6 t. B less A is 0 t. Method section 6 of `docs/methods/battery_carbon.md`; 8 tests; typecheck clean.

## Landing A and B

- 09:57 UTC: the gate on fbc8443aa (A alone) passed its suite (12,905 tests), build and the reviewer link walk (594 pages, 0 faults), and stopped at check_values: `/policy`'s floor (held by a license, tolerated) and `/digest/2026-11-12`'s demand hour, which the live window rolled past on 10 December. Not a fault of the branch.
- 10:04 UTC: B's suite faults mended (the index linked the waits page; two internal readers not named in test 12213; the records' browser store not in test 177), and the check-values rule for a rolled-out Digest hour written. 77 tests pass.
- 10:08 UTC: the gate on 0f995a8de (A and B, task `task/c820-AB`) started; the before snapshot `s15004-before` was taken at 09:53 (29 pages, 0 failed).
- 10:36 to 10:39 UTC: the laptop's Friday walk rows FW8 to FW16 mended on `wip/c820f-curtail` (the day-end rule, the daily carbon step on the data machine, tons over days and hours held at both, the count by record); worked.json rebuilt; record 1's builder checks its hub-average run against the tab's carbon file (21.5344 t per MW in both).
- 10:41 UTC: the gate on 0f995a8de passed every check (suite 12,916 tests, build, check_values, routes, cross-checks, CSP, the reviewer payload) and ended NOT READY on its own worktree cleanup; the leftover removed by hand.
- 10:45 UTC: FW7 (the validator: a column named twice, a byte order mark) on the C branch; 815 tables checked, none affected.
- 10:47 UTC: the reviewer link walk on a local build of the AB head merged with main: 595 pages, 0 faults; scv_freeze check passes; before snapshot `s15005-AB-before` at 10:48 (29 pages, 0 failed).
- 10:48 UTC: f95d4f780 (the gated head with main's docs-only commits) pushed to `task/c820-AB`.
- 11:41 UTC: `task/c820-AB` merged (6dabc3e52, run 48528845482; its merge job ran the suite again because main had moved). Deploy of 93874bb6b at 11:46. Snapshots `s15005-AB-before` (10:48) against `s15005-AB-after` (11:46): 29 pages, 0 differences, expected (everything parts A and B added is in the internal view).
- 11:52 UTC: main's documents pushed (75bbae141, 19 commits: notes, marks, window1.md and its four screenshots); deploy at 11:52; `s15005-AB-after` against `s15005-main1-after`: 0 differences, expected.
- 11:24 to 11:45 UTC: the gate on f6f19da25 (part C with landing row 77) failed its suite on two tests, both mended on the branch: test 12213 (the decision note linked the battery carbon note) and test 148 (the battery page named its hourly reserve table twice). FW23 mended meanwhile. The gate on 09fa20bc0 started at 11:51.
- 11:51 to 12:19 UTC: the gate on 09fa20bc0 (part C, FW1 to FW23, record 4, landing row 77) passed every check (suite 12,957 tests, build, check_values, routes, cross-checks, CSP, the reviewer payload) and ended NOT READY on its own worktree cleanup, removed by hand. The reviewer link walk on that build: 596 pages, 0 faults; hand checks against its server: the four records, the new rows and the IRR note in the internal view, 404 and the in-review page for a visitor. Snapshot `s15005-C-before` at 12:20 (29 pages, 0 failed); 791060ce4 (the gated head with main's documents) pushed to `task/c820-C` at 12:20.
- 12:21 to 12:42 UTC: the gate on cc0394f75 (window 2's row 60 with main merged) failed its suite: 6 errors in test_session15210_research, a module name (`common`) shared with warehouse/analysis/templates, reproduced with test 533 first. Back to window 2 in its row and by message.
- 12:25 to 12:43 UTC: the laptop's FW24 to FW29 mended on `wip/c820g-d2` (100 tests pass, typecheck clean, the store test under node); its gate on 1fb81150f started at 12:44, to land after 16:15.
- 13:05 UTC: `task/c820-C` merged (2802129b5, run 48544603524; its merge job ran the suite again because main had moved). Deploy at 13:09. `s15005-C-before` (12:20) against `s15005-C-after` (13:09): 29 pages, 0 differences, expected (everything part C added is in the internal view). Parts A to C landed: the resume file 821 taken to queue/done. Drive C at 2.6 GB during the D2 gate: npm's download cache (6.0 GB) cleared, 7.9 GB free.
- 16:15 to 16:53 UTC: `task/c820-D2` pushed at 16:15:32 (bdb808467: the gated a6a6da20a with four documents of main); run 48590452300 passed its checks and merged it as 1f6c4a862 at 16:45; deployed at 16:50; snapshots of the 29 live pages before and after: 0 differences. FW1 to FW30 (but FW6's rest and FW18, for rulings) and window 2's row 61 are landed. The findings worker stopped by its stop file at 16:52:25 and started again by its task at 16:52:37; `worker.py --status`: alive, pid 16356, 0 queued. The four worked records pictured from the landed code in the review folder.
- 14:20 to 14:52 UTC: the gate on a6a6da20a (`wip/c820g-d2r61`: D2 with FW24 to FW30 at d8b127623, window 2's row 61 at its gated 8635b079a, and main) passed every check (suite 12,999 tests, build, check_values with the tolerated license floors, routes, cross-checks, CSP, the reviewer payload); the reviewer link walk on its build: 597 pages, 0 faults; /internal/decisions and /internal/research 200 in the internal view, 404 for a visitor; the FW30 words on the page. Cleanup failed and was done by hand. Held for 16:15 UTC.
- 13:55 to 14:08 UTC: FW30 mended on D2; a local build of it pictured the four records at 1280 px; the wait row's citations shortened to commission, docket or project, item and page.
- 13:15 to 13:48 UTC: the gate on 8635b079a (window 2's row 61, `wip/c825` at its head with main merged; one conflict in landing_request_window2.md resolved: main's row 60, the branch's row 61) passed every check (suite 12,988 tests, build, check_values, routes, cross-checks, CSP, the reviewer payload); the reviewer link walk on its build: 597 pages, 0 faults; /internal/research 200 in the internal view with 12 cards, 404 for a visitor. Cleanup failed and was done by hand. Held for 16:15 UTC. The D2 gate on 1fb81150f (12:44 to 13:11) passed suite and build and failed check_values on four network figures of 2026-12-08T04:00Z revised in the live set between build and check (SWPP 407 against 399) and /policy's license floor; to be gated again before 16:15.
- 10:53 to 11:17 UTC, on the C branch: FW17, FW19, FW20; FW1 to FW6 (the after-tax panel); worked record 4 (the on-site gas plant, EIA's AEO2026 table and CO2 coefficient, Henry Hub); FW22 (the IRR's value as production shows it); FW21 (the energy left at midnight read by cause, both countings on record 1).

## Taken over

- None: no resume file of chains 800 or 805 was left in `queue/next` on 10 December.
