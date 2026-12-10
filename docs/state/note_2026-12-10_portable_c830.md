# Chain 830, the portable laptop: the difference counted, the Friday walk, a reader's own file (note)

Energy Research Warehouse (ERW). Kept current; newest state first. Session 15400. First commit 08:29 UTC on 10 December 2026 (00:29 PST). Step by step: `docs/state/progress_c830.md`. For Samuel in plain bullets: `docs/reviews/accelerator-2026-12-10/portable.md`.

## Where it stands (08:45 UTC)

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
