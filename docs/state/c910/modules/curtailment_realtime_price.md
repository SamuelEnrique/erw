# The real-time price in the hours CAISO curtailed (chain 910, session 23053)

Builder's report. Worktree `<repo>` on branch `wip/c910-research`; nothing committed or pushed by the builder. Tables read only, from the main copy's `runs/c910/in`. No web request, no model call (USD 0). Written on 15 December 2026, about 01:31 UTC.

## Read this first: what the held price is, and one wording of the brief I did not follow

The brief asked the card to say that the price is "CAISO's 15-minute real-time market price", and to refuse "5 minute" because "what is held is the 15-minute market". The table does not hold that. `iso_hub_prices_history`, market `caiso_rtm`, variable `lmp_rtm_15m_mean` is the warehouse's own 15-minute mean of CAISO's 5-minute real-time dispatch prices:

- `warehouse/connectors/iso_prices.py` (the CAISO spec, about line 1567): source `caiso:PRC_INTVL_LMP`, "OASIS Interval Locational Marginal Prices, real-time dispatch (RTD, 5-minute)", "aggregated to 15-minute means"; its note says each value is the mean of exactly three 5-minute prices.
- `docs/datastandard.md` rule 9: "A 15-minute mean of 5-minute prices is its own variable", so that "a derived value is never labeled as a published one".
- `package/llms.txt` (about line 519): `lmp_rtm_15m_mean` "is the ERW's time-weighted mean of the ISO's 5-minute prices, not a published price".
- The table's own header: "real-time lmp_rtm_15m_mean (15-minute means of 5-minute prices ...)".

CAISO also runs a fifteen-minute market with its own prices, which the warehouse does not hold. So the card says: CAISO's 5-minute real-time dispatch price as the warehouse holds it, in 15-minute means, the means being the warehouse's own and not CAISO's fifteen-minute market price. Everything else the brief asked the card to say is there (how an hour is formed, how many hours were counted of how many, energy only). If the owner wants other words, the sentences are in `card()` under the comment "session 23053" (`formed`, `held`, `price_is`).

Two things follow from the same fact and are decisions of mine:

- "5 minute", "five minute", "5 min" and "RTD" are refused by name, saying that the 15-minute means are held and not the 5-minute values. (An hour's mean of four such values is the mean of the hour's twelve 5-minute prices, so a later session could answer an hourly mean of 5-minute prices from this table; I did not, the brief said to refuse.)
- "15 minute", "fifteen minute", "15 min" and "FMM" stay refused (the module refused "15 minute" before), now saying that the fifteen-minute market's price is not held and what is.

## What was built

One file of the answer changed: `warehouse/analysis/research/q_curtailment_hours_price_co2.py`.

When the question says real-time (`real time`, `realtime`, `RTM`, `RT`), the answer makes the comparison it made with the day-ahead price, with the real-time price in its place:

- the same curtailment hours (the curtailment-hours answer's own, asked for the same period), the same hubs rule (one hub named: that hub alone; else the plain mean of SP15 and NP15, an hour kept when both hold it), the same period rule (a year named, or the last twelve whole months), the same floor (`PRICE_FLOOR`, 99 percent of the period's hours), and the same rule that only hours holding the price and the CO2 rate are compared;
- an hour's real-time price at a hub is the plain mean of its four 15-minute values (`:00`, `:15`, `:30`, `:45`); an hour that does not hold all four at a hub it needs is not counted and nothing is filled (`_rt_rows`, `_rt_prices`);
- only `iso_hub_prices_history` is read for it (the day-ahead reading also reads `iso_dam_hub_prices` where the history lacks an hour; that table holds no real-time row);
- the last twelve whole months end at the latest whole month the 15-minute rows hold (`_latest_end` counts a real-time row as 15 minutes);
- the card says, in `why`: what the price is, how an hour is formed, how many hours hold all four values of how many in the period (and, when any is not counted, how many, and how many of those hold some of the values), how many hours were compared, and that it is energy only and the hub's price, not what CAISO's settlement charged any load. Its title, chart series, callouts and "This card answers" line say real-time;
- the file (CSV) gains two columns, and only on a real-time card: `price_market` and `hours_price_incomplete`. `numbers()` gains `hours_price_incomplete` and `hours_price_not_counted`, and the Python file and the Stata file print both when the file holds the column, as the marginal and below-zero blocks do. Every other figure is reproduced by the lines that reproduce the day-ahead ones (the price sums are sums of the hours' real-time prices).

`read_question` returns one more key, `market` (`"rt"` or `"da"`), and `compute`'s meta carries it. `ASKS` gains the words "(or the real-time price, when the question says real-time)". `TITLE`, `EXAMPLE`, `MATCH`, `AVOID`, `TABLES` and `READS` are as they were. `ci_caution.py`, `engine.py` and every other module are untouched.

The engine's pick needed no change: all twelve questions below reach the answer.

## Decisions

1. **Both markets in one question: refused by name.** The module holds one price series and one set of hours compared (the hours that hold that price and the rate). The two markets do not hold the same hours, so two means side by side would be over different hours unless a fourth rule were added, and "how much higher was real-time than day-ahead" asks for a difference the answer does not compute. Answering the one named first would hand a day-ahead figure to a question that also asked for real-time. The refusal tells the reader to ask once for each market. Words: "the question asks for both the day-ahead and the real-time price; this answer reads one market's price at a time, each over the hours that hold that price, and does not set the two side by side: asked once for each market, it gives each price in the curtailment hours beside the other hours".
2. **Five-minute prices: refused by name** (see above). Words: "the question asks for five-minute prices (5 minute); the warehouse holds CAISO's real-time price as 15-minute means of its 5-minute dispatch prices (iso_hub_prices_history, market caiso_rtm, variable lmp_rtm_15m_mean), not the five-minute values themselves, and this answer gives no five-minute figure. Asked for the real-time price, it gives the mean of those 15-minute values over each clock hour, in the curtailment hours beside the other hours".
3. **A load's dollars at real-time prices: given.** They fall out of the same sums as the day-ahead dollars (MW times the sum of the hours' prices; MW times a quarter hour times each 15-minute value is the same number). The card says "at real-time prices", "of energy at that real-time price", and adds that it is the hub's price and not what CAISO's settlement charged any load, whose bill depends on what it bought day ahead and on its own point of delivery.
4. **The hours of the day with a real-time price, and a marginal CO2 rate beside it:** the same code path; they are answered with the real-time words. Not asked on the real tables (see "Not done").
5. **A count of hours with a real-time price below zero: refused by name.** The count by price (session 23038) is not built for the real-time price: "below zero" for an hourly mean of four values is not the same thing as a 15-minute value below zero, and its words would all have to be rewritten. Words: "the question asks for the hours with a real-time price below zero; this answer counts hours by their price only at the day-ahead price (the hours with a day-ahead price below zero, and how many of them were curtailment hours), and gives the mean real-time price of the curtailment hours beside the other hours".
6. **"spot": still refused**, as before, with new words, since the old ones ("reads no real-time price") are no longer true: "the question asks for spot prices, which names neither of CAISO's markets; this answer sets the curtailment hours beside CAISO's day-ahead hourly price, or beside its real-time price when the question says real-time".
7. **A highest, lowest, minimum or maximum real-time price** is refused as the day-ahead one is ("a highest figure"): the pattern that reads those words now lets the market's name stand before "price". Without that, "the highest real-time price" would have been given the mean.
8. **A quarter hour listed twice** is read once, the first as the table lists it (the day-ahead reader's rule). The table holds none today (counted: 0 repeated stamps in 120,484 rows a hub).
9. **`ASKS` changed**, so that the answer's own description says it reads the real-time price. It is shown in refusals and nowhere stored that I found.

Every other refusal of the module is as it was (26 day-ahead questions and refusals compared before and after, below).

## The figures on the real tables

Asked through the engine with its checks on, `RESEARCH_GENERAL=off`, on 15 December 2026 (cards computed 01:29 to 01:30 UTC). The questions are in `curtailment_realtime_price/questions.json`, the whole output in `curtailment_realtime_price/asked.out`. Every answered card says "python all matched: True" (8 of 8); Stata is not on this machine.

| key | period | hours of the period | with a real-time price (all four values) | compared (price and rate) | curtailment hours compared | others | real-time mean, curtailment hours | others |
|---|---|---|---|---|---|---|---|---|
| np15_solar_2025 | 2025 | 8,760 | 8,760 | 8,614 | 4,015 | 4,599 | USD 29.40 | USD 44.23 |
| sp15_solar_2025 | 2025 | 8,760 | 8,760 | 8,614 | 4,015 | 4,599 | USD 17.98 | USD 42.69 |
| nohub_solar_2025 (mean of SP15 and NP15) | 2025 | 8,760 | 8,760 | 8,614 | 4,015 | 4,599 | USD 23.69 | USD 43.46 |
| np15_solar_2024 | 2024 | 8,784 | 8,784 | 8,640 | 3,734 | 4,906 | USD 30.85 | USD 44.61 |
| np15_wind_2025 | 2025 | 8,760 | 8,760 | 8,614 | 2,883 | 5,731 | USD 28.61 | USD 41.70 |
| np15_solar_last12 | December 2025 to November 2026 | 8,760 | 8,736 | 8,399 | 4,538 | 3,861 | USD 29.19 | USD 38.46 |
| load_rt_2025 (50 MW, NP15) | 2025 | 8,760 | 8,760 | 8,614 | 4,015 | 4,599 | USD 5.90 million in the curtailment hours | USD 16.07 million in every hour compared |
| np15_dayahead_2025 (day-ahead, to show it is unchanged) | 2025 | 8,760 | 8,760 | 8,614 | 4,015 | 4,599 | USD 30.17 | USD 45.31 |

Notes on the table:

- In 2025 the 146 hours not compared lack EIA-930's CO2 rate, not a price (the rate is held in 8,614 hours; the answer's rule, as for the day-ahead price). 67 solar curtailment hours (109,471 MWh) are among them and are in neither mean; the card says so.
- In the last twelve months 24 hours hold no real-time value at all and none holds only some: the card says "hours not counted: 24, of which 0 hold some of the 15-minute values they need and not all; none is filled". 8,736 of 8,760 is 99.7 percent, above the floor.
- The day-ahead card of the committed module and of the edited module, on the real tables, are the same in rows, meta, numbers and card words (`runs/c910/rt53_table.out`, last line).

Refused by name on the real tables (four of twelve): `both_markets`, `five_minute`, `fifteen_minute`, `rt_below_zero`, in the words given under "Decisions" and, for the 15-minute question: "the question asks for a 15-minute price (15 minute); CAISO's fifteen-minute market price is not held: the warehouse holds CAISO's real-time price as 15-minute means of its 5-minute dispatch prices (iso_hub_prices_history, market caiso_rtm, variable lmp_rtm_15m_mean), which are not that market's prices. Asked for the real-time price, this answer gives the mean of those values over each clock hour, in the curtailment hours beside the other hours".

## The hand check beside the card

`curtailment_realtime_price/handcheck.py` (the csv module only; no pandas, none of the answer's functions), run on the same tables; its output is `curtailment_realtime_price/handcheck.out`. 2025, NP15, solar curtailment hours:

| figure | the card (`np15_solar_2025`) | the hand check |
|---|---|---|
| hours of the period | 8,760 | 8,760 |
| hours with a real-time price, all four values | 8,760 | 8,760 |
| hours with some of the four and not all | 0 | 0 |
| hours with a CO2 rate | 8,614 | 8,614 |
| hours compared | 8,614 | 8,614 |
| solar curtailment hours compared | 4,015 | 4,015 |
| solar curtailment hours not compared | 67 | 67 |
| other hours compared | 4,599 | 4,599 |
| MWh curtailed in every solar curtailment hour of the year | 3,482,322.874656 | 3,482,322.875 |
| mean real-time price, curtailment hours, USD per MWh | 29.3994 | 29.3994 |
| mean real-time price, other hours, USD per MWh | 44.2311 | 44.2311 |
| mean real-time price, every hour compared, USD per MWh | 37.3180 | 37.3180 |

They agree on every line. The hand check also prints, apart, the means without the rule that an hour must hold a CO2 rate: 4,082 curtailment hours at USD 29.1541 and 4,678 other hours at USD 44.3395. Those are not the card's figures. They show what the rule costs a question that asked only for a price: 146 hours, and about 25 cents on the first mean.

## Tests

One run of the six files, not piped, on the final code: `runs/c910/b53_tests.out`, exit 0, 63 passed.

| file | tests |
|---|---|
| `tests/test_session23012_research_caiso_curtailment_hours.py` | 9 |
| `tests/test_session23029_research_curtailment_hours_price_co2.py` | 14 |
| `tests/test_session23038_research_curtailment_negative_prices.py` | 15 |
| `tests/test_session23047_research_caiso_rate_caution.py` | 10 |
| `tests/test_session23049_research_not_applied.py` | 4 |
| `tests/test_session23053_research_curtailment_realtime_price.py` (new) | 11 |

The whole suite was not run (the main session runs it).

Two assertions pinned the old refusal and were changed, each with a comment naming session 23053:

- `tests/test_session23029_research_curtailment_hours_price_co2.py`, in `test_what_it_does_not_give_is_refused_by_name`: the line `("... what was the real-time price?", "reads no real-time price")` is now `("... what was the five-minute price?", "gives no five-minute figure")`.
- `tests/test_session23038_research_curtailment_negative_prices.py`, in `test_what_it_does_not_give_is_refused_by_name`: the real-time form of fd06 was pinned to "reads no real-time price" and is now pinned to "counts hours by their price only at the day-ahead price".

Before those two were changed, the same six files gave 2 failed, 61 passed (`runs/c910/b53_tests_first.out`): those two assertions and nothing else.

The new file, on made-up tables in a temporary folder (no network, no model; the environment is set inside `setUp` with `mock.patch.dict`): the pick of nine real-time wordings; the market read from the question; sixteen refusals by name; at NP15 the real-time mean in the curtailment hours (6,203 / 729) and in the others (524,969 / 8,028) against arithmetic done in the file; an hour with three of its four values not counted on either side and its 20 MWh said apart; SP15 read alone (NP15's values not in it) and no hub named (the mean of the two, an hour kept when both hold all four); a 50 MW load's dollars; a period under the floor refused; "5 minute" refused through the engine; a day-ahead card pinned word for word and the same whether or not the table holds a real-time row; the last twelve months ending a month earlier at the hub whose 15-minute rows stop 15 minutes short; and the two files' new lines. Rows that must never be read stand in the made-up table: another node, another variable at the same hub, a stamp off the quarter hour, a quarter hour listed twice, a held grid's rows.

**A day-ahead card is unchanged.** Beside the test, `runs/c910/rt53_before_after.py` loads the module as committed (`git show HEAD`, saved under `runs/c910/rt53_before/`) and the module as edited, and asks both 26 day-ahead questions and refusals on the made-up tables of tests 23029 and 23038: 26 the same, 0 differ, in rows, meta (but for the new key `market`), numbers and card words (`curtailment_realtime_price/before_after.out`). What does change on a day-ahead card: its Python file gains 3 lines and its Stata file one block, which print only when the file holds the real-time column.

## Files

Changed:

- `warehouse/analysis/research/q_curtailment_hours_price_co2.py`
- `tests/test_session23029_research_curtailment_hours_price_co2.py` (one assertion)
- `tests/test_session23038_research_curtailment_negative_prices.py` (one assertion)

Created, in git's reach:

- `tests/test_session23053_research_curtailment_realtime_price.py`
- `docs/state/c910/modules/curtailment_realtime_price.md` (this report)
- `docs/state/c910/modules/curtailment_realtime_price/questions.json`, `asked.out`, `handcheck.py`, and beside the three asked for, `handcheck.out` and `before_after.out`

Created under `runs/c910/` (ignored by git): `rt53_q.json`, `rt53_handcheck.py` and `.out`, `rt53_explore.py` and `.out` (what the table holds for `caiso_rtm`), `rt53_pick.py` and `.out`, `rt53_before_after.py` and `.out`, `rt53_before/q_curtailment_hours_price_co2_before.py`, `rt53_table.py` and `.out`, `rt53_ask.out`, `rt53_ask_first.out`, `rt53_out/` (the twelve cards' files), `b53_tests.out`, `b53_tests_first.out`, `b53_tests_new.out`, `b53_collect.out`, `rt53_flakes.out`.

## An engine change I propose and did not apply

On a real-time card the CSV's first header line still reads "Research, THE HOURS CAISO CURTAILED WIND OR SOLAR: THEIR DAY-AHEAD PRICE AND CO2 RATE": `engine._one` writes `mod.TITLE` there, and the answer can change only the card's own title (which reads REAL-TIME). The second header line (the question as typed), the `price_market` column and the card are right. The exact change, in `warehouse/analysis/research/engine.py`, function `_one`:

```diff
-    header = [f"Energy Research Warehouse (ERW): Research, {mod.TITLE}", f"The question as typed: {typed}",
+    header = [f"Energy Research Warehouse (ERW): Research, {words_.get('title') or mod.TITLE}", f"The question as typed: {typed}",
```

`words_` is set a few lines above it. I did not check which other answers return a title of their own from `card()`; for any that do, this would change their CSV's first line and its hash, so it needs the whole suite.

Also the engine's, and left: the header line "Rows read: iso_dam_hub_prices: only the rows of CAISO are read ..." is written for every table in the module's `TABLES`, so it stands on a real-time card, which does not read that table.

## Not done, and not verified

- **`docs/methods/research_typed_questions.md` is not updated** (the brief named the files I may touch). It describes this answer at about lines 125 and 171 and now lacks the real-time reading. A paragraph ready to place after the session 23038 paragraph:

  > **The real-time price in the hours CAISO curtailed** (`q_curtailment_hours_price_co2`, session 23053). When the question says real-time, the same comparison is made with CAISO's real-time price in place of the day-ahead price: `iso_hub_prices_history`, market `caiso_rtm`, variable `lmp_rtm_15m_mean`, at the hub named or as the plain mean of SP15 and NP15. Those rows are the warehouse's 15-minute means of CAISO's 5-minute real-time dispatch prices, not CAISO's fifteen-minute market price. An hour's price is the plain mean of its four 15-minute values; an hour that does not hold all four at a hub it needs is not counted, its count is on the card, and nothing is filled. The same floor holds (99 percent of the period's hours). A load's dollars are the hub's energy price times its MW, not CAISO's settlement. Refused by name: a five-minute or 15-minute market price, a "spot" price, both markets in one question, and a count of hours with a real-time price below zero.

- **The whole test suite was not run**, by the brief. No lint was run: `pyflakes` is not installed in the repository's interpreter.
- **Stata was not run** (not on this machine); the do-file's new block is pinned only as text.
- **Not asked on the real tables:** a real-time question with the hours of the day, with a threshold, with a marginal rate, or with CO2 asked beside the price. They take the same code path and the made-up tables cover the hub, no-hub and load forms only.
- **The hand check covers one card** (2025, NP15, solar), as asked. SP15, the mean of the two hubs, 2024, wind and the last twelve months were not redone by hand.
- **The 24 hours with no real-time value in the last twelve months** were counted, not looked into (which day, and whether the publisher lacks it or a pull failed).
- **`TH_ZP26_GEN-APND` is not read**, as the brief said; a question naming ZP26 is refused as a place inside California, as before.
- **One sentence of the card rests on no table:** "It is the hub's price and not what CAISO's settlement charged any load: a load's bill depends on what it bought day ahead and on its own point of delivery, which no table here holds." It says what the figure is not, from how a market with a day-ahead and a real-time settlement works in general; I read no CAISO document for it (no web request was allowed). It is for the owner's ruling whether it stays.
- A question that names real-time and asks only for CO2 is answered over the hours that hold the real-time price, and its paragraph gives the real-time price. I did not test that wording.

## The main session's check (01:34 to 01:39 UTC, 15 December 2026)

- **The sentence on CAISO's settlement is taken out** of the card and the module's docstring; test 23053 now asserts that "settlement" is not in the card. No table holds what a load is charged.
- The table's own header confirms what the series is: "real-time lmp_rtm_15m_mean (15-minute means of 5-minute prices)", source `caiso:PRC_INTVL_LMP`, real-time dispatch.
- Every Research test file with the six others, on the working tree with this work and session 23055's: 737 passed, 6 skipped, 0 failed.
- `runs/c910/rt53_handcheck.py` run again by the main session: the same figures (4,015 hours at USD 29.3994, 4,599 at USD 44.2311).
- The twelve questions asked again after the sentence was taken out: 8 answered, all reproduced; 4 refused by name (`asked.out` replaced).
- The method paragraph is placed by the main session (`docs/methods/research_typed_questions.md`). The engine diff for the CSV's first header line is not applied.
