# Round Y70, registered before any reader answers (chain 920, session 25001, 17 December 2026, about 06:05 UTC)

The batch is `batch70.md`, twelve posts. Nine come from Part BT's answers (`docs/state/c920/questions_bt.md`, `answers/q1381` to `q1400`). Every post is dated between 28 December 2026 and 8 January 2027, the turn of the year, and every candidate names its year or its span in its first sentence (round Y48's ruling).
- Two are the home and the winter, in words the outsider can hold (round Y69's lesson: the outsider stopped for gasoline at Christmas and passed it on):
  - T3, the states with a winter storm, an ice storm or a blizzard in January 2026 (Ohio named);
  - T7, the states where homes burned more gas in January 2026 than in any January since 2001.
- Three are the year's turn in power plants: T4 (solar farms over coal in 20 states), T8 (the megawatts planned for December), T12 (coal retirements in 5 states, the fewest from 2015).
- Four are for the trade, each with the run of years or the whole span (round Y69's lesson: one month or one winter reads as noise): T1 (America a net seller of oil to 71 countries, each July from 2010), T6 (ERCOT's $100 days, every winter from 2015 to 2016), T10 (California's curtailed days, 2026 against 2025), T11 (LNG terminals, January to September).
- **Positive controls**, word for word as in rounds Y8 to Y69: T2 (Thanksgiving) and T9 (the queue).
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

**Every claim of the batch was checked, words as well as figures** (`runs/c920/check_batch70.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included). The checks read the names out of each post and compare them with the answer's lists:
- the nine states where solar passed running coal (T4);
- the seven states with a winter storm in January 2026 and none in January 2025 (T3);
- the six states of a record January for homes' gas (T7);
- the five states of 2025's coal retirements (T12);
- the four largest net buyers of America's oil in their order (T1);
- the two terminals that shipped less (T11).

Rounding is half up throughout.

**Both routes were written before any post** (527 figures, 0 differ; route 2 written and committed first).

**Faults found before any reader:**
- **One refused by name:** q1391 asked how many months of 2026 America's nuclear plants ran at 90% of capacity. EIA's capacity factors as held run from January 2023 to December 2025. The span had been taken from memory, not from `coverage.csv`; the lesson stands: read each table's span from `coverage.csv` as well as its variables.
- **EIA-860M's lists are October's and August's, not December's:** `coverage.csv` gives the date the list was retrieved (14 December), not the list's month. q1396 and q1397 asked for "EIA's list of December 2026". Both answer from October 2026's list and say so; T8 names October's list.
- **A cause the tables do not give was taken out before any post:** route 1 had first called the winter of 2020 to 2021 "the February 2021 storm" (q1383). No post gives a cause.
- **A start that would look chosen was moved:** q1381 first counted Januaries from 2016; the table holds January 2015 as well, and both routes now count from 2015 (T3 says "from 2015").
- **Gaps and limits the tables have:**
  - NOAA's storm events of 2026 may still be added to (T3 says so);
  - the state generation table's 2026 months are EIA's first figures, and rooftop solar is left out (T4 says so);
  - EIA withholds the gas price paid by power plants in 22 states (q1389, not sent);
  - the daily interchange's held operators move from 54 to 45 between winters (q1384, not sent).
- **Not sent:**
  - q1382 (January colder than the 20th-century average in 21 states against 28) is near round Y69's T6 and the outsider's weather;
  - q1384 (operators taking more than they sent: 21 of 45 against 24 of 54) barely moved;
  - q1385 (coal up in January in 2 of 13 regions) is one month against one month;
  - q1387 (homes' electricity a record January in 2 states) is small, and the US's record January was 2025;
  - q1388 (energy use up in 3 of 8 months, renewables in all 8) is near Y-findings on renewables' share;
  - q1389 (gas to power plants dearer in 14 of 29 states) is one month and 22 states are withheld;
  - q1390 (coal stocks lower in 15 of 26 states, the US level) moved nothing;
  - q1394 (gas half or more in 11 states against 13) is near T4 and moved little;
  - q1396 (more capacity than all of 2025 in 14 states, to October) is a year not yet ended;
  - q1399 (more electricity in January in 25 of 27 EU countries) is one month against one month.
- **Near repeats checked against the kept findings:**
  - T4 is near q1329 (wind and solar over half by state, not kept) and q1337 (sun over coal by country); T4 is solar farms against coal by state.
  - T8 is near q923 (the month of 2027 with the most planned) and Y68 (q1312, batteries in the plants planned for 2027); T8 is the December rush of 2026.
  - T10 is near q888, q1163 and q1242 (California's curtailment by month and hour); T10 counts days of 10,000 MWh or more.
  - T11 is near q1074 (to which country) and q1071 (terminal capacity); T11 is shipments by terminal against a year before.
  - T12 is near q1015 and q1227 (retired MW and the oldest unit); T12 counts states.
  - T1 is near q1353 (countries America buys crude from); T1 is the net flow both ways, crude and products.
  - T6 is near q667 (the dearest part of Texas) and q1383's own run; no kept finding counts ERCOT's dear days.

**Round Y69's lessons, applied before writing:**
- **The run of years, not one against one:** T1 (each July from 2010), T6 (every winter from 2015 to 2016), T12 (each year from 2015), T3 (each January from 2015).
- **Count the large:** T8 counts the states at 100 MW or more.
- **Name the outsider's state where the table gives it:** T3 gives Ohio's count.
- **No cause the tables do not give.**
