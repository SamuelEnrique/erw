# Round Y38, registered before any reader answers (chain 920, session 25001, 16 December 2026, 17:38 UTC)

The batch is `batch38.md`: twelve posts. Nine come from Part AN's answers (`docs/state/c920/questions_an.md`, `answers/q741` to `q760`).

**Every claim of the batch was checked, not only its figures** (`runs/c920/check_batch38.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included).

**The faults a reader was likely to name were checked first**, and the posts were written to them:
- **q743.** Each grid's net imports are minus the sum of its own interchange reports, a day's MWh on EIA's Eastern days; the storm's three days (23 to 25 December 2022) are set against 2 to 20 December's weekdays. 61 grids have every pair whole; one is left out. The post names the largest swing (MISO) and the largest toward imports (TVA), nothing of cause.
- **q744.** Eastern days 1 to 13 December 2026, 312 hours; an hour counts for a grid when every pair it reported is present, and a grid needs 90% of the hours. 55 grids; 5 left out. "Took power from its neighbours" is the hour's net, not every line.
- **q747.** Winter is January, February and December of the same year, summer June to September (UTC months). December 2022 holds Winter Storm Elliott; the post does not say why the count rose, and says "some parts", not a trend.
- **q749.** Hours below 32 F at each region's stations, weighted by the population of the counties chosen for them (docs/methods/region_weather.md), each station's local standard days, 25 December to 1 January (192 hours). 13 regions; the post names two.
- **q750.** Only 27 November to 6 December 2026 is held for both the forecasts and the readings; seven airports; a station's three coldest days by measured mean. A short window, and the post gives its dates.
- **q755.** MSHA gives each mine's current status and its date only: a mine counts by the date it was marked abandoned or abandoned and sealed, not the date it stopped producing. The post says "marked abandoned".
- **q756.** The table holds the estimates base of 1 April 2020 and the estimate of 1 July 2025 only; the post gives both dates.
- **q758.** One snapshot a grid (CAISO and ERCOT 19 October, SPP 26 October 2026); "listed as storage" is the queue's own label by the method's first matching rule, and storage paired with solar or wind is kept apart. ISO-NE's, MISO's, NYISO's and PJM's queues are not summarized. Requests in a queue are not plants that will be built.
- **q759.** ILR's monthly withdrawals of its three customer classes summed; each year with both months held (2017 to 2025).
- **Not sent:** q741 (one pair on one day); q742 (New Year's Day 3% below in 2024); q745, q746 and q748 (Christmas and New Year's Eve dips of parts of the grids died twice in round Y37; December's highest hour against the autumn's only); q751 (one station's low); q752 (hours, not prices); q753 and q760 (refused as asked); q754 (one month of node prices around the hub, as round Y37's T4); q757 (circuits counted by the utilities that report them).

**The readers.** Nine fresh readers: the three personas of rounds Y8 to Y37 (investor, engineer, outsider), word for word, with `batch37.md` changed to `batch38.md`, in three draws of three (`runs/c920/y38_<persona>.txt`). Each reads only `batch38.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q743, Winter Storm Elliott's swing in each grid's net imports.
  - T3: q744, the share of this December's hours each grid took power from its neighbours.
  - T4: q747, the parts of the grids that peak in winter, 2021 and 2022.
  - T6: q749, hours below freezing from Christmas to New Year's Day, by region.
  - T7: q750, the next-day temperature forecast on the coldest days.
  - T8: q755, coal mines marked abandoned in ten years, by state.
  - T10: q756, the metro areas that grew fastest, 2020 to 2025.
  - T11: q758, the storage waiting in the queues.
  - T12: q759, Luxembourg's December against June.
- **Positive controls**, word for word as in rounds Y8 to Y37: T2 (Thanksgiving) and T9 (the queue).
- **Negative control:** T5 (eleven weeks).

**The rules, unchanged from round Y29.**
- **R0:** every reader of draw 1 stops, and none writes "cannot say".
- **R4:** the draws in which the outsider stops and nobody writes "cannot say".
- **Valid round:** Thanksgiving passes R4 in at least 2 of 3 draws, and the negative control in at most 1.
- **Kept:**
  - A candidate that survives R0 is kept for every reader.
  - Failing that, a candidate is kept for the trade when every professional stops in at least two draws and at least two pass it on.
  - R4 alone keeps nothing (rounds Y35 to Y37).
- Every fault a reader names is checked against the tables before anything is kept.
