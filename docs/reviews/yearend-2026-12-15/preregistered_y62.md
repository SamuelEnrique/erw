# Round Y62, registered before any reader answers (chain 920, session 25001, 17 December 2026, about 03:05 UTC)

The batch is `batch62.md`, twelve posts. Nine come from Part BL's answers (`docs/state/c920/questions_bl.md`, `answers/q1221` to `q1240`). Every post is dated between 17 and 31 December 2026, and every candidate names its year or its span in its first sentence (round Y48's ruling).
- Four are about America's grid and its plants (T1 what cut power in 2025, T8 the oldest generator retired, T10 the balancing areas that made less, T11 wind's best December hour).
- Two are about money and the market (T4 the utility whose sales to businesses grew most, T12 what Texas's batteries sold a day ahead).
- Three are abroad (T3 southeast Europe's coal, T6 what Scotland sends England, T7 the Netherlands' gas).

**Every claim of the batch was checked, words as well as figures** (`runs/c920/check_batch62.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included). Beyond the figures the answers carry, the checks cover:
- "Physical attacks came second; generators lost or failing came third" (T1), the order of every event type of 2025, and 2016's first;
- "Bulgaria's share fell most" (T3), from the four countries' falls;
- "the largest rise of the 346" (T4), from every utility held both years;
- "The most it sent England was 19.1 TWh, in 2020" (T6), from every year held;
- "All Dutch production rose 31%" (T7), the ratio of the two totals;
- "23 entered service before 1960", "the median one in 1983" (T8), from every generator retired in 2025;
- "21 of 65", "PJM rose most" (T10), from every area held both years;
- "2 a.m. in New York" (T11): 07:00 UTC on 12 December is 02:00 Eastern Standard Time;
- "the most of the nine months from December", "rose 31%" (T12), the nine months and the ratio.

Rounding is half up throughout.

**Both routes were written before any post** (397 figures, 0 differ; route 2 written and committed first).

**Faults found before any reader:**
- **Three first choices repeat findings that died or were kept, and were not sent:**
  - Canada's electricity sold to the US (q1234: 31.9 TWh in 2025, 56% less than in 2016) repeats Y20 (q684, kept for the trade) and q1077 (round Y54, no keeper).
  - Propane in the week of 19 October 2026 (q1221) repeats q90 (heating oil and propane, kept as G2), and readers of round Y61 called October stale.
  - Canada's wind (q1235, 8.2% of its electricity) repeats q574 (Canada's wind and solar capacity).
- **Refused by name:** q1223 (Energy Trends 5.1 holds no homes' use), q1229 (no pellet tonnages), q1232 (the bands table holds shares, not prices), q1233 (no coal tonnages).
- **T1's physical attacks come mostly from three reports of 14 and 15 October 2025** (El Paso County, Colorado, 280,000; Pima County, Arizona, 250,000; Creek County, Oklahoma, 160,000). The post gives the sum as DOE's reports give it and says one event can be reported more than once. DOE's names for event types changed between 2016 and 2025; the post names each year's own.
- **T3's fall of coal came with the sun's rise:** the four countries' solar output rose from 7.5 TWh to 29.7 TWh over the same spans (`runs/c920/pre_y62.out`). The post is about coal, the question asked; a reader may ask what took its place.
- **T4 is near q151** (Virginia's business electricity +3.7% against the US's +4.0%, dead when the outsider never stopped). T4 is one utility over seven years, not a state over one; Virginia Electric & Power's sales are almost all in Virginia (0.57 TWh of its 37.9 in North Carolina). The table does not say who the new customers are, and the post does not.
- **T6 is near q400** (Scotland's renewables, dead as annual totals). T6 is what Scotland sends England, net of receipts.
- **T7's share fell because the total grew:** the post says so (gas plants made as much as in 2016).
- **T8 is near q173 and q815** (the oldest generator still running, a curiosity with no reason now). T8 is the oldest retired in 2025; sent once, with the risk named here.
- **T10 compares 2025 with 2023**, two years; an area's generation is not its use.
- **T11 is near q101** (Christmas Day's wind, dead). T11 is the best hour of the first 13 days of December 2026, from EIA's early hourly figures.
- **T12 compares August with December**, and the fleet grew between them; the post gives the fleet's summed highest output beside the energy sold.

**Round Y61's lessons, applied before writing:**
- **A share that moved from a fuel switch is a story about the fuel:** T7 gives gas's output beside its share; T3 is a fall of coal, said as one.
- **Check each part of a total:** T1's attack figure checked report by report (above); T4's rise checked state by state.
- **No note to the record in a post:** no post says "the ERW's copy".
- **A known pattern sold as a surprise stops no one:** T4 gives the rise without saying why; T7 and T3 state their change plainly.
- **Readers call 2024 figures stale:** every candidate's newest figure is of 2025 or 2026.

**The faults of rounds Y42 to Y60 were applied before writing:**
- **The span in the title:** every candidate names its year or its span in its first sentence.
- **A ratio gives both amounts:** T1, T3, T4, T6, T7, T8, T10, T11 and T12.
- **A fall is named as a fall:** T3 "fell", T7 "fell", T10 "made less".
- **No cause the table does not hold:** none is given for what cut power, coal's fall, Virginia's rise, Scotland's transfers, the Dutch production, the retirements, the areas' falls, December's wind or the batteries' sales.

**Faults a reader is likely to name, checked first and written into the posts:**
- **T1:** the first type each report lists; one event can be reported more than once.
- **T3:** the four countries the table holds named; storage's own use left out.
- **T4:** commercial sales defined; summed over each utility's states.
- **T6:** net of receipts; 2025 is DESNZ's first figure.
- **T7:** 2026's months provisional; production, not use.
- **T8:** EIA-860M's vintage named.
- **T10:** an area that makes less can buy more from its neighbours.
- **T11:** EIA's hourly figures are early and revised.
- **T12:** an award is energy sold a day ahead, not discharged.
