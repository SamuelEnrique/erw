# Round Y20: nine readers on Part V's candidates (chain 920, session 25001, 16 December 2026, about 04:56 UTC)

**One phrase of the batch was ours and wrong, and two engineers found it.**
- **T1, the storms from the sun.** "The strongest of all came in May and October 2024, November 2025 and January 2026" should have said "the strongest since 2006". The key (`preregistered_y20.md`) lists the days with Kp 9- or more since 2006; the batch dropped the "since 2006". Over the whole record the index reached its top, 9o, on 27 days, among them 13 and 14 March 1989 and 29 and 30 October 2003; since 2006 only 11 May 2024 reached it. E d1 and E d3 named March 1989.
- Every figure of the batch was checked against `answersV.json` before it was sent (53 checks, 0 differ), and the figures were right; the words around them were not checked. The lesson: the check of a batch reads the claims, not only the numbers. A superlative ("the strongest", "the most", "never") is checked against the whole table, with its period written in the post.
- T1 is not kept (no reader would pass it on), so nothing is mended.
- A second, smaller slip of ours, found while writing the specs: T3's "3.6 times" counted 1977's production against the reserves at the end of 1977; from 1978 it is 3.5 times (below, V1). No reader named it.

**Setup.**
- The round was registered in `preregistered_y20.md` before any reader answered. The batch is `batch20.md`.
- Every answer is kept word for word in `answers/y20_d<draw>_<persona>.md`, copied from the session's own record by `runs/c920/save_y20.py`.
- The persona prompts are those of round Y19 with `batch19.md` changed to `batch20.md` (`runs/c920/y20_<persona>.txt`).
- The tally is `runs/c920/tally_y20.py`, and its output is `runs/c920/tally_y20.out`.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q381 storms from the sun ("strongest of all" wrong, see above) | n n n | Y Y Y | Y Y Y | 0 | none | 3 | dies (I) |
| T2 | control: Thanksgiving | Y n n | n n n | Y Y Y | 3 | none | 3 | dies |
| T3 | q386 oil reserves in years | Y Y Y | Y Y n | Y Y Y | **5** | none | **3** | **survives** |
| T4 | q382 heat and cold deaths | Y n Y | Y Y Y | Y Y Y | 3 | none | **3** | **survives** |
| T5 | negative control: eleven weeks | Y Y n | n n n | Y Y Y | 0 | every investor, every engineer, O d1, O d3 | 0 | dies |
| T6 | q388 refineries | n n n | n Y Y | n n n | 0 | none | 0 | dies |
| T7 | q390 a mall building against a home | n n n | n n n | Y Y n | 0 | none | 2 | dies |
| T8 | q391 Texas's large loads | Y Y Y | Y Y Y | n n n | **6** | every outsider | 0 | dies (O) |
| T9 | control: the queue | Y n n | n n n | Y Y Y | 0 | every outsider | 0 | dies |
| T10 | q400 Scotland's wind | Y n n | Y Y n | n n n | 0 | none | 0 | dies |
| T11 | q394 the Netherlands' chargers | Y n n | n n n | n Y n | 1 | none | 1 | dies |
| T12 | q396 hydropower plants' age | Y n n | n Y Y | n n n | 1 | none | 0 | dies |

**Two candidates survive R0.**
- **T3, oil reserves counted in years.** Eight of nine readers stopped (not E d3), and five would pass it on: "to a junior analyst or an LP repeating peak-oil arguments" (I d1), "to a colleague or LP who worries that oil supply is about to run out" (I d2), "to a colleague or LP who still quotes reserve-life figures as running out" (I d3), "my husband or my dad, who always says we're running out of oil" (O d1), "to my dad" (O d3). Six readers named the one fault: "the newest count" is the end of 2021 (below).
- **T4, heat and cold deaths.** Eight of nine stopped (not I d2), and the three pass-ons are the outsiders', all to school staff about heat. Five of the six professionals call the headline misleading: the Weather Service's storm records undercount deaths from cold, and death-certificate studies find cold kills as many or more (I d1, I d2, I d3, E d1, E d2, E d3; O d1, O d2 and O d3 say it too, in their words). The tables hold the storm records only, so the claim cannot be checked here (below).
- **T8, Texas's large loads, for the trade.** Every professional stopped, in every draw, and all six would pass it on, to deal teams and planning colleagues: "it backs a heavy haircut on queue-based demand forecasts" (I d2). Every outsider wrote "cannot say". The most pass-ons of the round.

## Is the round valid?

Yes:
- Thanksgiving passed 3 of 3 draws: the outsider stopped in every draw, and no reader wrote "cannot say".
- The negative control passed 0 of 3: the investor and the engineer wrote "cannot say" in every draw.
- The queue passed 0 of 3: the outsider wrote "cannot say" in every draw. It is reported, not required.

## Faults named, each checked against the tables

The checks are `runs/c920/faults_y20.py` (csv module only) and its output `runs/c920/faults_y20.out`.

| Post | Fault (who) | Checked | Done |
|---|---|---|---|
| T1 | "The strongest of all" disputes March 1989 (E d1, E d3) | **True, and the words were ours:** Kp 9o on 27 days of the record, 13 and 14 March 1989 among them; since 2006 only 11 May 2024 | Dead |
| T1 | The 2026 count stops at 22 October (O d1, O d2, E d2, E d3) | True: the index is held to 2026-10-22T21:00Z | Dead |
| T3 | "The newest count" is the end of 2021, five years old (I d1, I d2, I d3, O d1, O d2, O d3, E d1, E d2, E d3) | True that the table holds 1977 to 2021 and no later year. Three engineers say EIA has published later years; the tables can neither confirm nor deny it | **For Samuel's ruling:** a data chain refreshes `eia_crude_reserves_annual` (and `eia_gas_reserves_annual`) before any post, or the post says "at the end of 2021, the newest year the ERW holds". Not filmed before the ruling |
| T4 | The Weather Service's records undercount deaths from cold; death certificates and excess-mortality studies find cold kills as many or more (all six professionals; O d1, O d2, O d3) | **Not held:** the tables hold NCEI's Storm Events only, the deaths the Weather Service ties to an event. Within them heat led in every year 2016 to 2025 (2015 the one year cold led: 106 against 64); in 2026 to 1 July, cold 102 against heat 63 | **For Samuel's ruling,** not filmed: the headline "heat kills far more Americans than cold" cannot be carried by the storm records. A narrow line ("in the Weather Service's storm records") answers the readers' words but not their point, and five professionals would distrust the account for it |
| T8 | March, June and July figures mixed (O d1, I d3, E d2, E d3) | True: new submissions are in one report only (13 March 2026); approved and observed are monthly to 19 June 2026; the record hour is 22 July 2026 | The trade line names each date |
| T8 | Peaks of each load summed, not at once (I d2, E d2) | True: the simultaneous peak is also held, 3,675 MW (19 June 2026), against 3,900 summed | The line gives the simultaneous peak |
| T8 | Approved loads ramp up over years, so drawn under approved may be a schedule, not inflation (E d3) | Partly checked: approved rose from 6,874 MW (28 May 2025) to 8,927 (19 June 2026), +30%; drawn at once from 3,441 to 3,675, +7%. The ramp schedules are not held | The line gives both changes and does not say why |
| T7 | A whole building against one home, no floor area (I d1, I d2, I d3, E d1, E d2, E d3, O d2, O d3) | True: CBECS's table as held gives no floor area (q390 refused per square foot) | Dead |
| T10 | Annual totals hide the hours Scotland imports, and curtailment (I d1, I d2, I d3, E d1, E d2, E d3) | True: the table is annual; 110% is wind over consumption, 72% renewables over generation, two denominators (O d1 was confused by them) | Dead |
| T11 | Points against ports; slow kerbside against fast; 77% is not "nearly as many" (I d1, I d2, I d3, E d1, E d2, E d3, O d1, O d2, O d3) | True: Eurostat counts points open to the public; AFDC counts ports, public and private non-residential (68,599 of 271,488 DC fast in 2025) | Dead |
| T12 | First generator, not equipment age; a mean by plant count (I d2, E d1, E d2, E d3) | True: weighted by capacity the first year is 1959.1, older than by count (1961.9); 639 plants first came online in the 1980s, with 8,468 MW | Dead |
| T6 | 1982 inflated by small refineries the entitlements program propped up (E d1, E d2, E d3) | Not held: the table gives counts and capacity, not why | Dead |

## What is kept

- **V1, oil reserves in years (q386): for Samuel's ruling before any film.** It survives R0 with five pass-ons, from investors and outsiders. Its one fault is the year: the tables end at 2021. The line if he rules to post on the 2021 figure: "At the end of 2021, the newest year we hold, America's proved oil reserves were 10.7 years of that year's production. In 1977 they were 11.1 years, and in no year between were they fewer than 9 or more than 15. From 1978 to 2021 the country pumped 3.5 times the oil it held in proved reserves at the end of 1977." Specs are written now, so a film follows the ruling at once. (The batch's "3.6 times" counted 1977's own production against reserves measured at that year's end: 114,217,000 thousand barrels from 1977, 111,355,000 from 1978. Ours; small; mended in route 1 and route 2, 97 figures, 0 differ.)
- **V2, for the trade: Texas's large loads (q391).** Six pass-ons, every professional in every draw. The mended line: "In its March 2026 report, ERCOT counted 137 new requests from large loads for 140 GW, 1.5 times its highest hour since 2015 (91.1 GW, 22 July 2026). By 19 June 2026 it had approved 8,927 MW of large loads to switch on, 30% more than on 28 May 2025; drawn at the same moment, they used 3,675 MW, 7% more." (Its first wording said "its highest hour ever": the table starts in 2015, so the superlative was cut to what it holds, by the rule above.)

**Held, for Samuel's ruling:** T4, heat and cold deaths (q382). It survives R0, but the headline needs mortality data the tables do not hold.

**Dead:** T1 (no pass-on, and its superlative was wrong), T6, T7, T10, T11, T12.
