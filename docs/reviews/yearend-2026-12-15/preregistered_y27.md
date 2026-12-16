# Round Y27, registered before any reader answers (chain 920, session 25001, 16 December 2026, 09:58 UTC)

The batch is `batch27.md`: twelve posts. Nine come from Part AC's answers (`docs/state/c920/questions_ac.md`, `answers/q521` to `q540`).

**Every claim of the batch was checked, not only its figures** (`runs/c920/check_batch27.py`, kept in the window's run folder: 9 checks, 0 differ).

**The faults a reader was likely to name were checked first** (`runs/c920/precheck_y27.py` and its output), and the posts were written to them:
- **q523.** Salt caverns' share of working gas swings through the year (8.1% to 13.8% at the month ends of 2025), so T1 says "about a tenth" and gives July 2026 as the newest month. Their share of withdrawals rose from 18.8% in 2016 to 23.6% in 2025, though not every year (2018 and 2020 dipped): T1 gives the two ends only. "More than once a year": 2025's withdrawals were 2.5 times salt's fullest month-end in 2025.
- **q529.** Estonia's turn came in 2019, not in 2025: its own share was over 100% every year from 2005 to 2018 but 2009 (99%), and under 100% every year since (lowest 61% in 2020). T3 says so; it names no cause (the table holds none).
- **q527.** Eurostat's EU figure is the members' imports summed, so what they bought from each other counts (11.0% of 2024's, 9.8% of 2021's): T4 says so. Russia's share was 21.5% in 2022 and 0.9% in 2023; no cause is named.
- **q525.** Winter is October to March; January to March 2026 are provisional (BFE's flag): T6 says so. 85% is not the least: 2016-17 was 76% and 2021-22 83%. T6 claims no record.
- **q522.** 2025 is the newest whole year; January's ratio to May was 4.1 in 2023 and 5.4 in 2024, so 2025's 5.5 is not typical of every year. T7 gives 2025 only.
- **q531.** The median rose every year since 2021 ($50, $51, $55, $60): T10 says so and names 2021's low. Medians over projects, not weighted by size; before tax credits.
- **q530.** StatCan's top line counts the oil sands' bitumen: T11 says so. 2016 is the first year held.
- **q540.** MECS Table 3.2 is fuel use only: feedstock is not in it, so T12 says so. 2022 is the newest survey.
- **Not sent:** q535 (shale's share peaked at 76% in 2019 and fell to 67% in 2021, the last year held: stale and turning); q521 (eleven regions within 20% of each other); q524, q526's siblings and the rest are notes; q528, q531's cost to build, q532, q533, q537 and q539 are refused in whole or part.

**The readers.** Nine fresh readers: the three personas of rounds Y8 to Y26 (investor, engineer, outsider), word for word, with `batch26.md` changed to `batch27.md`, in three draws of three (`runs/c920/y27_<persona>.txt`). Each reads only `batch27.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q523, salt caverns.
  - T3: q529, Estonia.
  - T4: q527, EU coal and Russia.
  - T6: q525, Switzerland's winter.
  - T7: q522, homes' gas in January.
  - T8: q526, Ireland's wind in winter.
  - T10: q531, the solar farm's cost.
  - T11: q530, Canada's crude.
  - T12: q540, chemicals' fuel.
- **Positive controls**, word for word as in rounds Y8 to Y26: T2 (Thanksgiving) and T9 (the queue).
- **Negative control:** T5 (eleven weeks).

**The rules, unchanged from round Y26.**
- **R0:** every reader of draw 1 stops, and none writes "cannot say".
- **R4:** the draws in which the outsider stops and nobody writes "cannot say".
- **Valid round:** Thanksgiving passes R4 in at least 2 of 3 draws, and the negative control in at most 1.
- **Kept:**
  - A candidate that survives R0 is kept for every reader.
  - Failing that, a candidate is kept for the trade when every professional stops in at least two draws and at least two pass it on.
- Every fault a reader names is checked against the tables before anything is kept.
