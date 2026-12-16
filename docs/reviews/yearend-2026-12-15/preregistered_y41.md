# Round Y41, registered before any reader answers (chain 920, session 25001, 16 December 2026, 18:30 UTC)

The batch is `batch41.md`: twelve posts. Nine come from Part AQ's answers (`docs/state/c920/questions_aq.md`, `answers/q801` to `q820`).

**Every claim of the batch was checked, not only its figures** (`runs/c920/check_batch41.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included). The checks also cover the words the answers do not carry: the 1891 generators and the Whiting unit's state, kind and MW, and the years of coal receipts held.

**The faults round Y40's readers named were applied before writing:**
- A count of years beside a span (Y40's "seven years" beside 2018 to 2025): no post here counts years.
- A month set against a shorter one: T1 gives kWh a day beside the month's total.
- A sum of prices: T7 sets one mean against another.
- A name a reader would contest: no post calls a balancing authority a grid.

**The faults a reader was likely to name were checked first**, and the posts were written to them:
- **q811.** Only the utilities EIA samples each month, and sellers behind the meter are left out. The post says "homes served by the utilities EIA surveys each month".
- **q815.** Nine generators began in 1891, and the post does not say which was first. Half the capacity began in 2003 or before, by nameplate MW.
- **q802.** Eurostat's EU total counts imports between members. The EU aggregate holds no partner row for December 2019 or 2020, so the shares are set against December 2021.
- **q803.** The tons are the rank total of every key EIA gives, and EIA withholds some. The plants are those with a row.
- **q807.** Hub average, real-time, peak block 16:00 to 21:00 local against all intervals. The span is year to date, the same for every year.
- **q816.** Net summer capacity, all producers. The country's net growth is 162 GW.
- **q814.** AEO2026 names no Reference case, so every case is given. The manufacturing industries are the 18 purchased electricity series, with the bulk chemical hydrogen line left out.
- **q819.** The capability ERCOT counts for winter 2026/27, from the December 2025 CDR, the one held.
- **q817.** The MW out over capacity, summed over plants each day. 2026 is held to 21 October.
- **Not sent:**
  - q801 (distillate only);
  - q804 (France's size);
  - q805 (supplied, not use);
  - q806 (two measures, partial year);
  - q808 (two Phoenix utilities);
  - q809 (no temperature);
  - q810 (2026 is ten months);
  - q813 (a region and a reading of 2005);
  - q820 (two months);
  - q812 and q818 (refused as asked).

**The readers.** Nine fresh readers: the three personas of rounds Y8 to Y40 (investor, engineer, outsider), word for word, with `batch38.md` changed to `batch41.md`, in three draws of three (`runs/c920/y41_<persona>.txt`). Each reads only `batch41.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q811, a December home's electricity, state by state.
  - T3: q815, the oldest generators still running.
  - T4: q802, the EU's gas from Russia and the United States.
  - T6: q803, the coal America's power plants took in.
  - T7: q807, the extra price of Texas's evening hours.
  - T8: q816, the state whose capacity grew the most.
  - T10: q814, factories' electricity in EIA's 2026 outlook.
  - T11: q819, batteries against gas in ERCOT's winter count.
  - T12: q817, the nuclear fleet on New Year's Day.
- **Positive controls**, word for word as in rounds Y8 to Y40: T2 (Thanksgiving) and T9 (the queue).
- **Negative control:** T5 (eleven weeks).

**The rules, unchanged from round Y29.**
- **R0:** every reader of draw 1 stops, and none writes "cannot say".
- **R4:** the draws in which the outsider stops and nobody writes "cannot say".
- **Valid round:** Thanksgiving passes R4 in at least 2 of 3 draws, and the negative control in at most 1.
- **Kept:**
  - A candidate that survives R0 is kept for every reader.
  - Failing that, a candidate is kept for the trade when every professional stops in at least two draws and at least two pass it on.
  - R4 alone keeps nothing (rounds Y35 to Y40).
- Every fault a reader names is checked against the tables before anything is kept.
