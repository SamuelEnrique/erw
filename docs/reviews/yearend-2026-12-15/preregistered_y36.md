# Round Y36, registered before any reader answers (chain 920, session 25001, 16 December 2026, 15:03 UTC)

The batch is `batch36.md`: twelve posts. Nine come from Part AL's answers (`docs/state/c920/questions_al.md`, `answers/q701` to `q720`).

**Every claim of the batch was checked, not only its figures** (`runs/c920/check_batch36.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included).

**The faults a reader was likely to name were checked first**, and the posts were written to them:
- **q720 not sent.** Canada's unallocated electricity rose from 2.6% of the electricity available in 2015 to 8.9% in 2025, but it is a residual, not losses: across 2005 to 2025 it runs from -0.5% (2018) to 11.5% (2009). A post would call it losses, and the table does not.
- **q716.** The two years come from two sources at the same airports: the National Weather Service's observations for 2026 and NOAA's station record for 2025. The post names both. Only La Guardia and Logan are held for 2025.
- **q703.** 19 of the 21 Texas stations held all of Christmas 2025's hours, 20 in 2022; the weights are taken over the stations held. 2025 is the second warmest (69.8 F), not the warmest (2021, 70.3 F): the post says so.
- **q713.** The system notices since 2010 are Flex Alerts, alerts, warnings, Energy Emergency Alerts and their watch, two stages and one load interruption; Restricted Maintenance Operations and transmission emergencies are left out, and the post's words name the kinds. The table ends on 8 October 2026.
- **q712.** The congestion part's weight is the mean of its absolute value over the mean price; the signed mean is small at SPP's North hub in December ($0.13) and negative at the South hub (-$3.65). The post says "the congestion part", not "a cost added".
- **q708.** The question asked the strained days of 2026; none is held for Texas. The post is the answer's held instead: Elliott, Christmas Eve 2022, against January 2026 (q688 of Part AK, the same model).
- **q710.** One winter month is held in both tables (February 2026); the post names it. Offers, not sales.
- **q705, q709, q714:** checked as said. q714's planned plants are EIA-860M's statuses L, P, T, TS, U and V; "planned is not built" is in the post.
- **Not sent:** q701, q702, q704, q706, q707, q711, q717 and q719 (refused as asked); q715 (a forecast of a week already past by the post's day); q718 (pipelines: no place held); q720 (above).

**The readers.** Nine fresh readers: the three personas of rounds Y8 to Y35 (investor, engineer, outsider), word for word, with `batch35.md` changed to `batch36.md`, in three draws of three (`runs/c920/y36_<persona>.txt`). Each reads only `batch36.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q716, New York's and Boston's December, 2026 against 2025.
  - T3: q703, Texas's coldest Christmas Day of eight.
  - T4: q710, batteries' offers in real time against a day ahead.
  - T6: q705, the grid that sent the most power on Christmas Day 2025.
  - T7: q708, a battery's Christmas Eve in Winter Storm Elliott.
  - T8: q713, California's winter emergencies.
  - T10: q712, congestion's weight at the hubs, December against July.
  - T11: q714, batteries against gas waiting to be built.
  - T12: q709, batteries' offers on last winter's coldest day.
- **Positive controls**, word for word as in rounds Y8 to Y35: T2 (Thanksgiving) and T9 (the queue).
- **Negative control:** T5 (eleven weeks).

**The rules, unchanged from round Y29.**
- **R0:** every reader of draw 1 stops, and none writes "cannot say".
- **R4:** the draws in which the outsider stops and nobody writes "cannot say".
- **Valid round:** Thanksgiving passes R4 in at least 2 of 3 draws, and the negative control in at most 1.
- **Kept:**
  - A candidate that survives R0 is kept for every reader.
  - Failing that, a candidate is kept for the trade when every professional stops in at least two draws and at least two pass it on.
- Every fault a reader names is checked against the tables before anything is kept.
