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

## Where things are

- Questions and answers: `docs/state/c920/questions_40.md`, `docs/state/c920/answers/`.
- Reader rounds: `docs/reviews/yearend-2026-12-15/` (`round_y1.md`, `round_y2.md`, `answers/`).
- Scoring and the findings kept: `docs/state/c920/candidates.md`.
- Specs and their builder: `motion/specs/posts/c920/`, `docs/state/c920/posts/build_specs.py`.
- Stills, films, frames: `docs/research/motion/posts/c920/`. Film checks: `docs/state/c920/posts/film_checks.md`.
- Review page: `docs/reviews/review-2026-12-15-yearend-findings.md`.

## Next

- Twenty more questions, done the same way (Part E): written and committed before any table is opened, answered by two routes, scored, and sent to the panel where they pass the six tests.
- Add a landing-request row for the documents in `docs/state/landing_request_window1.md` (chain 900 lands it).
