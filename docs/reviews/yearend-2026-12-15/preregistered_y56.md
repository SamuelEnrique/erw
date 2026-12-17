# Round Y56, registered before any reader answers (chain 920, session 25001, 17 December 2026, about 00:50 UTC)

The batch is `batch56.md`, twelve posts. Nine come from Part BF's answers (`docs/state/c920/questions_bf.md`, `answers/q1101` to `q1120`). Every post is dated between 17 and 31 December 2026, and every candidate names its span or its list's year in its first sentence (round Y48's ruling).
- Seven are about what America has built or plans (T1 pumped storage in development, T3 Texas's and California's batteries, T4 New York's old gas, T6 the size of solar projects, T8 gas that can switch to oil, T10 coal's sulphur scrubbers, T11 bifacial solar).
- One is about trade (T7 Canada's electricity sold to the US).
- One is about the sky (T12 the year's strongest geomagnetic storm).

**Every claim of the batch was checked, words as well as figures** (`runs/c920/check_batch56.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included). Beyond the figures the answers already carry, the checks cover:
- "2.7 times" (T1), from the pipeline's and EIA-860M's MW;
- "20% more" and "41% less" (T3), and the two states' shares of the nation;
- "four times" (T6), the whole number of 80 over 19.75;
- "level with 2010" (T7), within 0.1% (28.495 against 28.487 TWh), and "below every year from 2011 to 2023", the least and the most of those years;
- "net sales nearly doubled" (T7), 16.0 against 8.4 TWh;
- "23.5% of the nation's" (T8).

Rounding is half up throughout.

**Both routes were extended for the posts before the batch** (423 figures, 0 differ): EIA-860M's October 2026 batteries by state, the pumped storage pipeline by permit status and pumped storage running, each state's gas capacity in NEEDS, LBNL's smallest project and its medians for 2020 to 2023.

**Faults found before any reader** (`runs/c920/faults_bf1.py` and its output):
- **The Kp scale (q1101) was mended before this batch.** GFZ gives Kp in thirds as decimals: 8.333 is 8+, 8.667 is 9-, 9 is 9o. The first sentence called 2026's 8.667 "8+". T12 says 9-.
- **Moldova's imports (q1119) are not sent.** Its imports were 80% of its use from January to August 2026 against 16% in 2024, but Moldova's balance moved its supply from one row to another: "acquired from other sources" gave 73.5% of its use in 2024 and nothing in 2025 or 2026, and imports plus that row were 76% to 91% of use in every year since 2015. Its own production rose to 29.4% of use, the most of the years held, but q573 asked how much it makes itself.
- **Whiting's hydropower units (q1111) are not sent.** EIA-860M agrees (nine units of 1891 at Whiting, Wisconsin, operated by Consolidated Water Power Co), but q173 already asked the oldest generator running and found Whiting; the subject check of questions_bf.md looked for "oldest hydro" and missed q173's wording.
- **The pumped storage pipeline (T1):** 47.4 of its 59.3 GW holds only a preliminary permit; the post names each permit status and says what a preliminary permit is.
- **The batteries (T3):** EIA-860 for 2025 gives the same order (Texas 14.1 GW and 21.8 GWh, California 14.9 GW and 50.6 GWh); the post uses EIA-860M's October 2026, the newest. Texas means the state, not ERCOT's grid.
- **New York's gas (T4) agrees with EIA-860M of October 2026:** 10.4 of 24.2 GW on line 1975 or before, 42.8%; Texas 15.5 of 84.1 GW. NEEDS counts units whose fuels include gas, so dual-fuel units are in.
- **Canada's exports (T7):** a rise of a third that only returns to 2010's level; the post gives both.
- **Bifacial solar (T11):** only 501 of 7,999 generators answer the question; the post says "at least" and why.
- **Dams without power (q1114) are not sent.** Oak Ridge's assessment is its file of fiscal 2011; its top dam, Ohio River Locks and Dam 53, may have changed since, and the table cannot say.
- **Refused as asked:** q1116 (counties, not area), q1118 as asked (the months hold Canada as a whole: T7 is the national figure), q1120 (no industry row: Malaysia's homes and commerce sum to the whole). **In part:** q1107 to q1110 and q1117 (EIA-860's lists are its annual for 2025, not October 2026), q1115 (LBNL ends with 2024: T6 says so).

**Round Y55's lessons, applied before writing:**
- **A total without the sectors that are not energy:** no post sums a mixed count.
- **A part-year share beside the whole year:** T7 gives January to July of each year, and no post compares a part-year share with a whole year.
- **A rank within 0.1% is "level with":** T7's 2010.
- **The method as the publisher's document says it:** T1 "reserves a site for study"; T6 "the median by year of commercial operation"; T10 names the matching of EIA-860M to EIA-860's boilers.
- **The source line names the publisher's form or file:** EIA-860M, EIA-860's multifuel and solar files, NEEDS, ORNL's pipeline data, LBNL's data update, the CER's trade summary, GFZ's Kp.

**The faults of rounds Y42 to Y54 were applied before writing:**
- **The span in the title:** every candidate names its months, its list's year or its days in its first sentence.
- **A ratio gives both amounts:** T1, T3, T4, T6, T7, T8, T10 and T11.
- **A fall is named as a fall:** T3 "less", T7 "less".
- **No cause the table does not hold:** none is given for Canada's sales, the old gas, the larger projects or the storm.
- **Checked against the kept findings' bodies as well as their titles** (round Y51's lesson):
  - q285 (Q5, for the trade) kept battery power by state, Texas 19.6 GW and California 16.3 GW; T3 is the energy beside the power, which q18's readers named as the fault of a power-only figure.
  - q214 (M4) kept batteries against pumped storage running; T1 is pumped storage in development.
  - q551 asked the nation's battery hours; T3 is two states'.
- **What things do, not their status or printed name** (round Y54's lesson): T1 gives each permit's meaning; T10 counts a control as fitted only when EIA lists it as operating.

**Faults a reader is likely to name, checked first and written into the posts:**
- **T1:** a preliminary permit is not a decision to build.
- **T3:** nameplate energy as reported; the state, not the grid.
- **T4:** NEEDS' active units, gas among their fuels.
- **T6:** projects of 5 MW or more, MW AC, the median.
- **T8:** EIA-860 for 2025, nameplate MW.
- **T10:** matched across two lists; 2.9% not matched.
- **T11:** a floor.
- **T12:** Kp in thirds.

**Not sent:**
- q1111 (repeat), q1119, q1114 (faults, above);
- q1102 (no station had its sunniest), q1103 (the coldest hour fell in January), q1104 (11th of 46), q1105 (two regions since April), q1106 (one span only), q1109 (two states level), q1112's Texas alone;
- q1116, q1118 as asked, q1120 (refused); q1115 is T6, in part.

**The readers.** Nine fresh readers in three draws of three. Each takes one of the three personas of rounds Y8 to Y55 (investor, engineer, outsider), word for word, with `batch55.md` changed to `batch56.md` (`runs/c920/y56_<persona>.txt`). Each reads only `batch56.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q1113, pumped storage in development.
  - T3: q1108, Texas's and California's batteries.
  - T4: q1112, New York's old gas.
  - T6: q1115, the size of solar projects.
  - T7: q1118, Canada's electricity sold to the US.
  - T8: q1107, gas that can switch to oil while running.
  - T10: q1117, coal's sulphur scrubbers.
  - T11: q1110, bifacial solar.
  - T12: q1101, the year's strongest geomagnetic storm.
- **Positive controls**, word for word as in rounds Y8 to Y55: T2 (Thanksgiving) and T9 (the queue).
- **Negative control:** T5 (eleven weeks).

**The rules, unchanged from round Y29.**
- **R0:** every reader of draw 1 stops, and none writes "cannot say".
- **R4:** the draws in which the outsider stops and nobody writes "cannot say".
- **Valid round:** Thanksgiving passes R4 in at least 2 of 3 draws, and the negative control in at most 1.
- **Kept:**
  - A candidate that survives R0 is kept for every reader.
  - Failing that, a candidate is kept for the trade when every professional stops in at least two draws and at least two pass it on.
  - R4 alone keeps nothing (rounds Y35 to Y55).
- Every fault a reader names is checked against the tables before anything is kept.
