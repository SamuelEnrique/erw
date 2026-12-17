# Round Y64, registered before any reader answers (chain 920, session 25001, 17 December 2026, about 03:38 UTC)

The batch is `batch64.md`, twelve posts. Nine come from Part BN's answers (`docs/state/c920/questions_bn.md`, `answers/q1261` to `q1280`). Every post is dated between 17 and 31 December 2026, and every candidate names its year or its span in its first sentence (round Y48's ruling).
- Five are about the American home, its bill and its car (T1 Con Edison's price for a kilowatt-hour, T3 Massachusetts homes' gas, T4 fast-charging ports, T6 Puerto Rico's home solar, T7 electric vehicles registered). Round Y63's outsider stopped for nothing abroad, so this round leans to the household.
- One is about building in America (T8 the size of a solar farm).
- Three are abroad or about trade (T10 Canada's gas pipelines, T11 Australia's coal price, T12 Brazil's solar by state).
- **Positive controls**, word for word as in rounds Y8 to Y63: T2 (Thanksgiving) and T9 (the queue).
- **Negative control:** T5 (eleven weeks).

**The rules, unchanged from round Y28, restated:**
- **R0:** every reader of draw 1 stops, and none writes "cannot say".
- **R4:** the draws in which the outsider stops and nobody writes "cannot say".
- **Valid round:** Thanksgiving passes R4 in at least 2 of 3 draws, and the negative control in at most 1.
- **Kept:**
  - A candidate that survives R0 is kept for every reader.
  - Failing that, a candidate is kept for the trade when every professional stops in at least two draws and at least two pass it on.
  - R4 alone keeps nothing.
- Every fault a reader names is checked against the tables before anything is kept.

**Every claim of the batch was checked, words as well as figures** (`runs/c920/check_batch64.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included). Beyond the figures the answers carry, the checks cover:
- "between 1.93 and 2.05" (T1), the least and most of the ratio from 2017 to 2023;
- "1.51 times", "1.24 times" (T3), Massachusetts over the national mean of each span;
- "a quarter of America's 68,599", "grew 33%", "grew 18%" (T4), the ratios;
- "32% more than a year before" (T6), Puerto Rico's two years;
- "5.6 times", "2.4% as many" (T7), the ratios;
- "the five gas pipelines in the regulator's table" (T10), the pipelines held;
- "nearly three times" (T12), Minas Gerais over Bahia.

Rounding is half up throughout.

**Both routes were written before any post** (395 figures, 0 differ; route 2 written and committed first). After the answers, and before any post, q1261 gained January to July of each year from 2017 to 2026 for the two dearest utilities and for every utility EIA-861M lists (both routes, 441 figures, 0 differ), because round Y63's readers asked for money in a ratio and for the run of years behind a base year.

**Faults found before any reader:**
- **Two first choices repeat earlier questions and were not sent:** the diesel premium in the week of 7 December 2026 (q1266, $1.82 against $0.49 in 2019) repeats q162 (round dead), and America's energy jobs (q1272) repeat q1100.
- **One first choice was dropped on its run of years:** Union Electric's hours without power (q1265, 9.9 hours in 2025 against 1.9 in 2015) rests on one year of storms: without major event days its minutes were 119 in 2025 against 96 in 2015, and with them 480 in 2023 and 148 in 2024.
- **Refused by name:** q1273 (EIA-860's wind table holds hub height, not blade length).
- **T1's base year is the low of the run:** the ratio was 1.93 in 2019 and up to 2.05 from 2017 to 2023; the post gives the range and 2024's 2.22, so 2026's 2.15 is not read as a steady climb.
- **T3 is near q205 and q222** (homes' gas against power plants'; 2026 against 2025, Texas the largest rise). T3 is the dearest state against 2019 and against the national mean; the plain mean of the months is named.
- **T4 is near q104** (all public charging ports, not sent). T4 is fast ports and who added them.
- **T6 is near q501** (5.7 million homes net metering, round dead). T6 is Puerto Rico, second only to California in one year's additions.
- **T7 counts vehicles registered,** Experian's counts rounded to the hundred; the fastest growth is ranked only among states with 1,000 or more in 2020.
- **T8's 2025 may be incomplete;** the post says so and gives the median beside the mean.
- **T10 compares one key point a pipeline:** the post names the key point and direction; a pipeline's flow differs along its length.
- **T11 is dollars as paid;** the post leads with the year against the year before.
- **T12 counts central plants only;** ANEEL's register lists 13,109 tiny solar units in Pará (18 MW in all), so no post counts plants.

**Round Y63's lessons, applied before writing:**
- **Money across years goes in a ratio:** T1 and T3 give the ratio to the national average in both spans.
- **Parts add up to the total:** no post gives parts without the whole.
- **Do not lead with a source's repeated figure:** none is.
- **A fall the trade can explain is not news:** no post leads with a fall.
- **Choose the base year by the run of years:** T1 gives the run.
- **The outsider stops for the household:** five of the nine are about the home, the bill or the car.

**The faults of rounds Y42 to Y62 were applied before writing:**
- **The span in the title:** every candidate names its year or its span in its first sentence.
- **A ratio gives both amounts:** every candidate.
- **No note to the record in a post:** no post says "the ERW's copy".
- **Readers fill in causes; give none the table lacks:** no post gives a cause.
- **A season against another season is not growth:** every comparison is the same months of two years, or two year-ends.

**Faults a reader is likely to name, checked first and written into the posts:**
- **T1:** every charge on the bill included; dollars as paid; 2026 preliminary.
- **T3:** the plain mean of the months; summer months dearest; dollars as paid.
- **T4:** near the end of each December; a port charges one car at a time.
- **T6:** an installation is close to a home, not exactly one.
- **T7:** Experian's counts, rounded.
- **T8:** 2025 may be incomplete; facilities of 1 MW or more.
- **T10:** the busiest key point, the mean day.
- **T11:** the month's average, dollars as paid.
- **T12:** rooftop and small distributed solar not counted.
