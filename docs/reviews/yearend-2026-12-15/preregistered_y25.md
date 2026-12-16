# Round Y25, registered before any reader answers (chain 920, session 25001, 16 December 2026, 08:29 UTC)

The batch is `batch25.md`: twelve posts. Nine come from Part AA's answers (`docs/state/c920/questions_aa.md`, `answers/q481` to `q500`).

**Every claim of the batch was checked, not only its figures** (`runs/c920/check_batch25.py`, kept in the window's run folder: 9 checks, 0 differ).

**The faults a reader was likely to name were checked first** (`runs/c920/precheck_y25.py` and its output), and the posts were written to them:
- **q497.** California's community choice suppliers report their homes as energy-only sales (part B), so the 21 million includes them (5.5 million in California). Homes with a rooftop solar lease are counted again under the lease company (Sunrun, 0.36 million in California): the share of all homes is a little low, not high.
- **q492.** Britain's figure is CO2 for each unit of electricity supplied (DESNZ); the lower 48's is for each unit generated (EIA-930). T8 says they are measured a little differently.
- **q489.** BOEM's table begins in 1996: T10 says "since at least 1996", not a record of all time. The Gulf is named without either of its official names.
- **q481.** The table holds no lower-48 row, so the count is by region; T12 says so.
- **q500.** The year is compared on its first eight months only (the newest month held is August 2026); T1 says so.
- **Not sent:** q482, q494 and q495 (refused as asked, with what is held); q498 (the table ends in 2019); q483, q485, q486, q488, q491, q493 and q496 (kept for the trade or as notes; see the round's report).

**The readers.** Nine fresh readers: the three personas of rounds Y8 to Y24 (investor, engineer, outsider), word for word, with `batch24.md` changed to `batch25.md`, in three draws of three (`runs/c920/y25_<persona>.txt`). Each reads only `batch25.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q500, energy use not a record.
  - T3: q497, homes buying from a company other than their utility.
  - T4: q484, the Permian's share of the country's crude.
  - T6: q490, Europe's crude suppliers, 2021 against 2025.
  - T7: q499, fuel cost for each 1,000 kWh.
  - T8: q492, Britain's CO2 for each kWh against America's.
  - T10: q489, oil from the Gulf's federal waters.
  - T11: q487, Wyoming's coal.
  - T12: q481, the forecast's miss on Christmas Day.
- **Positive controls**, word for word as in rounds Y8 to Y24: T2 (Thanksgiving) and T9 (the queue).
- **Negative control:** T5 (eleven weeks).

**The rules, unchanged from round Y24.**
- **R0:** every reader of draw 1 stops, and none writes "cannot say".
- **R4:** the draws in which the outsider stops and nobody writes "cannot say".
- **Valid round:** Thanksgiving passes R4 in at least 2 of 3 draws, and the negative control in at most 1.
- **Kept:**
  - A candidate that survives R0 is kept for every reader.
  - Failing that, a candidate is kept for the trade when every professional stops in at least two draws and at least two pass it on.
- Every fault a reader names is checked against the tables before anything is kept.
