# Round Y69, registered before any reader answers (chain 920, session 25001, 17 December 2026, about 05:40 UTC)

The batch is `batch69.md`, twelve posts. Nine come from Part BS's answers (`docs/state/c920/questions_bs.md`, `answers/q1361` to `q1380`). Every post is dated between 17 and 31 December 2026, and every candidate names its year or its span in its first sentence (round Y48's ruling).
- Four are money or the home, in words the outsider can hold (round Y68's lesson: the outsider stopped for none of Y68's TWh and MWh):
  - T1, gasoline dearer than a year before in every region (dollars a gallon);
  - T4, the large utilities whose average customer went without power for a full day or more;
  - T7, the states where homes paid a tenth more for a kilowatt-hour than a year before, and the 9 where they paid less;
  - T12, electric cars tripled in every state.
- Two are the holidays and the weather: T3 (Christmas Day the grid's quietest day of December) and T6 (all 48 states warmer than their 20th-century average).
- Three are for the trade: T8 (grid operators whose winter peak beat the summer's), T10 (batteries the largest part of new plants in 8 states), T11 (states with a 100 MW solar farm).
- **Positive controls**, word for word as in rounds Y8 to Y68: T2 (Thanksgiving) and T9 (the queue).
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

**Every claim of the batch was checked, words as well as figures** (`runs/c920/check_batch69.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included). The checks read the names out of each post and compare them with the answer's lists: the four and the nine states (T7), the eight states (T10), the three utilities of 2024 and the two of 2025 in the table's order (T4), the four Christmases and the other three years' quietest days (T3), and the 22 of 23 winter peaks in the ten days (T8). Rounding is half up throughout.

**Both routes were written before any post** (398 figures, 0 differ; route 2 written and committed first).

**Faults found before any reader:**
- **Two refused by name:** q1378 and q1379 asked coal's and hydropower's share by country from the Ember table, which as held has two variables, demand and emissions. Part BP's q1317 had found the same; round Y67's lesson (read a variable's span before writing) was applied to the explore outputs but not to this table's variables. The lesson stands: list a table's variables, not only its span.
- **Causes the tables do not give were taken out of the answers before any post:** route 1 had first written that Christmas 2022 was a cold snap, that a cold late November outweighed Thanksgiving, and that 2024 was the year of three named hurricanes. No post gives a cause.
- **Gaps and limits the tables have:**
  - EIA-930's daily demand lacks 5 and 6 November 2026 (and 30 October) for every operator; T8 uses December 2025 to February 2026 and June to August 2025, which are whole;
  - the reliability reports count utilities reporting under the IEEE standard only; T4 says so, and Puerto Rico's authority is one of the 150;
  - the wind turbine database holds turbines standing in October 2026, so a year's count is of turbines still standing (q1373, not sent);
  - Eurostat's household electricity holds both 2010 and 2024 for only 12 of the 27 EU countries (q1380, not sent).
- **The newest week:** the regional fuel table now holds the week of 14 December 2026; the question asked the week of 7 December, and T1 gives that week.
- **Not sent:**
  - q1362 (homes' gas above 2022 in 26 of 36 states) is a plain mean of months with no volumes, and 15 states are missing;
  - q1363 (homes paid less than in 2023 in 3 states) is the small end of T7's story;
  - q1365 (weeks under 3 dollars) is near T1 and Y65 (q1283, heating oil and diesel);
  - q1367 (Thanksgiving the quietest day at no operator in 2026) is near T3 and counts nothing;
  - q1370 (customers out more than twice in 9 states against 7) is near H1 (q110) and T4;
  - q1372 (more cooling than 2025 in 41 states) rests on two years of weather; T6 carries the weather with the run;
  - q1373 (wind turbines in 20 states in 2025 against 24) counts turbines still standing;
  - q1375 (10 or more reactors at zero on 140 days against 131) barely moved;
  - q1380 (12 of 27 EU countries held).
- **Near repeats checked against the kept findings:**
  - T4 is near H1 (q110, hours without power by state) and round Y67's re-found T3; T4 counts utilities, not states, and a full day, not eight hours.
  - T7 is near Y64 (q1282, homes at 20 cents) and Y66 (q1302, bills of $150); T7 is the change in one year, not a level.
  - T1 is near Y65 (q1283, heating oil and diesel at the year's end); T1 is gasoline by region.
  - T8 is near Y71 (q1341, record days in 2026); T8 sets winter against summer, not a record.
  - T10 is near Y68 (q1312, batteries in the plants planned for 2027); T10 is what began operating in 2026, state by state.
  - T11 is near q1067 and q1274 (large solar farms, not kept); T11 counts states with one.

**Round Y68's lessons, applied before writing:**
- **A price against a year before, not a fixed nominal line over seven years:** T1 and T7.
- **Days are days:** T3 and T8 say "used the least electricity" and "counting the whole day".
- **A margin against padded counts:** T4 counts only utilities of 100,000 customers or more.
- **Words the outsider can hold:** dollars a gallon, cents a kilowatt-hour, a full day without power, Christmas Day, degrees.
- **Say when DC is counted:** T7 and T12 say "the 50 states and DC".

**Faults a reader is likely to name, checked first and written into the posts:**
- **T1:** the week, the same week a year before, taxes included.
- **T3:** the lower 48, and the years it was not Christmas.
- **T4:** the IEEE standard, major storms counted, the 100,000 floor.
- **T6:** the 1901 to 2000 average; 2026's months are first estimates; the run from 2000.
- **T7:** one month, a year apart; the states that paid less.
- **T8:** the whole day, not the peak hour; the lower 48 as a whole.
- **T10:** nameplate MW, to October.
- **T11:** MW AC, the database's date.
- **T12:** registered cars at each year's end.
