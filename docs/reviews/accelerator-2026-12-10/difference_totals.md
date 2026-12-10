# The difference, counted: totals

Energy Research Warehouse (ERW). Written by `build_difference.py` from `difference.csv`'s rows; recount with `python docs/reviews/accelerator-2026-12-10/build_difference.py --check`. What each word means is in `difference.md`.

Public tables: 601. Rows: 176,537,603.

## 1. Beside PUDL, every public table

| | Tables | Share of tables | Rows | Share of rows |
|---|---:|---:|---:|---:|
| holds | 67 | 11.1% | 73,111,379 | 41.4% |
| holds in part | 23 | 3.8% | 2,221,513 | 1.3% |
| planned | 5 | 0.8% | 9,161,015 | 5.2% |
| not listed | 506 | 84.2% | 92,043,696 | 52.1% |
| All | 601 | 100.0% | 176,537,603 | 100.0% |

## 2. Beside PUDL, by where the table comes from

| | Tables | Rows | holds | holds in part | planned | not listed |
|---|---:|---:|---:|---:|---:|---:|
| Read from a publisher | 478 | 149,619,826 | 64 | 23 | 5 | 386 |
| Computed or extracted by the ERW | 123 | 26,917,777 | 3 | 0 | 0 | 120 |

Of the 123 tables the ERW computes or extracts, 22 are computed from a source PUDL holds and 12 more in part (column `pudl_holds_an_input`).

## 3. The same count for tables about the United States only

PUDL's stated subject is US energy data [P1]. Leaving out the 127 tables about other countries: 474 tables, of which 67 holds, 23 holds in part, 5 planned, 379 not listed.

## 4. By kind, beside PUDL and Grid Status

| Kind | Tables | Rows | PUDL holds | holds in part | planned | not listed | Grid Status describes |
|---|---:|---:|---:|---:|---:|---:|---:|
| outside the United States | 127 | 14,047,370 | 0 | 0 | 0 | 127 | 3 |
| fuels | 99 | 5,543,354 | 0 | 5 | 2 | 92 | 0 |
| grid operations (demand, generation, forecasts, curtailment, outages) | 79 | 59,301,811 | 20 | 10 | 0 | 49 | 30 |
| projects, plants and places | 39 | 1,926,629 | 0 | 0 | 1 | 38 | 0 |
| federal forms | 38 | 5,690,286 | 31 | 4 | 0 | 3 | 0 |
| weather, water and hazards | 35 | 25,595,988 | 0 | 0 | 0 | 35 | 0 |
| wholesale prices and congestion | 33 | 17,429,103 | 0 | 0 | 0 | 33 | 17 |
| interchange | 21 | 27,009,817 | 14 | 0 | 0 | 7 | 13 |
| emissions | 19 | 11,079,354 | 0 | 0 | 2 | 17 | 2 |
| capital and deals | 18 | 420,076 | 1 | 3 | 0 | 14 | 0 |
| storage operations and revenue | 17 | 4,293,140 | 1 | 0 | 0 | 16 | 4 |
| queues and waits | 15 | 92,183 | 0 | 0 | 0 | 15 | 6 |
| policy, alerts and events | 14 | 51,089 | 0 | 0 | 0 | 14 | 0 |
| large-load rules and tariffs | 12 | 1,015 | 0 | 0 | 0 | 12 | 0 |
| ERW models and boards | 11 | 2,437,817 | 0 | 0 | 0 | 11 | 0 |
| people and the economy | 11 | 314,983 | 0 | 1 | 0 | 10 | 0 |
| ancillary services | 8 | 1,268,200 | 0 | 0 | 0 | 8 | 0 |
| news and attention | 5 | 35,388 | 0 | 0 | 0 | 5 | 0 |
| All | 601 | 176,537,603 | 67 | 23 | 5 | 506 | 75 |

## 5. Found on neither's pages

Tables that are "not listed" beside PUDL and "not found" beside Grid Status: 464 of 601 (66,178,724 rows); about the United States only, 340 of 474.

## 6. Where the ERW repeats PUDL's work

Tables marked `erw_should_read_pudl`: 55, with 58,748,274 rows (33.3% of the ERW's public rows). One table already reads PUDL: `ferc714_planning_area_forecasts`.

