# Round Y25: nine readers on Part AA's candidates (chain 920, session 25001, 16 December 2026, about 08:35 UTC)

**No figure of the batch was wrong, and no reader named one.** The words were checked as well as the figures (`runs/c920/check_batch25.py`, 9 checks). The faults readers were likely to name were checked before the batch was written (`runs/c920/precheck_y25.py`).

**No candidate survives R0.** In draw 1 no candidate stopped all three readers. Wyoming's coal (T11) stopped the outsider in every draw, with nobody writing "cannot say", but no professional stopped for it: the trade has known it for decades.

**Kept for the trade:**
- **Y5, the Permian's share of the country's crude (T4).** Every investor stopped in every draw, and the engineer in two of three; two pass it on (midstream and Texas gas-for-power deal teams). No reader named a fault.

**Setup.**
- The round was registered in `preregistered_y25.md` before any reader answered. The batch is `batch25.md`.
- Every answer is kept word for word in `answers/y25_d<draw>_<persona>.md`, copied from the session's own record by `runs/c920/save_y25.py`.
- The persona prompts are those of round Y24, with `batch24.md` changed to `batch25.md` (`runs/c920/y25_<persona>.txt`).
- The tally is `runs/c920/tally_y25.py`, and its output is `runs/c920/tally_y25.out`.
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q500 energy use not a record | n n n | n n n | n n n | 0 | none | 0 | dies |
| T2 | control: Thanksgiving | Y Y n | n n n | Y Y Y | 4 | none | 3 | dies (E) |
| T3 | q497 homes buying from a company other than their utility | n n n | n n n | Y n Y | 0 | none | 2 | dies (I, E) |
| T4 | q484 the Permian's share | Y Y Y | n Y Y | n n n | 2 | O d2 | 0 | dies (E, O) |
| T5 | negative control: eleven weeks | n Y Y | Y Y n | Y Y Y | 1 | every investor, every engineer | 0 | dies |
| T6 | q490 Europe's crude suppliers | Y n n | n n n | n n n | 0 | none | 0 | dies |
| T7 | q499 fuel cost for each 1,000 kWh | n n n | n n n | n n n | 0 | none | 0 | dies |
| T8 | q492 Britain's CO2 against America's | n n n | n n n | n n n | 0 | none | 0 | dies |
| T9 | control: the queue | Y Y Y | n n n | Y Y Y | 1 | every outsider | 0 | dies |
| T10 | q489 oil from the Gulf's federal waters | n n n | Y Y Y | n n n | 1 | none | 0 | dies |
| T11 | q487 Wyoming's coal | n n n | n n n | Y Y Y | 0 | none | 3 | dies (I, E) |
| T12 | q481 the forecast's miss on Christmas Day | n n n | Y Y Y | n n n | 0 | O d2 | 0 | dies |

## Is the round valid?

Yes:
- Thanksgiving passed 3 of 3 draws.
- The negative control passed 0 of 3 (every professional wrote "cannot say").
- The queue passed 0 of 3: every outsider wrote "cannot say" ("capacity", "asked to connect to the grid"). It is reported, not required. In round Y24 it passed 3 of 3 with the same words.

## Faults named, each checked against the tables

The checks are `runs/c920/faults_y25.py` (csv module only) and its output `runs/c920/faults_y25.out`.

| Post | Fault (who) | Checked | Done |
|---|---|---|---|
| T4 | none named; "basin" and "barrels a day" lost one outsider (O d2) | | Kept for the trade, as written |
| T3 | Does community choice explain the growth? (E d1, E d2) | **Yes, and more.** Homes buying from a supplier other than their utility rose by 4.4 million from 2015 to 2025; California's alone rose by 5.2 million (0.3 to 5.5 million), as its community choice programs grew. Illinois fell by 1.7 million and New York by 0.8 million | Dead (no professional stopped); the growth is California's local programs, not households choosing |
| T3 | In Texas a retail provider is required, not chosen (E d2) | True of the competitive areas: part D is Texas's retail providers | Dead |
| T11 | Tons flatter Wyoming's low-heat coal (I d3, E d1, E d2, E d3) | The table holds tons only, no heat content | Dead (no professional stopped) |
| T11 | Its share rose while its tons fell (I d3) | True: Wyoming mined 369 million tons in 2001, 468 million in 2008 (its most), 191 million in 2024, 48% less than 2001 | Dead; for Samuel's eye below |
| T12 | "Misses more" oversells 60 of 94 (every professional) | True: Christmas was no worse in 34 of 94 region-Decembers | Dead |
| T12 | A typical December day mixes weekdays and weekends (E d3) | True: the ordinary days are 1 to 24 December, all days | Dead |
| T10 | "Since at least 1996" hides a short series (I d2, E d1) | BOEM's table begins in 1996; the post says so | Dead (no investor stopped) |
| T7 | Fuel cost alone flatters nuclear (every professional, O d1, O d3) | True: the post gives fuel only | Dead |
| T8 | The two are measured differently; Britain imports power and counts biomass (several) | Supplied against generated, as the post says. Imports and biomass are not in the tables read | Dead |
| T6 | Russian crude still reaches Europe as refined products (E d1, E d3) | Not in the tables read: Eurostat's table is crude by origin | Dead |
| T1 | Argues against a claim nobody made; eight months called "this year" (several) | True: January to August only | Dead |

## What is kept

- **Y5, for the trade: the Permian's share of the country's crude (q484).** Line: "Nearly half of America's crude oil now comes from one basin. From January to July 2026 the Permian, in West Texas and southeastern New Mexico, gave 49% of the country's crude, 6.7 million barrels a day, against 22% in the same months of 2016. Its share has risen every year since 2015, the first year EIA's basin series holds." Every year's share is in `answers/q484.csv` (19.9% in 2015 to 49.0% in 2026, each higher than the one before).

**Dead:** T1, T3, T6, T7, T8, T10, T11 and T12.

## For Samuel's eye

- **Wyoming's coal (q487, T11) stopped the outsider in every draw**, the first Part AA candidate to do so, and nobody wrote "cannot say". By the registered rules it dies: no professional stopped. If a post for the public alone is wanted, it is the one: "Wyoming mined 37% of the country's coal in 2024, more than West Virginia and Kentucky together", with the readers' fault beside it, that Wyoming's tons fell 48% from 2001.
- **The queue control failed every outsider** this round, on the same words that passed in round Y24. A control is reported, not required.
