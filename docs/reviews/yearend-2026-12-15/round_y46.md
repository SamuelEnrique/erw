# Round Y46: nine readers on Part AV's candidates (chain 920, session 25001, 16 December 2026, about 20:50 UTC)

**Two candidates survive R0, and both repeat findings this chain had already kept and filmed:**
- **T1 (q916, the Strategic Petroleum Reserve at its lowest):** all nine readers stopped and seven passed it on. This is J1 (q141), kept from Part J with `spr_run` and `spr_bars`.
- **T3 (q914, diesel at the pump):** all nine readers stopped and three passed it on. This is E1 (q50), kept from Part E with `diesel_run` and `diesel_bars`, set week against week here, not year against year.

Questions q916 and q914 should not have been asked again. Part AV's questions were checked against the titles of the 900 before them, and the check missed both, because q141 asks about "the country's emergency reserve" and q50 about "a gallon of diesel this year". The round adds fresh readers to J1 and E1, and nothing to film.

**One new finding is kept for the trade, in the form the readers' faults left it:**
- **T6 (q902, California's imports this December):** two investors and every engineer stopped; two passed it on. The readers asked what replaced the imports. The table answers: wind, nearly three times as much as a year before.

**Setup.**
- The round was registered in `preregistered_y46.md` before any reader answered. The batch is `batch46.md`.
- Every answer is kept word for word in `answers/y46_d<draw>_<persona>.md` (`runs/c920/save_y46.py`). The tally is `runs/c920/tally_y46.py`.
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q916 the reserve at its lowest | Y Y Y | Y Y Y | Y Y Y | 7 | none | 3 | survives |
| T2 | control: Thanksgiving | n n n | n n n | Y Y Y | 3 | none | 3 | dies |
| T3 | q914 diesel at the pump | Y Y Y | Y Y Y | Y Y Y | 3 | none | 3 | survives |
| T4 | q905 batteries and the evening peak | n Y Y | Y Y Y | n n n | 0 | every outsider | 0 | dies |
| T5 | negative control: eleven weeks | n n n | n n n | Y Y Y | 3 | every investor, every engineer | 0 | dies |
| T6 | q902 California's imports | Y n Y | Y Y Y | n n n | 2 | two outsiders | 0 | dies |
| T7 | q908 negative prices in SPP | Y Y Y | n n n | n n n | 3 | every outsider | 0 | dies |
| T8 | q901 CAISO's solar forecast | n n n | Y Y Y | n n n | 1 | one outsider | 0 | dies |
| T9 | control: the queue | n n Y | n n n | Y Y Y | 1 | none | 3 | dies |
| T10 | q920 crude oil | n n n | Y n Y | Y n Y | 1 | none | 2 | dies |
| T11 | q911 power from Canada | n n n | n n n | n n n | 0 | one outsider | 0 | dies |
| T12 | q903 San Diego's peak | n n n | n Y n | n n n | 0 | one outsider | 0 | dies |

**The round is valid.** Thanksgiving passes R4 in 3 draws of 3; the negative control in none.

## The faults the readers named, checked (`runs/c920/faults_y46.py`)

### T6: "what filled the other eleven points? imports are probably net; two weeks could be hydro or weather" (every engineer, two investors)

**Answered by the table.** CAISO's supply by source over the 360 hours of 1 to 15 December held in both years:
- **Wind** rose from 0.46 to 1.34 million MWh, 2.9 times, and from 5.2% to 15.8% of the supply.
- **Net imports** fell from 2.41 to 1.02 million MWh, from 27.3% to 12.0%.
- **Gas** rose from 29.2% to 32.6%, and **solar** from 16.4% to 19.7%.
- **In-state large hydro** fell from 7.5% to 5.5%.
- **Total supply** fell 3.8%.
- **Imports are net.** The column falls below zero in 40 hours of 2026's fifteen days and in none of 2025's: California sent power out in those hours.

CAISO's Daily Renewable Report, a second publication in the ERW (q888, 1 to 14 December), also gives wind about three times 2025's: 1.25 million MWh against 0.42 million.

**The table says what changed, not why.** A windy fortnight, Northwest hydro and prices could each play a part, and the post names none of them.

**The finding as kept:** California made nearly three times as much wind power from 1 to 15 December 2026 as on the same days of 2025, 1.34 million MWh against 0.46 million (16% of its supply against 5%), and took less than half as much power from its neighbours, 1.02 million MWh net against 2.41 million (12% against 27%).

### T1: "August 1982 was while the reserve was still being filled" (two engineers, two investors)

**Right, and J1 already says so.** The first week held, 20 August 1982, is 270.5 million barrels; by the end of 1982 the reserve held 293.2 million. The year's fall is this year's:
- 415.1 million at the end of March 2026, 283.8 million at the end of September: 131.3 million barrels in six months.
- 37 of the 52 weeks to 4 December fell.

The table gives no cause.

### T3: "$5.01 minus $3.61 is $1.40, not $1.41; 'as the holiday freight moves' hints at a cause" (two engineers, two investors)

**Right on both.** EIA prints $5.015 and $3.607, which differ by $1.408. Rounded to cents they read $5.02 (half up) and $3.61; the route's figure was rounded down by the binary float. A post gives both prices so that they agree with the difference. The freight clause names a cause the table does not hold. E1 is the kept form.

### The rest, not kept

| Post | Fault named | Checked |
|---|---|---|
| T4 | 216 of 339 against 81 of 128 is the same rate, about 64% against 63%, over different seasons | Right, and further: in the months both years hold, 2026 has fewer days over a fifth in September (9 of 30 against 21) and October (18 of 30 against 24), and more in November (21 of 28 against 13). Not growth. |
| T7 | "Six times" on a base of 8 hours; the north hub barely moved; minus $17 is shallow | Right on each. |
| T8 | Actual solar is after curtailment, so part of the "miss" is curtailment | Right, and large: forecast less actual was 202,762 MWh in 2026 against 125,205; CAISO reported 53,705 MWh of solar curtailed in 2026's fourteen days against 7,548 (q888, two publications). Not a forecast-skill finding as written. |
| T10 | Six trading days, three weeks stale; the Brent less WTI spread unmentioned | Right: the spread is $13.55 against $4.46 a year before. A trade question for a later round. |
| T11 | Net imports from Canada are long known | Right; q157 (Part J) already holds the year's net figure. |
| T12 | Eleven days, no weather adjustment | Right: the table holds no temperature. |

## Kept

- **Y40 (q902):** California made nearly three times as much wind power from 1 to 15 December 2026 as on the same days of 2025, 1.34 million MWh against 0.46 million, and took less than half as much power from its neighbours, 1.02 million MWh net against 2.41 million. Kept for the trade.
- **J1 and E1** stand as kept, now with a second round of readers each.
