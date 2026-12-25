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

## If this window stops here

1. Read `runs/c1004/hostile/verdicts.md` (ignored by git). If it is there, write `docs/research/flagship/verdicts.md` from it and keep the best three; if it is missing, that helper was cut off: give it `brief_hostile.md` again, with `candidates.md`.
2. The piece in full is number 1 with its rider, joined to 4, 5 and 6: `draft.md`. If the verdicts kill number 1, the draft falls with it. The other two finalists are not chosen until the verdicts are in.
3. Then step D: a second helper works out every number in `draft.md` from the tables without opening `docs/research/flagship/scripts/`, `runs/c1004/own/`, `runs/c1004/h*/` or `runs/c1004/hostile/`; then up to four passes of three fresh readers, each alone, with `brief_readers.md`.
4. Then step E: the two finalists as one page each, and `docs/reviews/review-2026-12-25-flagship.md`, the draft's path first.
5. To run a script: `ERW_OUTPUT` set to the main checkout's `warehouse/output`, and the main checkout's `.venv`. Before every push: `bash runs/c1004/held.sh` (about two minutes, exit 0 needed) and `python runs/c1004/dash.py`.
