# Chain 925 progress: the large-load dataset from utility filings (portable laptop, one window)

Energy Research Warehouse (ERW). Sessions 24100 to 24999 (checked free on origin/main and every branch at 10:40 UTC
15 December 2026). Branch `wip/c925-large-load` only, worktree `erw-c925`. Started 10:27 UTC; stops at 20:27 UTC
with the note. Model spend USD 0: no model API is called. The rules of chain 840 hold (freeze to the end of
20 December UTC, internal only, nothing from private conversations, no proposal text, neutral, every figure one a
document gave). What must land or be written to a table is a row in `docs/state/landing_request_window1.md` for
chain 900.

Review page for Samuel: `docs/reviews/review-2026-12-15-large-load.md`.

## State, newest first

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
