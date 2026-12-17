# Round Y58: nine readers on Part BH's candidates (chain 920, session 25001, 17 December 2026, about 01:40 UTC)

**One candidate survives R0: T6, heating oil.** Every reader of every draw stopped for it, none wrote "cannot say", and five passed it on. It is kept for every reader, after its faults were checked and written into it. **Two more meet the trade rule and are kept for the trade**, each mended:
- **T4 (Norway's reservoirs):**
  - Every professional stopped in every draw, and six passed it on: each investor to a European power team, each engineer to a colleague who follows European prices.
  - The readers were right that "the lowest since 1995" rested on January's water, carried over from 2025. Over the refill, April to mid-October, 2026 is the third lowest of 32 years. The kept form says so.
- **T11 (grid demand against 2019):**
  - Every professional stopped in every draw, and three passed it on: an investor to an investment committee and an LP update, an investor to a deal team, and an engineer to a load-forecasting colleague.

**Setup.**
- The round was registered in `preregistered_y58.md` before any reader answered. The batch is `batch58.md`.
- Every answer is kept word for word in `answers/y58_d<draw>_<persona>.md` (`runs/c920/save_y58.py`). The tally is `runs/c920/tally_y58.py` (`runs/c920/tally_y58.out`).
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q1145 energy tax credits | n n n | Y n n | Y Y Y | 0 | none | 3 | dies |
| T2 | control: Thanksgiving | Y Y Y | n n n | Y Y Y | 4 | none | 3 | dies |
| T3 | q1143 billion-dollar winter storms | n n n | n n Y | Y Y Y | 0 | none | 3 | dies |
| T4 | q1142 Norway's reservoirs | Y Y Y | Y Y Y | n n n | 6 | the outsider of draw 2 | 0 | dies |
| T5 | negative control: eleven weeks | n n n | n n n | Y Y Y | 2 | every investor and every engineer | 0 | dies |
| T6 | q1141 heating oil and propane | Y Y Y | Y Y Y | Y Y Y | 5 | none | 3 | **survives** |
| T7 | q1156 Faroe fish farming against homes | n n n | Y n n | n n n | 0 | none | 0 | dies |
| T8 | q1147 uranium loaded and its price | Y Y Y | Y Y Y | n n n | 1 | none | 0 | dies |
| T9 | control: the queue | n Y n | n n n | Y Y Y | 1 | the outsiders of draws 1 and 3 | 1 | dies |
| T10 | q1149 renewable natural gas | Y n n | n n n | n n n | 0 | every outsider | 0 | dies |
| T11 | q1155 grid demand against 2019 | Y Y Y | Y Y Y | n n n | 3 | none | 0 | dies |
| T12 | q1152 offshore incidents by month | n n n | n n n | n n n | 0 | none | 0 | dies |

**The round is valid.** Thanksgiving passes R4 in 3 draws of 3, and the negative control in none.

## The faults the readers named, checked

The checks are in `runs/c920/faults_y58a.out`, `faults_y58b.out` and `faults_y58c.out`. The figures added for the mends and the charts are in both routes (1,476 figures, 0 differ).

### T6: "October's price, posted on 22 December" (every professional, every outsider)

Right. The newest week held is that of 19 October 2026: the ERW's copy of EIA's weekly prices was taken on 22 October, and nothing newer is held. The kept form names the week in its first line, and its "why now" is the season that week opened. It is not dated as this week's price.

### T6: "'since 2012' is where this copy starts, not EIA's history" (every professional)

Right. The ERW asks EIA for weeks from 2012 on, and EIA's series is older. The kept form says "since 2012, as far back as the ERW holds". It leads with the same week of each year: in the third week of October, 2026's $6.19 is the most of the 15 years held, with 2022's $5.72 next and 2025's $3.53.

### T6: "nominal dollars" (one engineer)

Right. EIA's prices are as paid each week and are not adjusted for inflation. The kept form says so.

### T6: what moved the price

The table holds the wholesale price of the same weeks. It was $5.32 a gallon in the week of 19 October 2026, against $2.34 a year before (+128%). The kept form gives it beside the price homes paid, without a cause the table does not hold.

### T4: "the highest in January is last year's water", or reads confusingly (two investors, one engineer, every outsider)

Right, and it changes the claim:
- 2026 began the year above the median: 69.5% in week 1, against 67.2%.
- It fell to its low, 31.8% in week 16, close to the median (31.6%).
- From week 28 it fell far behind: 62.8% against 71.9%.
- Over the refill, weeks 14 to 42 (April to mid-October), 2026's highest is 69.3%. That is the third lowest of 32 years (1996 63.8%, 2006 64.3%), against a median 86.7% for 1995 to 2025. The ranking is the same counted from weeks 14, 18, 20 or 26.
- In week 42 itself, 2026's 69.3% is the fifth lowest of 32, against a median 83.5%.

The kept form gives the refill and the week, and drops "the lowest since 1995".

### T4: "October data on 21 December leaves out two months of drawdown" (every professional)

Right. NVE's statistics in the ERW end at week 42 (the week to 18 October), taken on 24 October. The kept form names the week.

### T11: "two single years; weather is not adjusted" (five professionals)

Checked. ERCOT's average demand grew in 5 of the 6 years. It fell only in 2020 (-1.0%), and grew most in 2022 (+9.7%) and 2025 (+5.6%). The growth is not one hot year's. Weather is not adjusted, and the kept form says so and shows every year.

### T11: "demand on the grid, after rooftop solar" (every engineer)

Right. EIA-930's demand is what each grid served, and the table holds nothing behind the meter. The kept form says "drew from the grid" instead of "used".

### T11: "'Texas's grid' is ERCOT, not all of Texas" (one investor)

Right. The kept form names ERCOT.

### T11: "2025 averages at the end of 2026" (one investor)

The table holds whole years to 2025. A year of 2026 is not complete, so it is not compared.

### Posts not kept

- **T1, "the one credit of 2022" (five professionals).** Right in words. SOI's line for 2022 (A07260) is the residential energy credit as one line, and it covered both kinds of spending; for 2023 SOI splits it in two. The totals compare like with like; the words did not. Not kept (no pass-on).
- **T3, "7, 15 and 6 make 28, not 33" (every outsider).** Right. The other five began in March (3), April (1) and October (1); the post should have named them. Not kept.
- **T8, "nominal dollars; loadings follow the refuelling calendar" (every professional).** Right. EIA's header says its prices are not adjusted for inflation, and the table's loadings swing from year to year (2016 42.5, 2019 43.2, 2025 40.9 million pounds). Not kept (one pass-on).
- **T10, "ethanol-equivalent gallons overstate the gas" (every professional).** The post said so; the unit is EPA's. Not kept (one stop by a professional).
- **T12, "the doubling may be reporting, not risk" (every reader).** The table cannot tell. Not kept (no stops).
- **T7, "the group includes agriculture and resource companies" (every engineer).** The post said so. Not kept.

## What is kept

**Y52 (q1141), for every reader.** In the week of 19 October 2026, the newest the ERW holds, America's homes paid $6.19 a gallon for heating oil. That was 76% more than a year before ($3.53), and the most for that week of October since 2012, as far back as the ERW holds (2022 next, $5.72). The wholesale price had more than doubled, from $2.34 to $5.32.

**Y53 (q1142), for the trade.** In the week to 18 October 2026, Norway's hydropower lakes were 69.3% full, against 83.5% for that week in a usual year (the median of 1995 to 2025). Since April they had refilled only to 69.3%, the third lowest of 32 years (1996 63.8%, 2006 64.3%).

**Y54 (q1155), for the trade.** ERCOT's grid served 27.2% more electricity in 2025 than in 2019, an average 55.7 GW against 43.8. Its demand grew in five of the six years. Of the seven grid operators' areas, SPP's came next (+11.1%), and New York's and New England's drew less from the grid. The lower 48 together: +7.0%.

The full entries, their charts and source lines are in `docs/state/c920/candidates.md`, "Round Y58". Their stills and films wait for the render gate.

## Lessons for the next round

- **A record that rests on a carryover is not the season's record.** Measure the season the claim is about (the refill, not January), and check that the rank holds over a few starting weeks.
- **A post dated two months after the table's newest week reads as stale.** Lead with the week, or say why the week matters now.
- **When some months are named, the reader adds them up:** name the rest, or say "of the 33".
- **A line that is one in the source's table can be two in law:** say what the line held.
- **A record within the span held:** say "as far back as the ERW holds", and compare the same week of each year.
