# The Grid tool's newer views, `/congestion` and `/conditions`: the second read, as a power fund's quant would read them

Session 11410, 28 November 2026, chain 770 (part D, in the form of chain 710's part B), the old laptop. Read as the quant of a power fund who would trade on the two views and wants them wrong. The first read was on 26 November (`docs/reviews/congestion-model-audit-2026-11-26.md`, `docs/reviews/conditions-model-audit-2026-11-26.md`); nothing found there is repeated here except to say whether its fix landed and whether its words still hold.

- Nothing changed on main. This file, its evidence folder (`docs/reviews/grid-views-model-audit-2026-11-28/`) and the report are on `wip/audit-gridviews-doc`. No table written, no lock taken, no default moved, no model called, no request to any service, no build, no browser.
- Each finding has its own branch, `wip/audit-gridviews-<n>`. Words branches 1 to 4 are merged as `wip/audit-gridviews-words`; with branch 5 (which carries the conditions words of 26 November, row 114) as `wip/audit-gridviews-words-all`.
- The addresses: https://erw-flame.vercel.app/congestion and https://erw-flame.vercel.app/conditions (both in review, in no menu).

## In short

- **The arithmetic is right.** Every figure the two default views print was re-done from the page files of 28 November (built 03:09 and 03:11 UTC) to the digit: on `/congestion` 245 of 245 drawn figures, both lists' order, the held line ("1,896 constraints bound in 123,193 constraint-hours over 331 days held in 2026, to 2026-11-27"), the chosen constraint (7,072 hours, its table and line summing to 7,072, darkest cell 62) and SPP North's table (darkest 30.54); on `/conditions` ERCOT's window (2026-10-24 to 2026-11-28, 841 hours), its peak (65,888 MW on 2026-11-02), its alerts (0) and the 7 by 6 status table, and each grid's opening view. 15,858 daily figures checked against the kept hours agree but for the roundings the first read named.
- **What changed since 26 November.** Congestion's four words fixes landed (`45e118e40`); each still says what the code does on the new file. Conditions' seven words fixes (row 114) did not land, and one of their sentences is now false (finding 5). The page files were rebuilt twice; SPP's hub prices now go back to 1 March 2014 (they started in 2022 on 20 November), and the method note did not follow (finding 4). SPP North now heads the places table (2.17 USD/MWh) where SDG&E did.
- **No figure on either page can be had from a download (finding 1, Moderate, words).** All seven tables are out of the site's live catalogue, and six of them out of Redivis version 1; the downloads line still sent a reader to Redivis. The page file is in the public repository and each congestion list can be ranked again from it, but nothing can be rebuilt from the hours.
- **"Hour 17" on `/congestion` is an hour off for anyone reading the operators' files (finding 2, Moderate, words).** Columns 0 to 23 are the hour that starts then; SPP and CAISO number hours 1 to 24 by their end, and the page did not say which.
- **Neither page said which edition of the data it draws (finding 3, Moderate, words).** Operators' days are re-read for about four days and then frozen (later corrections not taken; SPP's Winter Storm Uri repricing not read); EIA's demand is EIA's adjusted, imputed-where-needed series as of the newest file. Measured: nothing before November changed between the builds of 20 and 28 November on either page.
- **Window, clock, losses, counts, held grids.** Each figure's window and clock is now said on `/congestion`; on `/conditions` the operator line still claims local hours for UTC charts until row 114 lands. The congestion part is the operator's own, against its own reference, with losses apart (the 26 November words hold: the energy part is identical across each operator's places in all 193 months). "Hours bound" and "constraint-hours" are hourly day-ahead intervals, said. A missing hour enters no mean and counts as no binding; no place-year is short of its hours. No held or paused grid's figure reaches a file, chart or download beyond EIA's public demand.
- **For Samuel's ruling (finding 6):** end "the newest 35 days" on the last day of demand instead of the build's UTC day (today 36 days whose last holds no row): the window moves to 2026-10-23 to 2026-11-26 and no glance figure moves. Default: left as it is.
- **Fixes:** five words branches (one replaces row 114, whose own test now fails on today's files), one ruling, three data requests.

## The ground: each file and what it does

| File | What it does |
|---|---|
| `site/app/congestion/page.tsx`, `Decisions.tsx`, `site/lib/congestion.ts` | `/congestion`: two ranked lists of 25 constraints by operator and year, the chosen constraint's hour-by-month table and months, the places table (both operators), two places side by side. Opens on SPP, 2026, the constraint whose summed shadow price is largest, SPP North |
| `site/app/conditions/page.tsx`, `Decisions.tsx`, `site/lib/conditions.ts` | `/conditions`: per grid, the window line, the glance, hourly and daily strips (demand and forecast, out of service, constraints, ERCOT's adder), alerts, the status table. Opens on ERCOT, the newest window |
| `site/components/tool/TableDownloads.tsx` | The downloads line, shared by 29 pages; reads the live catalogue |
| `site/data/conditions/congestion.json`, `<grid>.json`, `index.json` | The page files, rebuilt by the data machine on 26 November (20:31 UTC) and 28 November (03:09 to 03:11 UTC) |
| `warehouse/derived/congestion_page.py`, `conditions_page.py` | The builders (unchanged since 20 November) |
| `warehouse/connectors/grid_congestion.py`, `grid_outages.py`, `eia930_region_hourly.py` | Where each hour is stamped, how long a day is re-read (`stale`: four days), which EIA value is kept (`value` is EIA's adjusted value where printed) |
| `docs/methods/grid_congestion.md`, `grid_conditions.md` | The method notes |
| `warehouse/supabase/live_set.yaml`, `warehouse/redivis/release_v1.py` | Whether a table can be downloaded from the site or from Redivis |
| `docs/state/data_requests_five_tools.md`, rows 28 to 34 | The first read's data requests, all answered by the desk on 26 November |

## How every number here was computed

- **The page's own code:** `draw_cong.mjs` and `draw_cond.mjs` (the first read's draw scripts, the site's loaders, `Brand` as a plain wrapper, every network read refused) draw five views of `/congestion` and eight of `/conditions` on main and on each branch; `draw_note.mjs` draws a method note as `/data/methods/<slug>` renders it. `cmp_figs.py` compares every marked figure of two drawings.
- **The independent restatement:** the first read's `cong_restate.py` and `cond_restate.py` (standard library, written from the notes and the page's words, not from the page's code), run unchanged on the files of 28 November.
- **The new questions:** `m_cong.py` (days and hours held against the clock, the energy part by month, the lists and their labels, the builds of 20 and 26 November against today's), `m_cond.py` (the same for the seven grid files, missing hours in the kept windows, where demand and forecast stop, any figure in a held strip), `m_window.py` (finding 6).
- Every script and printout is in `docs/reviews/grid-views-model-audit-2026-11-28/`; the drawn text of main and of the merged branch in its `drawn/`.

## The arithmetic re-done (files of 28 November)

| Figures | Compared | Agree | The gaps |
|---|---|---|---|
| `/congestion` default (SPP, 2026): two lists of 25 (hours, mean, highest, summed), nine places (mean LMP, congestion part, share, hours above and below zero) | 245 drawn | 245 to the digit against the file; 206 exactly and 39 within the months' rounding when rebuilt from the months | sums by 1 to 3, two means by 0.01 (months are kept to the cent) |
| The lists re-ranked from the file's detailed constraints | 50 ranks | 50 | |
| Held line, chosen constraint, its table and line, SPP North's table | 7 | 7 | SPP North's year mean from its table weighted by days: 2.172 against 2.17 |
| `/conditions` default (ERCOT) and each grid's opening view: window, hours drawn, glance figures and days, alerts count, status table | every figure | every figure | |
| Daily figures against the kept hours (seven grids) | 15,858 | all but 215 | CAISO 9 and SPP 63 outage means 0.1 MW apart (the hours are kept to 0.1); ERCOT 143 adder counts (adders above zero kept as 0.0, the first read's finding 6) |
| Alerts by day against the list | 6,143 days | all | |

## What changed since 26 November

| What | Since | Effect on what a reader sees |
|---|---|---|
| Congestion words, findings 1, 2, 3, 4 and 7 of 26 November | landed `45e118e40` (26 November) | the reference line, "no contingency named", the newest day held, SPP's western area, UTC days said; every one still true on the new file (below) |
| Conditions words, findings 2, 5, 6, 8, 9, 10 and 11 of 26 November | **not landed**: row 114 (`wip/audit-conditions-words`, head `3d0037e90`) requested again on 26 November and still waiting | the alerts still read "in force" though they count rows; "none held" still rests on ERCOT notices last read on 19 October (the table's newest notice 15 October, no scheduled run); the operator line still says local hours for UTC charts; one of its new sentences is now false (finding 5) |
| Page files rebuilt (26 and 28 November) | data machine | windows end on 27 November (congestion) and 28 November (conditions); SPP's hubs now from 1 March 2014 (8 more years in the places' chooser); SPP North (2.17) now first in the places table, SDG&E (2.10) second |
| Data requests 28 to 34 answered (26 November) | desk | sizes the first read's findings: CAISO rows above distinct constraints in 540 of 8,760 hours (finding 9 of conditions); CAISO derates 18.9 percent of "out of service" (finding 10); PJM 6 days whose peak moves under the ERW's screen (finding 1); SPP's ceiling-priced hours 0 to 46 a year |
| Code of either page or builder | none since 26 November but the landed words | |

### The landed words of 26 November, against the code and the new file

- **The reference line** ("the energy part is the same at every place of one operator"): true in all 153 SPP months (now from March 2014) and 40 CAISO months.
- **"(no contingency named)" and the element hint:** true; on the new file SPP's every-year list also splits TEMP89_22229 (rows 4 and 22) and TMP109_22593 (21 and 23) the same way. One case the words do not name: CAISO renamed a contingency, "PG1 MERCED 115|70 BK2" to "PG1 MERCED 115-70 BK2", between February and March 2019, so 34112_EXCHEQUR to LE GRAND stands at rows 9 and 15 (6,830 and 4,698 hours, never overlapping). It is part of the 26 November ruling on joining keys; no new branch.
- **The newest day held, the places' hours held, each place's days, UTC days:** true (the newest day 2026-11-27; 182 of SPP's 614 and 125 of CAISO's 480 first and last dates fall on another day by the operator's clock).
- **SPP's western area:** true as words. **The ERCOT decision:** true.

## The questions the first read did not ask

| Question | `/congestion` | `/conditions` |
|---|---|---|
| Is each figure's window said? | yes: year and newest day on the held line, hours held on the places caption, each place's days under the chart, "every year held" on the constraint's table | yes for days; the window "the newest 35 days" is 36 days and its last day holds no row (finding 6; the words are in row 114, corrected by finding 5) |
| Is the clock said? | days, months, years: the operator's; the constraint's first and last day: UTC, said; **the hour of the day: unsaid which hour (finding 2)** | days local, said; hourly charts UTC, unsaid until row 114 lands |
| Congestion apart from losses and energy, as the operator defines them? | yes: the operator's congestion part (SPP's MCC, CAISO's congestion component) against the operator's own reference; losses in the file, not drawn, said; the share divides by the whole LMP, said | not a price page; the constraint strip is counts and the largest shadow price, said |
| "Binding": hours, intervals or days? | hours of the hourly day-ahead market ("Hours bound", "constraint-hours"); an element under two contingencies counts twice, said | the hourly chart is rows an hour, the daily chart rows a day; "(constraint, hour) pairs" is wrong by contingencies until row 114 lands (CAISO 1.5 rows a day above distinct, request 32) |
| First-published or revised? | neither said (finding 3): a day is re-read for about four days, then frozen; SPP's Uri repricing not read | neither said (finding 3): EIA's adjusted series as of the newest file; operators' days frozen after four days; alerts as last read |
| How a missing interval enters | a price day is written only whole (decision 7); a constraint has a row only when it bound, so a missing day reads as no binding; CAISO has 5 days since 2015 with no binding row, SPP none; no place-year short of its clock's hours | a day's peak, mean and count are over the hours held, and the page does not say how many; in the kept windows 2 demand days are short (MISO 26 November, 23 of 24; PJM 1 November, 24 of 25) and constraint hours with no row count as none bound. Minor, no branch |
| Can a reader reproduce a top-ten list from the download alone? | **no: there is no download (finding 1)**; from the page file in the repository, yes (each list re-ranked from the file: 50 of 50) | no download (finding 1); the daily figures are in the page files |
| Does a held grid's figure reach a file, chart or download? | no: the file holds SPP and CAISO only; ERCOT, PJM, NYISO, ISO-NE and MISO are named with reasons, no number | no: in the held strips of PJM, NYISO, ISO-NE and MISO (and ERCOT's outages and constraints) 0 daily and 0 hourly figures; only EIA-930 demand, EIA's public publication, is drawn for them; no alert row for any grid but CAISO and ERCOT |

## One rule changed at a time

| Choice the page makes | The other choice | Worth (files of 28 November) | Said? |
|---|---|---|---|
| `/conditions`' newest window: the build's UTC day less 35 days, to that day | 35 days ending on the last day of demand | 2026-10-24 to 2026-11-28 (36 days, the last with no row, the one before it the forecast only, SPP neither) becomes 2026-10-23 to 2026-11-26 on every grid; no glance figure moves on any grid | the window's dates are; that its end carries nothing, no (finding 6) |
| Each day kept as read about four days after it | read again each run | nothing before November changed between the builds of 20 and 28 November: 577 place-months, 1,902 constraint-years, 21,440 grid-days (to 18 November) | no (finding 3) |
| Hours numbered 0 to 23 by their start | 1 to 24 by their end, as the operators' files | every column moves one to the right; no figure changes | no (finding 2) |

## Findings, largest effect first

| # | Severity | Finding | Fix | Branch | Head |
|---|---|---|---|---|---|
| 1 | Moderate | No figure of either page can be had from a download: the seven tables are out of the live catalogue, six out of Redivis version 1, and the line said "every table is on Redivis" | words: each page names where its figures are (the page files in the repository) | `wip/audit-gridviews-1` | `0ef414939` |
| 2 | Moderate | `/congestion`'s hour-by-month tables number hours 0 to 23 by their start; the operators number them 1 to 24 by their end; unsaid | words: under each table, the clock decision, the note | `wip/audit-gridviews-2` | `ec1628b72` |
| 3 | Moderate | Neither page says which edition it draws (frozen after four days; EIA's adjusted and imputed series as of the newest file; alerts as last read) | words: each page's first decision, both notes | `wip/audit-gridviews-3` | `bd60b2d9a` |
| 4 | Minor | `/congestion`'s method note says SPP's archived price years are not read and its constraints run "from 2025"; the file holds both from 1 March 2014; the replication's stop of 26 November unsaid | words: the note | `wip/audit-gridviews-4` | `ec25ce82a` |
| 5 | Minor | Row 114's new operator line, "the days after it carry the forecast only", is false on today's files (SPP's forecast ends with its demand; the window's last day holds no row), and its own test fails on them | words, on row 114's branch with main merged; replaces row 114 | `wip/audit-gridviews-5` | `f7d7834db` |
| 6 | Minor | `/conditions`' newest window ends on the build's UTC day: 36 days, the last empty | figure: test only, for Samuel's ruling | `wip/audit-gridviews-6` | `51f6b0545` |

- Each words branch was drawn with the site's own code and read once: every drawn figure equal to main (`cmp_figs.py`, five congestion and eight conditions views), the new words in place. Tests: each branch with every test file that reads the two pages, their notes or `TableDownloads` (84 to 270 passed a branch); `wip/audit-gridviews-words` 303 passed; `wip/audit-gridviews-words-all` 329 passed. Each words test fails on main (its strings are new); each facts test passes on main.

## 1. No figure can be had from a download (Moderate; words)

- **Where.** `TableDownloads` keeps a table only if the live catalogue lists it. `live_set.yaml` puts the four congestion tables, `generation_outages_hourly`, `grid_all_alerts` and `eia930_ba_demand_hourly` under `catalogue_hold` ("/congestion and /conditions read site/data/conditions/, not the live set"), and `ercot_rtm_price_adders` under `review_hold`, which the catalogue leaves out. So both pages drew "this page's tables are not in the site's live set; every table is on Redivis (version 1 pending release)". `release_v1.py` holds six of the seven out of version 1 ("first written on 20 November 2026 ... after the v1 package was prepared; not on Redivis"); only `ercot_rtm_price_adders` is in it.
- **Why it matters.** A quant who wants to check a top-ten list, or to weight it differently, is sent to a dataset that does not hold the table. The page files are public (the site links the repository elsewhere): each congestion list can be ranked again from `congestion.json` (every constraint in any year's top 25 is detailed in it, so re-ranking the detailed set gives the same 25: checked, 50 of 50), but no figure can be rebuilt from its hours anywhere.
- **The fix, words only.** `TableDownloads` takes an optional `missing`, drawn only while none of the page's tables is in the catalogue; every other page is unchanged (the session 333 line is kept word for word). `/congestion`: "none yet. This page's four tables are in neither the site's live set nor Redivis: they were first written on 20 November 2026, after Redivis version 1 was prepared. Every figure the page draws is in its page file, site/data/conditions/congestion.json (linked), in the ERW's public repository: each constraint's year and month figures for every constraint in any list (so each list can be ranked again from the file), and each place's months and years, but not the hours they are counted and averaged from." `/conditions` the same for its five tables, naming `ercot_rtm_price_adders` as in version 1, not yet released.
- **The test.** `tests/test_audit_gridviews_1.py`.
- **Beside it.** Putting the tables in Redivis version 1 or the live set is the owner's (an upload is a person's, rule 6).

## 2. Which hour "hour 17" is (Moderate; words)

- **Where.** The heat tables' columns `0` to `23`. The connector stamps an hour by its start (`spp_time(GMTIntervalEnd) - 1 hour`; CAISO's `INTERVALSTARTTIME_GMT`), and `congestion_page.py`'s `hod` is the local hour of that start. SPP's files (`Interval`, the hour's end) and CAISO's (`OPR_HR`, 1 to 24) number the hours by their end.
- **Why it matters.** The question a trader asks of the table is which hours a constraint binds, to set it beside an hourly product or a shape. Read as hour ending, every column is an hour early. The clock-change days (hour 1 holds two hours in November, hour 2 none in March) were also unsaid.
- **The fix, words only.** Under each table: "Hour 0 is the hour from midnight to 1:00, which the operators' files call hour ending 1; hour 17 is hour ending 18. On the day the clocks go back, hour 1 holds two hours; on the day they go forward, hour 2 holds none." The clock decision and the note's decision 10 say the same.
- **The test.** `tests/test_audit_gridviews_2.py`.

## 3. Which edition (Moderate; words)

- **Where.** `grid_congestion.stale`: a day is fetched again only while it is within four days of the run; `fetch_raw` then reuses the saved copy (CAISO: while the month request's last day is). `grid_outages.py` uses the same rule. SPP's repriced files of February 2021 are named in the gaps and not read (note, decision 9). `eia930_region_hourly.py`: `value` is EIA's adjusted value (after its checks and imputation) wherever EIA prints one, else the reported value; each build reads EIA's newest six-month files, which EIA rewrites as balancing authorities revise. The alerts are each source as last read.
- **Why it matters.** A backtest needs to know whether the series is what was known on the day or what is known now. Both pages said only "as published".
- **How much.** Between the page files of 20 and 28 November 2026: 0 of 577 place-months and 0 of 1,902 constraint-years before November changed on `/congestion`; 0 daily figures before 19 November changed on any of the seven `/conditions` files. How many of EIA's hours are imputed is not measurable here (data request c).
- **The fix, words only.** Each page's first decision gains "Which edition: ...", and each method note the same with the measure.
- **The test.** `tests/test_audit_gridviews_3.py`.

## 4. The congestion note on depth and on its replication (Minor; words)

- The note said SPP's constraints run "from 2025, deepening a year at a time toward 2014" and that SPP's archived price years "are not read until a later session chooses to". The files built from 26 November hold SPP's constraints and both hubs from 1 March 2014, CAISO's constraints from 1 January 2015. The note's replication section named only the parts check; `replicate.py` stopped on 26 November (request 31: the page file of 20 November against tables that already held SPP's hubs from 2014). Fixed in the note; drawn as `/data/methods/grid_congestion` draws it. Test `tests/test_audit_gridviews_4.py`.

## 5. Row 114's operator line, against today's files (Minor; words)

- **Where.** `wip/audit-conditions-words` (`3d0037e90`) adds `demandEnds`: "EIA's demand is held to <day>; the days after it carry the forecast only." On the files of 28 November every grid's demand ends on 2026-11-26, its forecast on 2026-11-27 (SPP: 2026-11-26), and the window's last day, 2026-11-28, holds no row. So the sentence is false for SPP and for every grid's last day, and the branch's own `test_audit_conditions_11.py` fails on these files (IndexError: it looks for the window's last row).
- **The fix, words only,** on a branch from `3d0037e90` with origin/main merged in (clean): the line names both last days ("EIA's demand is held to 2026-11-26 and its forecast to 2026-11-27; no demand or forecast is held after 2026-11-27"; SPP: "EIA's demand and forecast are held to 2026-11-26; no demand or forecast is held after it"), and test 11 reads the last day of demand. Drawn: eight views, every figure equal to main. Test `tests/test_audit_gridviews_5.py`. **This branch replaces row 114**: landing `3d0037e90` as it stands would put a failing test on main.

## 6. The newest window (Minor; a figure, for Samuel's ruling)

- `conditions_page.py`: `recent = (today - 35 days, today)`, today the build's UTC day. EIA's demand reaches the files one to two days later, so the window is 36 days whose last holds nothing. Ending it on the last day of demand moves it to 2026-10-23 to 2026-11-26; no glance figure moves on any grid today. Test `tests/test_audit_gridviews_6.py` (passes on main). Default: left as it is.

## The rulings of 26 November, measured again on the files of 28 November

- Congestion 1 (one operator's places a table): SPP North now 1 of 9 (2.17), stays 1 of 2; SDG&E 2 of 9 becomes 1 of 7.
- Congestion 2 (an element's keys joined): TEXAS_CO_TXPS_TXCO_PHSHFT_PS 60,293 and 31,835 hours unchanged (92,128 joined); add CAISO's renamed contingency at EXCHEQUR to LE GRAND, 6,830 and 4,698 (11,528, which would stand third of CAISO's every year held).
- Congestion 3 (the operator's own days): 182 of 614 SPP and 125 of 480 CAISO dates move back a day.
- Conditions 1 (the ERW's screen on EIA's demand): PJM's COVID window still prints 215,682 MW on 2020-04-09 (drawn); request 34 found 6 PJM days whose peak moves (that day to 79,156 MW).

## What was checked and found right

- Every figure of both default views and each grid's opening view, against an independent restatement and against the page's own code.
- The congestion part is the operator's own, against its own reference; losses are in the file and said; the share divides by the whole LMP and says so.
- Places: no place-year short of its clock's hours; the price day is written only whole.
- No held or paused grid's figure in any file, chart or download.
- The landed congestion words of 26 November, on the new file.

## Not covered, or left open

- The hourly tables are not on this machine; how much of EIA's demand is imputed, and SP15's October gap after the rebuild, are data requests.
- The site was not built; the downloads line was read from the code and the catalogue's lists, not from a live page.
- `/grid`'s own views were audited on 26 November and are not re-read here.

## Rows for the main session to write

- **Landing (words), best as one:** `wip/audit-gridviews-words-all` (`5f5ea7ec0`): findings 1 to 5 and row 114's seven words fixes, clean on origin/main; 329 tests pass; drawn and read. It replaces row 114 (`3d0037e90`, whose test 11 fails on today's files). Or `wip/audit-gridviews-words` (`c9fa1bb08`, findings 1 to 4, without row 114). Each alone: `-1` `0ef414939`, `-2` `ec1628b72`, `-3` `bd60b2d9a`, `-4` `ec25ce82a`, `-5` `f7d7834db` (row 114 plus its fix). Branch 1 conflicts with branch 5 in `site/app/conditions/page.tsx` (resolved in words-all), branches 2 and 3 in the note (resolved in words).
- **For Samuel's ruling, default "left as it is":** finding 6, `wip/audit-gridviews-6` (`51f6b0545`): end `/conditions`' newest window on the last day of demand (2026-10-24 to 2026-11-28 becomes 2026-10-23 to 2026-11-26; no glance figure moves).
- **Data requests:** (a) `price_congestion_hourly` `lmp_dam` at `TH_SP15_GEN-APND` against `iso_dam_hub_prices`, hour by hour, 1 to 21 October 2026: the page file rebuilt on 28 November still gives October 46.75 against the warehouse's 46.78, and request 29 found 22 to 31 October equal, so the gap is earlier in the month. (b) `replication/congestion/replicate.py` on the page file of 28 November and the tables it was built from (request 31's stop was an old file against newer tables). (c) `eia930_ba_demand_hourly` for the seven grids since July 2018: the hours whose `x_basis` is adjusted and whose value differs from `x_value_reported`, by grid and year, and the local days whose peak moves; it sizes how much of `/conditions`' demand is EIA's imputation.

## Answers of 28 November

Session 11414 (chain 770). The desk (chain 760, session 11200) answered rows 73 to 75 of `docs/state/data_requests_five_tools.md`, which are this audit's data requests (a) to (c). Answer files: `docs/reviews/answers-c760-2026-11-28/audit_requests_73_77.txt` (and `.py`), `congestion_replicate.txt`.

- **Request (a), row 73, SP15's October gap.** Came back: 504 hours of 1 to 21 October in both tables, 486 equal to the cent; the 18 that differ are all CAISO's operating day of 20 October (07:00 UTC on the 20th to 06:00 UTC on the 21st), by up to USD 108.07 (13:00 UTC: 59.93 against 168.00). Cause: `iso_dam_hub_prices` kept CAISO's first day-ahead publication of that day (read 00:12 UTC on 20 October); `price_congestion_hourly` read the day on 20 November, after CAISO had published it again. The 21 days' means, 48.7485 against 48.7854, account for the whole October gap (46.75 against 46.78). Settles: a cause found, and a measured case for finding 3 (which edition): two ERW tables hold two publications of the same CAISO day, and neither page nor note says which a table keeps. The desk leaves it as read: which publication a table keeps is the method's to say.
- **Request (b), row 74, the congestion replication.** Came back: `replication/congestion/replicate.py` on the page file of 28 November, 13,508 of 13,508 figures equal. Settles: finding 4 confirmed as the audit read it; the stop of 26 November was an old page file set against newer tables, not a fault of the replication. The note's replication section can say the run passes.
- **Request (c), row 75, EIA's adjusted demand.** Came back in part: of 513,831 hours of the seven grids since July 2018 holding both values, EIA's adjusted demand differs from the reported value by more than 0.5 MW in 8: PJM 7 (2019 1, 2020 3, 2021 3) and SPP 1 (2023). The local days whose peak moves were not counted (at most 8). Settles: a figure measured. EIA's adjustment is negligible for the seven grids `/conditions` draws, so finding 3's EIA half matters in words only; its operators' half (which publication of a day a table keeps: a day pulled daily, or read again in a later rebuild) is the one request (a) shows can move a price.
