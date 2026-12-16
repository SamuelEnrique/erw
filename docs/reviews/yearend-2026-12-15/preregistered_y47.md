# Round Y47, registered before any reader answers (chain 920, session 25001, 16 December 2026, about 21:15 UTC)

The batch is `batch47.md`: twelve posts. Nine come from Part AW's answers (`docs/state/c920/questions_aw.md`, `answers/q921` to `q940`). Every post is dated between 17 and 31 December 2026.
- Three are about the grid this December and this year (T1, T10, T11).
- One is about use this autumn (T12).
- Two are about plants and wind turned away (T3, T8).
- Three are about money and prices ahead (T4, T6, T7).

**Every claim of the batch was checked, not only its figures** (`runs/c920/check_batch47.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included). The checks also cover the words the answers do not carry:
- "one quarter-hour in eight" for 12.6% of the West hub's intervals, and that no other hub has a third of its hours (T1);
- "more than the next three states together" and "more than three times California's" (T3);
- that October 2026 is the highest month of the series and that it begins in January 2019 (T4);
- that March 2026 is the highest month since March 2014 (T8);
- "a fifth more" for 20% (T11).

Rounding is half up throughout (1,056.5 hours is "about 1,057").

**Faults found before any reader, and mended in both routes (route 2 first where it counts the figure):**
- **Two price series.** AEO2026's price tables hold a nominal series beside the series in 2025 dollars. Route 2 first took one by row order; both routes now take 2025 dollars by name, and q936 gives the nominal change beside it (T7 carries both).
- **A day missing is not a restart.** EIA's daily nuclear file skips 26 November 2026; a first count broke every run there. Runs now hold across an absence of up to 7 days, and Palisades, which left EIA's list after May 2022 and came back in September 2025, is flagged as relisted (q924, not sent).
- **The base year of the utilities' forecasts.** One planning area in the latest FERC-714 filings starts at 2024; q938 compares 2026 with 2030 for every area. Its sum is of filings that overlap; not sent.
- **The hours each region holds.** Eight of EIA-930's 13 regions miss some hours of 1 to 15 December (the Carolinas hold 77 of 360). q930 sums each region over the hours it holds in both years, and T11 says "at least" and names it.
- **Refused as asked:** q925 (no withdrawn position in `ercot_interconnection_queue`) and q940 (`ercot_transmission_projects` holds no cost).
- **In part:** q926 (Texas's share from EIA's Texas region in a second table), q927 (utility areas, not cities; to 26 November), q930, q931, q933, q935 (generation, not use), q937 (renewables together), q938.

**The faults of rounds Y42 to Y46 were applied before writing:**
- **A price named wholesale, retail or a forecast:** T1 real-time wholesale; T4 world market; T6 and T7 a forecast, after inflation, its dollars named.
- **An extreme beside the typical:** T1 the lowest price; T4 October's high; T8 the record month beside the year; T10 the windiest hour.
- **A ratio gives both amounts:** T1 (1,057 against 619 hours), T3 (27.0 against 7.8 GW).
- **What replaced what (Y46's T6):** T10 gives wind and gas together.
- **A share named by its source:** T10 names EIA's Texas region and its hours.

**The faults a reader was likely to name were checked first**, and the posts were written to them:
- **q928.** Real-time prices, every 15 minutes, hours as intervals divided by four; the span to 15 December in both years; the average over the hubs fell, which the answer names.
- **q921.** Planned dates are the owners'; capacity is nameplate.
- **q932.** Monthly averages; USD a metric ton.
- **q939.** The baseline case is EIA's Counterfactual Baseline, the only case of the regional table; 2025 dollars.
- **q936.** Both the real and the nominal change.
- **q929.** SPP's own footprint, all three kinds of curtailment together; December not complete, so January to November.
- **q926.** The 287 hours held in both years; storage left out of the total.
- **q930.** The hours each region holds in both years; a floor.
- **q927.** Areas that used at least 1 million MWh in those days of 2025.

**Not sent:** q922 (2026 only to October), q923 (December is the owners' habit), q924 (four reactors; Palisades relisted), q925 and q940 (refused), q931 (a sum of filings that overlap), q933 (a project's end state), q934 (a 9% change in a cost estimate), q935 (generation, not use), q937 (renewables together), q938 (filings overlap).

**The readers.** Nine fresh readers: the three personas of rounds Y8 to Y46 (investor, engineer, outsider), word for word, with `batch46.md` changed to `batch47.md`, in three draws of three (`runs/c920/y47_<persona>.txt`). Each reads only `batch47.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q928, West Texas below zero.
  - T3: q921, Texas's plants planned for 2027.
  - T4: q932, copper.
  - T6: q939, Texas's price in EIA's outlook.
  - T7: q936, a household's kilowatt-hour in EIA's outlook.
  - T8: q929, SPP's record month of wind held back.
  - T10: q926, Texas's wind this December.
  - T11: q930, the lower 48's solar this December.
  - T12: q927, Omaha's use.
- **Positive controls**, word for word as in rounds Y8 to Y46: T2 (Thanksgiving) and T9 (the queue).
- **Negative control:** T5 (eleven weeks).

**The rules, unchanged from round Y29.**
- **R0:** every reader of draw 1 stops, and none writes "cannot say".
- **R4:** the draws in which the outsider stops and nobody writes "cannot say".
- **Valid round:** Thanksgiving passes R4 in at least 2 of 3 draws, and the negative control in at most 1.
- **Kept:**
  - A candidate that survives R0 is kept for every reader.
  - Failing that, a candidate is kept for the trade when every professional stops in at least two draws and at least two pass it on.
  - R4 alone keeps nothing (rounds Y35 to Y46).
- Every fault a reader names is checked against the tables before anything is kept.
