# Round Y29, registered before any reader answers (chain 920, session 25001, 16 December 2026, 10:45 UTC)

The batch is `batch29.md`: twelve posts. Nine come from Part AE's answers (`docs/state/c920/questions_ae.md`, `answers/q561` to `q580`).

**Every claim of the batch was checked, not only its figures** (`runs/c920/check_batch29.py`, kept in the window's run folder: 9 checks, 0 differ at the first run).

**The faults a reader was likely to name were checked first** (`runs/c920/precheck_y29.py` and its output), and the posts were written to them:
- **q576.** The precheck found that Eurostat's table holds eleven months of 2021 (October is missing) and ten of 2022. q576 was corrected in both routes before this batch (route 2 first): T11 says "the eleven months of 2021 that Eurostat holds". Over the same eleven months of 2025, CPC Blend gave 401 million barrels, still above 2021's Urals. In 2026 to August, WTI and CPC Blend are level (253 and 252 million), so T11 is written on 2025, not on this year. A stream is a blend under one name; the table does not say by what route it travels.
- **q562.** Wyoming's share has stayed near half since 2008 (49% to 56%), so the post is not written on it: T12 is written on the total, which rose in 2025 for the first time since 2022 and is about half of 2015's. Receipts at the plants EIA-923 surveys.
- **q561.** 2026 to 3 December is already more than any whole year held (2025: 3.8 million MWh). Curtailment has more than one cause (the grid's limits and offers to cut); the table's day rows do not split them, so T3 names no cause.
- **q571.** Fuel-burning ("thermal") positions are 35 GW, of which 31.8 GW name gas; the rest are 2.3 GW named only "Thermal", 0.45 GW coal, 0.22 GW engines and 0.15 GW diesel. Gas alone (31.8 GW) is above batteries (30.4 GW). Hybrids (19.3 GW) are nearly all solar or wind with storage, and a reader may add them to batteries (49.7 GW, more than gas): not hidden, as T4 names them. A place in the queue is a request, not a plant.
- **q577.** 2021's mean is $373, from February 2021's storm; the video begins in 2022. The responsive reserve is one of several services; the others fell too (regulation up 93%). The table holds prices, not why they fell, so T6 names no cause.
- **q572.** January to March only, since Energy-Charts has no nuclear figure in most hours of four months of 2026; the share is of what Belgium used (load), not of what it made. No plant names or closures are held, so T1 names none.
- **q574.** Capacity, not output; all classes of producer.
- **q565.** EPA AVERT's rate for a uniform cut in demand, kg of CO2 a MWh, its 2023 model; regions are EPA's, not states.
- **q566.** Winter is January, February and December of 2025 (not one season); the share is of what was generated in Northern Ireland.
- **Not sent:** q564 (dams that make no power: potential, not a turn); q568 (only 14 members give both years); q570 (Peru: far from the reader); q573 (the bureau's lines moved); q578 (Canada's export share is flat); q579 (an index few can read); q563 and q575 (refused in part); q567, q569 and q580 (refused as asked).

**The readers.** Nine fresh readers: the three personas of rounds Y8 to Y28 (investor, engineer, outsider), word for word, with `batch28.md` changed to `batch29.md`, in three draws of three (`runs/c920/y29_<persona>.txt`). Each reads only `batch29.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q572, Belgium's nuclear.
  - T3: q561, California's curtailment.
  - T4: q571, SPP's queue by kind.
  - T6: q577, ERCOT's reserve price.
  - T7: q574, Canada's wind and solar.
  - T8: q565, CO2 avoided by region.
  - T10: q566, Northern Ireland's winter wind.
  - T11: q576, the EU's crude streams.
  - T12: q562, coal received.
- **Positive controls**, word for word as in rounds Y8 to Y28: T2 (Thanksgiving) and T9 (the queue).
- **Negative control:** T5 (eleven weeks).

**The rules, unchanged from round Y28.**
- **R0:** every reader of draw 1 stops, and none writes "cannot say".
- **R4:** the draws in which the outsider stops and nobody writes "cannot say".
- **Valid round:** Thanksgiving passes R4 in at least 2 of 3 draws, and the negative control in at most 1.
- **Kept:**
  - A candidate that survives R0 is kept for every reader.
  - Failing that, a candidate is kept for the trade when every professional stops in at least two draws and at least two pass it on.
- Every fault a reader names is checked against the tables before anything is kept.
- T4 and T9 both speak of a grid's queue. A reader who joins them is not a fault of T4.
