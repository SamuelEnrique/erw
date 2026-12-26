# Progress, chain 1004 (lab-desktop, the flagship research piece)

Energy Research Warehouse (ERW). Sessions 46000 to 46999 (checked free on 25 December 2026: no commit, report or state file names one). Branch `wip/c1004-flagship`, cut from `origin/main` `324251bda6` in the worktree `erw-c997`, whose own branch `wip/c997-labs` was clean and pushed (0 ahead, 0 behind) before the switch. Its ignored folders `runs/c975` and `runs/c997` were left where they are.

## The rules of this chain

- It lands nothing and pushes only `wip/c1004-flagship`.
- Tables are read from `C:\Users\Shared\Documents\erw\warehouse\output`, never written. No connector is run. Only tables whose verdict in `docs/licenses.md` is public are used in the piece.
- Model spend is USD 0: no model API is called. The helpers and readers are subagents of this session.
- No npm install, no site build. No file is deleted.
- `held_public` runs over `docs/` and `runs/` before every push.
- Working files are in `runs/c1004/` (ignored by git). What the piece needs is under `docs/research/flagship/`.

## Where it stands

- 21:26 UTC, 25 December 2026: branch cut, this note written, step A begun (five helpers, brief in `docs/research/flagship/brief_helpers.md`).
- 22:32 UTC: four of the five helpers have reported (night demand; two places and the forecasts; prices; who generates at night). Candidates 1 to 7 are in `docs/research/flagship/candidates.md`. The fifth (place, imports, batteries, hours of joint stress) is still counting. The hostile helper has begun on 1 to 7 (brief in `brief_hostile.md`).
- The lead's own second counts so far: candidate 1 by a different route (+42.4 GW against the helper's +41.0), candidate 5 from its sentence alone (157 days against 155).
- `scripts/night_floor.py` makes the night floor by region and the comparison with Berkeley Lab straight from the table, in 14 seconds.

- 23:11 UTC: all five helpers have reported; nine numbered candidates and one rider (ten in all) are in `candidates.md`. The hostile helper is writing its verdicts on them. While it does, the lead has written the likely winner in full from its own scripts: `docs/research/flagship/draft.md`, five charts in `charts/`, their data in `data/`, the code in `scripts/`. Every figure the piece quotes is printed by `scripts/sums.py` from the data files alone.
- The headline moved from +42.4 to +41.2 GW: EIA's California demand is too low in early 2019 (the ERW's own register of source faults), so California is read from June to November in every year, and its hours of November 2023 to December 2025 are set back one hour. Both are in `scripts/common.py`; as published the figure is still 42.4 and the piece says so.

- 00:04 UTC, 26 December: steps A and B are done and step C stands in a new draft. The hostile helper's verdicts are in `docs/research/flagship/verdicts.md`: the best three are the quietest hour (with the gas and Texas findings under it), Texas's free power, and the forecasts graded. The headline was recounted at one moment, every balancing authority in the same hour: 316.6 GW in 2019, 359.8 in 2026, and 434 hours of 2019 under 359 GW against none in 2026. `draft.md` is recast on it (about 2,320 words, five charts). `scripts/run_all.py` makes every file and chart in four minutes and ends by checking 53 figures' lines and 16 claims of the draft against `data/`.
- EIA's own national line, a daily one, was found in the public tables and set beside the rebuilt sum: on the median day they are within 0.2 GW in every year but 2026 (0.8).
- The recounter has been at work since 22:50 UTC on the numbers alone. Its interim agrees with the lead on the headline within 0.5 GW.

## If this window stops here

1. Step D, first half: a second helper works out every number of `draft.md` from the tables without opening `docs/research/flagship/scripts/`, `data/`, `runs/c1004/own/`, `runs/c1004/h*/` or `runs/c1004/hostile/`. Its interim report is `runs/c1004/recount/report.md` (ignored by git). Compare, mend, and write `docs/research/flagship/recount.md`.
2. Step D, second half: up to four passes of three fresh readers, each alone, with `brief_readers.md`; answers and what was changed go in `docs/research/flagship/readers.md`. Push after each pass.
3. Step E: `page_texas.md` (chart 6) and `page_forecasts.md` (chart 7), one page each; their data and charts are made. Then `docs/reviews/review-2026-12-25-flagship.md`, the draft's path first, and stop.
4. To run a script: `ERW_OUTPUT` set to the main checkout's `warehouse/output`, and the main checkout's `.venv`. Before every push: `bash runs/c1004/check_tree.sh` (about three minutes; it runs `held_public` over `docs/` and `runs/` and the em dash count, and both must pass on the tree that is pushed).
