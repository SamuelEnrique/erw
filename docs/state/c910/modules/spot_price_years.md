# spot_price_years: the spot price year by year, and the largest change from one year to the next

Energy Research Warehouse (ERW), chain 910, session 23012 (builder 3), 14 December 2026. Not committed, not pushed.

- Module: `warehouse/analysis/research/q_spot_price_years.py` (NAME `spot_price_years`). Test: `tests/test_session23012_research_spot_price_years.py`.
- Table: `eia_fuel_spot_prices` (EIA, public), variable `spot_price`: WTI at Cushing (RWTC), Brent (RBRTE), Henry Hub (RNGWHHD), each trading day, to 8 December 2026. Read from `C:\Users\lossa\Documents\erw\runs\c910\in`, read-only.
- Outputs beside this file, in `spot_price_years/`: `prove.out`, `three_wordings.json`, `engine_log.txt`, `handcheck.out`, `one_day_card_seen.out`, and the stored files of the EXAMPLE question. Scripts (git-ignored): `runs/c910/b3_prove.py`, `runs/c910/handcheck_spot_price_years.py`, `runs/c910/b3_seen.py`.

## What it gives

For WTI, Brent or Henry Hub (WTI when the question names crude without Brent, as the one-day card reads it): the plain mean of each calendar year's trading days, for the last N whole years (N from two to ten), every whole year since a year named, or a span named ("2015 to 2020"); with none, the five latest whole years, said so. The largest change from one year to the next, in dollars and in percent, taken between the unrounded means of consecutive years; when the largest in percent is another pair of years the card gives it too. A year is whole by the one-day card's rule: it is over in the table (a trading day after it is held) and holds trading days in each of its twelve months. A year not whole is not in the answer; when it falls inside the years asked the question is refused, naming it.

## 1. Three wordings agree: PASS

| Wording | Picked by | Python file |
|---|---|---|
| What did Henry Hub average in each of the last five whole years, and what was the largest change from one year to the next? | spot_price_years | 26 numbers, all matched |
| Henry Hub natural gas spot price by year for the past five years: what was each year's average, and the biggest move between two years running? | spot_price_years | 26 numbers, all matched |
| Year by year, what was the average Henry Hub spot price in each of the last 5 whole years, and which change from one year to the next was largest? | spot_price_years | 26 numbers, all matched |

The three cards' numbers are equal (`spot_price_years/three_wordings.json`). No figure of `numbers` is left unprinted by the Python file.

Headline (Henry Hub, USD per MMBtu, the plain mean of each year's trading days): 2021 3.89, 2022 6.45, 2023 2.53, 2024 2.19, 2025 3.52. The largest change from one year to the next in dollars: a fall of USD 3.91 (60.7%) from 2022 to 2023. The largest in percent is another pair: a rise of 65.5% (USD 2.55) from 2021 to 2022. 2026 is not over in the table (latest trading day 8 December 2026) and is not in it.

## 2. The question of the thirty (l04, expected "answer"): answered as typed

It is wording 1 and the module's EXAMPLE. Before this module the pick went to `spot_price_day`, which read no period in it and gave the latest trading day (USD 3.09 on 2026-12-08): `spot_price_years/one_day_card_seen.out`. The engine's span rule did not stop it, because "in each of the last five whole years" is not one of the span wordings it knows.

## 3. Refusals (all in `spot_price_years/prove.out`)

| Question | Outcome |
|---|---|
| What did the day-ahead price in New York average in each of the last five whole years? | refused by the engine before any module: a held grid |
| What will Henry Hub average in each of the next five years? | refused by the engine: a forecast |
| ... in each of the last five whole years in real terms? | refused by the engine: a condition the answer does not apply |
| What did Henry Hub average each year since 1990? | refused by the module: 1990 is not held (trading days run from 1997-01-07); the whole years held run from 1997 to 2025 |
| ... in each of the last twelve whole years? | refused by the module: it reads two to ten, or the whole years since a year named |
| What did propane at Mont Belvieu average in each of the last five whole years? | refused by the module, by name: it reads WTI, Brent and Henry Hub; a product is held for a day, a month or one year |
| What did Henry Hub and WTI average in each of the last five whole years? | refused by the module: more than one spot price |
| What was the median Henry Hub spot price in each of the last five whole years? | not taken (a median is not a mean); no module matches |
| `q_spot_price`'s own questions (its EXAMPLE; "What did Henry Hub average in 2025?"; "What did WTI average over 2025 against 2024?") | stay with `spot_price_day` |

Also read from a question (each reproduced by its Python file): WTI each year since 2019 (USD 65.39 in 2025; the largest change a rise of USD 28.97, 74.0%, from 2020 to 2021); Brent in each of the last ten whole years (2016 to 2025; a rise of USD 30.20 from 2021 to 2022); Henry Hub by year from 2015 to 2020; West Texas Intermediate year by year (no number named: 2021 to 2025, said so); the last two whole years.

## 4. Hand check by another route: 23 of 23 match

`runs/c910/handcheck_spot_price_years.py` (the csv module only, no code of the module): Henry Hub's rows from the table's file, each year's trading days added as exact decimals and divided by their count, the changes taken from those means. Each year's mean and count of days, both largest changes with their years, and the highest and lowest year match to the card's rounding (`spot_price_years/handcheck.out`).

## 5. It steals no question

`runs/c910/pick_regress.py` at the end of the session: "questions: 192 | modules now: 46 | picks that moved: 0" (`b3_pick_regress.out` beside this file). The module has three word groups against `spot_price_day`'s two, and its third needs a by-year wording ("each of the last", "by year", "year by year", "each year", "one year to the next", "since 19", "since 20"). It declares `SPANS`, so the engine's span rule passes "since 2019" to it. A question with "since YYYY" and a spot price, which `spot_price_day` was refused for by the span rule, now comes here.

## 6. Tests

`tests/test_session23012_research_spot_price_years.py`: 7 tests, 7 passed. The pick for the three wordings and "since", `spot_price_day` keeping its questions, a forecast, real terms and a median not taken, the question read or refused by name, and on a made-up table written into a temporary folder: each year's mean, the largest change in dollars and the other pair in percent, a year in progress left out, a year lacking a month refused, and the Python file reprinting every figure. `RESEARCH_GENERAL` is set in `setUp` with `patch.dict` and put back, not at import. With the two other new files: 24 passed. `tests/test_session15210_research.py` and `tests/test_session23000_research_read_day.py`: 22 passed, 0 failed.

## 7. The method line (for `docs/methods/research_typed_questions.md`, not written there)

- **The spot price year by year** (`q_spot_price_years`): `eia_fuel_spot_prices`, variable `spot_price`, WTI (else Brent or Henry Hub): the plain mean of each calendar year's trading days for the last N whole years (two to ten), every whole year since a year named, or a span named; with none, the five latest, said so. A year is read only when it is over in the table and holds trading days in each of its months, the one-day card's rule; a year in progress is not in it, and a year not whole inside the years asked refuses the question. The largest change from one year to the next in dollars and in percent, from the unrounded means of consecutive years; the largest in percent is given too when it is another pair. Left out: a spot price at the hub is not a delivered price (no transport, basis or distribution charge); prices are in each year's own dollars; a refined product by year is refused by name.

## 8. The stored files

`spot_price_years/erw_2026_research_spot_price_years.csv` (1,248 rows: every Henry Hub trading day of 2021 to 2025), `spot_price_years.py`, `spot_price_years.do`, `spot_price_years.json`, written by the engine for the EXAMPLE question. The Python file was run by the engine and matched. Stata is not on this machine: the do-file is written and was not run.

## Decisions and things seen

- **The card's read day is 2026-09-29**, the newest `retrieved_at` of the rows behind it: the table was read again on 13 December 2026, but a row EIA did not revise keeps the day it was first read.
- **The sentence holds three numbers** (the latest year's mean, the largest change in dollars and its percent); each year's mean is in the paragraph, the chart and the CSV.
- **Seen, not mended (not a file of mine):** "What did Henry Hub average in each month of the last five years?" is still taken by `spot_price_day`, which gives the latest trading day (`spot_price_years/one_day_card_seen.out`). It was so before this module. A mend would be in `q_spot_price.period_of`: refuse a question that names "each month" or "the last N years" and no period it reads.
- **No diff is needed in a shared file.**
- Not done: nothing of the brief is left out.
