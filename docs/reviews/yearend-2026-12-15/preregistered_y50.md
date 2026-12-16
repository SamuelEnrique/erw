# Round Y50, registered before any reader answers (chain 920, session 25001, 16 December 2026, about 22:15 UTC)

The batch is `batch50.md`, twelve posts. Nine come from Part AZ's answers (`docs/state/c920/questions_az.md`, `answers/q981` to `q1000`). Every post is dated between 17 and 31 December 2026, and every candidate names its span in its first sentence, the title (round Y48's ruling).
- Three are about money and oil and gas at home (T1 federal revenue, T7 refineries, T12 the basins).
- Two are about trade and supply abroad (T3 the EU's crude, T8 Canada's gas).
- Three are about the year's weather and air (T4 carbon dioxide, T6 wildfires, T10 disasters declared).
- One is about coal in Germany (T11).

**Every claim of the batch was checked, words as well as figures** (`runs/c920/check_batch50.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included). Beyond the figures the answers already carry, the checks cover:
- "$4.2 billion arrived in July alone": the largest bonus month (T1);
- the leader of every half-year from 2023 to 2026 (T3), mended before any reader: a first draft said Norway led in the first half of 2024, and the count gave the US;
- "the least since 2011" and "the most of the 65 years compared" (T4);
- "the highest since 2005" from each year 2006 to 2025 (T7);
- "only 2020 and 2024 had more" (T10);
- "less than half of 2015's" (T11).

Rounding is half up throughout.

**Faults found before any reader, and mended in both routes (route 2 first):**
- **A code read as missing.** pandas reads Namibia's partner code, `NA`, as a missing value. Route 1 keeps it as the csv module does (q991).
- **The newest month held.**
  - The EU27 crude total ends in June 2026, so q991 is January to June.
  - NOAA's storm events end on 1 July, so q984 is January to June.
- **Extended for the batch:** q988's bonuses by month and by place, and its royalties; q991's US and Norway each half-year, 2023 to 2026. Route 2 was extended first: 1,100 figures, 0 differ.
- **Refused as asked:** q987 (`rrc_lease_production_monthly` holds Martin County alone).
- **In part:** q982 (fires of 1,000 acres or more), q984, q986 (EIA's estimates), q988 (federal land and offshore, the four oil and gas commodities), q990 (two lines held), q991, q995 (generation, not use), q997 (turbines confirmed so far), q998 (18 members), q1000 (a simple mean).

**The faults of rounds Y42 to Y49 were applied before writing:**
- **The span in the title:** every candidate.
- **A ratio gives both amounts:** T1, T3, T4, T6, T7, T10 and T11.
- **What replaced what:** T1 names the bonuses, the month and the state; T11 gives hard coal beside lignite; T3 names who sent less.
- **An extreme beside the typical:** T7 July beside the average; T4 2024's rise beside 2026's.
- **No cause the table does not hold:** none is given for the July bonuses, the fires or the rise in declarations.

**Faults a reader is likely to name, checked first and written into the posts:**
- **q988:** federal land and offshore only, not Native American land. Bonuses are paid once, when a lease is won.
- **q991:** crude only, in tonnes, from outside the EU; January to June.
- **q981:** a monthly mean at one station; the rise is year on year.
- **q982:** large fires only, by the day each was found.
- **q1000:** utilization of operable capacity, a simple mean of months.
- **q989:** marketable production.
- **q983:** each disaster number counted once, every kind together.
- **q992:** net generation by SMARD's sources.
- **q986:** EIA's model estimates, not reported output.

**Not sent:**
- q984 (tornado records, an ordinary year);
- q985 (gasoline, 1% less);
- q987 (refused);
- q990 (two pipelines, small changes);
- q993 (Sweden's nuclear, tenth least);
- q994 and q995 (records of under 3%);
- q996 (an index, hard to picture);
- q997 (turbines, still being confirmed);
- q998 (18 members, Greece the odd one);
- q999 (Canada's nuclear, 3% less).

**The readers.** Nine fresh readers in three draws of three. Each takes one of the three personas of rounds Y8 to Y49 (investor, engineer, outsider), word for word, with `batch49.md` changed to `batch50.md` (`runs/c920/y50_<persona>.txt`). Each reads only `batch50.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q988, federal oil and gas revenue.
  - T3: q991, the EU's crude from the US.
  - T4: q981, carbon dioxide at Mauna Loa.
  - T6: q982, wildfire acres.
  - T7: q1000, refinery utilization.
  - T8: q989, Canada's gas.
  - T10: q983, disasters declared.
  - T11: q992, Germany's lignite.
  - T12: q986, gas by basin.
- **Positive controls**, word for word as in rounds Y8 to Y49: T2 (Thanksgiving) and T9 (the queue).
- **Negative control:** T5 (eleven weeks).

**The rules, unchanged from round Y29.**
- **R0:** every reader of draw 1 stops, and none writes "cannot say".
- **R4:** the draws in which the outsider stops and nobody writes "cannot say".
- **Valid round:** Thanksgiving passes R4 in at least 2 of 3 draws, and the negative control in at most 1.
- **Kept:**
  - A candidate that survives R0 is kept for every reader.
  - Failing that, a candidate is kept for the trade when every professional stops in at least two draws and at least two pass it on.
  - R4 alone keeps nothing (rounds Y35 to Y49).
- Every fault a reader names is checked against the tables before anything is kept.
