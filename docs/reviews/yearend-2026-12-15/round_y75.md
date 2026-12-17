# Round Y75: nine readers on Part BY's candidates (chain 920, session 25001, 17 December 2026, about 08:45 UTC)

**No candidate survives R0. Three meet the trade rule, and all three are kept after their faults were checked and mended.**
- **Y86 (T1, q1482), mended to give each tie:** from 1 to 14 December 2026 the tie with Hydro-Quebec carried 48 MW into New England on average, against between 1,264 and 1,796 MW in every year from 2018 to 2024; in 2025 it carried 112 MW the other way. New Brunswick's tie carried 138 MW in. All of Canada's ties together carried 177 MW in, against 1,373 to 2,279 MW from 2018 to 2024. Every professional stopped in every draw; six passed it on.
- **Y87 (T12, q1498), mended to say the span and the unit:** in the seven months from February to August 2026 together, ERCOT's batteries of 2 to 4 hours took in $10,733 per MW of power in Texas's markets, 40% more than the $7,681 of those under 2 hours; the fleet of about 20 GW took in $9,126 per MW. It is the ERW's reading of ERCOT's 60-day disclosures, with real-time energy at the hub average's price, not what any battery was paid. Every professional stopped in every draw; six passed it on.
- **Y88 (T10, q1495), mended to use EIA's word and give ethane's part:** from January to July 2026 America's product supplied of hydrocarbon gas liquids was 3.92 million barrels a day, 817,000 more than in the same months of 2019, the largest rise of the 16 products; finished motor gasoline fell the most, 546,000 barrels a day to 8.77 million. In 2021, the newest year the table splits them, ethane was 52.5% of the gas liquids supplied. Every engineer stopped in every draw and the investors in two; two passed it on.

**Setup.**
- The round was registered in `preregistered_y75.md` before any reader answered, with the rules of round Y28 restated. The batch is `batch75.md`.
- Every answer is kept word for word in `answers/y75_d<draw>_<persona>.md` (`runs/c920/save_y75.py`). The tally is `runs/c920/tally_y75.py`.
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q1482 New England's power from Canada, December | Y Y Y | Y Y Y | n n n | 6 | every outsider | 0 | dies |
| T2 | control: Thanksgiving | n n n | n n n | Y Y Y | 3 | none | 3 | dies |
| T3 | q1481 December peak records by balancing authority | Y Y Y | Y Y Y | n n n | 1 | every outsider | 0 | dies |
| T4 | q1485 coal's share of the power sector's CO2 | Y Y n | Y Y n | n n n | 0 | none | 0 | dies |
| T5 | negative control: eleven weeks | n n n | n n n | Y Y Y | 1 | every investor, two engineers | 0 | dies |
| T6 | q1491 energy spending for each resident | n n n | n n n | Y Y Y | 0 | none | 3 | dies |
| T7 | q1489 states where coal beats gas | n n n | Y n n | n n n | 0 | none | 0 | dies |
| T8 | q1497 queue requests that reached operation | Y n Y | n n n | n n n | 1 | every outsider | 0 | dies |
| T9 | control: the queue | n n n | n n n | Y Y Y | 0 | none | 3 | dies |
| T10 | q1495 gas liquids and gasoline against 2019 | Y Y n | Y Y Y | n n n | 2 | two outsiders | 0 | dies |
| T11 | q1492 gas for power against all other users | n n n | n n n | n n n | 0 | none | 0 | dies |
| T12 | q1498 ERCOT's battery revenue per MW by duration | Y Y Y | Y Y Y | n n n | 6 | every outsider | 0 | dies |

**The round is valid.** Thanksgiving passes R4 in 3 draws of 3, and the negative control in none.

**R0:** no post survives; T1, T3 and T12, stopped by every professional of draw 1, lose the outsider.

**The trade rule:** T1 (I YYY, E YYY, 6 pass-ons), T10 (I Y Y n, E YYY, 2) and T12 (I YYY, E YYY, 6) meet it. T3 is stopped by every professional but passed on once; T4 is stopped twice by each and passed on by none; T8 has one engineer stop.

**R4 alone keeps nothing:** T6 passes R4 in every draw, but no professional stopped it, and every reader who stopped called "per resident" misleading (below).

## The faults the readers named, checked

The checks were made against the tables. Every figure the kept findings give is in both routes (436 figures, 0 differ): q1482 already held each tie's mean; q1495 gains ethane's share of the gas liquids in the newest year the table splits them (2021, 52.5%).

### T1: "summing all Canadian ties hides which tie did what" (two engineers)

Right, and the answer held both. By the ERW's daily pair table (`interchange_pair_daily`, built from ISO New England's EIA-930 reports), Hydro-Quebec's tie carried between 1,264 MW (2023) and 1,796 MW (2022) into New England on average from 1 to 14 December in every year from 2018 to 2024, then 112 MW out in 2025 and 48 MW in for 2026; New Brunswick's carried between 58 MW out (2024) and 482 MW in (2020), and 138 MW in for 2026. The fall is Hydro-Quebec's tie. The two ties summed differ from the hourly region pair by 3 to 27 MW a year (two tables, the daily one summed from the hours as reported); the kept finding leads with the tie and gives the total as the region pair's.

### T1: "it gives no reason: low reservoirs, Quebec's own demand, an outage" (every investor, one engineer)

Right, and by design: no cause is in the tables. The kept finding gives none.

### T1: "two weeks is a thin window" (one engineer, one investor)

The span is the same 14 days, 336 hours, every year. The kept finding names the span.

### T12: "a seven-month total or a monthly figure? easy to misread" (every investor)

Right: the post said "from February to August" but not that the figure is the seven months together. The kept finding says so.

### T12: "per MW favours longer batteries; per MWh they may have earned less" (every engineer)

Not checkable: the table classes each battery by the hours it was seen to hold, a floor, and gives no MWh. The kept finding says "per MW of power" and leaves per MWh out.

### T12: "hub prices are not what any battery was paid" (every professional)

The post said so; the kept finding keeps the sentence.

### T10: "'used' blurs that much of the rise is ethane fed to chemical plants; product supplied is not end use" (every engineer, two investors)

Right in part. The table splits gas liquids only to December 2021; in 2021 ethane was 52.5% of the gas liquids supplied (49.0% in 2019). Which part of 2026's rise is ethane the table cannot say. The kept finding uses EIA's term, product supplied, and gives the 2021 share with its year.

### T3: "a footprint change, such as Gulf Power folding in, or a cold snap" (one engineer; every investor and two engineers raised the weather)

Checked in part. FPL's busiest December hour was 18,406 MW in 2018, 18,278 MW in 2022 and 19,346 MW in 2025: no step at 2022. The rise to 22,995 MW is 2026's alone; the weather was not checked. T3 is dead (one pass-on).

### T6: "per resident counts industry and transport, so it is not what a family pays" (every outsider, every professional)

Right: the State Energy Data System's expenditures are every sector's, and the post said so in its source line, not its first sentence. T6 is dead for the trade and kept by no rule; a household's spending is not in the table.

### T4, T7, T8 and T11, dead

- T4: no pass-on; four professionals said a share of CO2 reads as a share of generation, and coal's tonnes per MWh were not given.
- T7: one engineer stop; the professionals called the trend known. Two engineers doubted the list (Utah missing, Tennessee present); the table bears it out: in January to September 2026 Utah's gas made 12.3 TWh against coal's 9.6, and Tennessee's coal 14.7 TWh against gas's 14.2.
- T8: one engineer stop ("Queued Up already told me this").
- T11: no reader stopped.

### T5 and T9, the controls

Every investor and two engineers again wrote "cannot say" on the negative control, as designed; the queue control was stopped by every outsider.

## What round Y75 teaches

- **A total over several ties asks for each tie.** The answer held both; the post gave one beside the sum, and two engineers asked which did what.
- **A sum over months reads as a rate unless the post says "together".** Every investor asked.
- **A per-head figure over every sector is read as a household's.** Every reader of T6 said so; a stranger's "per resident" needs the household's own figure or none.
- **EIA's own word beats an everyday one.** "Used" invited the feedstock fault; "product supplied" is what the table measures.
