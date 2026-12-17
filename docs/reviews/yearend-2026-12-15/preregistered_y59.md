# Round Y59, registered before any reader answers (chain 920, session 25001, 17 December 2026, about 02:10 UTC)

The batch is `batch59.md`, twelve posts. Nine come from Part BI's answers (`docs/state/c920/questions_bi.md`, `answers/q1161` to `q1180`). Every post is dated between 17 and 31 December 2026, and every candidate names its year or its span in its first sentence (round Y48's ruling).
- Four are about winter and the home (T3 Canada's gas by month, T4 British homes' gas, T6 Texas's winter peak against its summer peak, T12 demand response).
- Two are about the grid's makings (T8 coal mines, T10 hydropower relicensing).
- One is about rooftops (T11 net-metered solar, homes against businesses).
- Two are abroad (T1 the UK's CO2 a kWh, T7 the EU's import dependency).

**Every claim of the batch was checked, words as well as figures** (`runs/c920/check_batch59.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included). Beyond the figures the answers carry, the checks cover:
- "the cleanest of the 30 years held" and "fallen four years running, from 200 grams in 2021" (T1), each year from 2021 to 2025 against the one before, and 2021 above 2020;
- "every region fell by a third or more" (T4), each of the eleven regions;
- "the seven largest grid operators" and "none of the 33 grid years" (T6), from every grid year held;
- "the least of the 27" and "the most" (T7);
- "two in three are gone" (T8), from 1,512 and 524;
- "the most of the 11 years held" (T12), from every year held;
- "homes now hold 68%" (T11), from the businesses' share.

Rounding is half up throughout.

**Both routes were written before any post** (1,094 figures, 0 differ; route 2 written first).

**Faults found before any reader:**
- **California's curtailment (q1163) is kept already**, twice: Y12 (q561) and Y39 (q895). Not sent, though it was the strongest of Part BI.
- **Dynamic pricing (q1166) is kept already**: T2 (q348, one American home in nine on a price that changes with the time of day). Not sent.
- **The demand table holds each season's highest hour, not each day's use (q1161)**: answered in part. T6 speaks of the highest hour.
- **The power sector's coal price begins in 2001 (q1173)**: answered in part; not sent (a ton of coal is not a like amount of energy from basin to basin).
- **Kenya's year to June 2023 is not held (q1178), nor Fiji's fuels (q1179), nor Liechtenstein's solar (q1180)**: answered in part; not sent.
- **From 2015 DESNZ gives Scotland and Great Britain with the gas it cannot place (T4)**; the post says so. Weather corrected, as DESNZ gives it.
- **The relicensing wait counts from the application (T10)**: the years of study before it (from the notice of intent) are not counted, and the post says so.
- **T6's winter is December to February**: the year 2026's winter is December 2025 to February 2026.
- **Canada's figures are pipeline exports to the US only (T3)**: LNG is a separate entity in the table and is not counted.

**Round Y58's lessons, applied before writing:**
- **A total that looks like one credit or one kind:** no post adds unlike things; T11 gives homes and businesses each with their own amount.
- **Prices in nominal dollars:** no post gives a price.
- **Counts that follow a calendar:** T10 gives the waits by the year issued; T3 a day's average, so months of 28 and 31 days compare.
- **A group's members:** T11 names the business sectors; T7 counts all products.

**The faults of rounds Y42 to Y57 were applied before writing:**
- **The span in the title:** every candidate names its year or its span in its first sentence.
- **A ratio gives both amounts:** T1, T3, T4, T6, T7, T8, T11 and T12.
- **A fall is named as a fall:** T1 "less", T4 "less", T8 "are gone", T12 "less than in 2015".
- **No cause the table does not hold:** none is given for the UK's falling CO2, the gas per home, Texas's winter peak, the Dutch and Polish rise in imports, or the closing mines.
- **Checked against the kept findings' bodies as well as their titles** (round Y51's lesson):
  - Y7 (q508) is France's power to Britain; T1 is the UK's CO2 a kWh.
  - Y20 (q684) is Canada's electricity to the US; T3 is its gas.
  - Y19 (q663) is California's peak, and Y54 (q1155) Texas's average demand; T6 is Texas's winter against its summer highest hour.
  - q217 asked coal exports (dead); T8 is mines and what they dug.
  - Y3 (q471) is the utilities' forecast peaks; T12 is what they can cut from the peak.
  - X3 (q431) and Y25 (q735) are the wait to connect; T10 is the wait for a hydropower licence.

**Faults a reader is likely to name, checked first and written into the posts:**
- **T1:** the UK, Northern Ireland included; 2025 provisional.
- **T3:** pipeline only; a day's average.
- **T4:** per domestic meter, weather corrected; the unplaced gas from 2015.
- **T6:** the highest hour, not the day; ISO-NE's summer of 2025 is not held, hence 33 grid years, not 35.
- **T7:** all products; imported fuel burned at home counts as imported.
- **T8:** preparation plants left out.
- **T10:** from the application, not the notice of intent.
- **T11:** net metering only; businesses are the commercial and industrial sectors.
- **T12:** potential and actual savings, every sector; a grid operator's own programs are not here.

**Not sent:**
- q1163 and q1166 (kept already, above); q1173, q1178, q1179 and q1180 (answered in part, above);
- q1162 (when wind and sun run hardest is what they always do), q1164 (Alaska's gateway does not cover all of Alaska, and ends in 2021), q1169 (Tracking the Sun holds 22 states in 2010 and 15 in 2024: unlike sets), q1171 (LNG peak-shaving at a third of 1983's: little moves), q1175 (transit's battery electricity blank from 2024 where zero before).

**The readers.** Nine fresh readers in three draws of three. Each takes one of the three personas of rounds Y8 to Y58 (investor, engineer, outsider), word for word, with `batch58.md` changed to `batch59.md` (`runs/c920/y59_<persona>.txt`). Each reads only `batch59.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q1176, the UK's CO2 a kWh.
  - T3: q1165, Canada's pipeline gas to the US by month.
  - T4: q1170, British homes' gas, 2005 against 2024.
  - T6: q1161, Texas's winter peak against its summer peak.
  - T7: q1177, the EU's import dependency.
  - T8: q1172, America's coal mines.
  - T10: q1174, hydropower relicensing waits.
  - T11: q1168, net-metered solar, homes against businesses.
  - T12: q1167, demand response.
- **Positive controls**, word for word as in rounds Y8 to Y58: T2 (Thanksgiving) and T9 (the queue).
- **Negative control:** T5 (eleven weeks).

**The rules, unchanged from round Y29.**
- **R0:** every reader of draw 1 stops, and none writes "cannot say".
- **R4:** the draws in which the outsider stops and nobody writes "cannot say".
- **Valid round:** Thanksgiving passes R4 in at least 2 of 3 draws, and the negative control in at most 1.
- **Kept:**
  - A candidate that survives R0 is kept for every reader.
  - Failing that, a candidate is kept for the trade when every professional stops in at least two draws and at least two pass it on.
  - R4 alone keeps nothing (rounds Y35 to Y58).
- Every fault a reader names is checked against the tables before anything is kept.
