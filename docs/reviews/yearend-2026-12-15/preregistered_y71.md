# Round Y71, registered before any reader answers (chain 920, session 25001, 17 December 2026, about 06:50 UTC)

The batch is `batch71.md`, twelve posts. Nine come from Part BU's answers (`docs/state/c920/questions_bu.md`, `answers/q1401` to `q1420`). Every post is dated between 28 December 2026 and 8 January 2027, the turn of the year, and every candidate names its year or its span in its first sentence (round Y48's ruling).
- Two are the land, in words the outsider can hold: T3 (the states with a wildfire of 10,000 acres or more, the most from 2015) and T7 (the states with a major disaster declared).
- Three are prices and oil abroad: T1 (eight of the World Bank's nine energy prices dearer than a year before, US gas the one cheaper), T4 (Russian crude in 2 EU countries against 17 in 2021) and T6 (American crude a tenth or more of 9 EU countries' imports against 3 in 2019).
- Four are for the trade, each with the run of years or the whole span: T8 (New Mexico's share of federal onshore royalties), T10 (the Gulf's best first half from 1996), T11 (pipeline gas to Mexico, the record month from 1973), T12 (three pairs of grid regions whose net flow reversed from 2019).
- **Positive controls**, word for word as in rounds Y8 to Y70: T2 (Thanksgiving) and T9 (the queue).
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

**Every claim of the batch was checked, words as well as figures** (`runs/c920/check_batch71.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included). The checks read each post's figures and compare its names with the answer's lists:
- the one price of nine that fell, and the five lower than in September 2022 (T1);
- the three states with a large fire in 2026 and none in 2025 (T3);
- the two countries still taking Russian crude, and that the fourteen that stopped leave Spain out (T4);
- the six largest shares of American crude, and Spain as the one country without all six months (T6);
- the three largest payers of royalties, in their order (T8);
- the three reversed pairs and the direction of each, read against the table's rule that a pair's value above zero is power from its first region to its second (T12).

Rounding is half up throughout.

**Both routes were written before any post** (route 2 committed first; 597 figures, 0 differ; 628 after q1408 was extended with each year's first half for T10).

**Faults found before any reader:**
- **One refused by name:** q1413 asked to how many countries America shipped LNG. The table holds EIA's vessel series for 32 countries only, 57% of the twelve months' vessel total to July 2026; no count of destinations can be made.
- **Spans read from the tables, not from coverage:** EIA's world oil production by country ends at June 2026 (coverage gives July, the newest month of its consumption rows), and Eurostat's 2026 crude months end between June and September by country. q1410, q1411, q1415 and q1416 count January to June (q1411 January to July, for the countries EIA gives), said in the rules and the answers.
- **A comparison that is not like for like, named in the answer:** the gauge below Hoover Dam holds 36 days of 2026 (q1405, not sent).
- **Context the tables do not give was taken out before any post:** T1 first called September 2022 "the month after Europe's gas peaked"; T4 first said Russian crude reached 2 "of the 27"; Spain's 2026 months are incomplete, so the post counts 2 and leaves Spain out by name.
- **Not sent:**
  - q1401 (drought on a tenth of the land in 38 of 48 states) is near q383 (the half line);
  - q1404 (Texas's earthquakes over Oklahoma's from 2020) repeats q343, kept as T3 of an earlier round;
  - q1405 (rivers below dams) holds six gauges and one with 36 days;
  - q1406 (sunshine at 4 of 6 stations) is small;
  - q1407 (ERCOT's 91,134 MW hour) repeats q84;
  - q1410 (18 of 41 producers up; the Gulf producers down) repeats the kept finding on the eight Gulf producers' cuts;
  - q1411 (7 of 8 countries used less oil) is the eight EIA gives monthly, China and India not among them;
  - q1417 (Canada's deliveries to the US up 33%) is near q157, which died;
  - q1418 (hydropower down in 6 of 11 provinces) is near q1417;
  - q1420 (no 765 kV line under construction on HIFLD's map) is a map that can lag the utilities' own lists.
- **Near repeats checked against the kept findings:**
  - T1 is near q51 (WTI and Brent a year before, not sent); T1 is the nine prices and the one that fell.
  - T7 is near q362 (NOAA's billion-dollar disasters, dead); T7 is FEMA's declarations by state.
  - T11 is near q158 (pipeline against LNG to Mexico, a trade figure); T11 is the record month.
  - T12 is near q20 and q21 (the Mid-Atlantic is not Virginia, a true fault then); T12 names regions only as EIA names them.

**Round Y70's lessons, applied before writing:**
- **The run of years, not one against one:** T3 and T7 (each year from 2015), T10 (each first half from 1996), T11 (every month from 1973).
- **Count the large:** T3 counts fires of 10,000 acres or more.
- **No cause the tables do not give.**
