# Round Y50: nine readers on Part AZ's candidates (chain 920, session 25001, 16 December 2026, about 22:15 UTC)

**No candidate survives R0.** In draw 1 the outsider stopped for Thanksgiving, the queue, the negative control (eleven weeks), and two candidates: T4 (carbon dioxide) and T10 (disasters declared). The engineer of draw 1 stopped for T4 but not for T10, and the investor for neither.

**One candidate met the rule for the trade:**
- **T1 (q988, federal oil and gas revenue):** every investor and every engineer stopped in every draw, and four passed it on (three investors and one engineer). **It is kept for the trade as Y44**, in the form the readers' faults leave it.
- No earlier question asked it. No kept finding reads `onrr_revenue_monthly`.

**Close, but not kept:**
- **T12 (gas by basin):** every investor stopped and one engineer; one investor passed it on. Every reader who stopped called it something they already knew.
- **T4 (carbon dioxide):** every engineer and every outsider stopped, and no investor; no one passed it on. It passes R4 in three draws, and R4 alone keeps nothing (rounds Y35 to Y49).
- **T10 (disasters declared):** every outsider stopped, no professional; it passes R4 in three draws, which alone keeps nothing.

**Setup.**
- The round was registered in `preregistered_y50.md` before any reader answered. The batch is `batch50.md`.
- Every answer is kept word for word in `answers/y50_d<draw>_<persona>.md` (`runs/c920/save_y50.py`). The tally is `runs/c920/tally_y50.py`.
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q988 federal oil and gas revenue | Y Y Y | Y Y Y | n n n | 4 | none | 0 | dies |
| T2 | control: Thanksgiving | Y n Y | n n n | Y Y Y | 5 | none | 3 | dies |
| T3 | q991 the EU's crude from the US | n n n | n n n | n n n | 0 | one outsider ("sent the most less") | 0 | dies |
| T4 | q981 carbon dioxide at Mauna Loa | n n n | Y Y Y | Y Y Y | 0 | none | 3 | dies |
| T5 | negative control: eleven weeks | n n n | n n n | Y Y Y | 3 | every investor, every engineer | 0 | dies |
| T6 | q982 wildfire acres | n n n | Y n n | n n n | 0 | none | 0 | dies |
| T7 | q1000 refinery utilization | n n n | n n n | n n n | 0 | two outsiders ("capacity") | 0 | dies |
| T8 | q989 Canada's gas | n n Y | n n n | n n n | 0 | one outsider ("billion cubic feet a day") | 0 | dies |
| T9 | control: the queue | Y Y Y | n n n | Y Y Y | 1 | two outsiders | 1 | dies |
| T10 | q983 disasters declared | n n n | n n n | Y Y Y | 0 | none | 3 | dies |
| T11 | q992 Germany's lignite | n n n | n n Y | n n n | 0 | every outsider ("lignite", "TWh") | 0 | dies |
| T12 | q986 gas by basin | Y Y Y | n Y n | n n n | 1 | two outsiders ("basin") | 0 | dies |

**The round is valid.** Thanksgiving passes R4 in 3 draws of 3, and the negative control in none.

**One wording fault of the writer's own:** "Iraq and Russia sent the most less" (T3) was called garbled by six readers of nine, and one outsider could not say what the post meant. It is the writer's fault, not the reader's. From this round a fall is named as a fall ("Iraq's fell the most, then Russia's").

## The faults the readers named, checked (`runs/c920/faults_y50.py`, `runs/c920/faults_y50.out` and the extended q988)

### T1: "one lumpy lease sale"; "nominal dollars"; "what is a bonus?"; "no reason given" (all six professionals, three outsiders)

**"One lumpy sale makes 88% look like a trend."** Partly right, and the table settles how much. q988 was extended, route 2 first: 1,195 figures, 0 differ between the routes.
- **July's share of the bonuses.** Of 2026's $4.97 billion in bonuses (January to August), $4.19 billion came in July: 84.2%.
- **Two counties.** Of July's bonuses, $4.00 billion came from two New Mexico counties: Lea ($2.25 billion) and Eddy ($1.76 billion). Each county is one row of ONRR's table.
- **Without any bonuses, 2026 is still a record.** January to August revenue without bonuses was $11.34 billion, 32% more than 2025's $8.56 billion. That is the highest of the 24 years held, above 2022's $10.96 billion.
- **Royalties.** Royalties on oil rose 38% (from $7.04 billion to $9.71 billion), and royalties on gas fell 2%.

So the rise has two parts: an exceptional July and a record year without it.

**The month itself.** July 2026, at $5.81 billion, is the largest month of the 284 held since January 2003. The second largest is May 2008, at $3.85 billion. July 2026 is 4.5 times July 2025 ($1.28 billion). The median month from 2003 to 2025 is $0.78 billion.

**"Nominal dollars":** right. The table holds dollars of each year, and the warehouse holds no price index whose licence lets a post use it (FRED needs written permission). The kept form says "in dollars of each year" and makes no claim across 2008 that inflation could overturn: its record is the month, which beats May 2008 by half again.

**"What is a bonus?":** three outsiders could not tell. The kept form says what it is: "the price companies bid to win a lease".

**"No reason given":** the table holds who paid where and when, not why. The kept form gives none.

**The finding as kept:** "In July 2026 companies bid $4.0 billion to win federal oil and gas leases in two New Mexico counties, Lea and Eddy. That made July the largest month for federal oil and gas revenue in ONRR's record from 2003: $5.8 billion, against $3.8 billion in May 2008, the next largest. Even without any lease bids, January to August 2026 brought in more than the same months of any year held: $11.3 billion, 32% more than 2025, as royalties on oil rose 38%."

### The rest, not kept

| Post | Fault named | Checked |
|---|---|---|
| T3 | "sent the most less" garbled; the US and Norway trade places | Right on both: the US led in four of the seven half-years from 2023 and Norway in three (both halves of 2025 and the first of 2023). |
| T4 | One year's rise follows El Niño and La Niña; it reads as good news | The table holds no ocean index and gives no cause; the CO2 level still rose 1.8 ppm. Not kept. |
| T6 | 88% against a quiet 2025; fourth of twelve is middling | Right: 2025 (4.44 million acres) is the fourth lowest of the twelve years; 2026 is above the mean of 2015 to 2025 (6.84 million). |
| T7 | Closures shrink capacity; July data is old by December | Half right. The table cannot show closures, but the gross inputs it holds (16.76 million barrels a day) rank 4th, above utilization's 6th, so more crude was run, not only on less capacity. July is the newest month. Not kept. |
| T8 | A record over a series from 2016 is thin | Right: the kept wording says "of the N years held". |
| T10 | Declarations measure decisions, not damage; 2020 was COVID | Right: 165 of 2020's 302 were for the pandemic (incident type Biological); the table holds every kind together. |
| T11 | Hard coal rose 13%, so coal power as a whole rose | Right: lignite and hard coal together, 71.4 TWh in 2026 against 69.7 TWh in 2025. |
| T12 | EIA's model estimates; known to the trade | Right: the post said "estimates"; the readers who stopped knew it. |

## Kept

- **Y44 (q988):** in July 2026 companies bid $4.0 billion to win federal oil and gas leases in two New Mexico counties. That made July the largest month for federal oil and gas revenue in the record since 2003. Even without the bids, January to August was a record. Kept for the trade.
