# Progress, chain 920 (lab-desktop window 3, year-end findings)

Energy Research Warehouse (ERW). Sessions 25000 to 25999 (25000 checked free: no commit, report or state file names it). Branch `wip/c920-yearend`, cut from `origin/main` `9587fa216`. It lands nothing. Model spend is USD 0: no model API is called. The reader panel and the film checks are subagents of this session. Nothing is posted anywhere. The freeze of chain 840 holds to the end of 20 December UTC: nothing a visitor or a reviewer sees changes. Tables are read only from `C:\Users\Shared\Documents\erw\warehouse\output`, read-only, and only those whose verdict in `docs/licenses.md` is public. No connector is run.

## Clock (UTC, 15 December 2026, from the commit times)

- 10:22: branch cut from origin/main. The old branch `wip/c880-research` was already pushed (`042724b29`, the same on origin).
- 10:24: Part A, forty questions (`docs/state/c920/questions_40.md`), committed before any table was opened (`77ad9f5ee`). (An earlier version of this file said 10:45; the commit time is 10:24.)
- 10:40: Part B route 1, 38 answered and 2 refused, each with its CSV, Python and Stata files (`1d7e2a1a6`).
- 10:43: Part B route 2, 180 figures recounted by the csv module alone, 0 differ (`c55054b5d`).
- 10:44: reader round Y1 batch and registration (`ee855738d`). 10:49: round Y1 answered and scored, and round Y2 registered (`6e7be6cbd`).
- 10:52: round Y2 answered and scored (map, Easter and gasoline pass R4 in both rounds; the map passes R0 in both).
- 11:00: Part C stills, 13 specs and 26 stills (`d9d504eca`).
- 11:11: Part D, six films in two shapes, with thumbnails, all passing `check_post_film --strict` (`6c5b79588`).
- 11:16: the first-5-seconds test passes for all six films, and two mends were re-rendered (`af3917c03`).
- 11:20: Part C scoring of all 38 answers and the six findings kept (`906a06e48`).
- 11:21: the review page and this file with true times (`45f1797d7`).
- 11:20 to 11:23: the 66 tree-walking test files run on the branch (`OPENBLAS_NUM_THREADS=1`): 937 pass, 32 skipped, 5 fail, none in a file this branch changes (`test_session161`'s `/ask` node fixture; `test_session8410_events_regions` two and `test_session8430_supply_regions` two, pages against pinned copies).
- 11:23: row C920-1 for chain 900 pushed to main (`fa96fae73`, the landing file only, from a sparse worktree `erw-w3-row`). `freeze.py status` 0. Snapshots of the 29 live pages before (11:23:31) and after the deploy's `success` (11:27:54, taken 11:28:01): 0 differences (`runs/snapshots/c920-before`, `c920-after`, `runs/c920/snap_compare.out`). Expected: a docs push changes no page.
- 11:24: Part E, twenty more questions, committed before any table was opened for them (`00a20e8fe`, `docs/state/c920/questions_20.md`).
- 11:36: Part E answered: 18 of 20, 2 refused by name (q56, q58); route 2 recounts 80 figures by the csv module, 0 differ (`f9e126fc9`). A lone faulty hour (Public Service Company of Colorado, 13 February 2026) was found and is now left out by a stated rule.
- 11:40: round Y3 registered (`a666dcd35`), nine readers running.

## Where things are

- Questions and answers: `docs/state/c920/questions_40.md`, `docs/state/c920/answers/`.
- Reader rounds: `docs/reviews/yearend-2026-12-15/` (`round_y1.md`, `round_y2.md`, `answers/`).
- Scoring and the findings kept: `docs/state/c920/candidates.md`.
- Specs and their builder: `motion/specs/posts/c920/`, `docs/state/c920/posts/build_specs.py`.
- Stills, films, frames: `docs/research/motion/posts/c920/`. Film checks: `docs/state/c920/posts/film_checks.md`.
- Review page: `docs/reviews/review-2026-12-15-yearend-findings.md`.

## Next

- Round Y3 scored; Part E's kept findings into `candidates.md` and the review page, with stills for those kept (and films only if one outranks the top three).
- Row C920-1 names head 45f1797d7; a second row will name the head that carries Part E.
