# Round Y1: nine readers on fifteen posts (chain 920, session 25000, 15 December 2026, 10:45 to 10:55 UTC)

Registered in `preregistered.md` before any reader answered. Batch `batch1.md`. Every answer, word for word, in `answers/y1_d<draw>_<persona>.md`. The readers are fresh subagents of this session that read only the batch file; they are not people. "Correct" (does the reader say what the post means) is the editor's judgment, written below for each post.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Every "means" correct? | R4 draws passed (O stops and all three correct) | R0 (draw 1: all three stop and correct) |
|---|---|---|---|---|---|---:|---|
| P1 | Easter, not Christmas, is the quietest day (q08, q09) | n n n | n Y Y | Y Y Y | yes, all nine | 3 | dies (I, E) |
| P2 | control: Thanksgiving | n n n | Y n n | Y Y Y | yes | 3 | dies |
| P3 | gasoline 2026, 74 cents more (q29) | n n n | n n n | Y Y Y | yes | 3 | dies |
| P4 | Texas: sun beat coal (q16) | Y Y Y | Y Y n | n n Y | yes | 1 | dies (O) |
| P5 | Texas batteries against California (q18) | Y Y Y | Y Y Y | n n n | O d1 "cannot say" | 0 | dies |
| P6 | negative control: eleven weeks of falling gasoline | n n n | n n n | Y Y Y | no: eight of nine "cannot say" ($1.01) | 0 | dies |
| P7 | the map: household price by state (q13) | Y Y Y | Y Y Y | Y Y Y | yes, all nine | 3 | **survives** |
| P8 | Texas's dearest day was in the cold (q34) | Y n Y | n n n | n n n | yes | 0 | dies |
| P9 | built 21 times what closed, no coal closed (q28) | Y Y Y | Y Y Y | n n n | O "cannot say" three times | 0 | dies |
| P10 | control: the queue and the divorce rate | Y n n | n n n | Y Y Y | O d1 and d2 "cannot say" | 1 | dies |
| P11 | gas held its share (q19) | Y Y Y | Y Y Y | n n n | yes | 0 | dies |
| P12 | batteries one seventh of Texas at 7 pm (q33) | Y Y Y | Y Y Y | n n n | O d1 "cannot say much" | 0 | dies |
| P13 | Texas power cheap on Christmas (q04) | n n n | n n n | n n n | yes | 0 | dies |
| P14 | demand grew most in California and Texas (q20, q21) | Y Y Y | Y Y Y | n n n | yes | 0 | dies |
| P15 | Christmas is cleaner (q06) | n n n | n n n | n n n | yes | 0 | dies |

## Is the round valid?

- Negative control P6 passed 0 draws of 3 (at most 1 allowed): it holds.
- Thanksgiving P2 passed 3 of 3: it holds.
- The queue P10 passed 1 of 3: it fails, for the reason chain 880 found in every round it failed: the outsider "cannot say" what "capacity that asked to connect to the grid" means (draws 1 and 2). As chain 880 wrote it: valid but for the queue.

## What goes forward

- **By R0** (the step as written): P7 only, the map of household prices.
- **By R4**: P1, P3 and P7, each 3 draws of 3, each with faults to check (below). P7 is also "trade too" (both professionals stopped in all three draws).
- **The trade's own** (both professionals stopped in at least two draws, the outsider in at most one): P4, P5, P9, P11, P12, P14. A trade note by both steps, unless the owner rules otherwise (ruling 1 of `docs/reviews/research-standard-2026-12-10.md`).
- **Dead by both**: P8, P13, P15.

## Every fault a reader named on the three that go forward, checked

**P1 (Easter).**
- "Ranked 23rd" does not say from which end (I d1): true. Mend: "the 23rd quietest".
- "Quietest" is not defined (O d1, O d3, E d2, I d3): true. Mend: "the day Americans used the least electricity".
- Easter wins on mild spring weather, not on the holiday (I d2, I d3, E d1, E d2, E d3): true as a cause, and the post claims no cause. Checked against the table: Easter Sunday was the lowest day in 2019, 2021, 2023, 2024 and 2025; in 2020 the lowest was Palm Sunday (5 April, the first weeks of the pandemic) and in 2022 a Sunday in late October. The post stays true; the mend adds the season in a few words so that no reader thinks the holiday alone does it.

**P3 (gasoline).**
- "Only 2022 was dearer" ranks 36 years in dollars of each year (I d1, d2, d3; E d1, d2, d3): the post says so, and the fault is still true in substance: in dollars of today several earlier years would be dearer, and the warehouse holds no price index to say which. Mend: drop the ranking; say "the most since 2022".
- No reader faulted the figures. The subject repeats the pump posts of November (Black Friday) and the proposals of 10 December (diesel, the tank): an editor's fault, not a reader's, written down for the owner.

**P7 (the map).**
- "Every state but Connecticut" (none of the readers, the editor's own check): **false as written**. Colorado and New Mexico have no 2026 months in `eia_retail_electricity_prices`, so 48 states and Washington DC are counted, not 50. Mend: "in every state but Connecticut of the 48 that EIA has reported for 2026 (Colorado and New Mexico not yet)", and the map shows those two in grey.
- Washington DC is not a state (I d2): true. Mend: "and in Washington DC".
- Not adjusted for inflation (I d2, E d2): true. Mend: say it in the source line.
- Average price per kilowatt-hour is not a tariff or a bill (E d1, E d2, E d3): true, and the post says "what a household pays for each unit". Kept, said in the source line as EIA's average residential price.
- Connecticut's fall may be a charge moved off the rate (I d1, I d3, E d2, E d3): a reading, not checkable in the warehouse. The post states no cause; kept as it is.
- The outsider wants Ohio (O d1, d2, d3): not a fault; the map gives every state. Ohio rose 12.7%.

**Faults on the trade posts, checked, for the record.**
- P5: megawatts, not megawatt-hours (all six professionals): **true and large**. In `storage_buildout_monthly`, October 2026, ERCOT's batteries hold 1.68 hours each on average and CAISO's 3.46: about 33,000 MWh against 59,800 MWh, so in stored energy California's grid holds 1.8 times Texas's. The post is mended or dropped.
- P4: nine months presented as the year (I d2, d3; E d1, d2, d3; O d2, d3): true. Mend: "in the first nine months of 2026". "300 times" on a near-zero base (E d1, d2, d3; O d3): true as a fault of tone. Mend: drop it.
- P9: nameplate megawatts treat solar like firm plants (all six professionals): true. Mend: say "most of it solar and batteries".
- P11: a full-year claim on nine months (I d2, d3; E d3): true. Mend as P4.
- P12: "27% smaller" could be the share or the megawatts (E d1, d2, d3): true. Mend: "in 2025 their best hour gave 27% less power". One cherry-picked hour (I d1, d2, d3): the post names the hour; kept.
- P14: the Mid-Atlantic is wider than Virginia's data center country (all six professionals): true; EIA's region is PJM's whole footprint. Weather is not removed (I d2, d3; E d2, d3): true. The post is not offered.
