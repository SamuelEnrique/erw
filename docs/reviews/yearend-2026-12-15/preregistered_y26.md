# Round Y26, registered before any reader answers (chain 920, session 25001, 16 December 2026, 08:50 UTC)

The batch is `batch26.md`: twelve posts. Nine come from Part AB's answers (`docs/state/c920/questions_ab.md`, `answers/q501` to `q520`).

**Every claim of the batch was checked, not only its figures** (`runs/c920/check_batch26.py`, kept in the window's run folder: 9 checks, 0 differ).

**The faults a reader was likely to name were checked first** (`runs/c920/precheck_y26.py` and its output), and the posts were written to them:
- **q520.** Permits rose, but wells started on federal land did not (2,358 in fiscal 2025 against 2,383): T1 says so. Fiscal 2025 runs October 2024 to September 2025, across the change of administration; T1 gives the months and does not name a cause. Both fiscal years are as of 1 October 2025 in BLM's table, so 2025 is complete. "The most since 2008": fiscal 2004, 2006, 2007 and 2008 had more.
- **q518.** The series first counted for the question ran the wrong way (the Midwest's receipts from the Gulf Coast); route 2 was amended to the header's name before route 1 was written, and T3 gives both directions. The flow south first passed the flow north in 2015. January to September 2026 ran 5.4% below the same months of 2025; T3 claims only 2025. Where the crude was produced (Canada, North Dakota) is not in the table, and T3 does not say.
- **q509.** The share is of the power produced in the Netherlands (net), not of its use: the country sold more abroad than it bought in 2026's months. All 2026 months are provisional (CBS's status): T4 says so. The months to July are set only against the same months of 2021.
- **q504.** The share is of Finland's own generation; Finland still bought more than it sold (5.6 TWh net). The reactor's start date is not in a table: T6 says only that a new reactor is running, and gives the TWh.
- **q501.** EIA counted customers to 2020 and installations from 2021: T10 sets 2025 only against 2021, within the new count.
- **q511.** A plant is the unit (EIA ties controls to boilers only in part). Equipment counted is any with an SO2 control id (spray dryers, wet scrubbers, dry sorbent injection and others). T11 says plants without may burn low-sulfur coal.
- **q513.** The median is of units; weighted by capacity it is 1971. T12 says "generator", counts units, and gives the capacity share apart.
- **Not sent:** q519 (refused as asked); q507 and q515 (refused in part); q502 (its December is 2025's, a year old); q503, q505, q510, q512, q514, q516, q517 (kept as notes or for the trade; see the round's report).

**The readers.** Nine fresh readers: the three personas of rounds Y8 to Y25 (investor, engineer, outsider), word for word, with `batch25.md` changed to `batch26.md`, in three draws of three (`runs/c920/y26_<persona>.txt`). Each reads only `batch26.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q520, drilling permits on federal land.
  - T3: q518, crude pipelines between the Midwest and the Gulf Coast.
  - T4: q509, the Netherlands' wind and sun against gas.
  - T6: q504, Finland's nuclear share.
  - T7: q506, Sweden's net exports of electricity.
  - T8: q508, Britain's undersea cables.
  - T10: q501, homes sending rooftop solar power back to the grid.
  - T11: q511, coal plants without sulfur dioxide equipment.
  - T12: q513, the age of hydropower generators.
- **Positive controls**, word for word as in rounds Y8 to Y25: T2 (Thanksgiving) and T9 (the queue).
- **Negative control:** T5 (eleven weeks).

**The rules, unchanged from round Y25.**
- **R0:** every reader of draw 1 stops, and none writes "cannot say".
- **R4:** the draws in which the outsider stops and nobody writes "cannot say".
- **Valid round:** Thanksgiving passes R4 in at least 2 of 3 draws, and the negative control in at most 1.
- **Kept:**
  - A candidate that survives R0 is kept for every reader.
  - Failing that, a candidate is kept for the trade when every professional stops in at least two draws and at least two pass it on.
- Every fault a reader names is checked against the tables before anything is kept.
