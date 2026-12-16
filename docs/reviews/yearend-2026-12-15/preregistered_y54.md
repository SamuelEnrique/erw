# Round Y54, registered before any reader answers (chain 920, session 25001, 16 December 2026, about 23:58 UTC)

The batch is `batch54.md`, twelve posts. Nine come from Part BD's answers (`docs/state/c920/questions_bd.md`, `answers/q1061` to `q1080`). Every post is dated between 17 and 31 December 2026, and every candidate names its span or its list's date in its first sentence, the title (round Y48's ruling).
- Four are about America's land and water (T1 Arkansas's drought, T6 the Colorado at Lees Ferry, T7 earthquakes in Texas and Oklahoma, T8 coal mines).
- Three are about what America has built (T10 LNG export terminals, T11 high-voltage lines, T12 hydropower).
- Two are abroad (T3 Canada's electricity sold to the US, T4 Estonia).

**Every claim of the batch was checked, words as well as figures** (`runs/c920/check_batch54.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included). Beyond the figures the answers already carry, the checks cover:
- "fell to 21.9% by early August" (T1): 4 August's map, and the lowest map from 14 April on is July's 21.87%;
- "41.2% more than in 2024" (T3), from the two amounts;
- "76.0% below the most" (T4), from the two amounts;
- "more than California and Oregon together" (T12), from the three amounts;
- "since 2010" (T7): no year before 2010 is held.

Rounding is half up throughout.

**Faults found before any reader** (`runs/c920/faults_bd1.py` to `faults_bd4.py` and their outputs):
- **California's carbon intensity (q1065, the largest fall, 38%) is not sent.** It is EIA's reporting break of 16 December 2025, which the ERW's own record of faults names (`eia930_ciso_generation_break`): EIA's natural gas for California halves from that hour while demand and interchange do not move. The monthly means show it: 172 kg/MWh in December 2025, then 116, 110, 83, 58 and 45 from January to May 2026, against 208 to 139 in 2025.
- **The EU's crude from American fields (q1075, +24.0%) is not sent.** Eurostat's other table of crude imports, by partner in tonnes (`eurostat_crude_imports_monthly`), puts the EU's crude from the United States 1.8% below 2025 from January to August, and its EU total 27% below; the two tables of one publisher disagree, and neither can be preferred from the tables alone.
- **The largest solar state (q1067) is not sent.** The USGS and LBNL database held lists projects to 2025 only (217 of 2025's); EIA's operating generators of October 2026 (`eia860m_operating_generators`) give Texas 35.1 GW of solar against California's 26.0, where the database has the two within 0.2 GW.
- **Coal mines (q1072) were mended in both routes before this batch:** MSHA's active list holds 175 preparation plants beside 430 mines, and the first answer had counted them together as 605 mines.
- **Arkansas (T1) was extended in both routes before this batch:** its every map from 2025, and its highest of each year. 2026's spring drought, 92.71% on 14 April, is the most held since the first map, 30 December 2014; October's 91.32% is second.
- **Canada's sales (T3) agree in direction with EIA's own:** EIA-930's net flows from Canada to US regions, January to July, are 8.6 TWh in 2025 and 11.4 in 2026 (+32%). The two measure different things (StatCan's gross deliveries, EIA's net flows by region) and no EIA figure is used in the post.
- **The earthquake (T7)** is USGS-reviewed, magnitude type ml, 5.7 km deep. 2025's strongest in Texas and Oklahoma was 5.0 near Toyah, Texas; a 5.4 near Whites City, New Mexico, lies outside the two states and is not counted.
- **Refused as asked:** q1062 (no Lake Powell: Flaming Gorge given), q1066 (no states: the grids given), q1070 (no acres or state), q1074 (no destinations: terminals given), q1079 (no oil shale: production other than hydro, wind and the sun given). **In part:** q1080 (output, not use), q1078 (distillate, not diesel alone), q1075 (to August).

**The faults of rounds Y42 to Y53 were applied before writing:**
- **The span in the title:** every candidate; a list's date where the table is one list (T8, T10, T11, T12).
- **A ratio gives both amounts:** T1, T3, T4, T6, T10, T11 and T12.
- **A fall is named as a fall:** T1 "fell to", T3 "a third below", T4 "the least" and "76.0% below", T6 "below".
- **No cause the table does not hold:** none is given for the drought, the river, the earthquake, Canada's sales or Estonia's imports. T4 does not name oil shale, which the table does not hold (the refusal of q1079).
- **Checked against the kept findings' bodies as well as their titles** (round Y51's lesson):
  - q1061, California's grid notices, is not sent: Y19 (q663) kept California's 2026 with no emergency alert.
  - q1066, the batteries added, is not sent: Y16 (q665) kept Texas's battery power against California's.
  - q1074, LNG exports, is not sent: q54 and N4 (q233) told them.
  - q1073, gas in Europe and Japan against America, is not sent: Y32 (q827) kept Europe's and Asia's gas prices.
  - Estonia (q529, Y27) asked whether it makes its own power; T4 is its fuels and imports. q383 (not kept) asked the drought nationally; T1 is one state through the year. q406 (not kept) was the LNG trains; T10 is the terminals.
- **A date from an older dataset** (round Y52's lesson): q1067's database was checked against EIA's newer list (above) and not sent; ORNL's list (T12) is its FY2026 release; HIFLD's lines (T11) carry each line's own source date, and the post says the map, not the year each line was drawn.

**Faults a reader is likely to name, checked first and written into the posts:**
- **q1064:** D2, severe drought or worse, as a share of the state's area; the Monitor's weekly map.
- **q1077:** Statistics Canada's deliveries to the US, gross, not net of what Canada bought.
- **q1063:** the mean of the daily means at one gauge; four gauges held can be compared.
- **q1076:** a place as the catalog names it, magnitude 2.5 and up, 1 January to 21 October each year.
- **q1072:** MSHA's Active and New Mine; preparation plants counted apart.
- **q1071:** EIA's baseload capacity of the operating trains, by terminal.
- **q1069:** owners as HIFLD prints them; lengths measured along each line.
- **q1068:** conventional hydro and pumped storage apart.

**Not sent:**
- q1061, q1066, q1073, q1074 (repeats, above); q1065, q1067, q1075 (faults, above);
- q1062, q1070 (refused);
- q1078 (distillate 1.0% above 2019), q1080 (Ireland's output, the third most).

**The readers.** Nine fresh readers in three draws of three. Each takes one of the three personas of rounds Y8 to Y53 (investor, engineer, outsider), word for word, with `batch53.md` changed to `batch54.md` (`runs/c920/y54_<persona>.txt`). Each reads only `batch54.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q1064, Arkansas's drought.
  - T3: q1077, Canada's electricity sold to the US.
  - T4: q1079, Estonia's imports and fuels.
  - T6: q1063, the Colorado at Lees Ferry.
  - T7: q1076, earthquakes in Texas and Oklahoma.
  - T8: q1072, active coal mines.
  - T10: q1071, Sabine Pass.
  - T11: q1069, Bonneville's high-voltage lines.
  - T12: q1068, Washington's hydropower.
- **Positive controls**, word for word as in rounds Y8 to Y53: T2 (Thanksgiving) and T9 (the queue).
- **Negative control:** T5 (eleven weeks).

**The rules, unchanged from round Y29.**
- **R0:** every reader of draw 1 stops, and none writes "cannot say".
- **R4:** the draws in which the outsider stops and nobody writes "cannot say".
- **Valid round:** Thanksgiving passes R4 in at least 2 of 3 draws, and the negative control in at most 1.
- **Kept:**
  - A candidate that survives R0 is kept for every reader.
  - Failing that, a candidate is kept for the trade when every professional stops in at least two draws and at least two pass it on.
  - R4 alone keeps nothing (rounds Y35 to Y53).
- Every fault a reader names is checked against the tables before anything is kept.
