# Session 11411 report: the price board's computed columns, second read (chain 770, part D)

28 November 2026, the old laptop (samueloldlaptop, code role), worktree `../erw-c770-r`. Model spend USD 0. No table written, no lock, no loader, no build, no browser.

## What was asked

Part D's second audit of `/board`'s computed columns (`https://erw-flame.vercel.app/board`), as a trading desk's analyst would read it: what changed since the audits of 26 November and whether each landed word fix says what the code does; the questions the first read did not ask (the prior of each move, the 7-day window, units and the dollars' basis, one stale rule, each row's source and time, held grids in the file, a spark line or a download); every computed figure re-done on today's `site/data/board.json`. The equities group left out.

## What was made

- `docs/reviews/board-model-audit-2026-11-28.md` and its evidence folder `docs/reviews/board-model-audit-2026-11-28/` (scripts and printouts), on `wip/audit-board2-doc`.
- Five finding branches, all words (one a mark), each with its test:

| Branch | Head | Kind | Touches |
|---|---|---|---|
| `wip/audit-board2-1` | `ec3d0d0cf` | words; ruling line | `BoardView.tsx`, `Workbench.tsx`, `price_board.md`, `tests/test_audit_board2_1.py` |
| `wip/audit-board2-2` | `bb6c941b0` | words | `BoardView.tsx`, `price_board.md`, `tests/test_audit_board2_2.py` |
| `wip/audit-board2-3` | `0e4650e09` | a mark | `BoardView.tsx`, `price_board.md`, `tests/test_audit_board2_3.py` |
| `wip/audit-board2-4` | `f1806c8c2` | words (builder) | `warehouse/derived/board_page.py`, `price_board.md`, `tests/test_audit_board2_4.py` |
| `wip/audit-board2-5` | `86590b834` | words (builder, note) | `warehouse/derived/board_page.py`, `price_board.md`, `tests/test_audit_board2_5.py` |

## Key results

- The arithmetic is right: 21,801 row figures, 267,491 power figures from the hours, 156,901 spread figures, 181 of 188 week figures to the cent (the 7 others: finding 1), 14 of 14 spread hovers.
- The 26 November fixes hold (held grids out of the file, the tile current, the battery words, the SPP cells, the heat-rate line, the heads), but the on-peak head's "9 calendar days" (finding 2).
- Finding 1 (Medium): the week's change is on the trader table's 7 days, which lack ERCOT's 16 November; ERCOT Hub average's real time less day-ahead change -1.69 against +0.59 on the calendar week before; the sign differs at five of six ERCOT hubs.
- Findings 3 to 5 (Low): no stale mark on the week's means (the heat-rate week 7 days old); the heat rate's and retail electricity's interval words "as the publisher reports it"; nominal dollars unsaid.
- Each branch's test passes on its branch and its words part fails on main (`runs/c11411/t*_main.out`). The five merge onto origin/main with no conflict (after one note line of branch 3 was moved, commit `0e4650e09`); on the merge 38 test files: 256 passed, 5 skipped, 1 failed (`tests/test_session1116.py`, failing on main too: it reads only `site/data/board.json`, `site/lib/board.ts` and its node script, which no branch touches).
- Drawn with the site's own code on main and on the merge (part E): the same 255 visible numbers in the week section, in order; 11 "stale" marks added; the hovers change only as the branches say; the heat and retail rows' interval words as the next build would write them; no em dash.

## Rows for the main session to write

Landing (words only; they merge together cleanly; 1 to 3 touch `BoardView.tsx`, 4 and 5 `board_page.py`):

1. `wip/audit-board2-1` (`ec3d0d0cf`): the week's hovers say its 7 days are the trader table's and the change is on the 7 such days before (second board audit, finding 1).
2. `wip/audit-board2-2` (`bb6c941b0`): the on-peak week's head says 10 or more calendar days with a NERC holiday (finding 2).
3. `wip/audit-board2-3` (`0e4650e09`): a week's mean past 3 days reads "stale" (finding 3).
4. `wip/audit-board2-4` (`f1806c8c2`): the implied heat rate's interval words, the board's own ratio with weekend values (finding 4; reaches the page at the next build).
5. `wip/audit-board2-5` (`86590b834`): retail electricity's interval words name the cents-per-kWh conversion; the note says the dollars are nominal (finding 5; next build).

For Samuel's ruling (default "left as it is"): the week built from the board's own hours, or its change on the 7 calendar days before (ERCOT Hub average's real time less day-ahead change -1.69 to +0.59 on the file of 28 November; the sign turns at five of six ERCOT hubs). Test on `wip/audit-board2-1`.

Data requests (data machine):

- (a) count of `ercot_rtm_hub_prices` intervals and of `ercot_all_hub_prices_history`'s on 16 November 2026 local, by hub (the cause of finding 1, inferred here).
- (b) `iso_trader_daily`'s ERCOT and CAISO rows of 12 to 26 November, to restate the week at full precision.
- (c) why EIA's daily spot prices end on 17 November on the board built 28 November (Henry Hub, Brent, WTI, products: 11 days, stale).
- (d) why `ercot_zone_prices_history` ends on 21 November and `ercot_rtm_price_adders` on 20 November while ERCOT's hubs reach 27 November (24 zone rows and the adder stale).
- (e) ERCOT's ancillary prices since 30 October and SPP's since 3 October (still stale; the first audit named them).
- (f) for the desk: `tests/test_session1116.py` (its `site/scripts/test-board-1116.mjs` check 2) fails on main since the held rows left the file on 26 November (`10b1890bf`); it expects rows with figures to strip.

## Decisions taken without a human

- Finding 1's words fix and its ruling line share one branch, as the trader audit's findings 1 and 2 did.
- The builder's words (findings 4 and 5) are fixed in `board_page.py` on their branches: no window is building the board today, unlike 26 November.
- The week's means get their own stale attribute (`data-week-mean-stale`), so `test-board-read.mjs`'s check that a fresh volatility leaves no `data-week-stale` stays true.
- Full precision from the warehouse's tables was not re-done for 13 to 27 November: this machine's tables end on 12 and 13 November. Asked as data request (b).

## Slips

- Three short `python -c` one-liners were run early (to print the hourly file's and one row's keys, and a count of kept rows), against the brief's rule of scripts under `runs/`. They printed no held value and wrote nothing; later checks were scripts under `runs/c11411/`.
- One test assertion first printed `trader_view.py` whole on failure (a wrong table name in the assertion); fixed before the commit.
