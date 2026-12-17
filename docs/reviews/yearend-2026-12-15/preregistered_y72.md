# Round Y72, registered before any reader answers (chain 920, session 25001, 17 December 2026, about 07:15 UTC)

The batch is `batch72.md`, twelve posts. Nine come from Part BV's answers (`docs/state/c920/questions_bv.md`, `answers/q1421` to `q1440`). Every post is dated between 28 December 2026 and 8 January 2027, the turn of the year, and every candidate names its year or its span in its first sentence (round Y48's ruling).
- Two are for the outsider, in plain words: T3 (America's wind made 93% as much electricity as its coal in the first half of December 2026, against 38% in 2019) and T10 (California's net inflow of electricity from other states, near its least from 1990).
- Four are Europe's energy: T1 (solar capacity above fuel-burning plants in 8 EU countries), T4 (Russian hard coal in 6 EU countries against 25 in 2021), T6 (American coal a quarter of the EU's hard coal imports), T12 (France the largest net seller of electricity from 2010, Germany a net buyer).
- Three are for the trade, each with the run of years or the whole span: T7 (the EU's electrification rate, 22.7% to 22.9% in ten years), T8 (pipeline capacity into Mexico, twice 2015's), T11 (the UK's renewable capacity by region).
- **Positive controls**, word for word as in rounds Y8 to Y71: T2 (Thanksgiving) and T9 (the queue).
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

**Every claim of the batch was checked, words as well as figures** (`runs/c920/check_batch72.py`, kept in the window's run folder: 13 checks, 0 differ, the twelve weekdays included). The checks read each post's figures and compare its names with the answer's lists:
- the eight countries' solar and fuel-burning capacity, one by one, and that 2022's one country was Luxembourg (T1);
- the five regions where wind beat coal, Texas's and the Central plains' figures, and that the two regions not held in 2026 make no wind at all (T3);
- the six countries still taking Russian coal (T4);
- that Germany, France, Italy, Spain and the Netherlands are among the eleven (T6);
- the three sending states and that the capacity is the same in 2023, 2024 and 2025 (T8);
- California's four smallest years and its largest, and that EIA's disposition lines add up in every state from 2007 (T10);
- the region with the largest gain in GW (T11);
- France's year of largest net sales from 2010, and the signs of France's and Germany's net trade (T12).

Rounding is half up throughout.

**Both routes were written before any post** (route 2 committed first; 724 figures, 0 differ).

**Faults found before any reader:**
- **One refused by name:** q1434 asked whether batteries signed more megawatts than solar in 2025. The table gives megawatts signed in each year only for a grid as a whole; by fuel it holds only the total of all years at the end of 2025. The answer gives that total instead (batteries above solar in 3 of 9 grids).
- **A rank mended by the check:** T10 first called 2024 California's second-smallest net inflow from 1990; 1993 and 1994 were smaller too, so the post names the three smaller years.
- **Tables thinner than their spans:** the region temperatures of October 2026 hold 5 of 13 regions at 90% of their hours (q1437, not sent); Eurostat's industry electricity holds 2019 and 2024 for 11 of 27 countries and no EU total (q1427, not sent).
- **EIA's identity checked:** net interstate trade is EIA's supply less its other dispositions; the lines add to total disposition in every state from 2007, not before (q1428, said in the answer; T10's 1990 to 2006 years rest on EIA's net figure as given).
- **Context the tables do not give was taken out of the answers before any post:** the date of the EU's ban on Russian coal, an inflation rate, and the grades of coal by state.
- **Not sent:**
  - q1422 (fossil fuels under half in 3 EU countries) is near q635;
  - q1427 (11 countries held);
  - q1429 (industry's energy price higher than 2022 in 2 states) is nominal dollars;
  - q1430 (coal's price at the mine up in 18 of 20 states) is nominal and near q1173;
  - q1431 (pipeline capacity into 39 states) counts a pipe at every border it crosses;
  - q1433 (time-based rates at 113 small utilities) covers the short form only;
  - q1436 (Canada's homes used 11.4% less gas) is weather;
  - q1437 (5 regions held);
  - q1438 (December demand down 6.6% from 2025) is weather;
  - q1439 (forecast misses) is near q1043.
- **Near repeats checked against the kept findings:**
  - T3 is near q97 and q767 (wind against coal in a month, in a day); T3 is the first half of December, each year from 2019.
  - T4 is near Y71's T4 (Russian crude); T4 is coal, by year.
  - T6 is near Y79 (American crude 17% of the EU's); T6 is coal.
  - T8 is near Y71's T11 (pipeline gas to Mexico, the record month); T8 is capacity, not flow.

**Round Y71's lessons, applied before writing:**
- **The run of years, not one against one:** T1 (each year from 2010 in the answer), T3 (each year from 2019), T4 (2021 to 2024), T10 (every year from 1990), T12 (every year from 2010).
- **Each region's report checked where a sign matters:** T12 uses each country's own imports and exports; T10 uses EIA's derived net, its identity checked.
- **No cause the tables do not give.**
