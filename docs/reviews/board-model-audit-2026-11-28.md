# The price board's computed columns, second read: the model audited as a hostile expert would

Session 11411, 28 November 2026, chain 770 (part D), the old laptop. Read as a trading desk's analyst who would quote the board in a morning note and wants to find it wrong. In the form of `docs/reviews/board-model-audit-2026-11-26.md` and `docs/reviews/trader-model-audit-2026-11-26.md`, read first and not repeated. The energy equities group on the board is left out (`docs/reviews/equities-model-audit-2026-11-28.md`, today).

- Nothing changed on main but this file and its folder of evidence (`docs/reviews/board-model-audit-2026-11-28/`). No table written, no lock taken, no default moved, no model called, no request to any service.
- Each finding's test is on its own branch, `wip/audit-board2-<n>`. All five change only words (or a mark) and are for landing; finding 1 also carries a line for Samuel's ruling, whose test is on the same branch.
- The board's file read here: `site/data/board.json` as origin/main holds it, built `2026-11-28T03:44:37Z` (1,225 rows: 1,114 with a value, 88 licensed, 19 paused, 4 not held; 1,114 series files and 46 hourly files under `site/public/board/`). The page: `https://erw-flame.vercel.app/board` (in review: a visitor sees the in-review page).

## In short

- **The arithmetic is right.** The restatement of 26 November, run again on today's file, gives every row figure (21,801 on 1,114 rows), every power figure from the hours (267,491), every spread (156,901) and the week table (188) as the file holds them, to the fourth decimal within the rounding of the inputs, but for one rule (finding 1). The 14 spread rows' "Made of" hovers name the inputs and dates the figure is made of, 14 of 14. The on-peak flag of 1,147,840 hours agrees with the rule written again.
- **The 26 November fixes landed and hold, but one.** The held grids are out of the public file (0 rows with a figure, 0 week lines, 0 spikes, 0 series or hourly files); ERCOT's tile reads 27 November, not a kept 20 November; the strip's stale mark, the battery spread's words (34 of 34 rows), the SPP cells, the heat-rate line and the volatility and hours heads say what the code does. The on-peak head's "can run over 9 calendar days" does not this week: 10, over Thanksgiving (finding 2).
- **The week's change is on the trader table's days, not the calendar's (finding 1, Medium).** The week table takes the latest 7 days `iso_trader_daily` holds and the 7 such days before. That table reads the operator's current tables only and lacks ERCOT's real time on 16 November, which the board's own rows hold. So ERCOT Hub average's "RT minus DA, week" change reads -1.69 USD/MWh where the 7 calendar days before give +0.59; the sign differs at five of ERCOT's six hubs. On the file of 22 November SP15's week (-2.27) was not the group's 7-day avg with its sign turned (2.73), as the head said. Words fixed; the rule is Samuel's ruling.
- **A stale week mean carried no mark (finding 3, Low).** The heat rate's week ends on 21 November, 7 days before the build, drawn as current beside spark-group heat rows of the same days that read stale. Marked.
- **Two interval hovers said "as the publisher reports it" of figures the board makes (findings 4 and 5, Low).** The implied heat rate (a ratio with weekend values, the newest a Saturday) and retail electricity (EIA's cents per kWh times 10). No word said the board's dollars are nominal. Words fixed in the builder and the note.
- **Prior days are right.** A day's move is against the newest value before it: the prior trading day for a fuel, the prior delivery day for power, the prior on-peak day after Thanksgiving; 8 power rows' "Day" spans 2 to 5 days, each dated on hover. "7-day avg" is 7 calendar days with its count on hover on every row (5 values for a fuel, 2 to 7 for on-peak rows).
- **Five branches, all words; one ruling line (finding 1).** They merge together onto origin/main with no conflict; on the merge the 38 test files that read the changed component, builder or note give 256 passed, 5 skipped, 1 failed: `tests/test_session1116.py`, which fails on main too (its node script expects held rows with figures to strip, and since 26 November the file has none).

## The ground: what changed since 26 November

| Commit | What it changed | Read here |
|---|---|---|
| `10b1890bf` (26 Nov) | `build_week` skips a held grid's week lines and spikes; `page_keep.py` drops a held grid's row only the held file has, and its series file; the board rebuilt from the data machine's tables | 0 held figures in the file (below) |
| `f363151e9`, `8ff9bf11e` (26 Nov) | the board audit's words branches 3 (the week's on-peak block) and 4 (the strip's stale mark) | finding 2; the strip right today |
| `0fb807323`, `27f5bc4f2`, `87c74a2b5` (26 Nov) | the trader audit's words branches 1 (SPP real time "not computed"), 2 (the heat-rate line), 4 (the volatility and hours heads); 5 and 6 (the notes) on main too | drawn: say what the code does |
| `4be47cfef` (26 Nov) | the battery spread's formula: in either order, one hour each way, before losses, not what a battery earns | 34 of 34 battery rows carry it |
| `00fb0dc6d` (27 Nov) | a held board row carries no `heat_ref` (request 580) | 14 rows with it, all public |
| `8fcf85de3` (26 Nov) | no price file of a held grid served | 0 hourly or series files of a held grid |
| `26b00d06b`, `830eec3c6`, `15511cb2e` (26 to 27 Nov) | the data machine's and the runner's page files | today's file |

The files and their roles are as the first audit's table lists them (`site/app/board/page.tsx`, `site/components/board/BoardView.tsx`, `Workbench.tsx`, `site/lib/board.ts`, `warehouse/derived/board_page.py`, `page_keep.py`, `trader_view.py`, `docs/methods/price_board.md`); not repeated.

## How every number here was computed

- **The restatement:** the first audit's `restate_board.py`, run unchanged on today's file (parts rows, hours, spreads, week; the week also under `WEEK_PEAK=5x16`, the trader view's block). Written from the method notes, not the builder.
- **The second read's questions:** `second_read.py` (held grids in every public file, by id and count only; the stale rule by group; the 7-day counts; the day move's base; units; sources), `inputs_check.py` (the spread rows' hovers against their inputs), `week_prior.py` (which 7 days the week's change took, under three rules), `week_vs_row.py` (the week against the group's 7-day avg on eight board files since 22 November, from git), `spread_days.py` (day by day).
- **The drawings:** `draw_board.mjs` draws `BoardView` with the site's own code after `holdRows` (`node --import ./scripts/tsx-register.mjs`), on origin/main and on the five branches merged; for the builder's branches the interval words the next build would write are set from the builder's own constants (`basis_words.py`).
- Copies of every script and its printout: `docs/reviews/board-model-audit-2026-11-28/` (written to run from `runs/c11411/` of a worktree). No held grid's value is printed anywhere.

## The arithmetic re-done

| Figures | Compared | Agree | The gaps |
|---|---|---|---|
| Each row from its series file: latest; day, week, month, year and YTD moves (change, base date, percent where shown); 7-day and 30-day means and counts; 30-day low and high; 12-month mean, count, latest less it; one-year range, count, position; trend points | 21,801 on 1,114 rows | 21,784 | 14 at the fourth decimal (largest 0.00006: means of rounded values); 3 on the one kept row (Montana's gas to power plants, as on 26 November: no YTD, no 12-month mean, an older trend) |
| Daily means from the hours, to the cent | 80,824 days | 80,824 | to the fourth decimal the largest gap is 0.0024 (hours are rounded to the cent in the file) |
| On-peak, off-peak, on-peak less off-peak, by day | 7,263, 9,881, 7,263 | all, to the cent | |
| Battery spread, by day | 80,824 | all within 0.01 | 7,275 by 0.01: hours to the cent |
| The on-peak flag of each hour | 1,147,840 | all | |
| The day's high and low; the 7 and 30 days' peak hour, days, hours, hours above 100, 250, 1,000 | 34 rows | all | two peak hours within 0.005 |
| Hub spreads; spark; implied heat rate; dark; the eight cracks; Brent less WTI; day-ahead less real time | 24,778; 24,686; 4,925; 155; 59,474; 9,854; 33,001 | all, within 0.0001 | none |
| The spread rows' "Made of" hover: the hub's mean on its day, Henry Hub on its gas day, the figure made again, the gas day by the rule | 14 rows | 14 | |
| The week table under the trader view's block: day-ahead, on-peak, off-peak, real time less day-ahead, heat rate, their changes; largest real-time premium; hours 50 over; volatility | 188 on 11 hubs | 181 to the cent | the 7 changes of real time less day-ahead at ERCOT's six hubs and CAISO ZP26 (finding 1) |
| The week's day-ahead against the row's 7-day avg; the week's real time less day-ahead against the group's 7-day avg with its sign turned | 11; 9 | 11; 9 | none on today's file; SP15 and NP15 differ on the files of 22 and 23 November (finding 1) |

- **To the digit from the warehouse's own tables:** not re-done today. This machine's price tables end on 12 and 13 November (`iso_dam_hub_prices`, `iso_rtm_hub_prices`, `eia_fuel_spot_prices`) and `iso_trader_daily` on 21 October; the first audit did it at full precision for 26 August to 12 November (1,562 of 1,566 days, 4 by rounding), and those days are unchanged in today's series files (the restatement above agrees with them to the fourth decimal). The days since are restated from the page's own files only. A data request below asks the data machine for the trader table's ERCOT days of 12 to 26 November.
- **The rules found as the code does them** are the first audit's; not repeated.

## The questions the first read did not ask

| Question | What the code does, on today's file | Verdict |
|---|---|---|
| A day's move against the right prior | the newest value at least 1 day back, no more than 6 days older: for a fuel the prior trading day (Henry Hub, Brent, WTI on 17 November against 16 November); for power the prior delivery day (149 rows); the on-peak rows on 27 November against 25 November, Thanksgiving holding no on-peak hour (6 rows); SPP North's real-time on-peak rows against 20 November (5 days: SPP's real time has gap days); each base date on hover | **Right**; the "Day" label over 2 to 5 days on 8 rows is dated on hover |
| A week's move | the newest value at least 7 days back (172 daily rows at 7 days, 9 at 8: a trading day's week across a holiday) | **Right** |
| "7-day": calendar days or observations | every row's "7-day avg": the values held in the 7 calendar days to the latest, the count on hover (5 for a fuel, 2 to 7 for on-peak rows, 7 for power); the week table: the latest 7 days the trader table holds; its on-peak: the latest 7 weekdays | **Said on the rows; the week's hover said "the 7 days"** (finding 1); the on-peak's span (finding 2) |
| Units, and the dollars' basis | every row prints its unit (USD/MWh, USD/MW-hour, USD/MMBtu, USD/Mcf, USD/bbl, USD/gal, USD/t, USD/lb, USD/t CO2e, MMBtu/MWh, percent, MW, Bcf, MMcf); the cracks per barrel (gallons x 42, said); retail electricity converted from cents per kWh (x 10); every price nominal | **Units right**; the conversion and "nominal" unsaid (finding 5) |
| A stale row by one rule | rows, tiles, the group's lead, the strip and the volatility: past 3 days a power group's daily row, 10 another daily, 17 weekly, 132 monthly, 135 quarterly; the week's five means: no mark | **One rule but the week's means** (finding 3) |
| A row's source and time as its hover says | the date cell's hover is the latest's date and age; the name's hover the code, formula, interval and source; power rows name their tables; the spread rows' inputs agree (14 of 14) | **Right**, but the interval words of the heat rate and retail electricity (findings 4, 5) |
| A held grid's figure in the board file, a spark line, a download | `board.json`: 78 rows of NYISO, ISO-NE, MISO and PJM, every one with no figure, trend, extremes, inputs or `heat_ref`; no week line, no spike; no series or hourly file named for them; no hub spread with a held leg. Downloads: `/board/rows` after `holdRows`; the tables that mix grids (`iso_hub_prices_history`, `iso_zone_prices_history`, `iso_rtm_hub_prices`, `nyiso_as_prices`) are "license needed" and the download route refuses them (403) | **Right** |

## One rule changed at a time

| Choice the board makes | The other choice | Worth, on today's file | Said on the page? |
|---|---|---|---|
| The week's change on the 7 days before that the trader table holds | the 7 calendar days before, on the board's own rows | ERCOT Hub average's real time less day-ahead change -1.69 to +0.59; Bus average -1.62 to +1.03; Houston -1.80 to +0.17; North -1.77 to +1.49; South -0.82 to +1.37; West -2.38 to -0.66; CAISO ZP26 -5.78 to -6.69 | no: "the change is on the 7 days before" (finding 1) |
| The week from the trader table (current tables only) | the week from the board's own hours (history tables too) | today none in the week itself; on the file of 22 November SP15 -2.27 against -2.73, NP15 9.69 against 11.31; on the week to 22 November ERCOT Hub average -0.35 against -2.66 | no: the head said the two are one figure (finding 1) |
| The heat-rate week's end, unmarked at 7 days | marked stale past 3 days | 11 cells gain "stale"; no figure | no (finding 3) |

## Findings, largest effect first

| # | Severity | Finding | Effect | Fix | Branch |
|---|---|---|---|---|---|
| 1 | Medium | The week's 7 days and the 7 its change is on are the trader table's, which lacks days the board's rows hold; the hover said "the 7 days before"; the head said the group's 7-day avg is the same figure | ERCOT Hub average's real time less day-ahead change -1.69 against +0.59 on the 7 calendar days before; the sign differs at 5 of 6 ERCOT hubs | words; the rule: ruling | `wip/audit-board2-1` |
| 2 | Low | The on-peak week's head says its 7 weekdays "can run over 9 calendar days"; with a NERC holiday 10 or more | 18 to 27 November on today's file | words | `wip/audit-board2-2` |
| 3 | Low | The week's five means carry no stale mark | the heat-rate week 7 days old, unmarked beside stale heat rows of the same days | a mark | `wip/audit-board2-3` |
| 4 | Low | The implied heat rate's interval says "as the publisher reports it ... no weekend or holiday value" | the board's own ratio; its newest is a Saturday | words (builder) | `wip/audit-board2-4` |
| 5 | Low | Retail electricity's interval says "as the publisher reports it", converted from cents per kWh; the dollars' basis unsaid | 248 rows; no figure | words (builder, note) | `wip/audit-board2-5` |

## 1. The week's days are the trader table's (Medium; words, and a ruling)

- **Where.** `warehouse/derived/board_page.py`, `build_week`: `days_of` is the days any hub of the grid holds a measure on in `iso_trader_daily`; `week_of` the last 7, `prev_of` the 7 before. `warehouse/derived/trader_view.py` reads ERCOT's `ercot_dam_hub_prices` and `ercot_rtm_hub_prices` only, and writes a real-time day only with every interval of every hour; the board's rows read `ercot_all_hub_prices_history` and the other history tables too (`PRICE_TABLES`). `BoardView.tsx`, `weekWords`: "the 7 days to ...; the change is on the 7 days before"; the head of "RT minus DA, week": "its 7-day avg is this figure with its sign turned".
- **Why it is wrong.** A desk quoting "RT minus DA, week, change" reads the change on the calendar week before. On today's file the trader table lacks ERCOT's real time on 16 November (inferred: the board's change matches the 7 held days without 16 November at all six hubs within 0.0003, and the board's own hourly file holds a complete 16 November), so the prior week is 12 to 19 November without 16 November, eight calendar days. CAISO SP15's and NP15's real time lack 16 November everywhere, so their prior week runs over 12 to 19 November too, as the board's rows have it.
- **How much.** ERCOT Hub average: week -4.13 (20 to 26 November, as the file); change -1.69 as drawn, +0.59 on the 7 calendar days before (13 to 19 November, all held on the board's rows). Bus average -1.62 against +1.03, Houston -1.80 against +0.17, North -1.77 against +1.49, South -0.82 against +1.37, West -2.38 against -0.66; CAISO ZP26 -5.78 against -6.69. And on the file of 22 November (built 15:08 UTC), with both ending on 21 November, SP15's week read -2.27 where the group "Day-ahead minus real time, by hub" read a 7-day avg of 2.73 (6 values in 7 calendar days), NP15's 9.69 against 11.31.
- **The test.** `tests/test_audit_board2_1.py` on `wip/audit-board2-1`: from the page's hourly file the week (-4.13), the board's prior mean equal to the 7 held days without 16 November, and +0.59 on the calendar days (passes on main, on today's file); the rule in the two builders (passes); the words drawn (fails on main).
- **The fix on the branch, words only.** The five cells' hover: "the latest 7 days the grid's trader table holds this measure on, to ... (more than 7 calendar days when a day is missing there); the change is on the 7 such days before, not always the 7 calendar days before"; the head's: the group's 7-day avg is this figure with its sign turned "only when the two hold the same 7 days"; the workbench and the note the same. Drawn and read: pass. No figure moves.
- **For Samuel's ruling.** Default "left as it is". The other choice: the week built from the board's own hours, or its change on the 7 calendar days before (ERCOT Hub average's change -1.69 to +0.59 today; the sign turns at five ERCOT hubs).

## 2. The on-peak week's span over a holiday (Low; words)

- **Where.** `BoardView.tsx`, `WEEK_HEAD_TITLES.da_onpeak_mean_usd` (the fix of 26 November, finding 3): "so the 7 can run over 9 calendar days"; `price_board.md`: "its 7 values run over 9 calendar days".
- **Why it is wrong.** Seven weekdays run over 9 calendar days only in a week with no holiday. Thanksgiving (26 November) is off-peak, so on today's file the 7 run from 18 to 27 November at every public hub, 10 days; Christmas week does the same.
- **The test.** `tests/test_audit_board2_2.py` on `wip/audit-board2-2`: the span and the mean from three hubs' hourly files (passes on main); the head drawn (fails on main).
- **The fix on the branch, words only.** "so the 7 run over 9 calendar days, or 10 or more when a NERC holiday falls among them (Thanksgiving week: 18 to 27 November 2026)"; the note the same. Drawn and read: pass.

## 3. The week's means carry no stale mark (Low; a mark)

- **Where.** `BoardView.tsx`, `WeekTable`, `cell`: the end on hover only. The volatility cell beside it, the strip (the 26 November fix) and every power row are marked past 3 days (`weekStale`, `closeAge`).
- **Why it is wrong.** The rule of the read of 16 November (row 1: a stale number is never shown as current) held everywhere but here. The heat rate's week ends where Henry Hub allows: 21 November on a file built 28 November, 7 days, drawn as current, a screen above the group "Spark and dark spreads", whose three implied heat rate rows of the same days read stale.
- **The test.** `tests/test_audit_board2_3.py` on `wip/audit-board2-3`: the ages on the file (passes on main); drawn, exactly the means past 3 days marked (11, all heat rate), none on a copy dated the build's day (fails on main).
- **The fix on the branch, a mark.** "stale" beside a mean past 3 days, with the age on hover (`data-week-mean-stale`, its own attribute, so `test-board-read.mjs`'s volatility checks are untouched); the note's stale section says so. No figure moves.

## 4. The implied heat rate's interval words (Low; words, the builder)

- **Where.** `board_page.py`, `Board.add`: a row with no basis of its own takes `STEP_BASIS[freq]`; the heat rows (`build_spreads`) passed none, so they read "A daily value as the publisher reports it, dated its trading or operating day (a fuel or a rate has no weekend or holiday value)".
- **Why it is wrong.** No one publishes it: it is the hub's day-ahead mean over Henry Hub, and it has a value every complete day. Its newest on today's file is Saturday 21 November, on Tuesday 17 November's gas; each of the three series holds over a hundred weekend days.
- **The test.** `tests/test_audit_board2_4.py` on `wip/audit-board2-4`: the weekend values under words that say none (passes on main); the builder's `HEAT_BASIS` on the heat rows (fails on main).
- **The fix on the branch, words only.** `HEAT_BASIS`: "A daily ratio the board computes, not a published value: the hub's day-ahead mean of a complete local operating day over Henry Hub's spot price of that day, else of the newest trading day up to 4 days before. So it has a value on weekends and holidays, each on an earlier trading day's gas." It reaches the page at the data machine's next build. Drawn with those words set: pass.
- **Smaller, left as it is.** The cracks, the oil and gas spreads and Brent less WTI take the same default words; their dates are right (trading days only), and the formula beside them says the board makes them.

## 5. Retail electricity's unit, and nominal dollars (Low; words, the builder and the note)

- **Where.** `board_page.py`, the retail electricity rows: `STEP_BASIS["M"]`, "A monthly value as the publisher reports it". `eia_series.py` converts EIA-861M's cents per kilowatt-hour to USD/MWh (x 10, exact; the table's header says so). `price_board.md`: no word on the dollars' basis.
- **Why it matters.** The US all-sector price reads 146.20 USD/MWh where EIA prints 14.62 cents per kWh: right, but not "as the publisher reports it". And a desk comparing a one-year range or a 12-month mean wants to know the dollars are nominal; none is deflated.
- **The test.** `tests/test_audit_board2_5.py` on `wip/audit-board2-5`: 248 rows in USD/MWh under "as the publisher reports it" (passes on main); the builder's `RETAIL_POWER_BASIS` and the note's line (fails on main).
- **The fix on the branch, words only.** `RETAIL_POWER_BASIS`: "A monthly value as EIA-861M reports it, dated the first day of its month, converted from EIA's cents per kilowatt-hour to USD/MWh (x 10, exact); nominal dollars, as every price on the board." The note's common rules: every price is in nominal US dollars of its own date, and the one converted series is named. Drawn with those words set: pass.

## What was checked and found right

- **Every computed figure** from the page's own files, as the table above.
- **The held grids**, in the file, the spark lines, the series and hourly files and the downloads.
- **The fixes of 26 November** that landed, drawn: the strip's stale mark (today's strip day is 27 November, not marked; `tests/test_audit_board_4.py`, which marks a copy 5 days older, passes); the battery formula; the SPP real-time cells (6 hovers); the heat-rate line; the volatility and hours heads (`draw_main.txt`).
- **The drawings:** on origin/main and on the five branches merged, the week section's 255 visible numbers are the same, in order; the word "stale" goes from 6 to 17 (the 11 heat-rate weeks); the hovers change only as the branches say; no em dash on the page (`draw_main.txt`, `draw_trial.txt`, `numbers_same.out`).
- **The prior of every move**, the 7-day counts, the units, the spread rows' inputs.

## Not covered, or left open

- **Full precision from the warehouse's tables for 13 to 27 November**: this machine's tables end earlier; the data request below.
- **The cause of the missing 16 November in the trader table** is inferred from the figures, not read from `ercot_rtm_hub_prices`; the data request below asks for the count of its intervals that day.
- **The workbench's own arithmetic** and the spikes: as on 26 November.
- **Staleness that is the data's, not the model's** (each marked by the rule): EIA's daily spot prices end on 17 November (Henry Hub, Brent, WTI, products, the cracks: 11 days); ERCOT's load zones (24 rows) on 21 November and the real-time reliability adder on 20 November while ERCOT's hubs reach 27 November; ERCOT's ancillary prices on 30 October and SPP's on 3 October; the spark group on 21 November, as Henry Hub allows. Data requests below.

## Landing, rulings and data (returned to the chain's main session)

- **For landing (words only):** `wip/audit-board2-1` (`ec3d0d0cf`), `wip/audit-board2-2` (`bb6c941b0`), `wip/audit-board2-3` (`0e4650e09`), `wip/audit-board2-4` (`f1806c8c2`), `wip/audit-board2-5` (`86590b834`). They merge together onto origin/main of 28 November with no conflict. Branches 1 to 3 touch `site/components/board/BoardView.tsx` (1 also `Workbench.tsx`); 4 and 5 touch `warehouse/derived/board_page.py`, and reach the page at the data machine's next build.
- **For Samuel's ruling, default "left as it is":** finding 1, the week built from the board's own hours, or its change on the 7 calendar days before (ERCOT Hub average's real time less day-ahead change -1.69 to +0.59 on today's file; the sign turns at five of six ERCOT hubs).
- **Data requests:** (a) the count of `ercot_rtm_hub_prices` intervals on 16 November 2026 local, by hub, and of `ercot_all_hub_prices_history`'s, to confirm the cause of finding 1; (b) `iso_trader_daily`'s ERCOT and CAISO days of 12 to 26 November, to restate the week at full precision; (c) why EIA's daily spot prices end on 17 November on the board of 28 November; (d) why `ercot_zone_prices_history` ends on 21 November and the adders on 20 November while the hubs reach 27 November; (e) ERCOT's ancillary prices since 30 October and SPP's since 3 October (the first audit's finding 1 named them; still stale).

## Answers of 28 November

Session 11414 (chain 770). The desk (chain 760, session 11200) answered rows 76 to 81 of `docs/state/data_requests_five_tools.md`, which are this audit's data requests (a) to (e) and the failing test of "In short". Answer files: `docs/reviews/answers-c760-2026-11-28/audit_requests_73_77.txt` (and `.py`), `audit_request_77_trader_daily.csv`.

- **Request (a), row 76, why the trader table lacks ERCOT's 16 November.** Came back: ERCOT's operating day of 16 November is missing whole from the live real-time table (`iso_rtm_hub_prices` holds no interval of it: its 24 intervals dated the 16th in UTC are the 15th's), while `ercot_all_hub_prices_history` holds all 96 intervals of every hub. The live pull did not write that day and its window has passed it; a refill, from the history or by asking ERCOT again, is queued for when the data lock is next free. Settles: finding 1's cause, inferred in the audit, is confirmed. Once refilled, this week's prior 7 days become the 7 calendar days and its change reads as the other choice would (+0.59 at the Hub average); the rule stays the trader table's days, so any later missing day moves the week again. Samuel's ruling of finding 1 is unchanged (default: left as it is).
- **Request (b), row 77, the trader table at full precision.** Came back: 999 rows of `iso_trader_daily` for ERCOT's six hubs and CAISO's three, 12 to 26 November. Restated here (`board-model-audit-2026-11-28/request77_restate.py` and `.out`): every daily figure of the rows against the same measure made again from the board's own hours (rounded to the cent): day-ahead mean 135 of 135, on-peak 90 of 90 (by the 5x16 block), off-peak 135 of 135, real time 126 of 126, real time less day-ahead 126 of 126, hours 50 over 126 of 126, implied heat rate 90 of 90; the day's largest real time less day-ahead hour 118 of 126 to the cent, all 126 within 0.0092 (the hours are kept to the cent). The board's week table against the rows: the real time less day-ahead week and its change at all nine hubs, and the week's largest hour and hours 50 over, 36 of 36 to the fourth decimal. The trader table holds no 16 November in any of its 36 real-time series. Settles: the "Not covered" line on full precision for 13 to 27 November is done for the days the rows hold (the day-ahead week ends on 27 November, a day after them); the arithmetic is right from the warehouse side too, and finding 1's prior week is exactly the 7 held days without 16 November.
- **Request (c), row 78, EIA's daily spot prices ending on 17 November.** Came back: `eia_fuels` wrote no file on 26 and 27 November: EIA's API answered HTTP 504, and on the 27th its WTI series (RWTC) came back with a newest value of 3 November, so the connector's guard (no table more than 10 days stale) refused the whole table, Henry Hub and Brent with it. To be read again after today's GitHub run. Settles: a cause found, the data's and the publisher's, not the board's; the board marks the rows stale, as its rule says.
- **Request (d), row 79, ERCOT's load zones and real-time adder.** Came back: both are ERCOT's own cadence. The load zones come from ERCOT's yearly workbooks NP4-180-ER and NP6-785-ER, last published on 22 November, so they end with 21 November; the adders' run of 27 November found every document ERCOT lists already in the table. The hubs reach 27 November from the daily reports. Settles: a cause found; no fault of the board.
- **Request (e), row 80, ERCOT's and SPP's ancillary prices.** Came back: `ercot_as_prices` is held by ruling 2 of 6 November 2026 (ERCOT's `/misapp` and `/misdownload` paths, which its robots file disallows, are not asked again), so the daily run records it as skipped, newest hour 30 October; `spp_as_prices` was pulled once (4 October) and no scheduled step refreshes it. Settles: a cause found for each. ERCOT's stays stale by ruling; SPP's would need a new daily step (default: left as they are).
- **Row 81, `tests/test_session1116.py`.** Came back: its node script (`site/scripts/test-board-1116.mjs`) asked for at least 90 held rows carrying figures, and since chain 701's fix of 26 November the builder writes none; it now holds that no held grid's figure reaches the page either way; 3 passed. On `wip/c760-desk1` (commit `1da7fc6f5`), not yet on main at 16:10 UTC. Settles: the one failing test "In short" names is mended, at the desk's next landing.
