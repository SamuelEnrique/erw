# Round Y24: nine readers on Part Z's candidates (chain 920, session 25001, 16 December 2026, about 06:15 UTC)

**No figure of the batch was wrong, and no reader named one.** The words were checked as well as the figures (`runs/c920/check_batch24.py`, 9 checks). The faults readers were likely to name were checked before the batch was written (`runs/c920/precheck_y24.py`), and three answers were mended first (q469, q471, q463).

**No candidate survives R0.** The outsider stopped only for the controls (Thanksgiving, the negative control and the queue). Every Part Z candidate lost the outsider, and five of them on words the outsider did not know: gigawatts, planning areas, the Southwest Power Pool, an agreement to connect.

**Kept for the trade:**
- **Y3, the utilities' own forecasts (T1).** Every professional stopped in every draw; five of the nine would pass it on.
- **Y4, the gas plants that can burn oil (T11).** Every professional stopped in every draw; six would pass it on.
- Both are mended below, on faults the readers named and the tables confirm.

**Setup.**
- The round was registered in `preregistered_y24.md` before any reader answered. The batch is `batch24.md`.
- Every answer is kept word for word in `answers/y24_d<draw>_<persona>.md`, copied from the session's own record by `runs/c920/save_y24.py`.
- The persona prompts are those of round Y23, with `batch23.md` changed to `batch24.md` (`runs/c920/y24_<persona>.txt`).
- The tally is `runs/c920/tally_y24.py`, and its output is `runs/c920/tally_y24.out`.
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q471 the utilities' own forecasts | Y Y Y | Y Y Y | n n n | 5 | O d1, O d3 | 0 | dies (O) |
| T2 | control: Thanksgiving | n n n | n n n | Y Y Y | 3 | none | 3 | dies (I, E) |
| T3 | q462 New England's oil in January | n n n | n n n | n n n | 0 | none | 0 | dies |
| T4 | q464 SPP's outages on the coldest day | Y Y n | Y Y Y | n n n | 1 | every outsider | 0 | dies (O) |
| T5 | negative control: eleven weeks | n n n | n n n | Y Y Y | 2 | every investor, every engineer | 0 | dies |
| T6 | q469 batteries and solar waiting to connect | Y Y n | Y n n | n n n | 1 | every outsider | 0 | dies |
| T7 | q479 newer wind farms run harder | n n n | n n n | n n n | 0 | none | 0 | dies |
| T8 | q478 solar on trackers | n n n | n n n | n n n | 0 | none | 0 | dies |
| T9 | control: the queue | Y n n | n n n | Y Y Y | 1 | none | 3 | dies |
| T10 | q477 CO2 for each kWh by region | n n n | n n n | n n n | 0 | none | 0 | dies |
| T11 | q463 gas plants that can burn oil | Y Y Y | Y Y Y | n n n | 6 | every outsider | 0 | dies (O) |
| T12 | q470 agreements to connect | Y Y Y | n Y Y | n n n | 2 | every outsider | 0 | dies (O) |

## Is the round valid?

Yes:
- Thanksgiving passed 3 of 3 draws.
- The negative control passed 0 of 3 (every professional wrote "cannot say").
- The queue passed 3 of 3. It is reported, not required.

## Faults named, each checked against the tables

The checks are `runs/c920/faults_y24.py` (csv module only) and its output `runs/c920/faults_y24.out`.

| Post | Fault (who) | Checked | Done |
|---|---|---|---|
| T1 | 86 areas against 95, not like for like (I d1, I d2, I d3, E d1, E d3) | **The rise stands on the same areas.** The 82 areas in both filings: 17.8% from 2026 to 2030 in the 2025 filings, against 3.0% from 2021 to 2025 in the 2020 filings | Kept; the same areas lead |
| T1 | Summing each area's own peak overstates a system peak; nested areas can count twice (E d1, E d2, E d3) | True of the sum. The median area does not depend on it: 4.9% against 2.3% | Kept; the median and the same areas carry the line, the sum is not drawn as a peak |
| T1 | Forecasts overshoot; data centres may be speculative (I d1, I d2, I d3, E d2) | Not in the tables: they hold the forecasts, not their accuracy | Said: the forecasts are the utilities' own, not load |
| T1 | Three grids make most of it (E d3) | True, and it does not explain all of it: without ERCOT, PJM and MISO the same areas forecast 13.1% against 3.3% | Kept; said |
| T11 | 162 GW read as the whole gas fleet (I d3, E d1, E d2) | True: it is only the generators on EIA's multifuel schedule | Mended: "on EIA's list of generators that can burn more than one fuel, not every gas plant" |
| T11 | How much the two limits overlap (I d1, I d2, E d3) | Of the 147 GW that can switch: both limits 54.8 GW, air permits only 45.0, oil storage only 14.3, neither 33.0 | Kept; "33 GW report neither limit" |
| T11 | How long the oil lasts is not said (E d1, E d2) | Not in the table | Said |
| T4 | One day against a month; 2021 was colder; planned and forced are not split (I d1, I d2, I d3, E d1, E d2, E d3) | True. Over 14 to 17 February 2021 (SPP's mean temperature down to -4 F), outages averaged 23.1 GW, the most 25.5 GW. On 24 January 2026 (5 F): mean 12.6, the most 14.3. SPP's rows split by fuel, not by planned and forced | Dead: the two days are not equally cold, and maintenance cannot be taken out |
| T12 | "Where a date is given" may favour recent years (every professional) | Cannot be settled: of the requests with an executed agreement, 35% of those made in 2020 give a date, against 77% of those made in 2025 | Dead, though the rule's counts were met (investors 3/3, engineers 2/3, two pass-ons): its own caveat could carry the rise |
| T3 | New England's share is never given (I d2, I d3, E d1, E d2, E d3) | Oil made 5.2% of New England's generation in January 2025, against 0.69% in July | Dead (nobody stopped); the share is noted for a later round |
| T6 | Hybrid parts inflate the batteries; a year old (I d2, I d3, E d2, E d3) | The standalone figures are in the post; the queue file is through 2025 | Dead |
| T10 | Generation, not consumption; sixfold needs Puerto Rico (every professional) | True: in the Lower 48 the range is 110 to 634 g | Dead |
| T7, T8 | Known in the trade (every professional) | No fault in the figures | Dead |

## What is kept

- **Y3, for the trade: the utilities' own forecasts (q471).** Mended line: "The utilities now forecast their summer peaks to grow six times as fast as five years ago. The 82 planning areas that filed both years forecast 17.8% growth from 2026 to 2030 in their 2025 filings to the federal energy regulator, against 3.0% from 2021 to 2025 in their 2020 filings. The median area forecasts 4.9%, against 2.3%. Texas's grid, PJM and MISO make most of the rise; without them the same areas forecast 13.1%, against 3.3%. These are the utilities' own forecasts, not load."
- **Y4, for the trade: the gas plants that can burn oil (q463).** Mended line: "On EIA's list of generators that can burn more than one fuel (not every gas plant), 147 of 162 gigawatts of gas generators report they can switch to oil, 92 gigawatts within an hour. But 114 gigawatts of the switchers report limits in their air permits or on the oil they can store; 33 gigawatts report neither. How long their oil lasts is not reported."

**Dead:** T3, T4, T6, T7, T8, T10 and T12.
