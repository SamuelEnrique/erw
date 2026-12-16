# Round Y42, registered before any reader answers (chain 920, session 25001, 16 December 2026, about 18:56 UTC)

The batch is `batch42.md`: twelve posts. Nine come from Part AR's answers (`docs/state/c920/questions_ar.md`, `answers/q821` to `q840`). Every one of them is from a table held to November or December 2026, and every post is dated between 17 and 31 December 2026, so no post quotes a year-old figure as news (round Y41's fault).

**Every claim of the batch was checked, not only its figures** (`runs/c920/check_batch42.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included). The checks also cover the words the answers do not carry:
- that 1990 holds December days for jet fuel;
- the first year of SPP's daily curtailment, 2014;
- the last hour of ERCOT's ORDC adder and the first of the new reliability adder;
- the IMF table's first month, January 2019, behind "since 2019".

**The faults round Y41's readers named were applied before writing:**
- **Stale figures:** none older than November 2026 is put first.
- **"Burn" and "built":** T6 says "curtailed" and "could have made"; T7 says "used"; T11 says "capacity on outage".
- **A mean pulled by spikes:** T10 gives the hours above zero beside the mean.
- **One-sided framing:** T3 names the 2022 peak beside the rise.

**The faults a reader was likely to name were checked first**, and the posts were written to them:
- **q821.** Prices in dollars of the day: the post says "before inflation". The span is 1 to 8 December, the same days each year.
- **q827.** The IMF series are Europe's and Asia's: no US price is held, so the post sets none.
- **q833.** SPP's own footprint, not its western part (from April 2026).
- **q834.** The share is curtailed over curtailed plus produced.
- **q830.** ERCOT's native load by weather zone; the West zone is the fastest, North Central the largest rise.
- **q822.** Managed money only, the first report of each December.
- **q838.** In 2025 the adder in the energy price is RTORPA plus RTORDPA, then RTRDPA from 5 December; in 2026 RTRDPA alone.
- **q835.** SPP's own footprint; capacity on outage, planned and forced together.
- **q831.** CAISO's batteries, the positive part (sending power), 4 to 9 pm Pacific.

**Not sent:**
- q823 (no distillate series);
- q824, q837 and q840 (no December 2025 held);
- q825 (no floor price);
- q826 (a market few follow);
- q828 (two grids, one falling);
- q829 (the same pair as Y41's q808);
- q832 (ERCOT's 2025 hours hold no charging);
- q836 (a forecast's miss);
- q839 (prices few follow).

**The readers.** Nine fresh readers: the three personas of rounds Y8 to Y41 (investor, engineer, outsider), word for word, with `batch41.md` changed to `batch42.md`, in three draws of three (`runs/c920/y42_<persona>.txt`). Each reads only `batch42.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q821, jet fuel before the holiday flights.
  - T3: q827, gas in Europe and Asia.
  - T4: q833, wind held back in the central plains.
  - T6: q834, solar and wind held back in California.
  - T7: q830, West Texas's electricity use.
  - T8: q822, funds' bets on natural gas.
  - T10: q838, Texas's real-time price adder.
  - T11: q835, power plants out in the central plains.
  - T12: q831, California's batteries in December evenings.
- **Positive controls**, word for word as in rounds Y8 to Y41: T2 (Thanksgiving) and T9 (the queue).
- **Negative control:** T5 (eleven weeks).

**The rules, unchanged from round Y29.**
- **R0:** every reader of draw 1 stops, and none writes "cannot say".
- **R4:** the draws in which the outsider stops and nobody writes "cannot say".
- **Valid round:** Thanksgiving passes R4 in at least 2 of 3 draws, and the negative control in at most 1.
- **Kept:**
  - A candidate that survives R0 is kept for every reader.
  - Failing that, a candidate is kept for the trade when every professional stops in at least two draws and at least two pass it on.
  - R4 alone keeps nothing (rounds Y35 to Y41).
- Every fault a reader names is checked against the tables before anything is kept.
