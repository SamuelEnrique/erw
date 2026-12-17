# Round Y73, registered before any reader answers (chain 920, session 25001, 17 December 2026, about 07:30 UTC)

The batch is `batch73.md`, twelve posts. Nine come from Part BW's answers (`docs/state/c920/questions_bw.md`, `answers/q1441` to `q1460`). Every post is dated between 28 December 2026 and 8 January 2027, the turn of the year, and every candidate names its year or its span in its first sentence (round Y48's ruling).
- Three are for the outsider, in plain words: T1 (the data-centre industry's revenue, 73% of the power companies' in the last quarter of 2024 against 29% ten years before), T3 (241 American plants made electricity from coal in 2024 against 622 in 2004) and T8 (utilities' mercury releases 63% lower in 2023 than in 2015).
- Three are America's grid now or this year: T4 (California's batteries gave 25% more from September to November 2026), T6 (16 states whose utilities' winter peaks summed above their summer peaks in 2025), T12 (November 2026's CO2 per MWh, the second lowest November from 2018).
- Three are for the trade: T7 (the Permian Basin's reported emissions twice 2015's), T10 (97% of the UK's solar on the local networks, solar the largest source there), T11 (EU gas imports concentrated on few origins in 11 of 26 countries).
- **Positive controls**, word for word as in rounds Y8 to Y72: T2 (Thanksgiving) and T9 (the queue).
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

**Every claim of the batch was checked, words as well as figures** (`runs/c920/check_batch73.py`, kept in the window's run folder: 14 checks, 0 differ, the twelve weekdays included). The checks read each post's figures and compare its names with the answer's lists:
- that the QSS copy ends with the quarter from October 2024 (T1);
- coal's share of all plants' generation from the plants' own totals (T3);
- November's discharge from the monthly rows, and the two days the battery table lacks (T4);
- that Washington, Tennessee, Virginia and North Carolina are among the 16 and Texas is not (T6);
- that the Permian led in 2023 and the Williston in 2015 (T7);
- the fuel leading the distribution networks in 2011 and 2025 (T10);
- the three countries at an index of 1 (T11);
- that only 2024's November mean is below 2026's, and that 2026 holds the lowest November day from 2018, 29 days every year (T12).

Rounding is half up throughout.

**Both routes were written before any post** (route 2 committed first; 545 figures, 0 differ).

**Faults found before any reader:**
- **One refused by name:** q1443 asked in how many EU countries the energy supply grew more diverse. Eurostat's file gives the diversity index without its method, and the ERW reads no direction into it, so "more diverse" cannot be said; the answer gives the index's own rises (13 of 27) and its range.
- **A line that would have misled:** DESNZ's coal-fired line in Northern Ireland ends in 2001, but plants that can burn coal and another fuel are a separate line (mixed or dual fired), above zero there to 2022. q1446 names both (not sent).
- **Days the tables lack, said in the answers:** CAISO's interchange lacks 6 December 2026 (q1457, the mean a day given); the battery table lacks the two days of 25 hours (T4's 90 days).
- **Context the tables do not give was taken out of the answers before any post:** how EIA estimates emissions, the reach of Texas's ties to its neighbours, a gloss of de-rated capacity and of heavy metal, and NAICS's longer name for 518.
- **Not sent:**
  - q1442 (one EU country takes all its crude from one origin) is a count of one;
  - q1443 (refused);
  - q1444 (the EU's fresh nuclear fuel down 15% from 2014) is thin for a stranger;
  - q1446 (Scotland's share of de-rated capacity) moved 2.6 points in 26 years (13.9% to 16.6%);
  - q1447 (Puerto Rico's CO2 rate the highest of eGRID's subregions) is 2023's and near q477;
  - q1448 (wind and solar above coal in 14 subregions, 5 of 17 where coal is above 5%) is 2023's, its region names the ERW's own;
  - q1449 (homes' emissions down 22% from 2005) ends in 2022;
  - q1452 (utilities' losses 2.7%) depends on which utilities report losses;
  - q1456 (oil plants 0.16% of generation) is thin;
  - q1457 (California's December imports) and q1458 (Texas's export days) are small moves.
- **Near repeats checked against the kept findings:**
  - T3 is near Y75 (Texas's solar above coal) and Y77 (coal plants retired and dated); T3 counts the plants making any coal power, each year from 2001.
  - T4 is near q33 and q1042 (the batteries' highest moment); T4 is the energy over three months.
  - T6 is near Y55 (Texas's winter peak against its summer peak); T6 counts the states.
  - T8 is near q414 (toxic releases in general); T8 is mercury alone.
  - T12 is near q477 (the grid's CO2 per kWh by area); T12 is November, each year from 2018.

**Round Y72's lessons, applied before writing:**
- **Each region's hours counted before a sum:** T12 holds 29 days every year; T4 names the two days lacking.
- **No padded counts:** T6 names states by their own ratios; T3 counts plants that made any coal power and gives the TWh beside the count.
- **The flat run given whole where it is the finding:** none here is a flat run.
- **No cause the tables do not give.**
