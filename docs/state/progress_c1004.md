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

- 21:26 UTC, 25 December 2026: branch cut, this note written. Step A (five helpers, ten candidate findings) is next.

## If this window stops here

Nothing is found yet. Start at step A: the brief for the helpers is `docs/research/flagship/brief_helpers.md` once it is written; the prompt's five steps are A (ten candidates), B (a hostile helper, best three kept), C (the piece in full), D (a blind recount, then up to four passes of three fresh readers), E (two one-page finalists and `docs/reviews/review-2026-12-25-flagship.md`).
