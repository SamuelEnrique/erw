# Round Y24, registered before any reader answers (chain 920, session 25001, 16 December 2026, 06:12 UTC)

The batch is `batch24.md`: twelve posts. Nine come from Part Z's answers (`docs/state/c920/questions_z.md`, `answers/q461` to `q480`).

**Every claim of the batch was checked, not only its figures** (`runs/c920/check_batch24.py`, kept in the window's run folder: 9 checks, 0 differ).

**The faults a reader was likely to name were checked first** (`runs/c920/precheck_y24.py` and its output), and the answers were mended before the batch was written:
- **q469.** The first sentence said that more batteries than solar were waiting. Counted part by part, solar is more (773 GW against 544 GW). The answer and T6 say so.
- **q471.** Three grids make most of the rise. ERCOT, PJM and MISO make 59% of the summed rise; T1 says so and gives the median area beside the sum.
- **q463.** The switchers' own limits are given: air permits (100 GW) and oil storage (69 GW).
- **q473 is not sent.** Entergy's 2020 figure in its latest filing is tagged as another concept, so the sum mixes two measures.
- **q464.** The data do not split planned and forced outages. T4 claims only what the hours show: the coldest day was close to the winter's average.

**The readers.** Nine fresh readers: the three personas of rounds Y8 to Y23 (investor, engineer, outsider), word for word, with `batch23.md` changed to `batch24.md`, in three draws of three (`runs/c920/y24_<persona>.txt`). Each reads only `batch24.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q471, the utilities' own forecasts.
  - T3: q462, New England's oil in January.
  - T4: q464, SPP's outages on the coldest day.
  - T6: q469, batteries and solar waiting to connect.
  - T7: q479, newer wind farms run harder.
  - T8: q478, solar that tracks the sun.
  - T10: q477, CO2 for each kWh by region.
  - T11: q463, gas plants that can burn oil.
  - T12: q470, agreements to connect.
- **Positive controls**, word for word as in rounds Y8 to Y23: T2 (Thanksgiving) and T9 (the queue).
- **Negative control:** T5 (eleven weeks).

**The rules, unchanged from round Y23.**
- **R0:** every reader of draw 1 stops, and none writes "cannot say".
- **R4:** the draws in which the outsider stops and nobody writes "cannot say".
- **Valid round:** Thanksgiving passes R4 in at least 2 of 3 draws, and the negative control in at most 1.
- **Kept:**
  - A candidate that survives R0 is kept for every reader.
  - Failing that, a candidate is kept for the trade when every professional stops in at least two draws and at least two pass it on.
- Every fault a reader names is checked against the tables before anything is kept.
