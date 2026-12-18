# Chain 950 progress (portable-laptop, one window, sessions 28000 to 28999)

The goal: the Thesis Builder mends for the paid run of 1 January 2027, from
`docs/reviews/thesis-diagnosis-2026-12-17.md` (on `origin/wip/c945-review`). Branch `wip/c950-thesis` only, worktree
`erw-c950`, cut from `origin/main` at `f7c5a673e5`. Nothing lands from this chain: each finished mend is a row in
`docs/state/landing_request_window1.md` on this branch. No file under `site/` is changed. Model spend: USD 0 (no model
API called, no paid report run). Stop: 13:30 PST (21:30 UTC) on 18 December 2026, or the weekly limit.

**If this window stops here:** all four parts are finished, tested and pushed: Part A (mend 2, the empty lines), Part B
(mend 5, the rule for the money section), Part C (mend 1, the company list of each niche) and Part D (mend 3, the year's
events and laws of each niche, LNG first, with each list's gaps as a leads file). Rows C950-1 to C950-4 of
`docs/state/landing_request_window1.md` on this branch, their records in `docs/state/c950/mends.md`, the gaps by niche in
`docs/state/c950/company_gaps.md` and `docs/state/c950/year_gaps.md`. The page for Samuel is written:
`docs/reviews/review-2026-12-18-thesis-mends.md` (LNG first on 1 January). No run reads the company lists or the year lists yet (the first point
for Samuel under Parts C and D).

| UTC | Session | Step |
|---|---|---|
| 11:37 | 28000 | Start. `git fetch --all`; worktree `erw-c950` on `wip/c950-thesis` from `origin/main` at `f7c5a673e5`. The laptop is on a plan that never sleeps on AC power. No commit on any branch names a session from 28000 to 28999. Read whole: the diagnosis of 17 December, chain 930's progress (C1 to C110) |
| 11:57 | 28000 | Part A, mend 2. `warehouse/thesis/empty_lines.py` (three kinds of empty line, by rule) called in `run.market_report`; `warehouse/thesis/eval/stored.py` reads chain 930's stored reports back into the tool's shape (38 reports, no line unplaced); `eval/empty_on_stored.py` measures: 59 of 517 lines taken out, none a reader called useful (two named in a reader's praise, each read in its verdict), 24 acts left in two sections for a ruling. `tests/test_session28000_empty_lines.py` 29 pass; with the 28 thesis test files 810 pass, 9 skipped. Pushed at 340dd6a18 |
| 12:02 | 28000 | Part A's record `docs/state/c950/mends.md`; row C950-1 in `docs/state/landing_request_window1.md` (not requested of any window: for Samuel's reading) |
| 12:18 | 28001 | Part B, mend 5. `warehouse/thesis/money.py` (every Capital row classed from its own words; new money of the twelve months leads the table and the lead; a refinancing, a grant or a project's cost labelled; with rows and no venture round, "none was found" and where the tool looked, in the report's own sources; nothing taken out) called in `run.market_report`; `eval/money_on_stored.py` measures it on the 32 stored money sections (189 rows, 57 actions, 0 rows and 0 sentences lost) and on chain 945's 95 coded money faults (25 answered, 31 said, 4 rows whose words do not say, 35 not a rule's). `tests/test_session28001_money_section.py` 37 pass; with the 28 thesis test files and session 28000's 847 pass, 9 skipped. Pushed at dfcabea37 |
| 12:20 | 28001 | Part B's record in `docs/state/c950/mends.md` (five points for Samuel's ruling); row C950-2 |
| 12:40 | 28002 | Part C, mend 1. `warehouse/thesis/company_list.py` (schema and validator: a cell is filled with its page, its held document and that document's words, or it is empty and listed as a gap), `warehouse/thesis/eval/company_lists.py` (the builder, from chain 930's stored reports only), the nine lists under `warehouse/thesis/lists/companies/` with `plants.json` by hand: 151 companies, 136 statuses, 34 owners, 23 rounds, 48 plants; 113 cells empty and listed. `tests/test_session28002_company_list.py` 49 pass; thesis tests 896 pass, 9 skipped. Record in `docs/state/c950/mends.md` (six points for Samuel's ruling); row C950-3 |
| 13:02 | 28003 | Part D, mend 3. `warehouse/thesis/year_list.py` (schema and validator: an event in the events store's own form, with the held document it was read in, that document's words and its present state: final, followed, open or not known; an open or not known event is a gap), `warehouse/thesis/eval/year_lists.py` (the builder, from chain 930's stored reports and the three final packets only), the nine lists under `warehouse/thesis/lists/events/` with a leads file each: 194 events, 87 laws, rules or orders, 38 gaps, 110 readers' leads, 60 lines left out with their reason; no held grid's figure written down. `tests/test_session28003_year_list.py` 43 pass; thesis tests 939 pass, 9 skipped. Pushed at d14df17bf |
| 13:05 | 28003 | Part D's record in `docs/state/c950/mends.md` (seven points for Samuel's ruling); row C950-4 |
| 13:06 | 28003 | `docs/reviews/review-2026-12-18-thesis-mends.md`: what each mend changes, its test counts (29, 37, 49, 43 then; thesis tests 939 pass, 9 skipped then), the gaps still open by niche, and LNG as the niche to run first on 1 January |
| 13:13 | 28003 | A reader's pass by hand over the year lists (`warehouse/thesis/lists/events/by_hand.json`: 7 pairs of held lines joined as one event, 5 of the rule's 7 followed pairs undone, each with its reason) and the day each page was read, as a held document gives it (265 of 295 pages). Read in the code, not run: a run from a list (`--events-from`) checks figures against passages the six niches' lists do not hold. The lists now: 187 events, 82 laws, rules or orders, 39 gaps. `tests/test_session28003_year_list.py` 46 pass; thesis tests 942 pass, 9 skipped. Pushed at f859f35f5 |
| 13:16 | 28003 | Part D's record, row C950-4 and the review page brought to the final lists (187 events; tests 29, 37, 49, 46; 942 pass) |
