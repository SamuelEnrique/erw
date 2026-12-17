# Round Y51, registered before any reader answers (chain 920, session 25001, 16 December 2026, about 22:40 UTC)

The batch is `batch51.md`, twelve posts. Nine come from Part BA's answers (`docs/state/c920/questions_ba.md`, `answers/q1001` to `q1020`). Every post is dated between 17 and 31 December 2026, and every candidate names its span in its first sentence, the title (round Y48's ruling).
- Four are about oil and gas at home (T1 the Gulf's offshore oil, T6 the price homes pay for gas, T7 gas to Mexico, T12 the refineries by region).
- Three are about power (T3 Texas's large loads, T10 generators retired, T11 the UK's power stations).
- Two are about trade and supply abroad (T4 southeast Europe's sun, T8 US exports to Japan).

**Every claim of the batch was checked, words as well as figures** (`runs/c920/check_batch51.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included). Beyond the figures the answers already carry, the checks cover:
- "the most of the 31 years held" and "the earlier high, 2019's" (T1), from January to June of every year held;
- "the 2025 record" and "risen in 10 of the 11 years since 2015" (T7);
- "the least in any year since 2008" and "the most in one year" (T10);
- "77% more" (T8), from the two amounts.

Rounding is half up throughout.

**Faults found before any reader, and mended in both routes (route 2 first):**
- **The direction of a route.** EIA's pipeline codes name the receiving district first (MCRMPP2P31 is the Midwest's receipts from the Gulf Coast). Route 2's first draft read them the other way; the series list in the table's header corrected it before route 1 was written (q1009).
- **Days missing in one year.** Romania's 2026 holds 283 of the days to 22 October, 2025 294; each country is compared over the days held in both years (q1019).
- **The newest month held.** The EU27 gas total ends in August 2026, so q1018 is January to August; BOEM's lease production ends in June, so q1007 is January to June.
- **Extended for the batch:** q1007 January to June of every year held, from 1996; q1003 the second year and the years rising; q1015 the last year retiring less than 2025. Route 2 was extended first: 913 figures, 0 differ.
- **Refused as asked:** q1006 (`eia_crude_imports_detail_monthly` holds imports by origin, port and grade, not by company; the ports are given) and q1014 (`ba_supply_monthly` holds trade and demand, not generation by fuel).
- **In part:** q1002 (a simple mean, 36 states with every month), q1004 (federal land and offshore), q1007 (the Gulf of America), q1010 (a simple mean), q1012 (crude and products together), q1013 (the power sector), q1015 (EIA-860M's list), q1016 (approved and observed, not switched on), q1018, q1019 (four countries), q1020 (the list of 31 May 2026).

**The faults of rounds Y42 to Y50 were applied before writing:**
- **The span in the title:** every candidate.
- **A ratio gives both amounts:** T1, T3, T4, T6, T7, T8 and T10.
- **A fall is named as a fall** (round Y50's garbled "sent the most less"): T12 "took in 129 thousand less", T10 "half of 2024's".
- **An extreme beside the typical:** T6 Kentucky beside the country; T3 the most drawn at once beside what is approved.
- **No cause the table does not hold:** none is given for the Gulf's rise, Japan's purchases or the fall in retirements.

**Faults a reader is likely to name, checked first and written into the posts:**
- **q1007:** federal leases in the Gulf only, by the month produced; BOEM's OGOR-A.
- **q1016:** "approved to switch on" is not switched on; the observed peak is a single moment.
- **q1019:** four countries only; public net generation.
- **q1002:** a simple mean of monthly prices, the states with every month held.
- **q1003:** pipeline exports only, not LNG.
- **q1012:** crude and products together, by country of destination as EIA reports it.
- **q1015:** the generators EIA's list holds, by the month each retired; nameplate capacity.
- **q1020:** the list's own date, 31 May 2026; capacity as given.
- **q1011:** net input of crude oil, a day-weighted mean of the months.

**Not sent:**
- q1001 (storage by state, the country 0.2% less);
- q1004 (federal gas eleventh of 24; its oil a record, but beside T1);
- q1005 (heat content, within a few Btu);
- q1006 and q1014 (refused);
- q1008 (oil use, unchanged);
- q1009 (pipeline routes, 5% more on one);
- q1010 (crude quality, small changes);
- q1013 (coal stocks, third least, unchanged);
- q1017 (New Zealand's use, 1.2% more);
- q1018 (EU gas, unchanged).

**The readers.** Nine fresh readers in three draws of three. Each takes one of the three personas of rounds Y8 to Y50 (investor, engineer, outsider), word for word, with `batch50.md` changed to `batch51.md` (`runs/c920/y51_<persona>.txt`). Each reads only `batch51.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q1007, the Gulf of America's offshore oil.
  - T3: q1016, Texas's large loads.
  - T4: q1019, southeast Europe's sun.
  - T6: q1002, the price homes pay for gas.
  - T7: q1003, pipeline gas to Mexico.
  - T8: q1012, US exports by destination.
  - T10: q1015, generators retired.
  - T11: q1020, the UK's power stations.
  - T12: q1011, refinery input by region.
- **Positive controls**, word for word as in rounds Y8 to Y50: T2 (Thanksgiving) and T9 (the queue).
- **Negative control:** T5 (eleven weeks).

**The rules, unchanged from round Y29.**
- **R0:** every reader of draw 1 stops, and none writes "cannot say".
- **R4:** the draws in which the outsider stops and nobody writes "cannot say".
- **Valid round:** Thanksgiving passes R4 in at least 2 of 3 draws, and the negative control in at most 1.
- **Kept:**
  - A candidate that survives R0 is kept for every reader.
  - Failing that, a candidate is kept for the trade when every professional stops in at least two draws and at least two pass it on.
  - R4 alone keeps nothing (rounds Y35 to Y50).
- Every fault a reader names is checked against the tables before anything is kept.
