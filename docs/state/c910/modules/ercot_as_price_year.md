# ercot_as_price_year: builder 2's report (chain 910, session 23011, 14 December 2026)

Module: `warehouse/analysis/research/q_ercot_as_price_year.py` (NAME `ercot_as_price_year`). Test: `tests/test_session23011_research_ercot_as_price_year.py`. Outputs beside this file, in `docs/state/c910/modules/ercot_as_price_year/`. Scripts: `runs/c910/b2_prove.py`, `runs/c910/handcheck_ercot_as_price_year.py`, `runs/c910/b2_thirty.py`. Nothing was committed or pushed. No model was called, no web request made, no table written.

## What it answers

What one ERCOT reserve (ancillary service) product cleared at on average in the day-ahead market in one year against another, in USD per MW per hour. One table, `ercot_as_prices_daily` (the ERW's daily roll-up of ERCOT's hourly clearing prices, `docs/methods/ercot_as_prices_rollup.md`; public), variable `mcpc_dam_mean`, with `mcpc_dam_hours` and `mcpc_dam_hours_in_day` beside it.

- **The table holds daily means, not hours.** A year's figure is the plain mean of its daily means, which is how the roll-up's own note reads a year. The card says so, and says it differs from the mean of every hour only through the two clock-change days of 23 and 25 hours (the hand check shows both: 2025, 2.9785 against 2.9783).
- **Product:** read from the question as the table names them: Regulation Up (`ercot:REGUP`), Regulation Down (`REGDN`), Responsive Reserve (`RRS`), Non-Spin (`NSPIN`), ECRS (`ECRS`, bought from 10 June 2023). One product a question; "ancillary services" with no product, or two products, is refused by name.
- **Years:** two years named (the earlier against the later), one year (against the year before, said), or none (the latest whole year held against the year before, said).
- **A year is whole or it is refused:** every day of the year must hold the product's mean, and at least 99 percent of the year's hours; a refusal names the days lacking ("lacking 31 October to 31 December 2026") and the span the table holds. A day with fewer hours than it has, inside a whole year, is named on the card and not filled.
- **Unit:** USD per MW per hour (the payment for 1 MW of capacity held for one hour), which is the question's "dollars per MW per hour"; the card says it is not USD per MWh.
- **Day-ahead only:** a question naming the real-time market is refused: ERCOT's real-time reserve prices are not held.

## 1. Three wordings agree

`three_wordings.json`, `engine.log`, `prove.out`. All three picked by the module, numbers equal, `python_all_matched` true (10 numbers reprinted each time).

1. What did regulation up pay on average in ERCOT in 2025 against 2024, in dollars per MW per hour?
2. ERCOT regulation up clearing price: the 2025 average against the 2024 average, in USD per MW per hour?
3. What was the average day-ahead price of Regulation Up in Texas in 2024 and in 2025?

The card: "Regulation Up in ERCOT's day-ahead market paid an average of USD 2.98 per MW per hour in 2025 against USD 6.01 in 2024, USD 3.03 less". The change is -50.4 percent. 366 days and 8,784 hours in 2024; 365 days and 8,760 hours in 2025.

The third wording says "day-ahead price", three words the ERCOT hub price answer also holds. The module declares four word groups (the last repeats the product), so a reserve product's question is not given a hub's energy price; `ercot_hub_price` keeps "What was the average day-ahead price at ERCOT's North hub in 2025?" (pinned in the test).

## 2. The question of the thirty (l05)

Answered as typed (the writer had marked it "unsure"): the table holds every day of 2024 and of 2025 for Regulation Up.

## 3. Refusals

`refusals.json`.

| Question | Outcome |
|---|---|
| ... in New York ... | refused, held (NYISO), before any module |
| ... in MISO ... | refused, held (MISO) |
| ... in CAISO ..., ... in SPP ... | no module (the answer reads ERCOT's table; CAISO's and SPP's reserve prices are other tables, not read) |
| ... in ERCOT in 2026 against 2025 | refused by the module: "Regulation Up is not held for every day of 2026: 303 of its 365 days are held, lacking 31 October to 31 December 2026; the table holds Regulation Up from 1 January 2018 to 30 October 2026" |
| ECRS in 2023 against 2022 | refused: ECRS is held for 205 of the 365 days of 2023, lacking 1 January to 9 June 2023 |
| regulation up in 2017 | refused: 0 of its 365 days are held; the table begins on 1 January 2018 |
| ... in ERCOT's real-time market ... | refused: real-time reserve prices are not held |
| How many MW of regulation up did ERCOT procure ... | no module ("procure", "how many mw" in AVOID: a quantity, not a price) |
| the highest hourly price of regulation up | no module ("highest" in AVOID: the daily table cannot say which hour, and the answer gives a year's mean) |
| regulation up and regulation down | refused: one product a question |
| ancillary services (no product) | refused, naming the five products |
| What did a battery earn from regulation up ... | no module ("batter" in AVOID: a price is not a battery's revenue) |
| ... in July 2025 | refused by the engine, period (the answer reads years) |

Answered, shown for range (`also`, each reprinted): ECRS 2025 against 2024; Non-Spin 2021 (against 2020); Responsive Reserve with no year (2025 against 2024, said); Regulation Down 2019 against 2025.

## 4. Hand check by another route

`runs/c910/handcheck_ercot_as_price_year.py`, output `handcheck.out`: 10 figures, 0 different. The csv module and the standard library's time zones only. The route does not open the daily table: it reads ERCOT's hourly prices (`ercot_as_prices`, `mcpc_dam`, 8,784 and 8,760 hours of Regulation Up), places each hour on the Central clock, takes each local day's mean rounded to four places half up, and then the mean of the year's daily means: 6.007587 and 2.978545 against the card's 6.007586 and 2.978542 (the same to the cent the card prints, and to five places). It also prints the mean of every hour (6.007119 and 2.978277) and the two days of each year that are not 24 hours.

## 5. It steals no question

`pick_regress.out`: 192 questions, 45 modules, 0 picks moved. `thirty_picks.out`: of the thirty, the module takes l05 and no other. The reserve margin answer keeps "What planning reserve margin did ERCOT's latest reserve margin report give?" ("reserve margin" and "planning reserve" are in AVOID, and "reserve" alone is not a product word).

## 6. Tests

`tests/test_session23011_research_ercot_as_price_year.py`: 11 passed, 0 failed (`tests.out`). With the two files the brief names: 55 passed, 0 failed, in one process (`tests_with_15210_and_23000.out`). `tests/test_session15806.py -k Bw60to64`: 5 passed.

`RESEARCH_GENERAL` is set to off in `setUp` with `mock.patch.dict` and put back after each test, not at import. The made-up table (the real table's header lines, a first line saying the rows are made up) holds two whole years, a year to 19 July, a product that begins on 10 June and a third product with an absurd value that must not appear in the card's CSV; one test gives a day 20 of its 24 hours and checks it is named, not filled.

## 7. The method line (for `docs/methods/research_typed_questions.md`; not written there)

- **An ERCOT reserve price, one year against another** (`q_ercot_as_price_year`): `ercot_as_prices_daily` (the daily roll-up of ERCOT's day-ahead clearing prices for capacity, `docs/methods/ercot_as_prices_rollup.md`), `mcpc_dam_mean`, USD per MW per hour, one product read from the question (Regulation Up, Regulation Down, Responsive Reserve, Non-Spin or ECRS); two years named, or one against the year before, or the latest whole year held. A year's figure is the plain mean of its daily means (it differs from the mean of every hour only through the two clock-change days), answered only when every day of the year and 99 percent of its hours are held, else refused naming the days lacking. Day-ahead only: real-time reserve prices, the MW bought and what a deployed reserve earns are left out.

## 8. The stored files

In `docs/state/c910/modules/ercot_as_price_year/`, written by the engine for the EXAMPLE (l05 as typed): `erw_2026_research_ercot_as_price_year.csv` (731 rows, one a day), `ercot_as_price_year.py`, `ercot_as_price_year.do`, and the card `ercot_as_price_year.json`. The Python file was run by the engine and matched every number. Stata is not on this machine: the do-file is written and not run.

## For the main session

- **No diff is needed in a shared file** or in another module.
- **The table ends on 30 October 2026** on this machine (its header: restored as of run 20261030T153444Z-github), so 2026 will not be a whole year until the table is brought to 31 December; nothing in the module names a year.
- **The read day on the card is 2026-10-08**: the newest `retrieved_at` of the 2024 and 2025 rows, kept by the roll-up when a value did not change.
- **Not done:** a month or a quarter of a product (the monthly table `ercot_as_prices_monthly` holds months); a span ("since 2020"); a question about CAISO's or SPP's reserve prices. Each is refused, not answered with ERCOT's year.
