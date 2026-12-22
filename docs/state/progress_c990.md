# Progress, chain 990: the launch audit (portable laptop, 22 December 2026)

Energy Research Warehouse (ERW). Branch `wip/c990-launch-audit`, worktree `erw-c990`, cut from `origin/main` at
`578d7259fe`. Started 10:51 UTC, unattended, to about 20:51 UTC. Model spend USD 0. Nothing lands; production is not touched.

**If this window stops here:** the audit is `docs/reviews/launch-audit-2026-12-22.md` and its mends are rows C990-1 to
C990-45 in `docs/state/landing_request_window1.md`. Both are on this branch. Every page a visitor could open has been read by a stranger. To
go on: fetch origin/main, see what landed of the rows, change `docs/state/c990/verdicts.mjs` (or `patch_verdicts.mjs` with a
file of changes) and `audit_words.md`, and run `bash docs/state/c990/tools/refresh.sh`, which keeps the reads and rebuilds the audit.
Do not edit the audit itself. Push with `bash docs/state/c990/tools/push.sh`, which runs held_public first.

## What was done, by the clock (UTC)

- 10:51 precheck and freeze read (no freeze); worktree, branch.
- 10:57 the local production build with every page's release line opened. That change to `site/lib/release.ts` is not
  committed and must not be (skip-worktree is set on it).
- 11:09 first push: the tools and the readers' brief.
- to 11:14 106 addresses opened at 1280 and 390 px; `check-values` over 192 addresses; 531 links followed.
- 11:19 to 11:25 the reads of strangers, 72 pages; the verdicts; the rows; the audit's first version.

- 11:24 the first version pushed (`796bd5766a`).
- 11:25 to 11:32 the other 26 reads; the game replayed at a phone's true width; four faults that no check sees (rows C990-32,
  33, 25 and 1); rows C990-31 to C990-39.
- 11:33 pushed (`5f6ba7f33d`). Then the pages behind the lists: 40 companies, 42 problem-set pages, 16 tour stops, 108 method
  notes, 24 prices, all answer; one read of each kind; rows C990-40 and C990-41. The EV game answers a finger.
- The cold second reader refuted the first version in parts; each claim checked, then taken: Storage and six pages down to
  "with mends" (111 refused downloads, not 4), the map (278 rows of a held table, row C990-43), Curtailment (this audit's
  picture was wrong: every full desk picture was taken again), seven mends rewritten.

## Settled, so that nobody looks again

- The battery game ends properly on a phone in all three modes. The first two runs were not at phone width (Chrome's window is
  never under 500 px: set the device metrics), so their "390 px" was wrong; the third was, and found row C990-31.
- `check-holds.mjs` lists 23 figures (Texas's and California's bills, a load the reader types): none is of a held grid.
- `check-values` fails 18 pages and no figure: `/policy` has none, and 17 addresses of held grids answer 404.
- The board's strip does not compare different days: it falls back to the last day all its grids hold.
