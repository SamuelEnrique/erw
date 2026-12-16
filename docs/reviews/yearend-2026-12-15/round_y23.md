# Round Y23: nine readers on Part Y's candidates and Blue Mesa (chain 920, session 25001, 16 December 2026, about 05:55 UTC)

**No figure of the batch was wrong, and no reader named one.** The words were checked as well as the figures (`runs/c920/check_batch23.py`, 10 checks).

**Blue Mesa survives R0.** In its stronger words (round Y21's offer), T10 is the first candidate since round Y16 that every reader of draw 1 stopped for, with none writing "cannot say". All three engineers would pass it on, to colleagues in Western hydropower.

**Two things went wrong in the running:**
- **A reader launched by mistake.** A tenth reader was launched with a placeholder prompt and stopped before it answered (`runs/c920/y23_not_a_reader.txt`). It is no reader of this round. The d1 engineer was launched again, word for word.
- **Thanksgiving stopped no professional this time** (it did in Y22). Its outsiders stopped in all three draws, so it passes R4 3/3 and is valid; it dies on R0.

**Setup.**
- The round was registered in `preregistered_y23.md` before any reader answered. The batch is `batch23.md`.
- Every answer is kept word for word in `answers/y23_d<draw>_<persona>.md`, copied from the session's own record by `runs/c920/save_y23.py`.
- The persona prompts are those of round Y22, with `batch22.md` changed to `batch23.md` (`runs/c920/y23_<persona>.txt`).
- The tally is `runs/c920/tally_y23.py`, and its output is `runs/c920/tally_y23.out`.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q446 Texas's reserve prices | Y Y Y | Y Y Y | n n n | 3 | O d2, O d3 | 0 | dies (O) |
| T2 | control: Thanksgiving | n n n | n n n | Y Y Y | 3 | none | 3 | dies (I, E) |
| T3 | q448 ERCOT's reserve margin, December 2025 report | Y Y Y | Y n Y | n n n | 1 | none | 0 | dies (O) |
| T4 | q444 coal ran harder | n n n | n Y Y | n n n | 0 | none | 0 | dies |
| T5 | negative control: eleven weeks | n n n | n n n | Y Y Y | 3 | every investor, every engineer | 0 | dies |
| T6 | q459 Christmas Day's weather | n n n | n n n | n Y n | 0 | none | 1 | dies |
| T7 | q450 Texas's scarcity charge | Y Y Y | Y Y Y | n n n | 3 | every outsider | 0 | dies (O) |
| T8 | q456 America's uranium | n n n | n n n | n n n | 0 | none | 0 | dies |
| T9 | control: the queue | n n n | n n n | Y Y Y | 0 | none | 3 | dies |
| T10 | q401 Blue Mesa, the stronger line | Y n n | Y Y Y | Y n n | 3 | none | 1 | **survives** |
| T11 | q454 who reports the batteries | Y Y n | Y n Y | n n n | 2 | O d2, O d3 | 0 | dies (O) |
| T12 | q442 the fastest-growing sub-region | Y n n | n Y Y | n n n | 0 | none | 0 | dies (E, O) |

## Is the round valid?

Yes:
- Thanksgiving passed 3 of 3 draws (the outsider stopped in each, and nobody wrote "cannot say").
- The negative control passed 0 of 3: the investor and the engineer wrote "cannot say" in every draw.
- The queue passed 3 of 3. It is reported, not required.

## Faults named, each checked against the tables

The checks are `runs/c920/faults_y23.py` (csv module only) and its output `runs/c920/faults_y23.out`.

| Post | Fault (who) | Checked | Done |
|---|---|---|---|
| T10 | Two months old by the time of the post (I d1, I d2, I d3, E d2, E d3, O d1, O d2, O d3) | True: 22 October 2026 is the newest day held; the post said so | Kept, with the date in its first words |
| T10 | Releases to prop up Lake Powell, not drought alone (I d2, E d1, E d2, E d3) | **The table says otherwise.** Blue Mesa's total release averaged 886 cubic feet a second over the year to 22 October 2026, against 1,100 over the year before: less water was let out, not more. Inflow is not in the table | The kept line says that less was let out than the year before |
| T10 | What an acre-foot is (O d1, O d2); how full it normally is (I d3) | Fair | The kept line gives the year before, and the unit in gallons (an acre-foot is about 326,000 gallons) |
| T1 | 2023 was a peak year, a flattering baseline (I d2, I d3, E d1, E d2, E d3) | Partly: 2023 (24.50) was below 2019 (31.65) and far below 2021 (371.60). 2026 (1.61) is the least of all nine years held, 2018 to 2026 | The kept line leads with the least of nine years |
| T1 | The market redesign of December 2025 changes what the prices mean (E d1, E d2) | True that ERCOT's market changed on 5 December 2025 (the adder table's header). **But most of the fall came before it:** January to October 2025, all before the change, was already $2.79 | The kept line says so |
| T1 | "The prices alone do not say why" is coy; batteries are the obvious cause (I d1, I d2, E d3) | The tables read here hold no battery count beside these prices; the cause is not shown | Kept as it is: the post does not claim a cause |
| T7 | Hours, not dollars; the new charge's 1,685 hours undercut "faded" (I d1, I d2, I d3, E d1, E d2, E d3) | In dollars it did fade. The sum of the hourly means: the old adder 8,046 $/MWh-hours in 2023 (to 4 December), 1,771 in 2024, 528 in 2025; the new adder 2,671 in 2026. Hours above $10: 105, 27, 4; the new adder 44 | Dead in this form; the dollar measure is offered for the trade |
| T7 | Scarcity pricing moved into the reserve demand curves (E d1, E d2, E d3) | Not in the tables read | Said in the note |
| T3 | A year-old report; the 115 GW load includes speculative large loads (every professional) | True that only the December 2025 report is held. The load's make-up is not in the table | Dead |
| T4 | Retirements shrink the base; gas prices drove it (I d1, I d2, E d1, E d2, E d3) | True on both counts. Coal's time-adjusted capacity fell from 176,034 MW (2024) to 169,855 (2025), -3.5%. Gas delivered to power plants cost $4.06 per thousand cubic feet in 2025 against $2.84 in 2024 (+43%) | Dead |
| T8 | Small against what reactors use (I d1, I d2, I d3, E d2, E d3) | True. In 2025 US reactor owners bought 46.9 million pounds (q351, Part T); 2.13 million in half a year is about a tenth of that pace | Dead |
| T11 | Reporting companies are often project companies, not parents (I d1, I d2, I d3, E d1, E d2, E d3) | True: the table names the company that reports to EIA | Dead |
| T12 | ERCOT North is small (E d1, E d2, E d3) | True: 1,940 MW on average in 2025 (+272 MW), against Far West's 7,606 MW (+829 MW) and North Central's 15,516 MW | Dead |
| T6 | One temperature for a grid from the Dakotas to Oklahoma; year-old trivia (every professional) | The temperature is a weighted mean of five airport stations a grid | Dead |

## What is kept

- **Y1, for every reader (survives R0): Blue Mesa (q401, Part W, extended).** The mended line: "On 22 October, the newest day held, the Blue Mesa reservoir on the upper Colorado River system held 140 thousand acre-feet of water (an acre-foot is about 326,000 gallons): less than on that day in any of the 58 years held, from 1969, and 65% less than a year before. It let out less water over the year than the year before, so the fall did not come from larger releases."
- **Y2, for the trade: Texas's reserve prices (q446).** Every professional stopped in every draw; three investors would pass it on, to storage deal teams. The mended line: "From January to October 2026, ERCOT's day-ahead price for responsive reserve averaged $1.61 for each megawatt held for an hour, the least of the nine years held (2018 to 2026), against $24.50 in the same months of 2023. Most of the fall came before ERCOT's market changed on 5 December 2025: January to October 2025 was already $2.79."

**Offered, not kept:** T7 with the dollar measure (the old adder's summed value fell from 8,046 in 2023 to 528 in 2025; the new adder's was 2,671 in 2026). The batch's hour counts set two different adders side by side, and the professionals were right to object.

**Dead:** T3, T4, T6, T7 (in that form), T8, T11, T12.
