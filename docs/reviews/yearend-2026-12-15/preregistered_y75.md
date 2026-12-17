# Round Y75, registered before any reader answers (chain 920, session 25001, 17 December 2026, about 08:40 UTC)

The batch is `batch75.md`, twelve posts. Nine come from Part BY's answers (`docs/state/c920/questions_by.md`, `answers/q1481` to `q1500`). Every post is dated between 28 December 2026 and 8 January 2027, the turn of the year, and every candidate names its year or its span in its first sentence (round Y48's ruling).
- Two are December so far: T1 (New England took 177 MW from Canada on average from 1 to 14 December 2026, against 1,373 to 2,279 MW every year from 2018 to 2024), T3 (in 11 of 48 balancing authorities the busiest hour of 1 to 15 December 2026 was the highest of any year from 2018).
- Two are the year's CO2 and coal: T4 (coal 50.2% of the power sector's CO2 from 1 January to 17 November 2026, back above gas after 2024), T7 (coal made more electricity than gas in 12 states from January to September 2026, against 24 in 2016 and 32 in 2008).
- Two are what states burn and spend: T6 (Alaska spent $11,315 on energy for each resident in 2024, Florida $3,488), T11 (power plants burned more gas than all other users in 15 states in 2024, against 5 in 2004).
- Three are for the trade: T8 (23.8% of the queue requests of 2015 operating by the end of 2025), T10 (hydrocarbon gas liquids up 817,000 barrels a day on 2019, gasoline down 546,000), T12 (ERCOT's 2 to 4 hour batteries took in $10,733 per MW from February to August 2026, 40% more than those under 2 hours).
- **Positive controls**, word for word as in rounds Y8 to Y74: T2 (Thanksgiving) and T9 (the queue).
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

**Every claim of the batch was checked, words as well as figures** (`runs/c920/check_batch75.py`, kept in the window's run folder: 11 checks, 0 differ, the twelve weekdays included). The checks read each post's figures and compare its names with the answers:
- that every year holds all 336 hours and that only ISO New England's side reports Hydro-Quebec's tie (T1);
- the three authorities' 2026 hours and earlier records, and the one left out as suspect (T3);
- coal's and gas's shares and coal's tonnes in four years (T4);
- the four highest states and the lowest, from 51 held (T6);
- the twelve states by name (T7);
- the shares withdrawn and still waiting, recounted from the answer's rows by status (T8);
- that gas liquids are the largest rise and gasoline the largest fall of the 16 products (T10);
- the counts and the country's shares (T11);
- the classes' revenue per MW and the fleet's mean MW (T12).

Rounding is half up throughout.

**Both routes were written before any post** (route 2 committed first; 434 figures, 0 differ).

**Faults found before any reader:**
- **Columns that would have misled, mended in the answers:** CAISO's spinning reserve price for its system region (AS_CAISO) is $0 nearly every hour; the price lies in the region with the interties, so q1484 sums the two. ERCOT's ORDC adders ended on 4 December 2025; q1483 says the 2026 figure is a different adder.
- **A second table checked before sending:** T1's fall is ISO New England's report alone (Canadian authorities do not file EIA-930); the ERW's daily pair table, built from the same reports, gives the same means and splits them by tie.
- **Glosses taken out before any reader:** names of balancing authorities written from memory were replaced by EIA-930's own names (the ERW's table of balancing authority areas).
- **Not sent:**
  - q1483 (ERCOT's remaining adder, $0.015 a MWh) and q1484 (CAISO's spinning reserve, $0.61 per MW an hour) are small and mostly about a change of rules;
  - q1486 (New England's CO2 per MWh the lowest in November 2026) lacks CAISO's November 2026 and ERCOT's November 2018;
  - q1487 (ERCOT's wind and solar 8.4% below what they could have made) is the ERW's estimate over two and a half months;
  - q1488 (the authorities taking most of their power from neighbours) is led by small municipal authorities;
  - q1490 (Florida Power & Light's homes paid 14.62 cents a kWh against 10.65 in 2015) is in each year's cents;
  - q1493 (China 56.1% of the world's coal in 2024) and q1494 (the US 25.4% of the world's gas) are well known;
  - q1496 (solar above gas in California in 10 of 84 months) ends in May 2025;
  - q1499 (110 of 413 coal boilers in service before 1970) counts boilers, not capacity;
  - q1500 (one utility serves half the homes in 22 states) depends on how EIA-861's parts are read.
- **Near repeats checked against the kept findings and earlier questions:**
  - T1 is new: no earlier question asks about New England and Canada.
  - T3 is near q1309 and q1407 (New York City's and ERCOT's weather zones' busiest hours); T3 is every authority's December against its own record.
  - T4 is near q1459 (the CO2 per MWh of November); T4 is the shares by fuel over the year.
  - T6 is near q204 (electricity for each person by state); T6 is all energy, in dollars.
  - T7 is near q1393 (solar against coal by state); T7 is coal against gas.
  - T8 is near the queue control T9 (the queue's size) and Y74's T7 and T8 (the time to connect, the withdrawals); T8 is what share of a year's requests was built.
  - T10 is near q248 (gasoline against 2019); T10 is every product.
  - T11 is near q206 (the country's gas for power against homes); T11 is state by state.
  - T12 is near q1468 (ERCOT's resource classes against the hub); T12 is revenue per MW by duration.

**Round Y74's lessons, applied before writing:**
- **Set a column beside a second publisher's:** T1's fall was set beside the ERW's daily pair table (the same reporter; no second publisher reports these ties, which T1 says).
- **A record in volume asks for a share:** T4 and T11 lead with shares; T3's records are each against the authority's own record.
- **A price per unit of output asks for the size it buys:** T12 is per MW of capacity, with the fleet's size.
- **No cause the tables do not give:** no post says why New England's imports fell, why coal rose in 2025 or why gas liquids grew.
