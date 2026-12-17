# Round Y74, registered before any reader answers (chain 920, session 25001, 17 December 2026, about 07:50 UTC)

The batch is `batch74.md`, twelve posts. Nine come from Part BX's answers (`docs/state/c920/questions_bx.md`, `answers/q1461` to `q1480`); T4 also carries Part BW's q1460, round Y73's near miss, retested with the fleet's size beside it. Every post is dated between 28 December 2026 and 8 January 2027, the turn of the year, and every candidate names its year or its span in its first sentence (round Y48's ruling).
- Three are December so far: T1 (SPP curtailed 630 GWh of wind from 1 to 14 December 2026, the most of any year from 2014), T3 (imports 12.2% of California's supply from 1 to 15 December against 27.6% in 2025), T12 (ERCOT's day-ahead hub average 43% below 2025's for 1 to 15 December).
- Three are batteries and demand: T4 (17.3 GW of batteries operating on CAISO's grid, 51% more than at the end of 2024, beside the autumn's 25% more output), T6 (on 8 of 11 December days America's batteries beat 2025's best December day), T11 (average demand up 10% or more from 2019 to 2025 in 10 of 71 EIA sub-regions).
- Three are for the trade: T7 (a median 65 months from request to operation for projects of 2025, against 38 for 2015), T8 (80.2 GW withdrawn from CAISO's and SPP's queues in 2025, the most of any year), T10 (the battery's median adder in solar-plus-battery contracts signed from 2022, $31.82 a MWh of solar against $14.78 before).
- **Positive controls**, word for word as in rounds Y8 to Y73: T2 (Thanksgiving) and T9 (the queue).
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

**Every claim of the batch was checked, words as well as figures** (`runs/c920/check_batch74.py`, kept in the window's run folder: 11 checks, 0 differ, the twelve weekdays included). The checks read each post's figures and compare its names with the answers:
- that 2026 holds the most wind curtailed of every year from 2014, 2022 the most before, and 14 days every year (T1);
- the months of imports' share, June 2025 to December 2026 (T3);
- the fleet's MW at three dates and the autumn output from Part BW's answer (T4);
- the days 2026 lacks (12 to 15 December) and that 2025 holds all 15 (T6);
- that the US median is above five years (T7);
- that 2025 is the most of every full year, the two grids' rows summed again from the csv, and that the summary holds no ERCOT withdrawal (T8);
- the two medians and the contracts counted (T10);
- the three sub-regions by the table's own codes (T11);
- the dearest and cheapest of the 12 years, each holding 15 days (T12).

Rounding is half up throughout.

**Both routes were written before any post** (route 2 committed first; 335 figures, 0 differ).

**Faults found before any reader:**
- **One question answered in part, by name:** q1470 asked for the CAISO, ERCOT and SPP queues; the ERW's summary of ERCOT's queue holds no withdrawals, so the answer and T8 count CAISO and SPP and say so.
- **Days the tables lack, said in the answers:** ERCOT's battery days lack 4 to 6 December 2025 and 12 to 14 December 2026 (q1464, the mean a day given); the lower 48's lack 12 to 15 December 2026 (T6 says "to 11 December").
- **Context the tables do not give was taken out of the answers and the batch before any reader:** a gloss of what CAISO's imports are, of the kinds of curtailment, of CBP's pay period and what nonresidential builders build, of coal ranks' heat and of mine prices, of conveyors "from the mine", of ERCOT's queue list, of the hub average as "Texas's main price", and of CAISO's area as "California's main grid".
- **Not sent:**
  - q1464 (ERCOT's batteries 2.3 times 2024's in December) is near T6 and holds 11 of 14 days;
  - q1465 (generation out of service) has two grids counting differently and SPP's first December only;
  - q1466 (Oklahoma City's coldest hour, 24.8 F) is a weather fact with no grid figure;
  - q1468 (ERCOT's wind points $0.67 below the hub) is a small gap over 79 days;
  - q1472 (solar's avoided CO2 per MWh fell in all 14 regions) ends in 2023;
  - q1473 (the marginal CO2 rate's lowest hour) is 2023's;
  - q1474 (rail carried 72% of power plant coal in 2024) has no change over time;
  - q1475 (nonresidential construction jobs up 25% or more in 32 of 51) ends in 2023 and does not say what was built;
  - q1477 (batteries above gas in 334 hours) is a third California battery figure beside T4;
  - q1478 (DOE's grid grants, $7.68 billion) are selections of 2023 and 2024, not new;
  - q1479 (bituminous coal up 55%) is in each year's dollars and ends in 2024.
- **Near repeats checked against the kept findings and earlier questions:**
  - T1 is near q929 (the month SPP curtailed the most wind in 2026); T1 is 1 to 14 December against every year from 2014.
  - T3 is near q1457 (California's December net imports from EIA-930, not sent in Y73); T3 is CAISO's own supply mix, imports as a share.
  - T4 is round Y73's T4 retested, with the MW operating beside the output, as Y73 taught.
  - T6 is near q33 and q1042 (the batteries' highest moment); T6 is daily energy against last December's best day.
  - T7 and T8 are near the queue control T9 (the queue's size); they are the time to connect and the withdrawals.
  - T11 is near q756 (the fastest-growing metro area); T11 is EIA's sub-region demand, and gives no cause for the growth.
  - T12 is near q1383 (winter days of $100 or more at the hub); T12 is the mean of 1 to 15 December against every year from 2015.

**Round Y73's lessons, applied before writing:**
- **A gloss is a claim:** every post names a table's own entity (SPP's balancing area, CAISO's grid, ERCOT's hub average, EIA's sub-regions by EIA's names) and three glosses were taken out before any reader.
- **Output growth asks for capacity growth beside it:** T4 sets the MW operating beside the autumn's output.
- **Say the like-for-like span in the post:** T1 (14 days, every year), T6 (11 days against 15), T12 (15 days, every year).
- **No cause the tables do not give:** no post says why imports fell, why curtailment rose or why demand grew.
