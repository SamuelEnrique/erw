# caiso_curtailment_hours: the clock hours in which CAISO curtailed wind or solar

Energy Research Warehouse (ERW), chain 910, session 23012 (builder 3), 14 December 2026. Not committed, not pushed.

- Module: `warehouse/analysis/research/q_caiso_curtailment_hours.py` (NAME `caiso_curtailment_hours`). Test: `tests/test_session23012_research_caiso_curtailment_hours.py`.
- Table: `caiso_curtailment_intervals` (CAISO, public; `docs/methods/caiso_curtailment_intervals.md`). Read from `C:\Users\lossa\Documents\erw\runs\c910\in`, read-only.
- Outputs beside this file, in `caiso_curtailment_hours/`: `prove.out`, `three_wordings.json`, `engine_log.txt`, `handcheck.out`, and the stored files of the EXAMPLE question. Scripts (git-ignored): `runs/c910/b3_prove.py`, `runs/c910/handcheck_caiso_curtailment_hours.py`.

## What the table holds, and so what is answered

The prompt expected that 2025 might not be held at interval level. It is: the table holds CAISO's five-minute curtailment rows (MW) from 1 January 2019 to 31 December 2025, and from 1 January 2026 the Daily Renewable Report's hourly MWh by fuel (the "hourly from 2026-01-01" of `decision_records.py` is the change of source, not the start of the record). Its day rows (`curtailed_<fuel>_day_mwh`, one for every Pacific day covered) run from 2019-01-01 to 2026-12-03. So 2019 to 2025 are whole years, and 2026 is whole from January to November.

The module counts the clock hours of Pacific standard time (UTC-8 all year, said on the card) in which the curtailed energy of the fuel asked (solar, wind, or both together) is above zero, or above a threshold the question names in MWh or MW (an hour's mean MW is its MWh); the MWh curtailed in those hours; and the share of the period's hours. The period is a year, a month named with its year, or a year so far (January to its latest whole month); with none named, the latest whole year held. A period is answered only when the day rows hold every Pacific day it touches (a daylight-saving month touches the first day of the next month by one hour). Every reason is counted together, and the card says so, with the local and system MWh beside it.

## 1. Three wordings agree: PASS

| Wording | Picked by | Python file |
|---|---|---|
| In how many hours of 2025 was CAISO curtailing solar, and how many MWh did it curtail in those hours? | caiso_curtailment_hours | 14 numbers, all matched |
| How many hours in 2025 did CAISO curtail solar, and how much energy was curtailed in those hours? | caiso_curtailment_hours | 14 numbers, all matched |
| Count the hours of 2025 with solar curtailment in California, and the MWh curtailed in them. | caiso_curtailment_hours | 14 numbers, all matched |

The three cards' numbers are equal (`caiso_curtailment_hours/three_wordings.json`). No figure of `numbers` is left unprinted by the Python file.

Headline (2025, Pacific standard time): CAISO curtailed solar in 4,082 clock hours, 46.6% of the year's 8,760, and 3,482,323 MWh in those hours (local congestion 2,912,133 MWh, system oversupply 570,190 MWh). 3,896 of the 4,082 hours held more than 1 MWh. The largest hour held 9,382 MWh (from 15:00 on 18 March 2025).

## 2. The question of the thirty (b06, expected "unsure"): answered as typed

It is wording 1 and the module's EXAMPLE. Before this module `curtailment_year` took its words and answered with the year's MWh alone, with no count of hours.

## 3. Refusals (all in `caiso_curtailment_hours/prove.out`)

| Question (the b06 wording, changed as shown) | Outcome |
|---|---|
| New York, MISO | refused by the engine before any module: a held grid |
| ERCOT | no written answer takes it (ERCOT publishes no curtailment figure) |
| SPP | refused by the module, by name: SPP's curtailment is held by day, not by hour, in the tables an answer may read |
| "hours of 2026" | refused: 28 days of 2026 are not in the table; it names what is held (2019-01-01 to 2026-12-03, whole years 2019 to 2025) and that "2026 so far" is answered |
| "hours of 2018", "hours of December 2026" | refused: not held for every day |
| "for local congestion" | refused: every reason is counted together |
| "less than 100 MWh of solar" | refused: hours below a threshold are not counted |
| "while prices were negative" | refused by the engine: a measure (price) the answer does not give |
| "the longest run of consecutive hours" | refused: a run of hours is not the count |
| "hours of 2024 and 2025" | refused: more than one year |
| "How much wind and solar did CAISO curtail in 2025, in MWh, against the year before?" | stays with `curtailment_year` |

Also read from a question (each reproduced by its Python file): wind in 2025 (2,918 hours, 283,305 MWh); wind and solar together in 2025 (4,868 hours, 3,765,628 MWh); more than 1,000 MWh of solar in an hour (907 hours of 2025, 2,687,222 MWh); at least 2,000 MW (513 hours); 2026 so far (January to November 2026: 4,474 hours, 5,137,255 MWh); November 2026 (330 hours); June 2025 (439 hours); no period named (2025, said so).

## 4. Hand check by another route: 11 of 11 match

`runs/c910/handcheck_caiso_curtailment_hours.py` (the csv module only, no code of the module). Route one: each five-minute solar row's start turned into a Pacific standard clock time with `datetime`, kept when that clock year is 2025, added by clock hour as exact decimals. Route two, for the MWh: the table's own 365 day rows of 2025, which the module reads only to see that the year is whole: 3,482,322.883 MWh against the card's 3,482,322.875. The method note's cross-check with EIA gives the same year (solar 3,482,322.8 MWh). The hours counted fall between 04:00 and 20:00 on the Pacific standard clock (`caiso_curtailment_hours/handcheck.out`).

## 5. It steals no question

`runs/c910/pick_regress.py` at the end of the session: "questions: 192 | modules now: 46 | picks that moved: 0" (`b3_pick_regress.out` beside this file). The module has four word groups against `curtailment_year`'s three, and needs the word "hours" with a phrase of counting ("how many hours", "count the hours", "hours of 20" and the like), so `curtailment_year` keeps every question that does not ask for hours.

Two questions outside the 192 change hands, both on purpose: the SPP wording above went to `curtailment_year`, which answered an hours question with the year's MWh, and is now refused by name; the negative-price wording went to `hub_price_year` and is now refused as a measure the answer does not give.

## 6. Tests

`tests/test_session23012_research_caiso_curtailment_hours.py`: 9 tests, 9 passed. The pick for the three wordings and the refusals, `curtailment_year` keeping its questions, the question read or refused by name (a threshold's "2,000" not read as a year), the Pacific days a span of standard time touches, and on a made-up table written into a temporary folder: the numbers, the last hour of the standard-time year, a threshold, both fuels, hourly rows, a month refused for the one day it lacks, and the Python file reprinting every figure. `RESEARCH_GENERAL` is set in `setUp` with `patch.dict` and put back, not at import. With the two other new files: 24 passed. `tests/test_session15210_research.py` and `tests/test_session23000_research_read_day.py`: 22 passed, 0 failed.

## 7. The method line (for `docs/methods/research_typed_questions.md`, not written there)

- **The hours in which CAISO curtailed wind or solar** (`q_caiso_curtailment_hours`): `caiso_curtailment_intervals`, CAISO's five-minute curtailment rows to 2025 (`curtailed_<fuel>_mw` and its local and system rows, MW x 5/60 MWh) and its daily report's hourly MWh by fuel from 2026, summed into clock hours of Pacific standard time (UTC-8 all year): the hours with solar, wind or both above zero (or above a threshold named in MWh or MW), the MWh in those hours and the share of the period's hours. A year, a month with its year, or a year so far (January to its latest whole month), else the latest whole year; answered only when the table's day rows hold every Pacific day the period touches. Every reason is counted together. A reason, a run of hours, an hour of the day, a price and SPP's hours are refused. Left out: where on the grid a curtailment was, what the energy was worth, and output never built or bid; a count above zero depends on how small an amount the source lists, and the source changed on 1 January 2026.

## 8. The stored files

`caiso_curtailment_hours/erw_2026_research_caiso_curtailment_hours.csv` (4,082 rows, one for each clock hour with solar curtailment in 2025), `caiso_curtailment_hours.py`, `caiso_curtailment_hours.do`, `caiso_curtailment_hours.json`, written by the engine for the EXAMPLE question. The Python file was run by the engine and matched. Stata is not on this machine: the do-file is written and was not run.

## Decisions and things seen

- **A count above zero is not like for like across 1 January 2026.** The daily report lists hours with a hundredth of a MWh or less (361 of the 4,474 solar hours of January to November 2026); the five-minute workbooks to 2025 list none that small (0 of 4,082). The card gives the hours above 1 MWh and the hours at 0.01 MWh or less beside the count, and says that the source changed; it does not adjust anything.
- **The autumn hour.** On the day the clocks go back CAISO's workbook does not say which of the two 01:00 hours an interval is in, and the table dates it the first; the module's method paragraph says so. At most one hour a year, at night.
- **A guard:** if an hour were ever held both as five-minute and as hourly rows for one fuel, the module refuses and does not count it twice. No such hour is in the table today.
- **A year in progress named plainly is refused**, naming what is held; "so far", "to date" or "this year" asks for January to the latest whole month.
- **No diff is needed in a shared file.** `CONDITIONS_READ` lets the engine pass "greater than", "at least" and "MW or more" before a number of MWh or MW.
- Not done: nothing of the brief is left out.
