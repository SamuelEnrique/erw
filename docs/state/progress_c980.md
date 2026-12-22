# Chain 980 progress: the Christmas map, then large load

Energy Research Warehouse (ERW). lab-desktop, window 3, sessions 32000 to 32999. Branch `wip/c980-map-load` only, worktree
`erw-c980`, cut from origin/main at `528176c9d`. Started 21:37 UTC, 21 December 2026; unattended. Model spend USD 0: readers
are subagents of this session. This window lands nothing: each finished part is a row in
`docs/state/landing_request_window1.md` on this branch. No npm install and no site build here.

**If this window stops here:** take the worktree `erw-c980` (or make it again from `origin/wip/c980-map-load`) and go on
with the first part below not marked done. **Samuel's Christmas pick comes first**: look for it on
`docs/reviews/review-2026-12-22-christmas.md` (this branch and main) or in a message; then the 10-second film (motion from the
first frame), square and 9:16, and a thumbnail. Parts A to H, J and K are done; the film (I) waits. After Samuel's numbers on `docs/reviews/review-2026-12-22-findings.md`, the approved findings
still need their entries in `site/data/findings/daily/findings.json`, which no part of the brief asks for yet.

| Part | State |
|---|---|
| A. The Christmas map | done; replaced by A2 |
| A2. Christmas again, four readings | stills and page done (C980-4); the film waits for Samuel's pick of 1, 2 or 3 |
| B. Large load, rulings Q1 and Q2 | done: Q1 is landing row C980-2; Q2, Duke's terms forbid it, not read |
| C. The skeptical read of the large-load table | done: 18 rows mended, one added, written under the data lock at 22:13 UTC |
| D. The 19 parents that name no figure | done: seven have a public figure |
| E. What "where can a gigawatt go" needs | done: in landing row C980-2 |
| F. The benchmark, 150 questions, `docs/benchmark/` | done (C980-5): 150 keys, all agreed by a second reader; no model asked |
| G. The ERW connector, `connector/` | first version done (C980-6): four tools, 16 tests, ten benchmark questions answered |
| H. Twelve January posts, `docs/reviews/review-2026-12-22-posts.md` | done (C980-7): twelve stills, seven rounds of readers; six are advised, six are reserves |
| I. The Christmas film | waits for Samuel's pick of 1, 2 or 3 on `docs/reviews/review-2026-12-22-christmas.md`; not there at 21:59 UTC, 22 December |
| J. Findings for the Research page, `docs/reviews/review-2026-12-22-findings.md` | done (C980-8): thirty ranked, each with its still; sixteen are advised; waits for Samuel's numbers |
| K. The benchmark's hostile reader | done (C980-9): twenty charged, five dropped, fifteen mended; 145 questions stand |

## State, newest first

- Session 32009, part K, 22 December: two hostile readers (grid, statistics) charged twenty questions; `docs/benchmark/third_reader.csv`
  has each charge and what was done. A blind reader then worked the 23 reworded questions and all 23 agreed. The first page given to
  the hostile readers stopped at question 21 by a fault in my script; both read the full set afterwards. The live rows the keys were
  worked from are in `runs/c980/bench/` (not in git); `build.py --pull <folder>` makes them again.
- Session 32008, part J, 22 December: 42 questions, 37 candidates, thirty kept. Everything is in `docs/state/c980/findings/`. Order of the scripts:
  `figures.py`, `objections.py`, the second route (`check.sh`, `check_rows.py`, `check_objections.py`), `words.py`, `still.sh`, `page.py`.
  Eleven readings by fresh readers and markers (`marks.py`). Two findings changed when their hardest objection was worked: the power bill and the wind states.

- Session 32007, part H, 22 December: `docs/reviews/review-2026-12-22-posts.md`. Showing readers the finished pictures, not only
  the titles, found faults the titles hid: two overlapping coal maps, equal percentages in different colors, parts that did not
  add up. Dropped after reading: CO2 (true for 2024, about 37% by my estimate in 2025), solar homes (undercounts Texas), China's
  coal. Scripts, titles and the readers' answers: `docs/state/c980/january/`.

- Session 32005, part A2, 22 December: `docs/reviews/review-2026-12-22-christmas.md` with three stills. The finding is the evening:
  from 5 to 9 pm Christmas uses 9.2% less than an ordinary Sunday at the same temperature, in every year from 2019 to 2025. Gas is second. Flows
  hold no finding. The research tool refused all four questions. Method and scripts: `docs/state/c980/christmas2/`, run in the
  order `temps.py`, `readings.py`, `fit.py`, `others.py`, `evening.py`, `tests.py`, `neighbours.py`, `draw.py`; inputs are cuts of public tables in
  `runs/c980/xmas2/` (not in git).

- Session 32001 to 32004, parts B to E, 21 December: everything is in `docs/state/c980/large_load/` and the page
  `docs/reviews/review-2026-12-21-large-load.md`. The table before the mends and the lists the
  scripts read are in `warehouse/output/analysis_internal/c980_large_load/` of the main checkout, not in git: they name rows
  of an internal table. To rebuild: `apply_980.py`, then `build_view.py`. Two fresh readers: one of the table, one of the
  45 shown lines.
- **`runs/` was not checked by `held_public`.** The first pushes of this chain said it had read `docs/` and `runs/`; it read
  `docs/` only (row C980-3). Chain 900's wrapper was then started over the tracked `runs/` on a clean checkout and was
  stopped, with no result, when the computer ran low on memory. This branch changes no file under `runs/`. Its changed
  files were searched for the row ids of every internal large-load table: none.
- Session 32000, part A, 21 December: `docs/reviews/review-2026-12-21-christmas.md` with two stills (one map, two titles).
  Neither idea of the brief was plain to the readers; the third map is how much later the morning climb comes on Christmas
  than on a working day of the same temperature. Five draws of three readers. Scripts in `docs/state/c980/christmas/`.
  Found on the way: `eia930_region_hourly` has no demand for CAR, NW, SE and SW, and little for MIDW (landing row C980-1).

**Session 32006, 22 December, 11:27 UTC (parts F and G).** The benchmark's 150 keys were built, read again by three fresh
readers and, where a word or key changed, by a fourth. The connector answers ten of them over standard input and output.
Neither has been put before a model (model spend USD 0).
