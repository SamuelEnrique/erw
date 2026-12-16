# Round Y22: nine readers on Part X's candidates (chain 920, session 25001, 16 December 2026, about 05:35 UTC)

**No figure of the batch was wrong, and no reader named one.** The words were checked as well as the figures (`runs/c920/check_batch22.py`, 13 checks). Two faults were mended before sending (`preregistered_y22.md`).

**Three phrases of ours were read as faults, and the readers are right about each:**
- **T4: "half as much again"** sent four readers back to read it twice (I d1, I d2, I d3; O d1, O d2, O d3 were confused by it).
- **T3 and T4: "since 1999" and "any full year since 2015"** read as if an earlier year was higher (E d1, E d3, I d3). Each is the table's own first year, and the words did not say so.
- **T10: "the government does not expect"** treats the outlook's cases as an expectation (every professional). EIA calls them projections and names no reference case.

The kept lines below say "the first year held" in place of "since", and "in none of its 11 cases" in place of "expect".

**Setup.**
- The round was registered in `preregistered_y22.md` before any reader answered. The batch is `batch22.md`.
- Every answer is kept word for word in `answers/y22_d<draw>_<persona>.md`, copied from the session's own record by `runs/c920/save_y22.py`.
- The persona prompts are those of round Y21 with `batch21.md` changed to `batch22.md` (`runs/c920/y22_<persona>.txt`).
- The tally is `runs/c920/tally_y22.py`, and its output is `runs/c920/tally_y22.out`.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q421 France's winter evenings | n n n | n n n | n n n | 0 | none | 0 | dies |
| T2 | control: Thanksgiving | Y Y Y | n Y Y | Y Y Y | 4 | none | 3 | dies (E) |
| T3 | q431 the wait to connect | Y Y Y | n Y n | n n n | 3 | none | 0 | dies (E, O) |
| T4 | q425 California's curtailment | Y Y Y | Y Y Y | n n Y | **6** | none | 1 | dies (O) |
| T5 | negative control: eleven weeks | n Y n | n Y n | Y Y Y | 1 | every investor, every engineer, O d3 | 0 | dies |
| T6 | q424 New Zealand's summer Christmas | n n n | n n n | n n n | 0 | none | 0 | dies |
| T7 | q436 the forecasts on holidays | n n n | n Y n | n n n | 0 | none | 0 | dies |
| T8 | q429 the largest coal mine | n n n | Y n Y | Y n Y | 0 | none | 2 | dies |
| T9 | control: the queue | n Y Y | n n n | Y Y Y | 0 | O d2 | 2 | dies |
| T10 | q440 the outlook to 2050 | Y Y Y | Y Y Y | n n n | **6** | none | 0 | dies (O) |
| T11 | q432 where the LNG goes | Y Y Y | Y n n | n n n | 0 | O d1 | 0 | dies |
| T12 | q428 Denmark's wind hours | n n n | n n Y | n n n | 0 | none | 0 | dies |

**No candidate survives R0.** Three are kept for the trade:
- **T4, California's curtailment.** Every professional stopped, in every draw, and all six would pass it on: "to our storage and Western solar deal leads" (I d2), "to storage and transmission colleagues" (E d2), "a fresh figure I can quote when arguing for more storage" (E d3). One outsider stopped (O d3: "why my bill goes up when power is apparently being wasted").
- **T10, the outlook to 2050.** Every professional stopped, in every draw, and all six would pass it on: "to the partner who keeps quoting 'demand doubles' in investment committee" (I d1), "to planning colleagues who hear the claim that demand will double" (E d2). No outsider stopped: two had never heard that use would double (O d2, O d3).
- **T3, the wait to connect.** Every investor stopped and passed it on, to development and underwriting teams ("it backs pricing longer development timelines", I d2). Two of three engineers scrolled past it as known ("queue delay is the most repeated statistic in the industry", E d1).

## Is the round valid?

Yes:
- Thanksgiving passed 3 of 3 draws: the outsider stopped in every draw, and no reader wrote "cannot say". It died on R0 for the first time since round Y16, because E d1 did not stop.
- The negative control passed 0 of 3: the investor and the engineer wrote "cannot say" in every draw.
- The queue passed 2 of 3 (O d2 wrote "cannot say"). It is reported, not required.

## Faults named, each checked against the tables

The checks are `runs/c920/faults_y22.py` (csv module only) and its output `runs/c920/faults_y22.out`.

| Post | Fault (who) | Checked | Done |
|---|---|---|---|
| T4 | "Could not use" hides that much curtailment is economic (bids), not forced (I d1, I d2, E d1, E d2, E d3) | Partly checked: CAISO splits curtailment into local (transmission) and system-wide. In 2026, 4.67 of 5.67 TWh was local and 1.00 system-wide (18%); in 2025, 17% system-wide. Whether it was bid down (economic) or ordered (manual) is not in the table | The kept line says "curtailed" and gives the local share, not "could not use" |
| T4 | "Since 2015" hides that the series starts there (E d1, E d3, I d3) | True of the words: the table begins in May 2014, so 2015 is its first full year | The kept line names the first full year held |
| T4 | "Half as much again" is clumsy (I d1, I d2, I d3, O d1, O d2, O d3) | True | The kept line gives "+51%" |
| T4 | What the rise is made of (not named; checked for the line) | The jump is April and May: 1.46 and 1.45 TWh in 2026, against 0.74 and 0.45 in 2025 | The kept line names the spring |
| T10 | The cases are projections, not what the government expects (I d1, I d2, I d3, E d1, E d2, E d3) | True: AEO2026 names no reference case; its 11 cases are projections under its assumptions | The kept line says "in none of its 11 cases" |
| T10 | EIA has under-called load growth before (I d1, I d2, I d3, E d1, E d3) | Not in the tables: only AEO2026 is held, not earlier outlooks against what came | Said in the line's care note |
| T3 | The 65 months include building the plant, not only the queue (E d2) | True: the measure runs from the request to commercial operation | The kept line says "from asking to connect to switching on", as the batch did |
| T3 | Only finished plants are counted, so the true wait is longer (I d2, I d3) | True, and the post said so | Kept in the line |
| T3 | By grid (not named; checked for the line) | 2025 medians: CAISO 109.6 months (14 projects), PJM 83.1 (47), SPP 66.4 (11), Southeast 54.4 (19), ERCOT 48.7 (69); in 2015, PJM 31.2 (72) | For the trade line's care note; small counts in some grids |
| T7 | A 0.7-point gap, eight Christmases; Christmas against Thanksgiving is noise (every engineer, I d1, I d2, I d3, O d1, O d2, O d3) | True: Christmas 3.90% over 98 region-days, Thanksgiving 3.77% over 110; other December days 3.21%, so the gap is not a December effect, but it is small | Dead |
| T11 | The Netherlands is a gateway, not the end buyer; July data is stale (I d1, I d2, I d3, E d1, E d2, E d3) | True that EIA records a cargo's first destination. Europe's share by month fell from 83% (January 2026) to 36% (June) and 39% (July), while all LNG shipped rose 22% (3,683 against 3,008 bcf, January to July) | Dead; the monthly fall is offered for the trade |
| T12 | 47% looks low for Denmark (E d2, E d3); "covering" use ignores exports (I d1, E d1); data to 13 October (I d1, I d2, I d3, E d1, E d2, E d3, O d3) | 47.1% is wind over gross consumption (DK1 and DK2), which counts what is used, not what is made; Denmark was a net exporter in all 1,164 hours counted (a mean 1,538 MWh an hour out) | Dead |
| T8 | "One in nine" is nearer one in eight and a half (E d2); tons overstate low-heat coal (E d1) | True: 512.5 over 59.8 is 8.6; heat content is not in the table | Dead |
| T1 | July evenings at 6 pm are still daylight (E d3); "everyone knows" (every professional) | True that the hours are the same clock hours in both months; light is not in the table | Dead |
| T6 | Obvious for the southern hemisphere (every professional) | True | Dead |

## What is kept

- **X1, for the trade: California's curtailment (q425).** The mended line: "California's grid curtailed 51% more solar and wind power from 1 January to 12 December 2026 than on the same days of 2025: 5.7 billion kWh against 3.7 billion, more than in any full year since 2015, the first full year held. Most of the rise came in April and May. Four-fifths of 2026's curtailment was local (transmission), the rest system-wide."
- **X2, for the trade: the outlook to 2050 (q440).** The mended line: "In none of the 11 cases of EIA's 2026 Annual Energy Outlook does America's electricity use double by 2050: it is 27% to 51% above 2025's 4.3 trillion kWh, the most in the High Electricity Demand case. EIA names no reference case; these are projections."
- **X3, for the trade: the wait to connect (q431).** The mended line: "Power plants that started up in 2025 had waited a median of 65 months from asking to connect to the grid, the most of any year held (1999 on), against 38 months in 2015 and 22 in 2008. Only finished plants are counted; the wait includes building."

**Dead:** T1, T6, T7, T8, T11, T12.
