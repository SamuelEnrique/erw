# Round Y70: nine readers on Part BT's candidates (chain 920, session 25001, 17 December 2026, about 06:10 UTC)

**No new candidate survives R0: T10, the one post every reader of draw 1 stopped for, repeats X1 and Y12 (California's curtailment), kept already. Three meet the trade rule, and all three are kept after their faults were checked against the tables; each fault, checked, changed the words:**
- **Y75 (T4, q1393), mended to Texas:** Texas's solar farms made more electricity than its coal plants from January to September 2026, 64.8 TWh against 50.2, in every month but January; in the same months of 2019 solar made 3.4 against coal's 71.8. Of the 34 states still burning a billion kWh or more of coal, solar farms out-made it in 5 (Arizona, Florida, Mississippi, Texas and Virginia); in 2019 only Nevada, 1 of 37. Every professional stopped in every draw; six passed it on.
- **Y76 (T6, q1383), mended:** last winter was ERCOT's dearest on average of any held but 2020 to 2021's: $34.71 a megawatt-hour at the hub in real time, with 6 days at $100 or more, five of them 24 to 28 January. This winter to 15 December: none, the dearest day $36.93. Every professional stopped in every draw; three passed it on.
- **Y77 (T12, q1398), mended:** 2.6 GW of coal plants retired in 2025, the least of any year from 2015 (16.7 GW in 2015); EIA's August list shows none yet in 2026, while its October list of plants still running dates 4.1 GW of coal to retire in 2026 and 7.1 GW in 2027. Every professional stopped in every draw; five passed it on.

**Setup.**
- The round was registered in `preregistered_y70.md` before any reader answered, with the rules of round Y28 restated. The batch is `batch70.md`.
- Every answer is kept word for word in `answers/y70_d<draw>_<persona>.md` (`runs/c920/save_y70.py`). The tally is `runs/c920/tally_y70.py` (`runs/c920/tally_y70.out`).
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q1400 a net seller of oil to 71 countries | Y n n | n Y n | n n n | 0 | none | 0 | dies |
| T2 | control: Thanksgiving | Y Y Y | Y n n | Y Y Y | 5 | none | 3 | survives |
| T3 | q1381 winter storms in 40 states | n n n | n n n | Y Y Y | 0 | none | 3 | dies |
| T4 | q1393 solar farms over coal in 20 states | Y Y Y | Y Y Y | n n n | 6 | none | 0 | dies |
| T5 | negative control: eleven weeks | Y n n | n n n | Y Y Y | 3 | every investor, every engineer | 0 | dies |
| T6 | q1383 ERCOT's $100 days | Y Y Y | Y Y Y | n n n | 3 | every outsider | 0 | dies |
| T7 | q1386 record January gas in 6 states | n n n | n n Y | n Y n | 0 | none | 1 | dies |
| T8 | q1397 the December rush of planned plants | n n n | Y n n | n n n | 0 | every outsider | 0 | dies |
| T9 | control: the queue | Y Y Y | n n n | Y Y Y | 0 | none | 3 | dies |
| T10 | q1395 California's curtailed days | Y Y Y | Y Y Y | Y Y Y | 3 | none | 3 | survives |
| T11 | q1392 LNG terminals | n n Y | n n n | n n n | 0 | every outsider | 0 | dies |
| T12 | q1398 coal retirements in 5 states | Y Y Y | Y Y Y | n n n | 5 | none | 0 | dies |

**The round is valid.** Thanksgiving passes R4 in 3 draws of 3, and the negative control in none.

**R0:** T10 survives, every reader of draw 1 stopping and none writing "cannot say"; it is California's curtailment, X1 (q425) and Y12 (q561), kept already, and is not kept again.

**The trade rule:** T4 (I YYY, E YYY, 6 pass-ons), T6 (I YYY, E YYY, 3) and T12 (I YYY, E YYY, 5) meet it.

## The faults the readers named, checked

The checks are in `runs/c920/faults_y70.py` (`faults_y70.out`), with the csv module against the tables. Every figure a kept finding gives is in both routes (562 figures, 0 differ): q1383 gains December 2026's days, q1393 Texas's months from 2019 and the states burning a billion kWh of coal, q1398 the coal EIA's October list of operating plants dates to retire in 2026 and 2027.

### T4: "11 of the 20 burn little or no coal; the 9 are the story" (every investor, two engineers)

Right, and sharper than the readers said: of the 9 where coal still ran, California, Maine and Washington burned less than a tenth of a TWh from January to September 2026, and Nevada 0.8. Counting only the states still burning a billion kWh or more of coal (34 in 2026, 37 in 2019), solar farms made more than coal in 5 (Arizona, Florida, Mississippi, Texas and Virginia), against 1 in 2019 (Nevada). Texas is the one of size: solar 64.8 TWh against coal's 50.2, against 3.4 and 71.8 in 2019, 30.9 and 48.8 in 2024 and 51.4 and 52.5 in 2025; solar led in every month of 2026 but January. The kept finding leads with Texas and the 5, and no longer counts the states without coal.

### T4: "January to September leaves out solar's weak months" (one engineer)

Right, and the kept finding says so with the figure: over the whole of 2025 Texas's coal made 68.9 TWh and its solar farms 66.1, so the year was coal's; October to December 2026 are not yet held. The finding claims the nine months only.

### T6: "2019 to 2020 is a cheap base" (two investors, every engineer)

Right. Every winter's mean at the hub, from 2015 to 2016: $16.60, $22.76, $26.72, $24.95, $16.83, $487.29 (2020 to 2021), $33.36, $31.50, $23.12, $29.50 and $34.71. Last winter was the dearest of any but 2020 to 2021's, a little above 2021 to 2022's; the kept finding gives that and drops the doubling.

### T6: "posting last winter on New Year's Eve is stale" (two investors, one engineer)

Checked: this winter to 15 December, the 15 whole days held: no day at $100 or more, the dearest 8 December at $36.93, the mean $23.82. The kept finding gives this winter so far beside last.

### T6: "it never says the January days were one storm" (one investor)

The tables give no storm; the kept finding says five of the six days ran together, 24 to 28 January, and names no cause.

### T12: "count gigawatts, not states" (every engineer, two investors)

Right; the kept finding leads with gigawatts: 16.7 in 2015, 8.7, 6.9, 14.6, 14.5, 12.1, 6.4, 15.1, 9.5, 4.5 (2024) and 2.6 in 2025, the least of every year from 2015.

### T12: "none to August may be the list lagging" (two engineers)

Partly answered: EIA's October 2026 list of operating generators still dates 9 coal generators, 4.1 GW in Colorado, Indiana, Michigan and Minnesota, to retire in 2026, and 19, 7.1 GW in 8 states, in 2027. The kept finding gives both lists with their months; whether a retirement is late or not yet recorded the tables cannot say.

### T12: "it leaves out the cause: federal orders, demand" (every investor, one engineer)

The tables give no cause; the kept finding names none.

### T10: "112,900 MWh curtailed in one day looks implausible" (every engineer)

Checked, and it is the table's: 17 May 2026, 98,685 MWh of solar and 14,197 of wind curtailed, from CAISO's Daily Renewable Report; the same report gives 118,596 MWh of solar made that day. The largest days of earlier years: 75,885 MWh (2 April 2023) and 77,897 (18 May 2025). One caution for X1 and Y12, kept already, for Samuel: from 2026 the table reads the Daily Renewable Report and before it the production and curtailment workbook, so the change on 2025 sets two CAISO products side by side (the method note says the two output figures differ by 11 to 20 percent a month for solar; for curtailment no check across the two is held). Over 1 January to 12 December the curtailed share of wind and solar is 4.60% in 2024, 4.65% in 2025 and 8.88% in 2026 on the report's output.

### T1: "one July; the Netherlands is Rotterdam" (two investors, two engineers)

Over the twelve months August 2025 to July 2026, America was a net seller to 96 of 162 partners, against 59 of 170 over 2010; the Netherlands the largest net buyer (1.25 million barrels a day). The tables do not say what is re-exported. T1 is dead at R0.

### T3, T7, T8, T11

Storm event counts are by forecast zone (T3, every engineer); records not adjusted for weather or homes (T7); October's planned dates posted in January (T8, every professional); a terminal in its first year counted as "shipped more" (T11). All dead.

### T5, the negative control

"$1.01 a gallon" lost six of nine readers, as in earlier rounds.

## Lessons for round Y71

- **Count only the places where the comparison bites:** "20 states" with 11 that burn no coal reads as padding; "5 of the 34 still burning coal" does not.
- **One state of size beats a count of small ones:** Texas over coal is the post.
- **A winter needs every winter, and this winter so far.**
- **Lead with gigawatts, and with the list that is still to come:** the planned dates answer "the list lags".
- **A change across two products of one publisher needs saying.**
