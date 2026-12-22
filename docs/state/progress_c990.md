# Progress, chain 990: the launch audit (portable laptop, 22 December 2026)

Energy Research Warehouse (ERW). Branch `wip/c990-launch-audit`, worktree `erw-c990`, cut from `origin/main` at
`578d7259fe`. Started 10:51 UTC, unattended, to about 20:51 UTC. Model spend USD 0. Nothing lands; production is not touched.

**If this window stops here:** the audit is `docs/reviews/launch-audit-2026-12-22.md` and its mends are rows C990-1 to
C990-30 in `docs/state/landing_request_window1.md`. Both are on this branch and complete as a first version. To go on:
read the pages that have no stranger's read yet (`read: null` in `docs/state/c990/verdicts.mjs`), change that file, and run
`node docs/state/c990/tools/build_audit.mjs`, which rebuilds the audit from it, the measurements and `audit_words.md`.
Do not edit the audit itself. Push with `bash docs/state/c990/tools/push.sh`, which runs held_public first.

## What was done, by the clock (UTC)

- 10:51 precheck and freeze read (no freeze); worktree, branch.
- 10:57 the local production build with every page's release line opened. That change to `site/lib/release.ts` is not
  committed and must not be (skip-worktree is set on it).
- 11:09 first push: the tools and the readers' brief.
- to 11:14 106 addresses opened at 1280 and 390 px; `check-values` over 192 addresses; 531 links followed.
- 11:19 to 11:25 the reads of strangers, 72 pages; the verdicts; the rows; the audit's first version.

## Settled, so that nobody looks again

- The battery game plays to its end on a phone in all three modes. A first run could not find the button in Normal and
  Hard: the script looked for "Charge" and the button says "Hold to charge (buy)". The script's fault, not the page's.
- `check-values` fails 18 pages and no figure: `/policy` has none, and 17 addresses of held grids answer 404.
- The board's strip does not compare different days: it falls back to the last day all its grids hold.
