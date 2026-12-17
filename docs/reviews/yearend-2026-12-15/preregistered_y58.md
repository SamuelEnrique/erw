# Round Y58, registered before any reader answers (chain 920, session 25001, 17 December 2026, about 01:40 UTC)

The batch is `batch58.md`, twelve posts. Nine come from Part BH's answers (`docs/state/c920/questions_bh.md`, `answers/q1141` to `q1160`). Every post is dated between 17 and 31 December 2026, and every candidate names its span or its list's year in its first sentence (round Y48's ruling).
- Four are about winter and the home (T1 energy tax credits, T3 billion-dollar winter storms, T6 heating oil and propane prices, T12 offshore incidents by month).
- Three are about fuels and demand (T8 uranium loaded and its price, T10 renewable natural gas, T11 grid demand against 2019).
- Two are abroad (T4 Norway's reservoirs, T7 the Faroe Islands' electricity sold to fish farming).

**Every claim of the batch was checked, words as well as figures** (`runs/c920/check_batch58.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included). Beyond the figures the answers carry, the checks cover:
- "usually reach their highest in October" (T4): the median and the most common week of each year's highest, 1995 to 2025, both in weeks 40 to 44;
- "the most of any week since 2012" and the high before, November 2022 (T6), from every week held;
- propane's 11% (T6), from its two prices;
- "every year since 2021" (T7), each year from 2021 to 2025;
- "the dearest of those years" and "the least of the 23 years held" (T8);
- SPP "next" (T11), the second of the seven by growth;
- "the busiest" and "the quietest" (T12), per day, with each month's days over the years held.

Rounding is half up throughout.

**Both routes were extended for the posts before the batch** (575 figures, 0 differ): the US heating oil price of every week held, its rank and the high before 2026.

**Faults found before any reader:**
- **Eurostat counts charging points, not power (q1146)**: answered in points, and Germany is held to 2024 only. Not sent.
- **The uranium table holds origin as US or foreign, not by country (q1147)**: Russia is refused by name. T8 leads with what the table holds: uranium loaded, and the price.
- **The gas balance holds no sector (q1144)**: homes against power plants are refused by name. Not sent.
- **The drilling table holds rigs, not wells (q1148)**: refused by name.
- **BSEE's incidents lack 2019 (T12)**: the post names the years held, and gives a rate a day so that months of 28 and 31 days compare.
- **Renewable natural gas is counted in ethanol-equivalent gallons (T10)**, as EPA counts it, and only as vehicle fuel under the standard; the post says so. 2026 is the year to date and is not called a year.
- **Norway's highest of 2026 came in its first week (T4)**: the lakes fell and never rose above it. The post compares the same weeks of every year, and the week itself.
- **The disasters' costs (T3) are at today's prices**, as NCEI adjusts them; the post says so. Each is counted in the month it began.

**Round Y57's lessons, applied before writing:**
- **A ratio that looks like a known ratio:** none is given; T1 gives each credit's amount a return, T7 two shares of the same total.
- **What a thing always does is not a finding:** no candidate leads with a thing's nature (batteries charging, lakes filling); T4 leads with 2026 against every year.
- **A record share against a falling partner:** T7's two groups are both shown with their own amounts, and the fish farms' use is given against its own past.
- **One figure for two things:** checked: no two figures of a post round to the same number for different things.
- **Counts from two kinds of source:** T12 is one source, BSEE's statistics, over the years held.

**The faults of rounds Y42 to Y56 were applied before writing:**
- **The span in the title:** every candidate names its year, its weeks or its months in its first sentence.
- **A ratio gives both amounts:** T1, T4, T6, T7, T8, T10 and T11.
- **A fall is named as a fall:** T8 "the least", T11 "used less".
- **No cause the table does not hold:** none is given for the heating oil price, Norway's lakes, the uranium or Texas's demand.
- **Checked against the kept findings' bodies as well as their titles** (round Y51's lesson):
  - q90 asked whether heating oil and propane were dearer last winter; T6 is the newest week, every state and every week since 2012.
  - q342 asked how full Norway's lakes were going into winter 2025; T4 is 2026 against every year's same weeks.
  - q362 asked how many billion-dollar disasters in a year; T3 is winter's, by month.
  - q377 asked how many Americans claimed an energy credit; T1 is the two credits of 2023.
  - q351 asked the share of uranium from American mines; T8 is the uranium loaded and the price.
  - q409 asked biodiesel and renewable diesel; T10 is renewable natural gas.
  - q677 asked the most growth in one year; T11 is 2025 against 2019.
  - q588 asked the Faroe Islands' wind and water; T7 is who buys the electricity.
  - q371 asked fires, injuries and spills in a year; T12 is the months of the year.
- **What things do, not their status or printed name** (round Y54's lesson): T7 names the fish farming group by what Statistics Faroe Islands puts in it.

**Faults a reader is likely to name, checked first and written into the posts:**
- **T1:** returns, not households; dollars as filed.
- **T3:** today's prices; the month each began.
- **T4:** the same weeks of every year.
- **T6:** the newest week held is October's, not December's.
- **T7:** the group's members.
- **T8:** origin by US or foreign only.
- **T10:** ethanol-equivalent gallons; vehicle fuel only.
- **T11:** average demand; the seven operators' areas, not every utility.
- **T12:** 2019 not held; incidents of every kind.

**Not sent:**
- q1144, q1146, q1147 in the form asked, q1148 (faults, above);
- q1150 (few contracts a region since 2023, two dollar years), q1151 (Nadine's length is a record of 2012, not of now), q1153 (findings by count, not weight), q1154 (DOE's reports join disturbances with calls on supply), q1157 (Åland's imports, a small island), q1158 (Luxembourg's sources), q1159 (Tajikistan's output, rounded by the agency to 0.1 TWh), q1160 (few countries before 2022, zeros that are not use).

**The readers.** Nine fresh readers in three draws of three. Each takes one of the three personas of rounds Y8 to Y57 (investor, engineer, outsider), word for word, with `batch57.md` changed to `batch58.md` (`runs/c920/y58_<persona>.txt`). Each reads only `batch58.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q1145, the energy tax credits of 2023.
  - T3: q1143, billion-dollar winter storms and freezes by month.
  - T4: q1142, Norway's reservoirs that never filled.
  - T6: q1141, heating oil and propane prices.
  - T7: q1156, the Faroe Islands' fish farming against homes.
  - T8: q1147, uranium loaded and its price.
  - T10: q1149, renewable natural gas in vehicle fuel.
  - T11: q1155, grid demand against 2019.
  - T12: q1152, offshore incidents by month.
- **Positive controls**, word for word as in rounds Y8 to Y57: T2 (Thanksgiving) and T9 (the queue).
- **Negative control:** T5 (eleven weeks).

**The rules, unchanged from round Y29.**
- **R0:** every reader of draw 1 stops, and none writes "cannot say".
- **R4:** the draws in which the outsider stops and nobody writes "cannot say".
- **Valid round:** Thanksgiving passes R4 in at least 2 of 3 draws, and the negative control in at most 1.
- **Kept:**
  - A candidate that survives R0 is kept for every reader.
  - Failing that, a candidate is kept for the trade when every professional stops in at least two draws and at least two pass it on.
  - R4 alone keeps nothing (rounds Y35 to Y57).
- Every fault a reader names is checked against the tables before anything is kept.
