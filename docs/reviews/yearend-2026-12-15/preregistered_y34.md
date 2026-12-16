# Round Y34, registered before any reader answers (chain 920, session 25001, 16 December 2026, 13:06 UTC)

The batch is `batch34.md`: twelve posts. Nine come from Part AJ's answers (`docs/state/c920/questions_aj.md`, `answers/q661` to `q680`).

**Every claim of the batch was checked, not only its figures** (`runs/c920/check_batch34.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included).

**The faults a reader was likely to name were checked first** (`runs/c920/precheck_y34.py` and its output), and the posts were written to them:
- **q664 withdrawn.** Its strongest line was that California's wind and solar made more than its whole demand for the first time (110% of it, at 11 am on 7 March 2026). The grid stress method (`docs/methods/grid_stress.md`) says California is two series: from 16 December 2025 its wind and solar are CAISO's own figures, which run higher than EIA's did, while its demand stays EIA's. "The first time" crosses that break, so it is not said. CAISO's own supply by fuel for the hour agrees on the hour itself (wind and solar 14.2 GW; batteries charging 8.8 GW; imports 2.5 GW).
- **q668.** February 2026's midday median ($2.99) is the lowest of the 144 months held from January 2015, checked over every month, not only 2026's. The first quartile of February's midday prices was below zero (-$1.02), so "at least a quarter" is said, no more. February 2024 was next lowest ($4.93).
- **q665.** Every ERCOT unit in service gives its energy; one CAISO unit (17.5 MW) does not, counted as none. "Texas's grid" is ERCOT; Texas the state holds 19.8 GW.
- **q663.** Demand is EIA's hourly figure, not CAISO's own (CAISO's record in 2022 was higher). The alerts are the table's energy emergency alerts (stages 1 to 3); the 2026 notices are six restricted-maintenance notices, not emergencies, and the post does not call them alerts.
- **q661.** 31 December 2025 holds 19 hours, so "the least of any whole day" is said. Weather is not in the table.
- **q667.** The load zones, not the hubs: at the hubs West Texas was not dearer than Houston in 2025 ($32.88 against $33.05, the ERW's peak premium table), so the post says "load zone".
- **q671, q676, q666, q677:** checked as said; q676's newest month is July 2026.
- **Not sent:** q662 and q669 (refused as asked); q664 (above); q670 (Christmas again); q672 (two grids only); q673 (a flow between regions, one balancing pair's figure a fault); q674 (counts on two bases); q675 (one grid's month); q678 (five grids); q679 (Panama, 2021); q680 (England and Wales one line).

**The readers.** Nine fresh readers: the three personas of rounds Y8 to Y33 (investor, engineer, outsider), word for word, with `batch33.md` changed to `batch34.md`, in three draws of three (`runs/c920/y34_<persona>.txt`). Each reads only `batch34.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q665, battery power against stored energy.
  - T3: q668, February's midday price in Texas.
  - T4: q663, California's 2026 peak with no emergency.
  - T6: q661, New York City on Christmas Day.
  - T7: q671, California's power from other states.
  - T8: q676, the Gulf Coast's refineries.
  - T10: q667, West Texas against Houston.
  - T11: q666, California's batteries this December.
  - T12: q677, Texas's demand growth.
- **Positive controls**, word for word as in rounds Y8 to Y33: T2 (Thanksgiving) and T9 (the queue).
- **Negative control:** T5 (eleven weeks).

**The rules, unchanged from round Y29.**
- **R0:** every reader of draw 1 stops, and none writes "cannot say".
- **R4:** the draws in which the outsider stops and nobody writes "cannot say".
- **Valid round:** Thanksgiving passes R4 in at least 2 of 3 draws, and the negative control in at most 1.
- **Kept:**
  - A candidate that survives R0 is kept for every reader.
  - Failing that, a candidate is kept for the trade when every professional stops in at least two draws and at least two pass it on.
- Every fault a reader names is checked against the tables before anything is kept.
