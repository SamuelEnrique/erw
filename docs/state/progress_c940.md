# Chain 940 progress: the large-load dataset, from chain 925's tooling to a finished internal table

Energy Research Warehouse (ERW). lab-desktop (the data machine), one window, sessions 26000 to 26999 (checked free on
every branch at 09:07 UTC 17 December 2026). Branch `wip/c940-large-load` only, worktree `erw-c940`, cut from
`origin/wip/c925-extract` with origin/main (4066912bd) merged in. Started 09:02 UTC; unattended for 24 hours. Model
spend USD 0: no model API is called. Chain 925's rules hold (chain 840's): the freeze to the end of 20 December UTC,
so no file under `site/` changes; internal only; nothing from private conversations; no proposal text; neutral;
every figure one a document gave. What must land is a row in `docs/state/landing_request_window1.md` on this branch.

Review page for Samuel: `docs/reviews/review-2026-12-17-large-load.md`.

**If this window stops here:** the next window fetches, takes the worktree `erw-c940` (or makes it again from
`origin/wip/c940-large-load`), reads this file's newest line and goes on with the Part it names. The kept SEC text is
in `../erw-c925f/runs/c925/raw/` (77 MB, not in git); nothing has been written under `warehouse/` yet.

## State, newest first

- 09:10 UTC (session 26000): start. Worktree made; the merge of origin/main conflicted in the landing file only
  (main's C920 rows kept whole, chain 925's section after them). Read `docs/state/progress_c925.md` and
  `docs/reviews/review-2026-12-15-large-load.md` whole. The extract: 2,778 documents in the manifest, 1,172 sentences
  with a figure in 50 parents' files, 14 of them empty. Drive C 25.6 GB free. Next: Part A, the table.
