# Round Y60, registered before any reader answers (chain 920, session 25001, 17 December 2026, about 02:18 UTC)

The batch is `batch60.md`, twelve posts. Nine come from Part BJ's answers (`docs/state/c920/questions_bj.md`, `answers/q1181` to `q1200`). Every post is dated between 17 and 31 December 2026, and every candidate names its year or its span in its first sentence (round Y48's ruling).
- Two are about winter and the home (T1 meters still read by hand, T3 last December's cold).
- Four are about plants and fuel (T6 the gas used to move gas, T8 coal and gas plants, how hard each ran, T10 the cost of running nuclear and gas turbine plants, T12 California's coal).
- Three are abroad (T4 Britain's batteries against its pumped storage, T7 electricity for everyone, T11 the EU's solar added in 2024).

**Every claim of the batch was checked, words as well as figures** (`runs/c920/check_batch60.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included). Beyond the figures the answers carry, the checks cover:
- "fell every year of the eleven held" (T1), each year from 2016 to 2025 against the one before;
- "the coldest of the seven held" (T3), each grid's rank, and the seven Decembers held;
- "the first year of the 30 held" (T4), the first year the batteries' output passed pumped storage's, from every year held; "its least of the 30 years";
- "passed 1 trillion in 2019 and rose in all but one year since" (T6), each year from 2020 to 2025 against the one before;
- "the most since 2021" (T8), 2021 above 2025 and 2022 to 2024 below it;
- "the least of the 11 years held" (T10), the gas turbines' running cost each year;
- "a quarter of it" (T11), 26%;
- "the least of the 17 years held" (T12), from every year held.

Rounding is half up throughout.

**Both routes were written before any post** (1,191 figures, 0 differ; route 2 written and committed first; q1185's battery figures added to both routes before the batch).

**Faults found before any reader:**
- **Uranium (q1191) is dead already**: q456 (the second quarter of 2026 against a year before) was sent and died, small against the 46.9 million pounds reactor owners buy. Not sent. The table holds production from the second quarter of 2025 only, so the first halves before 2025 are refused by name.
- **France's power to Britain (q1200) is kept already**: Y7 (q508). Not sent.
- **The tested heat rates (q1182) are from Table 8.2, a second table** (the named table holds heat rates by fuel only): answered from both; not sent (a peaker's thirst against a combined-cycle plant's has barely moved in ten years).
- **Texas only (q1189), no population (q1196), no split by customer (q1199), 2024 the newest (q1192)**: answered in part. T7 counts countries, not people, and says no world figure is held.
- **The meters (T1) are meters, not homes**, and EIA renamed the standard meters' heading in 2020; the post says so. The fall from 12.5 million in 2023 to 6.3 million in 2024 is half in one year: the post claims only that it fell every year.
- **Five airports stand for each grid's area (T3)**; December's mean is over the hours held (ISO-NE's December 2025 holds 699 of 744). The coldest hour is MISO's weighted mean, not one town's reading.
- **Behind-the-meter batteries are not counted (T4)**; DUKES's table 5.16 gives grid-scale batteries only.
- **Pipeline and distribution use (T6)** is gas burned in compressors and used in distribution, as EIA counts it; no cause is given for its rise.
- **The costs (T10) are dollars as paid**, of the major investor-owned utilities only; the post says both.
- **Eurostat's additions (T11) are net**: a year's capacity less the year before's.

**Round Y59's lessons, applied before writing:**
- **A trend a few points cannot carry:** T8 claims no trend, only 2025 against 2024 and 2021.
- **What a group counts:** T6 names pipeline and distribution use; T10 names the investor-owned utilities.

**The faults of rounds Y42 to Y58 were applied before writing:**
- **The span in the title:** every candidate names its year or its span in its first sentence.
- **A ratio gives both amounts:** T1, T4, T6, T7, T8, T10, T11 and T12.
- **A fall is named as a fall:** T1 "fell every year", T10 "8% less", T12 "80% less".
- **Prices in nominal dollars:** T10 says "in dollars as paid".
- **No cause the table does not hold:** none is given for the meters' change, the cold, the batteries' rise, the gas used to move gas, coal running harder, or California's coal.
- **Checked against the kept findings' bodies as well as their titles** (round Y51's lesson):
  - q113 (smart meters, the share with one) failed the panel; T1 is the meters still read by hand.
  - M4 (q214) is America's batteries against its pumped storage in MW; T4 is Britain's, in electricity given back.
  - Y47 (q1113) is America's pumped storage proposed; T4 is Britain's running.
  - Y55 (q1161) is Texas's winter peak; T3 is the cold itself, by grid.
  - Y52 (q1141) is heating oil; T6 is gas.

**Faults a reader is likely to name, checked first and written into the posts:**
- **T1:** meters, not homes; the heading renamed in 2020.
- **T3:** five airports a grid, weighted; December's mean over the hours held.
- **T4:** grid-scale batteries only; the first year of the 30.
- **T6:** pipeline and distribution use, as EIA counts it.
- **T7:** countries and territories, not people; no world figure.
- **T8:** capacity factors, the energy made over what could be made.
- **T10:** investor-owned utilities; dollars as paid; fuel apart and with fuel.
- **T11:** net additions.
- **T12:** in-state and imported electricity, by fuel.

**Not sent:**
- q1191 and q1200 (above); q1182 (above); q1189, q1192, q1199 (answered in part);
- q1187 (efficiency programs: 2024's costs far above the years around it, as reported), q1188 (housing permits: not energy), q1193 (surface mines against underground: little moves against the mines' count, kept nowhere yet but weaker than T8), q1194 (refused), q1198 (Mauritius: small).

**The readers.** Nine fresh readers in three draws of three. Each takes one of the three personas of rounds Y8 to Y59 (investor, engineer, outsider), word for word, with `batch59.md` changed to `batch60.md` (`runs/c920/y60_<persona>.txt`). Each reads only `batch60.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q1186, meters still read by hand.
  - T3: q1181, December 2025's cold by grid.
  - T4: q1185, Britain's batteries against its pumped storage.
  - T6: q1195, the gas used to move gas.
  - T7: q1196, electricity for everyone.
  - T8: q1183, coal and combined-cycle gas, how hard each ran.
  - T10: q1184, the cost of running nuclear and gas turbine plants.
  - T11: q1197, the EU's solar added in 2024.
  - T12: q1190, California's coal.
- **Positive controls**, word for word as in rounds Y8 to Y59: T2 (Thanksgiving) and T9 (the queue).
- **Negative control:** T5 (eleven weeks).

**The rules, unchanged from round Y29.**
- **R0:** every reader of draw 1 stops, and none writes "cannot say".
- **R4:** the draws in which the outsider stops and nobody writes "cannot say".
- **Valid round:** Thanksgiving passes R4 in at least 2 of 3 draws, and the negative control in at most 1.
- **Kept:**
  - A candidate that survives R0 is kept for every reader.
  - Failing that, a candidate is kept for the trade when every professional stops in at least two draws and at least two pass it on.
  - R4 alone keeps nothing (rounds Y35 to Y59).
- Every fault a reader names is checked against the tables before anything is kept.
