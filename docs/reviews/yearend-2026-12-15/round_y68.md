# Round Y68: nine readers on Part BR's candidates (chain 920, session 25001, 17 December 2026, about 05:20 UTC)

**No candidate survives R0: the outsider of draw 1 stopped for none. Four meet the trade rule (every professional stops in at least two draws, at least two pass it on), and each is kept for the trade after its faults were checked against the tables:**
- **Y69 (T8, q1358):** from 2014 to 2024 China added 4,375 TWh of yearly generation, about all the US generated in 2024 (4,393 TWh). Every investor and every engineer stopped; five passed it on.
- **Y70 (T11, q1344):** American homes bought only 16 TWh more electricity than businesses in 2025, the smallest gap in any year since 2001, the first year held. Every professional stopped; four passed it on.
- **Y71 (T3, q1341), mended:** 15 of the 53 grid operators EIA has reported every year since 2019 had a day in 2026 at least 1% busier than any day of 2019 to 2025; the lower 48 as a whole did not set one. Every professional stopped; three passed it on.
- **Y72 (T4, q1345), mended:** factories paid 10 cents or more a kilowatt-hour in 17 states and DC from January to September 2026, against 11 and DC in 2025 and 9 states in 2019, in dollars as paid. (The batch said "18 states": its count takes DC with the states, and the kept finding says so.) Every investor and two engineers stopped; three passed it on.

**Setup.**
- The round was registered in `preregistered_y68.md` before any reader answered, with the rules of round Y28 restated. The batch is `batch68.md`.
- Every answer is kept word for word in `answers/y68_d<draw>_<persona>.md` (`runs/c920/save_y68.py`). The tally is `runs/c920/tally_y68.py` (`runs/c920/tally_y68.out`).
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q1343 states selling a tenth more than 2019 | Y Y n | Y Y Y | n Y n | 1 | none | 1 | dies |
| T2 | control: Thanksgiving | Y Y n | Y n n | Y Y Y | 4 | none | 3 | survives |
| T3 | q1341 grid operators' record days | Y Y Y | Y Y Y | n n n | 3 | every outsider | 0 | dies |
| T4 | q1345 factories at 10 cents | Y Y Y | Y Y n | n n n | 3 | none | 0 | dies |
| T5 | negative control: eleven weeks | n n n | n n n | Y Y Y | 3 | every investor, every engineer | 0 | dies |
| T6 | q1355 Brent under 65 dollars | Y n n | n n n | n n n | 0 | none | 0 | dies |
| T7 | q1351 homes on net metering | n n n | n n n | n n n | 0 | none | 0 | dies |
| T8 | q1358 countries whose power grew by half | Y Y Y | Y Y Y | n n n | 5 | none | 0 | dies |
| T9 | control: the queue | n Y Y | n n n | Y Y Y | 0 | the outsider of draw 3 | 2 | dies |
| T10 | q1357 wind and solar a quarter, by country | n n n | n n n | n n n | 0 | none | 0 | dies |
| T11 | q1344 businesses closing on homes | Y Y Y | Y Y Y | n n n | 4 | none | 0 | dies |
| T12 | q1346 homes buying electricity | n n n | n n n | n n n | 0 | none | 0 | dies |

**The round is valid.** Thanksgiving passes R4 in 3 draws of 3, and the negative control in none.

**The trade rule:** T8 (I YYY, E YYY, 5 pass-ons), T11 (I YYY, E YYY, 4), T3 (I YYY, E YYY, 3) and T4 (I YYY, E YYn, 3) meet it. T1 has every engineer and two investors stopping but one pass-on.

## The faults the readers named, checked

The checks are in `runs/c920/faults_y68.py` (`faults_y68.out`), with the csv module against the tables. Every figure a kept finding gives is in both routes (661 figures, 0 differ).

### T8: "the data ends in 2024" (two investors, every engineer in passing)

Right: EIA's international statistics end in 2024, and the kept finding says so in its first sentence.

### T8: "one country's increment against another's total is built to impress" (the engineer of draw 3)

Partly right. The kept finding gives both runs. China, TWh: 5,786 (2014), 5,821, 6,145, 6,656, 7,085, 7,446, 7,726, 8,321, 8,665, 9,483, 10,162 (2024). The US: 4,105, 4,093, 4,096, 4,059, 4,211, 4,166, 4,051, 4,159, 4,292, 4,257, 4,393; it added 288 TWh over the ten years. The comparison stays, beside the two runs.

### T8: "Burma's and Turkmenistan's figures are shaky" (the engineer of draw 1)

They are EIA's figures as published; the kept finding leads with China and the US and names the 14 only in its numbers.

### T11: "2020's gap is the pandemic, so the run looks more dramatic than it is" (every investor, two engineers)

Right about 2020, and the whole-year run answers it. The gap between homes' and businesses' electricity, whole years, TWh: 119 (2001), 161, 77, 62, 84, 52, 56, 45, 58, 116 (2010), 95, 47, 58, 55, 43, 44, 26 (2017), 87, 79 (2019), 177 (2020), 142, 118, 42, 32, 16 (2025). 2025's 16 TWh is the smallest of the 25 years; before 2020 the smallest was 2017's 26. The narrowing is not only the return from 2020.

### T11: "homes' use swings with the weather" (two engineers)

Right; the run of 25 years shows the swings (2010's 116 against 2009's 58). The kept finding gives the run and gives no cause.

### T11: "data centres are classified inconsistently, some as industrial; the post does not say what drives it" (every investor, two engineers)

Right, and the table cannot say: EIA's commercial class has no split by kind of business. The kept finding names the class (shops, offices, schools, hospitals and data centres, factories apart) and gives no cause.

### T11: "49 states against 51" (the engineer of draw 3)

Colorado and New Mexico lack residential months of 2026; the kept finding leads with the national whole years, which are complete.

### T3: "daily energy is not the peak hour that capacity turns on" (every investor of draws 1 and 3, every engineer)

Right, and checked. In EIA-930's hourly demand table, 17 of the 53 operators had an hour in 2026 above every hour of 2019 to 2025; 12 of the 20 with a record day also had a record hour (ERCOT, MISO and the Southwest Power Pool among them). The hourly table holds faulty hours: PJM's highest hour of 2019 to 2025 in it is 27.5% above its highest of 2026, though its busiest day of 2026 beat every day by 2.3%. A day's total dilutes one wrong hour, so the kept finding counts days and says "the busiest day, the total over the day" in its first words.

### T3: "several records are under 1% and within the noise; Homestead and Tallahassee pad the count" (every engineer, the investor of draw 2)

Right. Five of the 20 beat their old busiest day by less than 1% (the California ISO, Gainesville, Los Angeles's Department of Water and Power, the Southwest Power Pool and Tallahassee). The kept finding counts the 15 that beat it by 1% or more: Arizona Public Service, Duke Energy Progress East, Duke Energy Florida, El Paso Electric, ERCOT, Florida Power and Light, Homestead, MISO, NV Energy, PacifiCorp East, PJM, Public Service of New Mexico, Public Service of Colorado, Santee Cooper and the Salt River Project. A filter for one-day spikes (a day 10% above both neighbours) was tried and dropped: it also strikes real cold days, Florida's 1 February among them.

### T3: "December is not over" (the investor of draw 2)

Right; the span is to 13 December, the newest day held, and a later day can only add records.

### T4: "a fixed 10-cent line over seven years of inflation mostly measures inflation" (every engineer, every investor)

Partly right. The prices are in dollars as paid, and no price index is held to take inflation out (as for Y64). The run shows when the count moved: states at 10 cents or more (DC counted), January to September, 9 (2019), 9, 8, 10, 12, 10, 12 (2025), 18 (2026). Two thirds of the rise in the count (6 of 9) came in the last year, and the country's average went from 8.54 cents in 2025 to 9.14 in 2026 (+7.0%). The kept finding leads with 2026 against 2025 and gives the run.

### T4: "most of the new states are in PJM" (two investors)

The post gave no cause, and the kept finding gives none.

### T1: "2026's months are preliminary and the weather is not taken out" (every engineer)

Right; T1 is dead on the pass-on (one).

### T6: "counting days under 65 dollars buries the real news, an average 38% higher" (every professional)

Right: 96.36 dollars against 69.59, +38.5%. T6 is dead.

### T7: "California's newer net-billing customers may not be counted; the data ends in 2024" (every engineer, two investors)

Right that the table cannot say which tariff each home is on. T7 is dead.

### T12: "accounts, not homes" (every investor, the outsider of draw 3)

Said in the post. T12 is dead.

### T3 and T11 for the outsider

Every outsider wrote "cannot say" for T3 ("grid operators", "million MWh") and none stopped for T11 ("the TWh numbers lost me"). Both are kept for the trade only.

## Lessons for round Y69

- **The professionals stop for a contrast of scale (China's ten-year rise against the whole US) and for a line about to be crossed (businesses against homes).**
- **A count at a fixed price line is read as inflation:** give the run, so a one-year jump shows.
- **"Busiest day" is read as peak hour:** say "the total over the day" in the first words, or count hours from a table without faulty hours.
- **A list of names from small and large alike is read as padded:** count with a margin (1% or more) and lead with the large.
- **The outsider stopped for no candidate:** a state named (Ohio in T1) drew one stop and no pass-on; TWh, MWh and grid operators lost every outsider.
- **A count of days at a price line buries the average:** lead with the average when it moved most.
