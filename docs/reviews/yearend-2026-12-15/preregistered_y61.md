# Round Y61, registered before any reader answers (chain 920, session 25001, 17 December 2026, about 02:41 UTC)

The batch is `batch61.md`, twelve posts. Nine come from Part BK's answers (`docs/state/c920/questions_bk.md`, `answers/q1201` to `q1220`). Every post is dated between 17 and 31 December 2026, and every candidate names its year or its span in its first sentence (round Y48's ruling).
- One is about winter and the plants (T1 the month America's power plants burned the most gas).
- Two are about fuel and federal power at home (T7 what the West's federal dams sold, T12 the state where wind ran hardest).
- Six are abroad or the world's (T3 the world's lithium, T4 France's island grids, T6 the EU's coal, T8 Belgium's sun, T10 Austria's hydropower, T11 the fuel Britain's power stations burned).

**Every claim of the batch was checked, words as well as figures** (`runs/c920/check_batch61.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included). Beyond the figures the answers carry, the checks cover:
- "August and September came next; January was fifth, the most of the cold months" (T1), every month's rank;
- "held 2024 and 2025 only" (T3), the years held;
- "the most of the nine, the largest rise of the eight held for both years", "French Guiana led in 2018" (T4), from every grid;
- "the first year held", "peaked in FY 2011", "lowest in FY 2022" (T7), from every fiscal year held;
- "has risen every year since 2021" (T8), each year from 2022 to 2025 against the one before, and 2021 below 2020;
- "more than doubled", "grew faster" (T10), the two ratios;
- "the most of any year held, from 1996" (T11), the first year and the thirty years held;
- "the 27 states with ten plants or more", "1,210 plants, all placed" (T12).

Rounding is half up throughout.

**Both routes were written before any post** (618 figures, 0 differ; route 2 written and committed first).

**Faults found before any reader:**
- **Two first choices repeat findings that died, and were not sent:**
  - Transport's CO2 against electricity's (q1206, 32 states against 19) repeats q475 (transport 1.80 billion tonnes against power's 1.58 in 2022), dead as "2022 the newest, long known".
  - Wyoming's coal to power plants (q1208, 52.8%) repeats q487 (Wyoming 37% of US coal in 2024), dead when the outsider stopped every draw and no professional did.
  - In their place: T3 the world's lithium (q1214) and T7 WAPA's sales (q1215).
- **Data hosting businesses (q1211) repeat q392** (jobs in data processing and hosting, failed for the trade). Not sent.
- **Britain's batteries in the de-rated capacity (q1205) are refused by name**: DUKES table 5.7 has no battery line.
- **Answered in part:** q1201 (EU homes, 2025 not held), q1202 (CBECS counts buildings, not floor space), q1204 (wood and plant fuel not split from 'other renewables'; T11 says so), q1214 (lithium held for 2024 and 2025 only; T3 compares those two years and says so).
- **T4 is near q619** (Réunion's bioenergy, failed the panel in round Y31). T4 is a different measure: renewables' share across the nine island grids, and the change since 2018. Sent once, with the risk named here.
- **T1 counts every reporting plant's gas**, combined heat and power plants' whole burn included; a month's total depends on its days, so the daily means are given beside.
- **T6 is solid fossil fuels** (hard coal, lignite and their products), gross production, as Eurostat counts it.
- **T7 is fiscal years**, October to September; the table gives no reason for a year's rise or fall, and the post gives none.
- **T10's share is of electricity made**, not used; Austria's imports are apart.
- **T11 is fuel burned, as energy**, not electricity made.
- **T12 is each state's median plant**, Berkeley Lab's plants placed in a state by EIA-923; one year only.

**Round Y60's lessons, applied before writing:**
- **A record needs its measure:** T1 says "the most" of the months of 2025 only; T11 says "the most of any year held, from 1996"; T7 names its peak and its low.
- **A share and a volume can disagree:** T10 gives hydropower's output and its share; T8 gives solar's TWh and its share; T6 gives TWh and the share of each country's power.

**The faults of rounds Y42 to Y59 were applied before writing:**
- **The span in the title:** every candidate names its year or its span in its first sentence.
- **A ratio gives both amounts:** T1, T3, T4, T6, T7, T8, T10, T11 and T12.
- **A fall is named as a fall:** T6 "61% less", T7 "24% less".
- **No cause the table does not hold:** none is given for July's gas, lithium's rise, Réunion's rise, coal's fall, WAPA's sales, Belgium's sun, Austria's share or South Dakota's wind.
- **Checked against the kept findings' bodies as well as their titles** (round Y51's lesson):
  - The wind share by state (Iowa 58.5%, South Dakota 58.2%) is wind's share of a state's electricity; T12 is how hard the plants ran.
  - q653 (Austria a net exporter) is trade; T10 is hydropower's share of what Austria made.
  - q787 (Belgium between Christmas and New Year) is a week's demand; T8 is solar over eight years.
  - q512 (WAPA's prices) died as "not the same kind of price"; T7 is energy sold.
  - The July home bill (line 260 of candidates.md) is homes' bills; T1 is plants' gas.

**Faults a reader is likely to name, checked first and written into the posts:**
- **T1:** every reporting plant, CHP's whole burn; the daily means beside.
- **T3:** USGS's estimate, the world total rounded; 2024 and 2025 only.
- **T4:** renewables named; the Ponant islands have no 2018.
- **T6:** solid fossil fuels named; each country's share given.
- **T7:** fiscal years; no reason given.
- **T8:** gross production; nuclear's share given.
- **T10:** output and share both.
- **T11:** fuel energy; 'other renewables' not split.
- **T12:** the median plant; ten plants or more.
