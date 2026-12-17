# Round Y40, registered before any reader answers (chain 920, session 25001, 16 December 2026, 18:11 UTC)

The batch is `batch40.md`: twelve posts. Nine come from Part AP's answers (`docs/state/c920/questions_ap.md`, `answers/q781` to `q800`).

**Every claim of the batch was checked, not only its figures** (`runs/c920/check_batch40.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included). The check found one fault, mended before this record: ERCOT's peak interval named "17:00" ends at 5 pm (it begins 21:45 UTC, 4:45 pm Central), so T12 says "in the 15 minutes to 5 pm".

**The faults a reader was likely to name were checked first**, and the posts were written to them:
- **q781.** Curtailment is every reason CAISO gives, local and system, solar and wind; December 2025 and April 2025 are whole months in the daily reports (31 and 30 days).
- **q782.** The peak hour is the local hour of a day's largest discharge; the post gives the median day of 15. California's battery data are held from 2025, so December 2025 is set against June 2026; Texas's hours are the same in both years of each.
- **q783.** Wind and solar output only, MWh over Central days 14 to 28 of the month (360 hours each).
- **q785.** Homes (residential class), captive and free customers, every state; December against June of the same year.
- **q786.** Net output of Ireland's plants, not use (the post says "made").
- **q787.** Hourly load, mean MW over each week, Brussels days; 168 hours in every week.
- **q788.** The four coincident peaks are June to September by ERCOT's rule; the post says "summer peaks" and does not claim winter never held one.
- **q790.** The sum of the five products' day-ahead clearing prices, each a day's mean; holidays: the federal holidays of 2025 with Christmas Eve and New Year's Eve.
- **q795.** A county is in a balancing authority when EIA-861 lists a utility of that authority in it.
- **Not sent:** q784 (2024, the latest whole year); q789 (no point named); q791 (two grids only); q792 (filing years read from docket numbers); q793 (requests entered, not the queue's size); q794, q797, q798 and q799 (refused as asked); q796 (one week of flows); q800 (a reading of the question).

**The readers.** Nine fresh readers: the three personas of rounds Y8 to Y39 (investor, engineer, outsider), word for word, with `batch38.md` changed to `batch40.md`, in three draws of three (`runs/c920/y40_<persona>.txt`). Each reads only `batch40.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q781, California's curtailment, December against April.
  - T3: q782, the batteries' peak hour, the shortest days against the longest.
  - T4: q783, Texas's wind against its sun around the shortest day.
  - T6: q785, Brazil's homes, December against June.
  - T7: q786, Ireland's biggest month.
  - T8: q787, Belgium between Christmas and New Year.
  - T10: q790, Texas's cheapest day for reserves.
  - T11: q795, the state split among the most grids.
  - T12: q788, ERCOT's four summer peaks.
- **Positive controls**, word for word as in rounds Y8 to Y39: T2 (Thanksgiving) and T9 (the queue).
- **Negative control:** T5 (eleven weeks).

**The rules, unchanged from round Y29.**
- **R0:** every reader of draw 1 stops, and none writes "cannot say".
- **R4:** the draws in which the outsider stops and nobody writes "cannot say".
- **Valid round:** Thanksgiving passes R4 in at least 2 of 3 draws, and the negative control in at most 1.
- **Kept:**
  - A candidate that survives R0 is kept for every reader.
  - Failing that, a candidate is kept for the trade when every professional stops in at least two draws and at least two pass it on.
  - R4 alone keeps nothing (rounds Y35 to Y39).
- Every fault a reader names is checked against the tables before anything is kept.
