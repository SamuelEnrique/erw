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

## Taken over

- None: no resume file of chains 800 or 805 was left in `queue/next` on 10 December.
