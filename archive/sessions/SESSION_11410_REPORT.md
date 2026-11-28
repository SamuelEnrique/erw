# Session 11410 report: the Grid tool's newer views, `/congestion` and `/conditions`, read a second time

Chain 770, part D (in the form of chain 710's part B), the old laptop, 28 November 2026, worktree `../erw-c770-q`. Model spend USD 0: no model called.

## What was asked

The second read of `/congestion` and `/conditions` as a power fund's quant would read them: what changed since the audits of 26 November and whether their landed words still say what the code does; the questions the first read did not ask (window and clock, congestion against losses and energy, what a binding count counts, first-published or revised data, missing intervals, reproducing a top ten from the download, held grids); the default figures re-done to the digit.

## What was made

- `docs/reviews/grid-views-model-audit-2026-11-28.md` and its evidence folder `docs/reviews/grid-views-model-audit-2026-11-28/` (scripts, printouts, drawn text), on `wip/audit-gridviews-doc`.
- Branches, all pushed:

| Branch | Head | Kind |
|---|---|---|
| `wip/audit-gridviews-1` | `0ef414939` | words: the downloads line of both pages (no table downloadable, six not on Redivis) |
| `wip/audit-gridviews-2` | `ec1628b72` | words: `/congestion`'s hours are numbered by their start (hour 0 is hour ending 1) |
| `wip/audit-gridviews-3` | `bd60b2d9a` | words: which edition each page draws |
| `wip/audit-gridviews-4` | `ec25ce82a` | words: the congestion note on depth (SPP from March 2014) and the replication |
| `wip/audit-gridviews-5` | `f7d7834db` | words: row 114 (`wip/audit-conditions-words`) with main merged and its operator line corrected; replaces row 114 |
| `wip/audit-gridviews-6` | `51f6b0545` | figure, test only: the newest window of `/conditions`, for Samuel's ruling |
| `wip/audit-gridviews-words` | `c9fa1bb08` | 1 to 4 merged (the note's decisions 9 and 10 conflict, both kept) |
| `wip/audit-gridviews-words-all` | `5f5ea7ec0` | 1 to 5 merged (conditions `page.tsx` conflict, both blocks kept); clean on origin/main |

## Key results

- The arithmetic is right: 245 of 245 congestion figures, the lists' order, the held line, the chosen constraint; every `/conditions` default and opening figure; 15,858 daily figures against the kept hours (215 differ by the roundings the first read named).
- Congestion's landed words of 26 November hold on the rebuilt file. Conditions' words (row 114) never landed, and one of their sentences is now false on today's files, its own test failing (IndexError): branch 5 fixes it.
- No figure of either page can be had from a download; hours of the day were unsaid as hour beginning; neither page said which edition; the congestion note was stale on depth.
- Measured: nothing before November changed between the page builds of 20 and 28 November on either page; no held grid's figure in any file; no place-year short of its hours.

## Tests and drawings

- Each branch with every test file reading the two pages, their notes or `TableDownloads`: 84 to 270 passed a branch; `words` 303, `words-all` 329. Each words test's facts pass on main; its words fail on main (new strings).
- Each words branch drawn with the site's own code (five `/congestion` views, eight `/conditions` views, and the two method notes as `/data/methods/<slug>` draws them) and read once: every drawn figure equal to main.
- The whole suite was not run (this machine's memory; the brief allows no build).

## Decisions made without Samuel

- The downloads fix is a page-level prop on the shared `TableDownloads`, drawn only while none of a page's tables is in the catalogue, so the other 27 pages and the session 333 test are untouched.
- Branch 5 is cut from row 114's head, not from main, because its fix is to row 114's own sentence; it also merges origin/main, so it lands alone in place of row 114.
- The rename of one CAISO contingency ("115|70" to "115-70") is folded into the 26 November ruling on joining keys, not a new branch.

## Slips

- **A shared stash.** To check a test on the clean branch I ran `git stash` and `git stash pop` in my worktree. The stash list is shared by every worktree of the repository, and another session (11411, `../erw-c770-r`) stashed and popped at the same moment, so my pop brought back its three board files and my three edits went to its pop. Nothing was lost: its three files were already committed on its branch (`ec3d0d0cf`, checked byte for byte), so I put them back to main in my worktree, and I redid my edits from the session's record. Its worktree was clean when I looked. Rule for later: no `git stash` in a worktree of this repository; compare against `git show origin/main:<path>` or a clean worktree instead.
- A space was lost before two constants' values in branch 1's first edit; put back in a commit of its own on branches 1 and words.

## Rows for the main session to write

- Landing: `wip/audit-gridviews-words-all` `5f5ea7ec0` (findings 1 to 5 and row 114's words), in place of row 114 `3d0037e90`. Or `wip/audit-gridviews-words` `c9fa1bb08` without row 114.
- For Samuel's ruling (default left as it is): `wip/audit-gridviews-6` `51f6b0545`, end `/conditions`' newest window on the last day of demand (2026-10-24 to 2026-11-28 becomes 2026-10-23 to 2026-11-26; no glance figure moves).
- Data requests: (a) SP15 `lmp_dam` against `iso_dam_hub_prices`, 1 to 21 October 2026 (October still 46.75 against 46.78 after the rebuild); (b) `replicate.py` on the page file of 28 November; (c) EIA-930 hours whose adjusted value differs from the reported, seven grids since July 2018.
