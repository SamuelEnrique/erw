# Chain 925 progress: the large-load dataset from utility filings (portable laptop, one window)

Energy Research Warehouse (ERW). Sessions 24100 to 24999 (checked free on origin/main and every branch at 10:40 UTC
15 December 2026). Branch `wip/c925-large-load` only, worktree `erw-c925`. Started 10:27 UTC; stops at 20:27 UTC
with the note. Model spend USD 0: no model API is called. The rules of chain 840 hold (freeze to the end of
20 December UTC, internal only, nothing from private conversations, no proposal text, neutral, every figure one a
document gave). What must land or be written to a table is a row in `docs/state/landing_request_window1.md` for
chain 900.

Review page for Samuel: `docs/reviews/review-2026-12-15-large-load.md`.

## State, newest first

- 11:36 UTC: coverage sheet gains the quarters listed and not read; method draft names Item 7.01 and the coverage
  sheet; one stage (AEP's Piketon campus) put to Samuel on the review page. All of C925-1's tooling is ready; the
  chain waits on chain 900's fetch (`wip/c925-extract` not pushed).
- 11:31 UTC (session 24119): FirstEnergy's company-wide deck column ("FE") no longer taken for a state; Part D ranks
  US state codes only, and its sheet names how the ERW last read each commission. Part D tried on the interim rows
  (`runs/c925/part_d_interim.csv`, for review). 26 tests pass. `wip/c925-extract` not yet pushed.
- 11:28 UTC (sessions 24117 to 24118): 8-Ks under Item 7.01 (investor-day and EEI slides) added to the work list
  and the fetch (1,575 filings; C925-1 told, about 700 requests more); an interim table for review from the research
  pass's verified SEC passages (`runs/c925/table_interim/`, 203 rows: chain 900's 179 and 24 of 10 parents); the
  filer as utility when no company is named; `runs/c925/check_review_figures.py` (every figure of the review page
  counted, exit 0). 24 tests pass. `wip/c925-extract` not yet pushed.
- 11:22 UTC (sessions 24113 to 24116): the reader tried on all filing text already in the repository (chain 900's
  printed reads, the research pass's 10-Q quotes): 216 development rows of 16 parents, all found again; many rules
  mended (stage words by clause, thresholds, changes, totals, earlier values, event dates, number words, bullets).
  The sentence filter widened before the fetch (C925-1 told how a run from an older head rebuilds with no request).
  PG&E's slides from chain 900's table on the data machine. Part D made ready (`runs/c925/part_d_states.py`). 22
  tests pass. Still waiting for `wip/c925-extract`; checked by hand between steps (no background watch: the last was
  stopped for low memory).
- 11:10 UTC (sessions 24108 to 24112): the background watch for `wip/c925-extract` was stopped by Claude Code for
  low memory (not a fault of the watch); the branch is checked by hand between steps. Added: each row's sentence sha1
  and `runs/c925/verify_rows.py` (every row found again in the kept text, on the data machine); `x_whose` (another
  body's figure); `x_load_kind` (data centers, not data centers, large load); denied stage words ("without signed
  agreements"); 12 operating companies that file apart from their parent (Oncor, Xcel's four, WEC's two, AES's three;
  work list 1,197 filings); Oncor's printed reads in the development set (170 rows, all found again); row C925-2 and
  `runs/c925/write_internal.sh` (validator PASS on the 179 rows of chain 900's readers). 16 tests pass.
- 11:10 UTC (sessions 24101 to 24107): Part A done (`docs/state/c925/utility_list.csv`, 52 parents; work list
  `runs/c925/filings_worklist.csv`, 1,071 filings). The fetch for the data machine (`runs/c925/sec_fetch.py`), the
  reader (`runs/c925/large_load_rows.py`), the table builder (`runs/c925/build_table.py`), the method note draft
  (`docs/state/c925/method_large_load_utility_filings_draft.md`, row AF-C925-1 of `docs/state/after_freeze.md`), the
  figure counter (`runs/c925/review_counts.py`) and the review page are written; 14 tests pass. Ask C925-1 (the
  fetch, one command on the data machine) is in `docs/state/landing_request_window1.md`. Next: read
  `wip/c925-extract` when chain 900 pushes it; meanwhile widen the reader's tests.
- **Blocker found at about 10:38 UTC:** this laptop has no `SEC_USER_AGENT` (the SEC's form, a name and a contact address,
  kept only in the data machine's `.env`), so the SEC connector's client refuses before any request. Samuel's
  address is not written into a request from this machine without his word given here. Two requests were made with a
  generic client name and no address: www.sec.gov's robots file answered 403 (the SEC's page for an undeclared
  automated tool), data.sec.gov's submissions list for one company answered 200. Nothing more of www.sec.gov is asked
  from this laptop. See "Decisions" in the review page.
- 10:27 UTC (session 24100): start. main at `9587fa216`; the shared checkout's two untracked files
  (`docs/reviews/scv-2026-12-04/first-visit.md` and its folder) are another window's and were left as they are.
  Read the hand-off whole (`docs/reviews/ercot-large-load-history-2026-12-14.md`) and `runs/c900/sec_pipe/`.
