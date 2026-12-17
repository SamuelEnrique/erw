# Round Y67, registered before any reader answers (chain 920, session 25001, 17 December 2026, about 04:50 UTC)

The batch is `batch67.md`, twelve posts. Nine come from Part BQ's answers (`docs/state/c920/questions_bq.md`, `answers/q1321` to `q1340`). Every post is dated between 17 and 31 December 2026, and every candidate names its year or its span in its first sentence (round Y48's ruling).
- Seven count states, each with its list or its extremes, so a reader finds their own state in it (round Y65's lesson):
  - T1, the states where homes used less energy per person than in 2004;
  - T3, the states where the average customer went without power for more than eight hours;
  - T4, the states where wind and solar made more than half the electricity;
  - T6, the states with 1,000 or more public charging locations;
  - T7, the states whose power plants put out less CO2 than in 2005;
  - T11, the states with 1 GW or more of batteries in service;
  - T12, the states where low-income homes spent more than a tenth of their income on energy.
- Two count countries, each named: T8 (the coal-burning countries where solar made more than coal) and T10 (the countries where fewer than half the people had electricity).
- **Positive controls**, word for word as in rounds Y8 to Y66: T2 (Thanksgiving) and T9 (the queue).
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

**Every claim of the batch was checked, words as well as figures** (`runs/c920/check_batch67.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included). Beyond the figures the answers carry, the checks cover:
- the per-person change of every state and its extremes, Iowa and Wyoming (T1), from q1325's rows;
- the hours of each state named, both years (T3);
- the three states over half and their shares (T4), from q1329's rows;
- the 23 states and the 8 of 2020 (T6), and California's count;
- the 14 at half or less and the change of each of the 5 that rose (T7);
- the 27 countries and the 5 of 2015 by name (T8);
- the 15 countries by code, the 40 that crossed, and the three with no figure for 2000 (T10);
- each battery state's GW and that California and Texas are the two largest (T11);
- Maine's and Vermont's shares, from q1321's rows, and the one state whose poorest spent a tenth or less (T12).

Rounding is half up throughout.

**Both routes were written before any post** (440 figures, 0 differ; route 2 written and committed first). After the answers, and before any post, q1338's lowest share had been taken only over the countries held in both years (Chad, 13%); it is now taken over every country held in 2024 (South Sudan, 5%), and the three of the 15 with no figure for 2000 are named. Both routes were amended.

**Faults found before any reader:**
- **Refused by name, not held** (round Y66's lesson, a table's verdict read first, held; a new one, a variable's span read first, missed):
  - q1322: EIA's household survey as held is national, no state in it;
  - q1324: the table's smart meters end in 2019;
  - q1335: a year's efficiency savings end in 2019 (2020 to 2024 hold lifetime savings only);
  - q1339: Eurostat's business bands as held are shares of consumption, no prices.
- **Not sent:**
  - q1323 (homes with gas service fell in 3 states) counts accounts, not homes heating with gas;
  - q1327 (outages of 50,000 customers in 37 states) rests on reports whose number of every kind tripled from 2016;
  - q1328 (home solar under $4 a watt) prices 20 states in 2014 and 11 in 2024, not alike;
  - q1332 (1,000 wind turbines in 20 states) counts in 2010 only turbines still standing;
  - q1333 and q1334 (oil and gas wells, more than in 2019) are far from the home and the holidays; held for a later round;
  - q1340 (EU charging points) has 11 countries in 2020 against 24 in 2025.
- **Near repeats checked:**
  - T3 is near q1265 (the utility whose hours without power rose most); T3 counts states.
  - T6 is near q1270 (stations of other fuels) and q1267 (fast-charging ports by state); T6 counts states over 1,000 locations.
  - T8 is near q1196 (the world's share with electricity) only in source kind; T10 is near q1196; T10 counts countries under half.
  - T11 is near Y68 (q1312, batteries planned for 2027); T11 is batteries in service.
  - T7 is near q1206 (transport against electricity CO2); T7 counts states below 2005.
- **T1 is energy at the home's meter and tank,** not what power plants burned to make the home's electricity; the post says "electricity as delivered".
- **T4 is what a state's plants made,** including power sent to other states; the post says so.
- **T8's 27 include countries that burn very little coal** (Austria and Belgium about 0.02 TWh); the post counts countries that made any power from coal and gives the world's totals beside.
- **T11's end of 2020 is read from the list of 2026;** the post says so.
- **T12 is modelled,** from survey incomes and modelled costs; the post says so.

**Round Y66's lessons, applied before writing:**
- **A sum in dollars reaches the outsider where a price per unit does not:** no post leads with a price per kilowatt-hour; T12 gives a share of income.
- **A named extreme state is still a post for that state:** every post lists its states or countries beside any extreme.
- **A count's parts add up on the page:** T1 (37 and 14 of 51), T7 (46 and 5 of 51), T10 (14 and 1 of 15).
- **Say whose figure it is:** T3 says which utilities are counted; T6 says which chargers.
- **A century baseline reads as stacked to the trade:** none is used.
- **Capacity, net-metered and GW lose the outsider:** T11 says "batteries in service" and gives GW beside each state; no other post uses capacity.

**The faults of rounds Y42 to Y65 were applied before writing:**
- **The span in the title:** every candidate names its year or its span in its first sentence.
- **A ratio gives both amounts:** every candidate.
- **No note to the record in a post.**
- **Readers fill in causes; give none the table lacks:** no post gives a cause.
- **A season against another season is not growth:** every comparison is the same months, or the same year's end, of two years.

**Faults a reader is likely to name, checked first and written into the posts:**
- **T1:** a mild winter lowers a year; the population's growth given.
- **T3:** major event days counted; the utilities left out and the customers counted.
- **T4:** rooftop solar left out; exports; 2026 preliminary.
- **T6:** a location is a site, not a plug; home chargers not counted.
- **T7:** a state's own plants, including exports; 2024 the newest year.
- **T8:** 2024 partly estimated; the world's totals beside.
- **T10:** surveys and models; the economies held each year.
- **T11:** nameplate power; home batteries not in it.
- **T12:** modelled; the brackets combined; Puerto Rico given apart.
