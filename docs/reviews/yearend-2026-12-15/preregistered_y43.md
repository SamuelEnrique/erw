# Round Y43, registered before any reader answers (chain 920, session 25001, 16 December 2026, about 19:25 UTC)

The batch is `batch43.md`: twelve posts. Nine come from Part AS's answers (`docs/state/c920/questions_as.md`, `answers/q841` to `q860`). Every one of them is from a table held to November or December 2026, and every post is dated between 17 and 31 December 2026.

**Every claim of the batch was checked, not only its figures** (`runs/c920/check_batch43.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included). The checks also cover the words the answers do not carry:
- that LONESTAR_RN and ALP_BESS_RN are resource nodes in ERCOT's table;
- that 00:00 UTC on 9 December is 6 pm Central on 8 December;
- that MISO's ratio is above ten (10.5).

**The faults round Y42's readers named were applied before writing:**
- **A share over days that lack one part:** T1's share is outage over capacity on the same 15 days, both held every day for all 95 reactors.
- **A rise that may be more plants, not more held back:** no post sets a quantity without what it is out of, where the table holds it (T1, T11).
- **"West Texas" for a weather zone:** T3 names ERCOT's load zones as ERCOT does.

**The faults a reader was likely to name were checked first**, and the posts were written to them:
- **q857.** Every reactor in the table (95 each day); planned refuelling outages and forced outages together (the table does not part them).
- **q852.** The table holds real-time prices for four load zones only; the post says "the four zones held".
- **q853.** ERCOT's queue holds no withdrawn projects: the post says "and are still in it" and "withdrawn projects are not in the list".
- **q842.** Resource nodes only; the hub is ERCOT's hub average.
- **q859.** A negative total interchange is a net import; only the days held in both years.
- **q847.** The three trading zones summed, the hours with sun forecast or made.
- **q858.** The median evening less midday price, the ERW's own derived table, October and November 2026 only.
- **q860.** The high sustained limit is what the plants could have made, not what they made.
- **q851.** The table ends 17 November 2026: the post says November.

**Not sent:**
- q841 (no December 2025; September against December is the season);
- q843 (a component few follow);
- q844 (a limit's name few would know);
- q845 and q846 (small changes);
- q848 (no December 2025);
- q849 (small changes, two areas);
- q850 (the season, not growth);
- q854 (a cluster window's timing);
- q855 (no request held after 2023);
- q856 (a forecast).

**The readers.** Nine fresh readers: the three personas of rounds Y8 to Y42 (investor, engineer, outsider), word for word, with `batch42.md` changed to `batch43.md`, in three draws of three (`runs/c920/y43_<persona>.txt`). Each reads only `batch43.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q857, nuclear capacity out of service.
  - T3: q852, Texas's real-time prices.
  - T4: q853, gas in ERCOT's queue.
  - T6: q842, Texas's dearest node.
  - T7: q859, the Midwest's imports.
  - T8: q847, California's solar forecast.
  - T10: q858, Texas's evening premium.
  - T11: q860, Texas's darkest, calmest hour.
  - T12: q851, gas passing coal in emissions.
- **Positive controls**, word for word as in rounds Y8 to Y42: T2 (Thanksgiving) and T9 (the queue).
- **Negative control:** T5 (eleven weeks).

**The rules, unchanged from round Y29.**
- **R0:** every reader of draw 1 stops, and none writes "cannot say".
- **R4:** the draws in which the outsider stops and nobody writes "cannot say".
- **Valid round:** Thanksgiving passes R4 in at least 2 of 3 draws, and the negative control in at most 1.
- **Kept:**
  - A candidate that survives R0 is kept for every reader.
  - Failing that, a candidate is kept for the trade when every professional stops in at least two draws and at least two pass it on.
  - R4 alone keeps nothing (rounds Y35 to Y42).
- Every fault a reader names is checked against the tables before anything is kept.
