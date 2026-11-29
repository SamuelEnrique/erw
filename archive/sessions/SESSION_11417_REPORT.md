# Session 11417 report (chain 770, part E, the old laptop, 28 November 2026)

Asked: Part E's third bullet again, for what landed after session 11412's read: gate 3 (`e3dad43b7`, 16:47 UTC). Each page whose files changed, re-read for what changed; rows 144 to 149 of `docs/state/landing_request_oldlaptop.md` checked as landed; a dated section at the foot of `docs/reviews/changed-since-audit-2026-11-28.md` and one "(gate 3)" bullet in its "In short". The All grids regions section left out (audited at its gate head).

Read on `origin/main` at `a58515f77`, 17:13 to about 17:50 UTC. Worktree `../erw-c770-x`. Free disk 47 GB.

## What landed after `8965d8b93`

- One landing, gate 3, and after it only notes and progress files. Gate 3 brought: chain 780's regions section and six mends (the back button, the Grid tool's note, chart labels, bar figures, the bar chart on a phone); chain 730's forecast files of version 9 (52 wind and solar entries, `shown_for`, `long_ahead.json`, note section 30); the desk's own fixes (test 1116, the board builder carrying spreads, plain run reasons, the nightly metadata merge); the old laptop's rows 144 to 149.
- **Not landed, though the prompt named it:** the dates under `/supply`'s storage charts (the portable laptop's row 75, `ada0c9604`, still requested).
- The regions section's files on main equal the audited head `803a4501f`.

## Results

- The arithmetic of what changed is right: section 30's 301 of 320 place-horizons, its 19 misses and every median to the digit; the hubs' `shown_for` equals the page's own rule at 11 of 11 hubs; no place changed the wind and solar entry it shows; the board's file holds no held grid's figure (test 1116's new reading is true).
- Shared charts drawn with the site's own code at 760 px, before and after: twelve years all written both times; the read's grouped bars, same figures at the same places; the policy monitor's sectors, 12 names before, 6 after.
- No held or paused grid's figure entered outside the section.
- Rows 144 to 149: all landed as requested (heads are ancestors of main, every added line on main, 21 test files 54 passed, 3 skipped). Rows 148 and 149 are in the builder: on the page at the next board build (`board.json` on main built 03:44 UTC).

## Findings and branches (each pushed)

| n | Branch, head | Kind | What |
|---|---|---|---|
| 60 | `wip/audit-changed-60` `0ffcbdf8d` | words, for landing (the desktop's note) | Section 30 of `docs/methods/predict.md` said four places start late; `long_ahead.json` has seven (the Southwest, TEPC and HST by days) |
| 61 | `wip/audit-changed-61` `66cf4222c` | test only, for Samuel | AVRN, GRID and GWA (generation-only, Northwest) are in `wind_solar.json` "shown beside the region's own entry", but `windSolarFor` shows one entry a place: drawn nowhere |
| 62 | `wip/audit-changed-62` `ec2626ab4` | test only, structure | Row 71's label rule thins a whole names axis once two names clash: the policy monitor's sector chart writes 6 of 12 names at 760 px |

The audit section and this report: `wip/audit-changed-doc-2`. Evidence: `docs/reviews/changed-since-audit-2026-11-28/gate3/`.

## Rows for the main session

- Landing: `wip/audit-changed-60` `0ffcbdf8d`, words only (`docs/methods/predict.md` section 30, the desktop's note; its test's words part fails on main; the 10 test files reading the note pass, 81 passed, 4 skipped). Documents: `wip/audit-changed-doc-2` (this section, report, evidence).
- For Samuel (one line): draw the three generation-only wind and solar entries on the Northwest's view of `/forecast`? Default "left as it is" (in the file, drawn nowhere); effect: three wind lines and one solar line added to that view (mean 254.6, 213.6, 34.4 MW of wind and 31.4 of solar), no figure of the Northwest's own moves.
- Rows for other machines: finding 61 for the personal laptop (the page) and the desktop (the file's words, if left as it is); finding 62 for the portable laptop (row 71's mend).
- Data request (the desktop): is the three authorities' wind and solar inside `eia930_region_fuel_hourly`'s Northwest total? It decides whether drawing them adds output or repeats it.

## Slips and notes

- None of the hard rules slipped: no model call, no heredoc or one-liner, no build or browser, no table or lock, no shared file edited, no push but `wip/`.
- Two temporary copies of 8965d8b93's chart components were placed under `site/components/` for the before drawing and removed; never committed. The `site/node_modules` junction was removed with `rmdir`.
- Test 62's docstring points to the drawing script by its `runs/` path; the copy that is in git is in the evidence folder.
- Not done: the longer backtest's replication (memory); each chart page drawn whole.
