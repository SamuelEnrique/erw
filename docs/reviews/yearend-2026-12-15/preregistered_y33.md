# Round Y33, registered before any reader answers (chain 920, session 25001, 16 December 2026, 12:43 UTC)

The batch is `batch33.md`: twelve posts. Nine come from Part AI's answers (`docs/state/c920/questions_ai.md`, `answers/q641` to `q660`).

**Every claim of the batch was checked, not only its figures** (`runs/c920/check_batch33.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included).

**The faults a reader was likely to name were checked first** (`runs/c920/precheck_y33.py` and its output), and the posts were written to them:
- **q650.** The answer said 2026's evening-to-midday gap ($13.80) is the widest of any year; it is, but only just: 2022 was $13.68 and 2025 $13.65. T3 gives all three and says "about $14 since 2022, against under $1 in every year from 2015 to 2020". The gap is the median of 4 to 9 pm less the median of noon to 4 pm, real-time prices at ERCOT's hub average; 2026 runs to 14 December (33,408 intervals). No cause is said: the table gives prices only.
- **q642.** The table holds no weekly use of gas, so T4 speaks of withdrawals from storage and says a withdrawal is not all the gas burned. 359 bcf ties the week to 5 January 2018 for the largest since the first week held (8 January 2010). The newest week held is 16 October 2026, so the coming winter is not in it, and T4 says so. No weather is said: the table holds none.
- **q644.** Winter is February 2026 only (the table begins on 1 February 2026); summer is 1 June to 27 August 2026 (88 days). Hours on the Central clock, named by the hour they begin; telemetry, not settlement. T7 says "February is the one winter month held" and "from June to late August".
- **q651.** The answer's sentence said "oil sands among it"; the table does not name industries, so T6 does not.
- **q653.** Physical trade across the border, 1970 to 2024. Every year from 2001 to 2022 was a net import (checked year by year); 2023 a small net export (0.07 TWh).
- **q654.** Eurostat's total of the activities it lists for Germany; 2020 set aside (a split not reported). Use, not output: T11 says so.
- **q656.** Gross production, 1990 to 2024; 2022 the lowest year held.
- **q647.** The error is the sum of each hub-hour's absolute miss over the sum of actual output, December to February and June to August by UTC month, at SP15, NP15 and ZP26.
- **q657.** DESNZ's regional capacity at year end; "other sites" not placed in a region are left out of the regions.
- **Not sent:** q641 and q646 (refused as asked); q643 (2025 only, and half the gas's cost withheld); q645 (less sun in December: not new); q648 (California's load not held); q649 (no megawatts); q652 (the table holds Wednesdays only); q655, q658, q659 and q660 (weaker for an American feed).

**The readers.** Nine fresh readers: the three personas of rounds Y8 to Y32 (investor, engineer, outsider), word for word, with `batch32.md` changed to `batch33.md`, in three draws of three (`runs/c920/y33_<persona>.txt`). Each reads only `batch33.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q653, Austria a net exporter.
  - T3: q650, Texas's evening against midday.
  - T4: q642, last winter's gas withdrawal.
  - T6: q651, Canada's industry's own power.
  - T7: q644, Texas's batteries' winter morning.
  - T8: q656, France's reactors.
  - T10: q647, California's solar forecast in winter.
  - T11: q654, German industry's electricity.
  - T12: q657, the UK's solar by region.
- **Positive controls**, word for word as in rounds Y8 to Y32: T2 (Thanksgiving) and T9 (the queue).
- **Negative control:** T5 (eleven weeks).

**The rules, unchanged from round Y29.**
- **R0:** every reader of draw 1 stops, and none writes "cannot say".
- **R4:** the draws in which the outsider stops and nobody writes "cannot say".
- **Valid round:** Thanksgiving passes R4 in at least 2 of 3 draws, and the negative control in at most 1.
- **Kept:**
  - A candidate that survives R0 is kept for every reader.
  - Failing that, a candidate is kept for the trade when every professional stops in at least two draws and at least two pass it on.
- Every fault a reader names is checked against the tables before anything is kept.
- T1 speaks of Austria, T6 of Canada, T8 of France, T11 of Germany and T12 of the UK. A reader who calls the batch far from home names the reader's place, not a fault of one post.
