# Round Y31, registered before any reader answers (chain 920, session 25001, 16 December 2026, about 11:40 UTC)

The batch is `batch31.md`: twelve posts. Nine come from Part AG's answers (`docs/state/c920/questions_ag.md`, `answers/q601` to `q620`).

**Every claim of the batch was checked, not only its figures** (`runs/c920/check_batch31.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included).

**The faults a reader was likely to name were checked first** (`runs/c920/precheck_y31.py` and its output), and the posts were written to them:
- **q619.** Réunion's switch came in two years, not six: bioenergy was 7% to 8% of its grid from 2018 to 2022, 34% in 2023 and 68% in 2024; coal 1,097 GWh in 2020, 581 in 2022, 41 in 2024. T1 says two years and sets 2024 against 2022. The table does not say what the bioenergy burns; T1 does not name it. EDF's count is of the island grid's net injections.
- **q605.** ERCOT's planned units are those meeting its planning conditions, not its whole queue; MW installed, not what a unit gives at the peak. One storage unit has no date and is counted. The report is of December 2025, the newest held.
- **q603.** Net summer capacity of the generators in each balancing area, solar and batteries at their summer ratings; imports and outages are not in it, so it is not a reserve margin (the method's own words). T4 says imports and plants out for repair are not counted. One year, 2025.
- **q604.** The load factor of the major power producers' CCGT stations only. 2025 (29.7%) rose from 2024 (27.5%), the low; T6 names 2024 as the low.
- **q606.** EIA's status as printed; "operating" is not output. Hobson and Burke Hollow went from standby in 2025 to operating in the second quarter of 2026 (Burke Hollow "under construction" in the first). The third and fourth quarters are empty.
- **q607.** Net summer capacity, all producers; 2024 the newest year. DC (+194% on 21 MW) is set aside; the fastest state in percent was South Dakota (+75%). Nine states ended with less; DC rose.
- **q602.** DESNZ's share is the UK's maximum load over the major power producers' de-rated capacity (61.9 GW in 2025), not all capacity (74.5 GW). The load rose from 47.4 GW in 2024 to 51.5 GW, the most since 2017 (52.2 GW); the share was 87.7% in 2002, 83.4% in 2005, 73.0% in 2010. DESNZ's year for the maximum load runs over the winter.
- **q614.** The jump came after 2021 (17%), with 41% in 2022 and 58% in 2024 and 2025 (2024 a hair higher). Physical production, not trade.
- **q617.** Table 12's sources are rounded to 0.1 TWh; solar rose most in 2025 (2.3 TWh in 2024). Three years only.
- **Not sent:** q601 and q620 (refused as asked); q608 (losses: flat, near 6%); q609 (crude run: the same as 2019); q610 (Scotland's renewables: long known); q611 (Belgium's gas: a share against the first year held, not ten years); q612 (Denmark: exports not held, so not use); q613 (Serbia: one year, no fuels named); q615 (Czechia's regions: far, and the answer is the coal region); q616 (Tajikistan: far); q618 (Mauritius: flat).

**The readers.** Nine fresh readers: the three personas of rounds Y8 to Y30 (investor, engineer, outsider), word for word, with `batch30.md` changed to `batch31.md`, in three draws of three (`runs/c920/y31_<persona>.txt`). Each reads only `batch31.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q619, Réunion's bioenergy.
  - T3: q605, Texas's planned power plants.
  - T4: q603, PJM's peak against its capacity.
  - T6: q604, the UK's gas power stations.
  - T7: q606, America's uranium plants.
  - T8: q607, Texas's share of America's new capacity.
  - T10: q602, the UK's peak against the capacity it counts on.
  - T11: q614, the Åland Islands' wind.
  - T12: q617, Oman's solar.
- **Positive controls**, word for word as in rounds Y8 to Y30: T2 (Thanksgiving) and T9 (the queue).
- **Negative control:** T5 (eleven weeks).

**The rules, unchanged from round Y29.**
- **R0:** every reader of draw 1 stops, and none writes "cannot say".
- **R4:** the draws in which the outsider stops and nobody writes "cannot say".
- **Valid round:** Thanksgiving passes R4 in at least 2 of 3 draws, and the negative control in at most 1.
- **Kept:**
  - A candidate that survives R0 is kept for every reader.
  - Failing that, a candidate is kept for the trade when every professional stops in at least two draws and at least two pass it on.
- Every fault a reader names is checked against the tables before anything is kept.
- T1, T11 and T12 speak of places far from America (Réunion, Åland, Oman); T6 and T10 of the UK. A reader who calls the batch far from home names the reader's place, not a fault of one post.
