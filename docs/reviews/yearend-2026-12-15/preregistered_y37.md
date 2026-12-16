# Round Y37, registered before any reader answers (chain 920, session 25001, 16 December 2026, 15:25 UTC)

The batch is `batch37.md`: twelve posts. Nine come from Part AM's answers (`docs/state/c920/questions_am.md`, `answers/q721` to `q740`).

**Every claim of the batch was checked, not only its figures** (`runs/c920/check_batch37.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included).

**The faults a reader was likely to name were checked first**, and the posts were written to them:
- **q723 and q722.** The Christmas dip is measured against the 15 weekdays of 2 to 20 December of the same year, each day with all 24 hours held (EIA's Eastern days); Christmas Day fell on a Wednesday in both 2019 and 2024. No weather is held beside it, and the post says the weather is not in the comparison. 71 parts are whole in both years; 83 in 2024, none left out.
- **q730.** The table holds the day-ahead market from October 2025 to October 2026, so one December and one July; the nodes are ERCOT's resource nodes with at least 90% of the hub's days (806 in December, 852 in July). The spread is of each node's monthly mean, not of hours.
- **q726 and q727.** EIA gives the residential share in whole percents, for 24 states in 2024; the post names Georgia only, and says one other state is over half without naming it.
- **q735.** Completed projects with both dates only (3,098 of 4,789 operating requests in the table); 15 batteries began running in 2016 to 2020, a small base, and the post gives both counts. Hybrids are left out.
- **q733.** A shadow price is the value of one MW more on the limit, not a cost anyone paid; a limit listed under several causes in an hour is counted once. The limit's name is CAISO's own.
- **q738.** AEO2026 names no Reference case; the post says "its baseline case" (the Counterfactual Baseline case) and "a projection".
- **q734.** Each company measured in its own way (Google's 0.24 Wh is its whole boundary, 0.10 Wh a narrower one; OpenAI states no basis); the post says so. The study figures per 1,000 inferences are not sent.
- **q739.** The short form gives revenue and sales for all of a small utility's customers, not homes alone; the post says "all customers".
- **Not sent:** q731 and q732 (refused as asked); q721 (December 2025 is thin for every grid in the table, so its December is 2024's); q724 (a day's weather); q725 (pellets in January $4.38 a ton above July on average, about 2%); q727 (in T6); q728 (the fleet's outage share 9.1% against 8.8%); q729 (the grid that gained most did so by new reactors; restarts are not marked); q736 (a hybrid's capacity is not split); q737 (one county's queue); q740 (the utilities' own rows only).

**The readers.** Nine fresh readers: the three personas of rounds Y8 to Y36 (investor, engineer, outsider), word for word, with `batch36.md` changed to `batch37.md`, in three draws of three (`runs/c920/y37_<persona>.txt`). Each reads only `batch37.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q723, the Christmas dip in the grids' parts, 2019 against 2024.
  - T3: q722, the part of the grids that emptied most on Christmas Day 2024.
  - T4: q730, ERCOT's node prices around the hub, December against July.
  - T6: q726 and q727, home gas bought from other suppliers.
  - T7: q735, the wait to connect, batteries against gas.
  - T8: q733, California's most binding limit last December.
  - T10: q738, the government's outlook of power use by region to 2030.
  - T11: q734, the energy of one question to an AI chatbot.
  - T12: q739, what small utilities take a kWh, by state.
- **Positive controls**, word for word as in rounds Y8 to Y36: T2 (Thanksgiving) and T9 (the queue).
- **Negative control:** T5 (eleven weeks).

**The rules, unchanged from round Y29.**
- **R0:** every reader of draw 1 stops, and none writes "cannot say".
- **R4:** the draws in which the outsider stops and nobody writes "cannot say".
- **Valid round:** Thanksgiving passes R4 in at least 2 of 3 draws, and the negative control in at most 1.
- **Kept:**
  - A candidate that survives R0 is kept for every reader.
  - Failing that, a candidate is kept for the trade when every professional stops in at least two draws and at least two pass it on.
- Every fault a reader names is checked against the tables before anything is kept.
