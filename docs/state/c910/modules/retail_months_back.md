# retail_power reads "the last twelve months" (chain 910, session 23016)

Written at 13:50 to 14:05 UTC on 14 December 2026 for the thirty's b04, the last of the 24 answerable questions still refused: "What did industrial customers pay per kWh for electricity in Texas over the last twelve months, against Arizona and against Ohio?"

## What changed

- `warehouse/analysis/research/q_retail_power.py`, an answer of chain 840. Until session 23014 it gave the latest month alone to "over the last twelve months"; session 23014 refused the span by name; it now reads it.
- `months_back(question)`: the N of "the last N months" (also past, previous, trailing, latest, recent; a number or a word), 2 to 36. Another N is refused by name.
- The span is the last N months the tables hold for the place and sector, and they must be consecutive: a month not held is not filled, and the answer refuses.
- It is summed as the answer sums a year: sales added, the price as the months' revenue over their sales, customers the monthly mean.
- The first sentence names the span's last month ("In the twelve months to September 2026"), and the second paragraph says "the span ends with the latest month held, not with today".
- Side by side needs nothing new: each state is asked alone, and the engine refuses the whole when the sides' periods differ or a side is refused.
- Refused by name: a span beside a year or a month named ("the last twelve months of 2024"), and a figure for each month ("in each of the last twelve months", which the first asking gave the twelve months' one mean).

## The figures for b04, on this machine's tables (EIA-861M, industrial, October 2025 to September 2026)

| State | Cents per kWh | MWh sold | Customer accounts, monthly mean |
|---|---:|---:|---:|
| Texas | 6.69 | 176,788,586 | 413,204 |
| Arizona | 7.81 | 15,445,478 | 7,179 |
| Ohio | 9.95 | 50,827,912 | 17,400 |

Ohio less Texas: 3.26 cents per kWh. Checked by another route, the `csv` module over the two tables with none of the answer's code (`runs/c910/handcheck_b04.py`, output in `retail_months_back/handcheck.txt`): 6.6908, 7.8141 and 9.9525 cents, the same months, sales and accounts.

## Gates

- `tests/test_session23016_research_retail_months_back.py`: 7 tests on made-up tables, the figures worked by hand in its docstring. One test of session 23014 that pinned the refusal now pins that the span is twelve months and never the one month.
- Fourteen questions asked twice (`runs/c910/ask_retail_back.py`; `retail_months_back/first_asking.txt` and `second_asking.txt`): b04, two more wordings, and near neighbours written before any was asked.
- The thirty asked again: b04 answered, the other 29 unchanged in outcome, answer and number (`docs/state/c910/thirty_after_retail_span.json`): 24 of the 24 the warehouse can answer, each reprinted by its Python file; the 6 it must refuse are refused.
- The two twenties and the ten side-by-side neighbours: 0 of 50 differ. Chain 840's five twenties asked again: the same lines as before the change (`docs/state/c910/earlier_twenties_today.txt`). `runs/c910/pick_regress.py`: 0 of 192.

## What it does not do

- "Over the last year" and "this year" with no year named are still refused: the words do not say whether a calendar year or twelve months is meant.
- The span ends with the latest month EIA's tables hold here (September 2026 on 14 December 2026), not with today.
- A change over the span ("by how much did the price change over the last twelve months") is no written answer's question.
- The price is EIA's average revenue per unit sold; it is not a tariff and not a delivered price for a new load.
