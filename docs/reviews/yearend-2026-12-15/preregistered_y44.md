# Round Y44, registered before any reader answers (chain 920, session 25001, 16 December 2026, about 19:55 UTC)

The batch is `batch44.md`: twelve posts. Nine come from Part AT's answers (`docs/state/c920/questions_at.md`, `answers/q861` to `q880`). Every post is dated between 17 and 31 December 2026. Four look ahead to 2027 (T7, T8, T11, T12), as the turn of the year invites.

**Every claim of the batch was checked, not only its figures** (`runs/c920/check_batch44.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included). The checks also cover the words the answers do not carry:
- that 20 of the 29 years from 1997 to 2025 had a dearer 1 to 8 December than 2026 (T1);
- that 4,278 is more than five times 757 (T3), and $5,831 about a fifth of $29,486 (T6);
- that 5.31% on 5 October is the ten-year yield's highest of 2026 (T10);
- that 1,423 is nearly twice 735 (T12).

**A fault found by the check, before any reader:** `eia_steo_forecasts` keeps each release; both routes had averaged the October and November 2026 releases together (24 months a year). Both routes now take the November release only (route 2 mended first, `71f95ada7`), and T11 carries its figures: $2.88, not $3.02.

**The faults rounds Y42 and Y43 named were applied before writing:**
- **A price named wholesale or retail:** T1 and T4 say wholesale; T11 names the residential (retail) price.
- **An extreme beside the typical:** T3 gives 2025 beside the record; T4 gives the year above 2026's.
- **A ratio from a small base gives both amounts:** T3 (757 and 4,278), T6 ($29,486 and $5,831).
- **A lower bound named:** T7 and T12 leave cancelled projects out, and say so; T12 says dates not yet reached are projected.

**The faults a reader was likely to name were checked first**, and the posts were written to them:
- **q868.** Six trading days each year; 1 to 8 December 2025 was the dearest since 2008 ($5.01), so the post sets 2026 against 29 years, not only 2025.
- **q871.** A limit-hour counts an hour once for each limit binding in it; the table lists more limits for November 2026 (100) than for November 2025 (84). The post defines the unit.
- **q869.** Medians of the evening and midday hours, the ERW's derived table; one hub.
- **q872.** A model's earnings, not a battery's books: the ERW's revenue model on public prices; Texas's run ends October 2026.
- **q878.** Projects in EIA's list, by their year in service; not every project is built on time.
- **q876.** EIA-411's projected margins, as reported; a projection, not a measurement.
- **q879.** The 10-year yield is a benchmark, not any project's rate.
- **q875.** A forecast, the November 2026 release.
- **q877.** ERCOT's list, by in-service year (actual if finished, else projected).

**Not sent:**
- q861 (no reserve margin held; no notices either year);
- q862 and q863 (California again, after T8 of Y43);
- q864 (pairs of regions few would know);
- q865 (Texas nodes again, after T6 of Y43);
- q866 (four reactors; Y43's T1 was not kept);
- q867 (no 2025; two utilities few would know);
- q870 (a measure that needs its method);
- q873 (tonnes without MWh);
- q874 (counts what the ERW collects, not attention);
- q880 (seven companies).

**The readers.** Nine fresh readers: the three personas of rounds Y8 to Y43 (investor, engineer, outsider), word for word, with `batch43.md` changed to `batch44.md`, in three draws of three (`runs/c920/y44_<persona>.txt`). Each reads only `batch44.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q868, Henry Hub gas against a year ago.
  - T3: q871, California's transmission limits binding.
  - T4: q869, Texas's evening premium since 2015.
  - T6: q872, a Texas battery's earnings since 2021.
  - T7: q878, gas pipeline capacity due in 2027.
  - T8: q876, the West's capacity margin.
  - T10: q879, the ten-year Treasury yield.
  - T11: q875, EIA's 2027 outlook.
  - T12: q877, ERCOT's new circuit miles.
- **Positive controls**, word for word as in rounds Y8 to Y43: T2 (Thanksgiving) and T9 (the queue).
- **Negative control:** T5 (eleven weeks).

**The rules, unchanged from round Y29.**
- **R0:** every reader of draw 1 stops, and none writes "cannot say".
- **R4:** the draws in which the outsider stops and nobody writes "cannot say".
- **Valid round:** Thanksgiving passes R4 in at least 2 of 3 draws, and the negative control in at most 1.
- **Kept:**
  - A candidate that survives R0 is kept for every reader.
  - Failing that, a candidate is kept for the trade when every professional stops in at least two draws and at least two pass it on.
  - R4 alone keeps nothing (rounds Y35 to Y43).
- Every fault a reader names is checked against the tables before anything is kept.
