# battery_month_revenue: builder 2's report (chain 910, session 23011, 14 December 2026)

Module: `warehouse/analysis/research/q_battery_month_revenue.py` (NAME `battery_month_revenue`). Test: `tests/test_session23011_research_battery_month_revenue.py`. Outputs beside this file, in `docs/state/c910/modules/battery_month_revenue/`. Scripts: `runs/c910/b2_prove.py`, `runs/c910/handcheck_battery_month_revenue.py`, `runs/c910/b2_thirty.py`. Nothing was committed or pushed. No model was called, no web request made, no table written.

## What it answers

What a modeled battery earned per MW of rated power in each of the last twelve whole months, the highest and the lowest month, and the gap. One table, `battery_stack_monthly` (the ERW's battery revenue model, `docs/methods/battery_stack.md`; public), variable `<strategy>_<N>h_revenue_total_usd_per_mw`, USD per MW.

- **Grid:** ERCOT (`ercot:HB_HUBAVG`; "Texas" is read as ERCOT, as the other battery answers do) or CAISO (`caiso:TH_SP15_GEN-APND`; "California"). One grid a question. The table holds these two entities and no other; the module reads rows of these two only.
- **Duration:** 2, 4 or 8 hours, read from the question; 2 hours when none is named, said on the card. Any other duration is refused by name.
- **Strategy:** "perfect foresight" or "day-ahead schedule", read from the question; perfect foresight when none is named, said on the card. That is the table's first strategy and the battery page's default (`site/lib/batterystack.ts`, `strat` falls to `foresight`). The sentence says "with perfect foresight" and the paragraph says it is an upper bound.
- **Months:** the twelve whole calendar months ending with the latest whole month held, or the count the question names (2 to 36). A month is whole when `days_held` equals the calendar's days (and `days_in_month` agrees), because the table's monthly revenue is the sum over its held days and is never scaled up. A month that is not whole inside the run is a refusal naming it; a later month that is not whole is named on the card as not counted.
- **Unit:** USD per MW, as the table gives it. A question asking per kW, per kWh or per MWh is refused (no figure is converted on the card).
- **The card says modeled:** the sentence begins "A modeled 2-hour battery"; the paragraph begins "Modeled, not measured" and gives the model's assumptions in one line (one price-taking battery at the hub's price, hourly, round trip 86 percent, each local day from empty, at most one full cycle a day, reserves paid their capacity price and never deployed). Left out, said: capacity or resource adequacy payments, capital and operating costs, degradation and outages, the battery's own node, a fleet's effect on prices. Charging cost and losses are in the model, and the card says so.

## 1. Three wordings agree

`three_wordings.json`, `engine.log`, `prove.out`. All three picked by the module, numbers equal, `python_all_matched` true (24 numbers reprinted each time).

1. What did a 2-hour battery in ERCOT earn per MW in each of the last twelve months, and how far was the lowest month below the highest?
2. Month by month over the past twelve months, what revenue per MW did a two-hour battery make in Texas, and what was the gap between the top and the bottom month?
3. ERCOT 2-hour battery revenue by month for the last 12 months: which month was highest, which lowest, and the difference per MW?

The card: "A modeled 2-hour battery at ERCOT's hub average (HB_HUBAVG) earned between USD 2,558 per MW (June 2026) and USD 11,334 per MW (January 2026) a month from October 2025 to September 2026, with perfect foresight: the lowest month was USD 8,776 per MW below the highest". The gap is 77.4 percent of the highest month; the twelve months sum to USD 58,634 per MW. Each month's figure is in the paragraph, the chart and `numbers` (`usd_per_mw_<month>`).

## 2. The question of the thirty (l01)

Answered as typed. The twelve months are October 2025 to September 2026, not to November 2026: October 2026 is held for 30 of its 31 days (31 October lacks ERCOT's reserve prices) and ERCOT has no revenue row for November or December 2026. The card says "October 2026 is held for 30 of its 31 days" under "Not counted, not filled".

Why the table stops there (for the main session, not a fault of the module): `ercot_as_prices` and `ercot_as_prices_daily` on this machine end on 30 October 2026 (restored "as of run 20261030T153444Z-github"), and the model solves a day only when every reserve price of it is held.

## 3. Refusals

`refusals.json` (each with the engine's pick and the refusal's words).

| Question | Outcome |
|---|---|
| ... in New York ... | refused, held (NYISO), before any module |
| ... in MISO ... | refused, held (MISO) |
| ... in SPP ... | no module (the table holds no SPP; SPP's battery model is in the review table, not read) |
| a 6-hour battery in ERCOT | refused by the module: "a 6-hour battery is not modeled; the table holds 2, 4 and 8 hours" |
| per kW | refused by the module: held in USD per MW |
| each month of 2021 | refused by the engine, period (the answer reads months ending with the latest whole month) |
| CAISO, the last 36 months | refused by the module: "April 2025 is held for 27 of its 30 days" (CAISO returned no reserve prices for 6 to 8 April 2025) |
| the last twenty months | refused: a count it does not read is not taken as twelve |
| What profit ... | no module ("profit" is in AVOID: the table is revenue) |
| ERCOT's battery fleet ... | no module ("fleet" is in AVOID: no measure of what real batteries earned is read) |
| ... from ancillary services ... | not this module (AVOID); the engine's measure refusal through the hours answer |
| ... last month | refused by the module: one month alone is not its figure |
| ERCOT and CAISO together | refused by the module: one grid a question |

Answered, shown for range (`also` in `refusals.json`, each reprinted by its Python file): a 4-hour battery in ERCOT on the day-ahead schedule; a 2-hour battery in CAISO (November 2025 to October 2026: November 2026 holds 29 of 30 days with perfect foresight); an 8-hour battery in California over six months; ERCOT over 36 months.

## 4. Hand check by another route

`runs/c910/handcheck_battery_month_revenue.py`, output `handcheck.out`: 22 figures, 0 different. The csv module only. The route: rows chosen by the variable's own name (`foresight_2h_...`), not the `x_` columns; a month whole when `foresight_2h_days_held` equals the calendar's days; each month's revenue built as the energy row plus the ancillary row, not the total row. Every month, the highest, the lowest, the gap, the percent and the sum match.

## 5. It steals no question

`pick_regress.out`: 192 questions, 45 modules, 0 picks moved. `thirty_picks.out`: of the thirty, the module takes l01 and no other. The hours answer keeps its questions (pinned in the test): the module holds five word groups to its four and avoids its words (" half ", "50%", "which hour", " share "). "What did a 4-hour battery in ERCOT earn last year?" is still the measure refusal `tests/test_session15210_research.py` pins. "What did a 2-hour battery earn per MW in ERCOT in 2025?" (the sixty's i02) is not taken: it names no month.

## 6. Tests

`tests/test_session23011_research_battery_month_revenue.py`: 11 passed, 0 failed (`tests.out`). With the two files the brief names: 55 passed, 0 failed, in one process (`tests_with_15210_and_23000.out`: this file, the two other files of session 23011, `test_session15210_research.py` and `test_session23000_research_read_day.py`). Also run: `tests/test_session15806.py -k Bw60to64` (each module's EXAMPLE goes to its own module), 5 passed.

`RESEARCH_GENERAL` is set to off in `setUp` with `mock.patch.dict` and put back after each test, not at import (the main session's correction). The made-up table is written into a temporary folder with the real table's header lines and a first line saying the rows are made up; it holds a made-up `nyiso:` entity with an absurd value, and the test checks that neither appears in the card's CSV.

## 7. The method line (for `docs/methods/research_typed_questions.md`; not written there)

- **What a modeled battery earned month by month** (`q_battery_month_revenue`): `battery_stack_monthly` (the ERW's battery revenue model, `docs/methods/battery_stack.md`), `<strategy>_<N>h_revenue_total_usd_per_mw`, USD per MW of rated power, at ERCOT's hub average or CAISO's SP15 hub, one grid a question; 2, 4 or 8 hours (else 2, said) and perfect foresight or the day-ahead schedule (else perfect foresight, the upper bound, said). The twelve whole months ending with the latest whole month held (or the count named, 2 to 36), a month whole when the model solved every one of its days; a month short inside the run is refused and a later short month is named, never scaled up: each month, the highest, the lowest, the gap and the sum. Modeled, said on the card with the model's assumptions; capacity payments, the battery's costs and a fleet's effect on prices are left out.

## 8. The stored files

In `docs/state/c910/modules/battery_month_revenue/`, written by the engine for the EXAMPLE (which is l01 as typed): `erw_2026_research_battery_month_revenue.csv` (12 rows), `battery_month_revenue.py`, `battery_month_revenue.do`, and the card `battery_month_revenue.json`. The Python file was run by the engine and matched every number. Stata is not on this machine: the do-file is written and not run.

## For the main session

- **No diff is needed in a shared file** (`engine.py`, `research_common.py`, `engine_places.py`) or in another module.
- **The table's `days_left_out` rows are stale in places** (found while reading it; the module does not use them): CAISO perfect foresight, October 2026: `days_held` 31 of 31 with `days_left_out` 1; CAISO day-ahead, November 2026: 30 of 30 with `days_left_out` 1; ERCOT perfect foresight, October 2026: 30 of 31 with `days_left_out` 2. The header's own count agrees with `days_held`. For the data machine's builder, not mended here.
- **The source line** names the grid whose prices the rows rest on and says the revenue is modeled by the ERW ("ERCOT (prices; the revenue is modeled by the ERW)"): the license register names both operators for this table, and an ERCOT answer reads no CAISO row. Set in the module's own table line, no engine change.
- **The read day on the card is 2026-10-02**: the newest `retrieved_at` of the rows read, which the builder keeps when a value did not change. It is the engine's rule for every card.
- **Not done:** a year named ("each month of 2025") is refused as a period and not answered, though the table holds it; the answer was kept to the question it was written for.
