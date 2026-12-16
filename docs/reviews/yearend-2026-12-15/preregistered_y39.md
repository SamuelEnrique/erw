# Round Y39, registered before any reader answers (chain 920, session 25001, 16 December 2026, 17:49 UTC)

The batch is `batch39.md`: twelve posts. Nine come from Part AO's answers (`docs/state/c920/questions_ao.md`, `answers/q761` to `q780`).

**Every claim of the batch was checked, not only its figures** (`runs/c920/check_batch39.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included).

**The faults a reader was likely to name were checked first**, and the posts were written to them:
- **q763.** The ERW's event windows (Uri 7 to 24 February 2021, Elliott 19 to 29 December 2022) are wider than the storms' worst days; the figure is the pair's net flow over the window, and the other years' figure is a mean of the flow either way. The post gives both windows.
- **q767.** The table is a snapshot; its one whole UTC day is 10 December 2026; the post says "UTC day". Batteries, oil and other sources make up the rest.
- **q768.** The gap is EIA-930's hourly net generation summed over the year less EIA-923's plants coded to the grid, as a percent of EIA-923's; the table's own likely reason (plants' self-generation used on site, or scheduled into a neighbour) is not in the post, which says only that the counts disagree.
- **q771.** Each station's local standard days, 25 December to 1 January (192 hours), weighted by the population of the counties chosen for them; 13 regions.
- **q774.** A utility counts in a state when EIA lists at least one of its counties; a utility in several states counts in each; EIA gives no share of a county.
- **q776.** The voltage is that of the open TPIT projects whose start or end county is the node's county, not the voltage a node sits on; the post says "in counties where".
- **q777.** A day below full power is a report under 100%, which counts a reactor at 99% and one in a refuelling outage alike; the post gives the days at zero beside it. Reactors still reported on 15 December 2026 (95 of 99).
- **q779.** JEDI's models are of different dollar years (wind 2017, PV 2010) and their own default projects; the post says so.
- **q765.** One December is held, to the 12th; October and November are counted over the hours held (29 and 25 whole days).
- **Not sent:** q761 (one day of 2019); q762 (December 2020 against 2021, 7.3%); q764 (Bonneville's 18 neighbours); q766 (2015 to 2017 only); q769, q770 and q772 (refused as asked); q773 (five weeks of October and November); q775 (counted by county); q778 (the location field is mostly blank); q780 (the ERW's own register).

**The readers.** Nine fresh readers: the three personas of rounds Y8 to Y38 (investor, engineer, outsider), word for word, with `batch38.md` changed to `batch39.md`, in three draws of three (`runs/c920/y39_<persona>.txt`). Each reads only `batch39.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q763, the wires between neighbouring grids in Uri and Elliott.
  - T3: q767, yesterday's mix of the lower 48's power.
  - T4: q768, EIA's hourly count against its annual count.
  - T6: q771, the week from Christmas to New Year's Day, 2024 against 2019.
  - T7: q774, the states split among the most utilities.
  - T8: q776, ERCOT's plant price points by the highest voltage planned in their county.
  - T10: q777, the reactor below full power on the most days.
  - T11: q779, jobs per MW, wind against solar.
  - T12: q765, power from Canada in early December.
- **Positive controls**, word for word as in rounds Y8 to Y38: T2 (Thanksgiving) and T9 (the queue).
- **Negative control:** T5 (eleven weeks).

**The rules, unchanged from round Y29.**
- **R0:** every reader of draw 1 stops, and none writes "cannot say".
- **R4:** the draws in which the outsider stops and nobody writes "cannot say".
- **Valid round:** Thanksgiving passes R4 in at least 2 of 3 draws, and the negative control in at most 1.
- **Kept:**
  - A candidate that survives R0 is kept for every reader.
  - Failing that, a candidate is kept for the trade when every professional stops in at least two draws and at least two pass it on.
  - R4 alone keeps nothing (rounds Y35 to Y38).
- Every fault a reader names is checked against the tables before anything is kept.
