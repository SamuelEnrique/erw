# Round Y2: nine readers on the mended words (chain 920, session 25000, 15 December 2026, 10:50 to 11:05 UTC)

Registered in `preregistered_y2.md` before any reader answered. Batch `batch2.md`. Every answer is in `answers/y2_d<draw>_<persona>.md`. The same persona prompts as round Y1. Every reader is a new subagent that saw nothing of round Y1.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Every "means" correct? | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---|---:|---|
| R1 | the map: household price by state (mended P7) | Y Y Y | Y Y Y | Y Y Y | yes, all nine | 3 | **survives** |
| R2 | negative control: eleven weeks | n n n | n n n | Y Y Y | no: "cannot say" nine times of nine | 0 | dies |
| R3 | batteries one seventh of Texas (mended P12) | Y Y Y | n Y Y | n n n | yes | 0 | dies |
| R4 | Easter, not Christmas (mended P1) | n n n | Y Y Y | Y Y Y | yes, all nine | 3 | dies (I) |
| R5 | control: the queue | n n Y | n n n | n Y n | O "cannot say" three times | 0 | dies |
| R6 | Texas sun beat coal (mended P4) | Y Y Y | n Y Y | n n n | yes | 0 | dies |
| R7 | gasoline 2026 (mended P3) | n n n | n n n | Y Y Y | yes | 3 | dies |
| R8 | filler: Texas power cheap on Christmas (P13 as it was) | n n n | n n n | n n n | O d2 "cannot say exactly" | 0 | dies |
| R9 | no coal unit closed (mended P9) | Y Y Y | Y Y Y | n n n | yes; O "megawatts mean nothing" | 0 | dies |
| R10 | control: Thanksgiving | n n n | n n Y | Y Y Y | yes | 3 | dies |
| R11 | filler: Texas's dearest day (P8 as it was) | Y Y Y | n n n | n n n | yes | 0 | dies |

## Is the round valid?

Thanksgiving passed 3 of 3 draws and the negative control passed 0 of 3, so both hold. The queue failed again: the outsider "cannot say" what "capacity that asked to connect to the grid" means. That is the same failure as in round Y1 and in every round of chain 880. The round is valid except for the queue control. Its words would need mending before it could act as a control in the outsider's draw. That is the owner's to decide.

## What the mends did

- **The map (P7 to R1).** It stopped all nine readers in both rounds, eighteen of eighteen. R0 holds in both rounds. Six of nine would pass it on in each round (Y2: I d1, d2, d3, E d3, O d2, O d3). No reader named a false figure. The outsider asked about Ohio in four of six draws.
- **Easter (P1 to R4).** It passed R4 in both rounds. The engineer stopped in all three draws, against two of three before. No reader called "quietest" vague any longer. Five of nine would pass it on, at Christmas dinner, against one of nine before (O d1, d2, d3; E d1, d2). The investor scrolled past in all six draws: holiday trivia.
- **Gasoline (P3 to R7).** It passed R4 in both rounds. With the inflation ranking dropped, the faults on it fell from seven to four. Three of the four that remain say the year is not over. The outsider stopped in six of six draws, but in this round would pass it on once in three, against three in three before: "everyone already knows gas was expensive".
- **The trade posts (R3, R6, R9).** The mended words kept both professionals stopping on R9 (no coal closed) in six of six draws, and R9 is now the post the professionals would pass on most: five of six. R6 lost the engineer in draw 1 to "first time". R3 lost the engineer in draw 1 to "stale".

## Faults named in Y2, checked against the tables

- **R1, "this year" covers nine months (I d3).** True. The first sentence says "this year" and the second says "January to September". Mend: "so far this year (January to September)".
- **R1, which two states are missing (I d2, O d3).** The post names them in its video line. The still names them in the source line, and the map draws them in grey.
- **R1, Connecticut's fall is probably a charge moved off the bill (E d1, E d2).** This cannot be checked in the warehouse, and the post states no cause. Kept as it is.
- **R1, the real rise is about half once inflation is taken out (I d1).** The warehouse holds no price index, so this cannot be checked. The post says the figures are not adjusted for inflation.
- **R4, "Americans use" suggests households, when this is total grid load (E d2).** True. Mend: "the day the US uses the least electricity".
- **R7, a year average posted before the year ends (I d1, E d2, E d3).** True. `q29.csv` holds the first 49 weeks of each year, the same weeks every year: 2026 is 5 January to 7 December. Mend: "January to early December: $3.85 against $3.11 in the same weeks of 2025; the most since 2022 ($4.00)". 2023 was $3.54 and 2024 was $3.33, so "the most since 2022" holds for the same weeks.
- **R7, "the most since 2022" could mean the price or the rise (I d2).** The mend above names the price.
- **R6, "first time" (I d1, I d2, I d3, E d1, E d2, E d3).** **Partly true.** The month-by-month rows of `q16.csv` show Texas solar beat coal in single months from March to September 2025. Over January to September 2025, coal still led: 52.5 TWh against 51.4 TWh of solar. Mend: "the first year in which Texas's sun beat coal over the first nine months; it first beat coal in a single month in March 2025".
- **R6, "Texas" is ERCOT (E d3).** **False.** The figures are for the whole state, from EIA's state table (`state_generation_mix_monthly`, entity `eia:TX`), not the ERCOT grid.
- **R3, the post does not say 2 September was 2026's best hour (I d2, E d3).** It was. q33 is the hour of greatest battery share in each year. Mend: "2026's best hour".
- **R9, no reason given for why coal stayed open (I d2, I d3, E d1, E d2, E d3).** The warehouse holds no table of federal orders, so the cause is not stated. The professionals call this the part that matters. It is a reason the post stays a trade note, not a fault in it.

## What goes forward into the eight

The posts for everyone are R1 (the map), R4 (Easter) and R7 (gasoline). Each passed R4 in both rounds, and the map passed R0 in both.

The trade notes are R9 (no coal closed), R6 (Texas sun beat coal) and R3 (batteries at 7 pm). In both rounds the investor and the engineer stopped for each in at least two draws, and the outsider stopped in none. Under ruling 1 of the research standard they are trade notes until the owner rules otherwise.
