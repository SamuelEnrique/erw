# Chain 830, the portable laptop: the difference counted, the Friday walk, a reader's own file (note)

Energy Research Warehouse (ERW). Kept current; newest state first. Session 15400. First commit 08:29 UTC on 10 December 2026 (00:29 PST). Step by step: `docs/state/progress_c830.md`. For Samuel in plain bullets: `docs/reviews/accelerator-2026-12-10/portable.md`.

## Where it stands (09:19 UTC)

- **Part A: done** (session 15400), with one correction at 08:47 UTC (`1ba2a950a`: the released Redivis version v1.0 holds one starter table).
- **Part B (session 15402): the walk on main is done and written.** Fault rows FW1 to FW7 (`docs/state/landing_request_window1.md`) and FV1 to FV4 (`landing_request_window2.md`), `5f3480c68`. `docs/reviews/accelerator-2026-12-10/friday.md` holds the path. **Left:** (1) build and serve the look worktree `C:\Users\lossa\Documents\erw-look` (detached at `origin/wip/c820d-carbon` merged with main, local only, never pushed) with `runs\c780\build.ps1 -Mode build -Who c830 -Port 3780 -Checkout C:\Users\lossa\Documents\erw-look` when 2 GB is free, and read the CO2 row; (2) walk Ask's own controls (empty question, the failure with no model key, `/ask/ercot`) with `runs\c830\walk_ask.mjs`; (3) the battery tab's width at 1440 and 1920 px; (4) fill steps 4 and 5 of `friday.md` when window 1 pushes the Decisions page and window 2 `/internal/research`; (5) read `friday.md` again at the end of the night against what has landed and mark the mended faults in `portable.md`.
- **Part C (session 15401): the code is on `wip/c830-own-file`, head `1a7f4e7f2`** (worktree `C:\Users\lossa\Documents\erw-c830-pkg`): `package/src/erw/ownfile.py`, `package/tests/test_ownfile.py` (43 pass), the README's worked example. **Left:** the whole suite in the worktree (`runs\c830\wt_unittest.ps1 suite --suite`, with no build or server running and nothing written into the worktree meanwhile), then the row for window 1.
- **Part D (session 15403): the count beside Electricity Maps and EIA's Hourly Electric Grid Monitor is done** (09:26 UTC): `build_difference_more.py`, `difference_more.csv`, `difference_more_totals.md`, and section 7 of `difference.md`. The pages are in `runs/c830/pages/` (ids E0 to E8 and H0 to H9 in `log.tsv`; H5 and H8 are a mistyped and a redirected address and are cited nowhere; the Monitor's About text is H7, found through its script H6, which holds EIA's own public key for its page: never copied, never used). **Left of part D:** the second read of `friday.md` as an investor with ten minutes who asks who pays; rows from windows 1 and 2 that name this laptop (none found as of 09:15 UTC).
- Never pressed on a local build: Thesis Builder's Run and Research's question box (a queued run could be taken up by another machine and spend there). The build holds no model key.

## Where it stood (08:45 UTC)

- **Start: done.** File 830 taken, resume file `queue/next/831-resume-chain-830.md`, progress file. This folder was a detached HEAD 334 commits behind main; it was fast-forwarded, nothing of its own lost.
- **Part A: done.** `docs/reviews/accelerator-2026-12-10/difference.csv` (601 public tables beside PUDL and Grid Status), `build_difference.py` (writes and recounts), `difference_totals.md`, `difference.md` (the one screen), and sections 3a, 3b and 3c of `docs/positioning.md`.
- **Part B: not started.** Free memory was 1.2 GB at the start; a build needs 2 GB.
- **Part C, part D: not started.**

## What a later session needs to know

- This folder is a detached HEAD on main's line; commits are pushed with `runs/c830/save.ps1` (commit the named paths, merge origin/main, push HEAD to main; never a force). The folder `runs/` is not in git: the two scripts are rewritten in a minute if lost.
- The copies of the pages read are in `runs/c830/pages/` on this laptop only, with `log.tsv` (time, id, status, bytes, hash, address).
- `scripts/check_positioning.py` exits 1 on main for two reasons older than this chain; its output is the same before and after tonight's edit of `docs/positioning.md`.
- Two untracked files of 4 December in `docs/reviews/scv-2026-12-04/` (`first-visit.md`, `first-visit/`) are not this chain's and were left.
- No model API was called. No file of `scripts/scv_freeze.py files` was changed. No table was written.
