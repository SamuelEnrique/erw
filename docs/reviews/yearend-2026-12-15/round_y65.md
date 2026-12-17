# Round Y65: nine readers on Part BO's candidates (chain 920, session 25001, 17 December 2026, about 04:10 UTC)

**T1 (the states where homes paid 20 cents or more for a kilowatt-hour) survives R0: every reader of draw 1 stopped and none wrote "cannot say". It is kept for every reader, after its faults were checked. T3 (heating oil) meets the trade rule and is kept for the trade.**
- T1: all nine readings stopped, and seven passed it on (every outsider, every engineer, one investor).
- T3: every investor and every engineer stopped in all three draws, and five passed it on; no outsider stopped ("an October price in late December").
- They are findings Y64 (q1282) and Y65 (q1283).

**Setup.**
- The round was registered in `preregistered_y65.md` before any reader answered, with the rules of round Y28 restated. The batch is `batch65.md`.
- Every answer is kept word for word in `answers/y65_d<draw>_<persona>.md` (`runs/c920/save_y65.py`). The tally is `runs/c920/tally_y65.py` (`runs/c920/tally_y65.out`).
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q1282 the states at 20 cents or more | Y Y Y | Y Y Y | Y Y Y | 7 | none | 3 | survives |
| T2 | control: Thanksgiving | n n n | n n n | Y Y Y | 3 | none | 3 | dies |
| T3 | q1283 heating oil and diesel | Y Y Y | Y Y Y | n n n | 5 | none | 0 | dies |
| T4 | q1287 the warmest January to September | n n n | n Y n | n n n | 0 | none | 0 | dies |
| T5 | negative control: eleven weeks | n n n | n n n | Y Y Y | 3 | every investor, every engineer, the outsider of draw 1 | 0 | dies |
| T6 | q1286 utilities' use per home in July | n n n | n n n | n n n | 0 | none | 0 | dies |
| T7 | q1294 California's carbon allowance | n n n | n n n | n n n | 0 | the outsider of draw 2 | 0 | dies |
| T8 | q1290 plants planned for 2027 by grid | Y Y Y | n Y n | n n n | 2 | every outsider | 0 | dies |
| T9 | control: the queue | Y n n | n n n | Y Y Y | 0 | none | 3 | dies |
| T10 | q1296 what each grid made for itself | Y n Y | n Y Y | n n n | 0 | the outsiders of draws 1 and 2 | 0 | dies |
| T11 | q1295 Canada's crude exports | n n Y | Y Y Y | n n n | 1 | none | 0 | dies |
| T12 | q1281 use per home by state | n n n | n n n | n n n | 0 | none | 0 | dies |

**The round is valid.** Thanksgiving passes R4 in 3 draws of 3, and the negative control in none.

T10 drew stops from two investors and two engineers but no pass-on, and T8 from every investor but one engineer: both fail the trade rule.

## The faults the readers named, checked

The checks are in `runs/c920/faults_y65.py` (`faults_y65.out`), against `answersBO.json` and the tables.

### T1 is near q266, which died in round Y14, and it names the outsider's own state

Not caught before the round: q266 (13 states and DC over 20 cents in 2025, against 6 in 2020; 15 from January to September 2026) was T6 of round Y14 and died there (one investor, two engineers, no outsider, no pass-on). T1 differs in three ways: one September against another, the national rise beside the count (38%), and Ohio named (19.09 cents against 12.08). The outsider is a reader in Ohio, and all three outsiders gave Ohio as their reason. So T1's survival of R0 leans partly on naming the reader's own state. A post for the public cannot name every reader's state; the kept finding carries a map, on which every reader finds her own, and the sentence leads with the count.

### T1: "the 38% is in dollars as paid; inflation eats much of it" (every investor, every engineer, two outsiders)

Right, and not answerable from the tables: no price index is among the tables the ERW holds as public. The post said "dollars as paid"; the readers asked for the rise net of inflation. The kept finding leads with the count of states at 20 cents (a line in dollars as paid too), names the dollars as paid in its source line, and gives no real rise.

### T1: "a single September catches summer rate tiers" (the engineer of draw 2)

Not here. Taking each state's plain mean of January to September 2026 instead of September alone gives the same 15 (14 and DC). Whole years give 6 in 2019 (California just under) and 13 in 2025. Michigan paid 19.52 cents in January 2026 and 23.17 in September; Pennsylvania 20.19 and 22.20; Maryland 20.61 and 21.54.

### T1: is it new? (found in the check, not by a reader)

Not since last year: the count was 7 in September 2019, then 6, 8, 10, 10 and 11 to 2024, and 15 in September 2025, the same 15 states (DC counted) as in September 2026. The kept finding says so; the line chart runs 2019 to 2026.

### T1: "the 20-cent line is arbitrary" (the engineer of draw 1)

It is a round number, and the post says it is one. The second map draws the cents each state added since September 2019 (every state paid more; Hawaii 17.14 cents more, Nevada 1.13, Ohio 7.01, the country 5.01), so no state's reader depends on the line.

### T3: "an October week posted in late December" (every outsider, every investor, two engineers)

Right, and it is the table's newest week: the ERW's heating oil table was last retrieved on 22 October 2026 and ends on 19 October. Diesel, the nearest fuel, runs to 14 December 2026: $5.02 a gallon, 20% less than on 19 October, yet still the most for that week of the 15 years from 2012 (2022: $4.60) and 39% above the same week of 2025 ($3.61). The kept finding gives the heating oil week as the newest held and diesel's December beside it.

### T3: "one week picked for its peak" (the engineers of draws 2 and 3, the investor of draw 2)

Not picked: 19 October was the newest week held when the question was written. The three weeks of the 2026 season held are $6.05, $6.14 and $6.19. The season before ended near $5.5 (30 March 2026: $5.54).

### T3: "the first weeks of the survey have thin samples" (the engineer of draw 1)

Twenty-one states have a price on 19 October 2026. How many sellers each state's price rests on is not in the table.

### T3: "nominal dollars across fifteen years" (two engineers)

Right; dollars as paid, as the source line says. The comparison that carries the finding is a year against the year before (76% for heating oil, 39% for diesel in December).

### T7: "the auction's reserve price rises by rule each year" (every engineer, two investors)

The table holds the settlement price and the allowances offered and sold only; the reserve price is not in it. T7 is dead.

### T10: "made for itself" is murky (every investor, two engineers)

It is demand less net imports, the grid's own generation including its own use. The words lost every outsider and slowed every professional. T10 is dead.

### T11: "the Trans Mountain pipeline" (every professional who stopped)

A cause the table does not hold. T11 is dead.

### T12: "customer counts move per-home figures; weather" (the engineers of draws 2 and 3)

The check found one: New Mexico's 2026 lacked March sales, and both routes had summed what was there (fixed before the round, see `preregistered_y65.md`). Weather is in the post's own words. T12 is dead.

## Lessons for round Y66

- **The outsider stops for her own state, and the batch named it:** T1's survival leans on Ohio. A national post cannot name every reader's state; a map, or a count of states with a named list, is the honest form. A post naming one state is a post for that state's readers.
- **The newest week held is not "now":** a weekly price two months old reads as stale to every reader. Give the newest week of a nearby series beside it, or leave it.
- **A rise in dollars as paid over seven years draws "inflation" from every professional:** lead with a count or a year on year, not a seven-year percentage, unless an index is held.
- **Check a run before calling a level new:** T1's count was already 15 a year before.
- **A word the reader must work out ("made for itself") loses the outsider and slows the trade.**
- **Read every earlier question on a table, not the newest few:** q266 (same table, same 20-cent line) was missed because the repeat check listed only the last six questions of each table; search subject words ("20 cents") too.
