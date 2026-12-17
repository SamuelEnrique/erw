# Round Y65, registered before any reader answers (chain 920, session 25001, 17 December 2026, about 04:00 UTC)

The batch is `batch65.md`, twelve posts. Nine come from Part BO's answers (`docs/state/c920/questions_bo.md`, `answers/q1281` to `q1300`). Every post is dated between 17 and 31 December 2026, and every candidate names its year or its span in its first sentence (round Y48's ruling).
- Five are about the American home and its state (T1 the states where a kilowatt-hour cost homes 20 cents or more, T3 heating oil's price, T4 the states where January to September were the warmest, T6 the utilities whose homes used the most and least electricity, T12 the electricity a home used, state by state). Round Y64's outsider stopped for her own bill or state, so this round names every state it counts.
- Three are about American grids and markets (T7 California's carbon allowance, T8 the plants planned for 2027 by grid, T10 the electricity each grid made for itself).
- One is about trade (T11 Canada's crude oil exports).
- **Positive controls**, word for word as in rounds Y8 to Y64: T2 (Thanksgiving) and T9 (the queue).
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

**Every claim of the batch was checked, words as well as figures** (`runs/c920/check_batch65.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included). Beyond the figures the answers carry, the checks cover:
- the 14 states named (T1), and that DC was under 20 cents in September 2019;
- "the most before was $5.70, in 2022" (T3), the highest of 2012 to 2025 for that week;
- the 15 states named (T4) and 2012 as the second warmest of the lower 48;
- "1.09 million" homes (T6), Salt River Project's residential customers;
- "every allowance offered sold" (T7), the least share sold of the eight Novembers;
- the three energy sources of ERCOT's 2027 plants (T8) and the generator counts;
- "most of seven" and New York's grid as the least (T10);
- "the most of the 11 years" and the shares sent to the United States (T11);
- Colorado and New Mexico as the states left out (T12).

Rounding is half up throughout.

**Both routes were written before any post** (451 figures, 0 differ; route 2 written and committed first). After the answers, and before any post, q1281 was found to sum whatever months of sales a state held: New Mexico's 2026 lacks March, and its 34% fall in use per home was that missing month. Both routes now count a state only with all nine months of sales and of customers (452 figures, 0 differ); Colorado and New Mexico are left out, and the District of Columbia is the largest fall (16%).

**Faults found before any reader:**
- **Two first choices were not sent:** the hybrid cars registered (q1289) rose by 5.4 million in 2025 alone, against 1.1 million in 2024, while gasoline cars fell by 2.6 million; a change in how the source sorts cars cannot be ruled out from the table, so no post rests on it. US crude imports from Mexico (q1291, 284 thousand barrels a day, 54% less than in 2019) leads with a fall the trade can explain (round Y63's ruling).
- **Refused by name:** q1284 (the ERW's copy of EIA's sector consumption holds commercial and industrial series only, no homes) and q1297 (SMARD's monthly file holds no cross-border flows).
- **Answered in part:** q1295 (Statistics Canada's crude rows end in July 2026): T11 is January to July and says so.
- **Near repeats checked:** T3 is near q90, q1141 and q1221 (heating oil this winter, by state, and propane's week of 19 October); T3 is heating oil's week against fifteen years and against diesel. T6 is near q811 (use per home by state in December); T6 is utilities in July. T8 is near q714 (batteries waiting by grid); T8 is all plants for one year. T10 is near q721 (net imports by grid); T10 is what each grid made. T11 is near q530 (Canada's production); T11 is exports and the United States' share. Ontario's wind (q1300) was not sent: its gas share repeats q954.
- **T1's national figure is weighted by sales,** as EIA computes it (revenue over sales); the post says so.
- **T4 counts the years from 2000 only;** the post says it is not NOAA's record.
- **T6 is one month,** July 2026, preliminary; the post names heat, home size and cooling.
- **T8 is a plan;** the post says many slip or are cancelled.
- **T10 is seven grids;** the post names them and says the grid's own use is in the figure.
- **T12's national figure** is EIA's US row over its US customers, not a mean of states.

**Round Y64's lessons, applied before writing:**
- **The outsider stops for her own bill or state:** T1 and T4 name every state they count; T12 gives the US beside three states.
- **Give a count with its capacity:** T8 gives generators beside GW.
- **An average names its weighting:** T1 and T12 say how the national figure is made.
- **Keep national figures apart from a place's:** no post mixes them in one ratio.
- **Avoid small-base superlatives:** T6 counts utilities serving 500,000 homes or more; T12's Utah is 1.28 million homes.
- **Compare complete years only:** every comparison is the same months of two years; T11's months stop at July and say so.

**The faults of rounds Y42 to Y63 were applied before writing:**
- **The span in the title:** every candidate names its year or its span in its first sentence.
- **A ratio gives both amounts:** every candidate.
- **No note to the record in a post:** no post says "the ERW's copy" (T10 says "as the ERW balances it", the method's name).
- **Readers fill in causes; give none the table lacks:** no post gives a cause.
- **A season against another season is not growth:** every comparison is the same months of two years.

**Faults a reader is likely to name, checked first and written into the posts:**
- **T1:** every charge on the bill; dollars as paid; September 2026 preliminary.
- **T3:** the states EIA surveys; taxes included; dollars as paid.
- **T4:** the plain mean of the nine months; the years from 2000.
- **T6:** summed over a utility's states; preliminary.
- **T7:** current vintage; joint with Quebec; dollars as paid.
- **T8:** every status; a plan, not a promise.
- **T10:** demand less net imports; seven grids.
- **T11:** cubic metres, with the barrel conversion named as not the table's.
- **T12:** heat and cold move it; two states left out.
