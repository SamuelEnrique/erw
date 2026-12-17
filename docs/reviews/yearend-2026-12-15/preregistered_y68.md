# Round Y68, registered before any reader answers (chain 920, session 25001, 17 December 2026, about 05:15 UTC)

The batch is `batch68.md`, twelve posts. Nine come from Part BR's answers (`docs/state/c920/questions_br.md`, `answers/q1341` to `q1360`). Every post is dated between 17 and 31 December 2026, and every candidate names its year or its span in its first sentence (round Y48's ruling).
- Five count states, each with its list, so a reader finds their own state in it (round Y65's lesson):
  - T1, the states where utilities sold a tenth or more electricity than in 2019;
  - T4, the states where factories paid 10 cents or more for a kilowatt-hour;
  - T7, the states with 100,000 homes or more on net metering;
  - T11, the national gap between homes' and businesses' electricity, with the states where businesses bought more;
  - T12, the states where the number of homes buying electricity grew by a tenth or more.
- One counts grid operators, each named: T3 (the operators whose busiest day of 2026 beat every day since 2019).
- Two count countries, each named, with a floor of 10 TWh (round Y67's lesson): T8 (the countries whose electricity grew by half or more in ten years) and T10 (the countries where wind and solar made a quarter or more).
- One counts days: T6 (the trading days Brent crude cost less than 65 dollars a barrel).
- **Positive controls**, word for word as in rounds Y8 to Y67: T2 (Thanksgiving) and T9 (the queue).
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

**Every claim of the batch was checked, words as well as figures** (`runs/c920/check_batch68.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included). Beyond the figures the answers carry, the checks read the names out of each post and compare them with the answer's list:
- the 19 states, the 10 that sold less, the 22 others and the national run of every year (T1);
- the 20 operators by name, each named operator's day and rise, and the months of all 20 (11, 4 and 5) (T3);
- the 9 states of 2019, that all 9 are still on the list, and the 9 new (T4);
- the 12 states and California's share (T7);
- the 14 countries by name, the 3 that doubled, and the 22 and 63 that make up the 99 (T8);
- the 15 countries by name and the leader (T10);
- the gap of each year, and the states that joined and left the list (T11);
- the 14 states, the three fastest, and the 36 others (T12).

Rounding is half up throughout.

**Both routes were written before any post** (518 figures, 0 differ; route 2 written and committed first). After the answers, and before any post, q1343 and q1344 were extended with the national run of every year 2019 to 2026 (round Y67's lesson, the run and not two end years), and q1357 with the US share; both routes were amended.

**Faults found before any reader:**
- **Nothing refused** (round Y67's lesson applied: every variable's span was read from the explore outputs before the question was written).
- **Gaps the tables have:**
  - the daily demand table lacks 30 October and 5 and 6 November 2026 for every operator; q1342 compares the days held, and T3's busiest days are not on them;
  - Colorado and New Mexico lack residential months of 2026 in EIA's retail sales; T11 says so;
  - net metering's split by technology ends in 2019; T7 gives the solar share for 2019 and says so.
- **A likely data fault, checked:** Arizona Public Service's busiest day of 2026 (9 September, 186,746 MWh) is 17% above the day after and 20% above the day before, a spike that looks like a wrong hour. Its record holds without that day: 4 August 2026 (181,394 MWh) beats its busiest day of 2019 to 2025 (9 August 2025, 164,459 MWh). T3 names the operator and gives no day for it.
- **Not sent:**
  - q1342 (16 operators used a tenth more than in 2019) is near Y54 (q1155, grid demand 2025 against 2019, operator by operator);
  - q1347 and q1350 (gas and solar shares of capacity) lean on capacity, which loses the outsider (round Y66's lesson);
  - q1348 and q1349 (new and old generators, nameplate MW), the same;
  - q1352 (plug-in hybrids outnumber electric cars in 1 state against 7), a count of 1;
  - q1353 (crude from 27 countries against 33) is near N3 (q232, where America's imported crude comes from);
  - q1354 (Henry Hub at 4 dollars on 14 days against 40) holds one day at 30.72 dollars that a reader would ask about first; held;
  - q1356 (nuclear a fifth or more in 16 countries against 17), a count that barely moved;
  - q1359 (more electricity, less CO2 in 27 of 75 countries) has 24 of its 99 countries missing for 2025;
  - q1360 (more heating than 2025 in 12 states) rests on two years of weather.
- **Near repeats checked against the kept findings:**
  - T1 is near Y54 (q1155, grid operators' demand against 2019) and Y61 (q1224, the utility whose sales to businesses grew most); T1 counts states, with the national run.
  - T11 is near Q2 (q297, homes pay more a kilowatt-hour than businesses) only in its words; T11 is what each bought, not the price.
  - T4 is near Y64 (q1282, the states where homes pay 20 cents or more) in form; T4 is factories.
  - T8 and T10 are near Y67's T8 (solar against coal by country, dead) in source; each counts something else.
- **T3's records are what EIA-930 reports,** including any hour an operator reported wrongly; the post gives the day for each named operator, so it can be checked against the operator's own.
- **T6's average of 96.36 dollars** is over the trading days held; the post gives the cheapest day beside it.

**Round Y67's lessons, applied before writing:**
- **Give the run, not two end years:** T1 and T11 give every year from 2019 to 2026; T3 sets 2026 against every day of 2019 to 2025; T6 counts every trading day.
- **A count's parts add up on the page:** T1 (19, 10 and 22 of 51), T8 (14, 22 and 63 of 99), T12 (14, 1 and 36 of 51), T3 (11, 4 and 5 of 20).
- **A count of countries has a floor:** T8 and T10 count countries that generated 10 TWh or more, and say so.
- **Money and the home reach the outsider:** T4 (what factories pay), T6 (oil), T7 (homes' solar credit), T11 and T12 (homes).

**The faults of rounds Y42 to Y66 were applied before writing:**
- **The span in the title:** every candidate names its year or its span in its first sentence.
- **A ratio gives both amounts:** every candidate.
- **No note to the record in a post.**
- **Readers fill in causes; give none the table lacks:** no post gives a cause (T11 gives no reason for 2020's gap).
- **A season against another season is not growth:** every comparison is the same months, days or year's end of two years.
- **Capacity, net-metered and GW lose the outsider:** T7 says what net metering is in the post; no post uses capacity.

**Faults a reader is likely to name, checked first and written into the posts:**
- **T1:** power a business makes for itself is not in it; 2026's months are first figures.
- **T3:** what a grid operator is; the lower 48 did not set a record.
- **T4:** each year's dollars, not adjusted for inflation; the range from New Mexico to Hawaii.
- **T6:** the span, 1 January to 8 December, both years.
- **T7:** what net metering is; the share that is solar, and its year.
- **T8:** the floor; China's rise against the whole US.
- **T10:** the floor; the US share beside.
- **T11:** factories apart; the two states missing in 2026.
- **T12:** accounts, not homes exactly.
