# Session 11414 report (chain 770, the old laptop, 28 November 2026)

Chain 770's Part A item 3 (the review page kept current): the desk's answers to the data requests this chain filed today (rows 60 to 91 of `docs/state/data_requests_five_tools.md`) read and folded into the audits that asked and into Samuel's page. Worktree `../erw-c770-u`, branch `wip/c770-answers-1` from origin/main `ed5eb8979`. Documents only: no table written, no lock, no model call, no site build, no browser.

## What was read

- The State cell of rows 60 to 91 on origin/main; `docs/state/progress_c760.md` and `docs/state/note_2026-11-28_data_c760.md`; every file of `docs/reviews/answers-c760-2026-11-28/`.
- The five audits that asked (forecast, equities, impact datacenter, grid views, board) and `docs/reviews/weekend-2026-11-28.md` whole.
- Code read to judge the answers: `warehouse/predict/run.py` (`price_place`, the `--now` flag, the data panels) for row 63; `warehouse/connectors/sec_edgar.py` (`same_entity`, the joint-filing rule) and `docs/methods/equities.md` "Joint filings" for row 65; origin/main's log for rows 68, 69 and 81.

## Answered rows and what each settled

| Row | Audit's request | State | What it settles |
|---:|---|---|---|
| 60 | forecast 1 | answered, waits on tonight's run | finding 2's cause confirmed; files level after tonight's daily run |
| 61 | forecast 2 | in part | the operator's side measured: 25 of 64 places screen any hour; large only in SPA, PSEI, NEVP, LDWP, WALC; the ERW's side waits on the hourly backtest table |
| 63 | forecast 4 | done | less than it seems: `--now` sets only the day forecast, the tables are read whole, so the trial read the 19:00 making's inputs; it shows the hour label changes nothing, not the refit at two days of demand against three. Finding 3's size still open |
| 64 | forecast 5 | done | the 24 empty SPA rows are out of the public ledger |
| 65 | equities 1 | in part | finding 1 confirmed, cause found (the joint-filing rule read the parent's file); the note's "never read for a subsidiary" is false for these three |
| 66 | equities 2 | in part | finding 4 confirmed for Big Sky, VAALCO, Prairie; **withdrawn for Hadron Energy** (its 0 is its filing's); open for EON Resources and Spruce Power |
| 67 | equities 3 | done | the sample matches its filings, 43 of 44 (the 44th is finding 4's Prairie) |
| 68 | equities 4 | done, on main (`80efc673c`) | finding 9's table list fixed in the builder; `index.json` follows at the next build |
| 69 | equities 5 | done, on main (`4a71bd921`) | finding 10 fixed in the connector; the page follows at the next daily run |
| 70 | impact 1 | done | all 93 rows' quotes inside their kept documents (not only the 12 sampled) |
| 71 | impact 2 | in part | the statute's base is USD 15,750 (8,350 is below it); the 2026 amount is the Department's, unread (its robots file refuses this reader by name); measured here: at 15,750 Project Blue's income tax falls 9.9 percent (USD 17,911,140 to 16,135,140) |
| 73 | grid views a | done | cause of SP15's October gap: CAISO republished 20 October; the two tables hold two publications; a measured case for finding 3 |
| 74 | grid views b | done | the congestion replication 13,508 of 13,508; finding 4 confirmed |
| 75 | grid views c | in part | EIA's adjusted demand differs from reported in 8 of 513,831 hours: negligible for the seven grids |
| 76 | board a | done | finding 1's cause confirmed: ERCOT's 16 November missing whole from the live real-time table; a refill queued |
| 77 | board b | done | restated here at full precision (below): 36 of 36 week figures and every daily figure |
| 78 | board c | answered | EIA's API outage and the connector's 10-day guard on a stale WTI series |
| 79 | board d | answered | ERCOT's own cadence (yearly workbooks of 22 November; every adder document held) |
| 80 | board e | answered | ERCOT's held by ruling 2; SPP's has no scheduled step |
| 81 | board, failing test | done on `wip/c760-desk1` (`1da7fc6f5`), not on main at 16:10 UTC | test 1116 mended at the desk's next landing |

## Request 77 restated (the one answer that needed work here)

`docs/reviews/board-model-audit-2026-11-28/request77_restate.py` and `.out` (run from `runs/c770/s11414/` beside a copy of the audit's `restate_board.py`; exit 0):

- The trader table's daily figures against the same measures made again from the board's hourly files: day-ahead mean 135 of 135, on-peak (5x16) 90 of 90, off-peak 135 of 135, real time 126 of 126, real time less day-ahead 126 of 126, hours 50 over 126 of 126, implied heat rate 90 of 90; the day's largest real time less day-ahead hour 118 of 126 to the cent, all within 0.0092.
- The board's week table against the rows: 36 of 36 to the fourth decimal (week and change at nine hubs, largest hour and hours 50 over).
- No 16 November in any of the 36 real-time series of the trader table, where the board's hours hold it at every ERCOT hub and ZP26.

## Files changed (all on `wip/c770-answers-1`)

- `docs/reviews/forecast-model-audit-2026-11-28.md`: "Answers of 28 November" (rows 60, 61, 63, 64; 62 not answered).
- `docs/reviews/equities-model-audit-2026-11-28.md`: "Answers of 28 November" (rows 65 to 69), and one bullet added to "In short", marked "(28 November, answer to request 66)": finding 4's six zeros are three for certain.
- `docs/reviews/impact-datacenter-model-audit-2026-11-28.md`: "Answers of 28 November" (rows 70, 71; 72 not answered).
- `docs/reviews/grid-views-model-audit-2026-11-28.md`: "Answers of 28 November" (rows 73 to 75).
- `docs/reviews/board-model-audit-2026-11-28.md`: "Answers of 28 November" (rows 76 to 81); evidence `board-model-audit-2026-11-28/request77_restate.py`, `.out`.
- `docs/reviews/weekend-2026-11-28.md`: the first line and five lines of part 3 (below).
- `docs/reviews/changed-since-audit-2026-11-28.md`: untouched (rows 82 to 91 have no answer yet).

## The page's lines changed

1. Line 1: "Last changed 28 November 2026 at 08:12 PST (16:12 UTC) by session 11414 ..."; the older history shortened.
2. Part 3.3, `/forecast` 3: was "measured, no effect (data request 63 ...)"; now "not measured yet": the trial read the same tables as the 19:00 making, so it shows only that the hour label changes nothing; a new request asks for the trial on the demand 14:00 UTC held.
3. Part 3.3, `/equities` 1: "Edison 834 against 751" now "against 724", the figure the table shows (751 is Edison International's net income before noncontrolling interests).
4. Part 3.3, `/equities` 4: "their filings print it" now "the filings of 3 print it ... and Hadron Energy's 0 is its filing's: data request 66".
5. Part 3.3, the board's computed columns: the cause confirmed (data request 76) and the refill's effect added.
6. Part 3.5, Arizona's standard deduction: "today USD 17.91 million; at the statute's 15,750 before its yearly adjustment 16.14 million, 9.9 percent less; at the federal 16,100, 10.4 percent less".

No page item is settled outright by an answer (each still waits for Samuel or for a run), so the dropped list stays at 16. The page is before its freeze (22:00 PST).

## Rows not yet answered

- 62 (the band's coverage on the ledger): asked for after 27 December.
- 72 (Texas Tax Code 151.359 and Tennessee's exemption): waits for an allowed host.
- 82 to 90 (the changed-since audit's requests): "requested", no answer yet; 84 only if Samuel rules finding 31. 91 is a note.

## For the main session (state cells and new rows; this session edits no `docs/state/` file)

- Row 63's State could say: the trial read the tables as held on 28 November (`--now` sets only the target day), so the refit at three days of demand was not measured. **New data request:** `run.py` for 28 November with the demand and price tables cut to what 14:00 UTC of 27 November held (demand through 25 November, `hd = 3`), the four places, set beside the ledger's 19:00 making (finding 3 of the forecast audit).
- Row 65's State compares Southern California Edison against Edison International's 751 and 39,002; the table holds 724 and 40,806. **New words row for the desk:** `docs/methods/equities.md` "Joint filings" says a parent's file "is never read for a subsidiary"; row 65 shows it was read for three (the name check let it through).
- Rows 68 and 69's State say "on wip/c760-desk1, lands at the next gate": both are on main (`80efc673c`, `4a71bd921`); the page files follow at the next daily run.
- Row 71's State could carry the measured effect: at 15,750, Project Blue's income tax 9.9 percent lower.
- Row 77's State could say: restated by session 11414, 36 of 36 week figures, every daily figure to the cent but 8 maxima within 0.0092.

## Rules

- One slip: a `python -c` one-liner of about a line (it printed the three subsidiaries' `newest_filed` from `site/data/equities/index.json`, read only) where the brief allows only a few words; it ran without a prompt. Otherwise no heredoc; the one script is under `runs/c770/s11414/`, run by name with the venv's Python. No em dash written. No junction made (no drawing needed).
