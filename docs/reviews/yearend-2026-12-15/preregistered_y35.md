# Round Y35, registered before any reader answers (chain 920, session 25001, 16 December 2026, 14:21 UTC)

The batch is `batch35.md`: twelve posts. Nine come from Part AK's answers (`docs/state/c920/questions_ak.md`, `answers/q681` to `q700`).

**Every claim of the batch was checked, not only its figures** (`runs/c920/check_batch35.py`, kept in the window's run folder: 10 checks, 0 differ, the twelve weekdays included).

**The faults a reader was likely to name were checked first** (`runs/c920/precheck_y35.py` and its output), and the posts were written to them:
- **q693 not sent.** California's power plants put out 32% less CO2 in 2026 and the Northwest's area BPAT 34% less, but the months are too uneven to post as a cut:
  - BPAT's six months to June sit 42% to 87% below 2025's; from July they run from 26% below to 92% above.
  - California's six months to June sit 42% to 61% below; the months after run from 37% below to 7% above.
  - The question asked per unit of power, and the table holds no power beside the CO2.
  - The table does not say why. Water for the dams, the sun, and California's change of source at 16 December 2025 are all possible.
- **q683.** The cold week's mean is moved by its dearest hours: seven hours of responsive reserve above $100, the dearest $999.02. The post says the mean and names the dearest hour. The medians also rise (from $0.55 to $4.00 for responsive reserve), but they are not in the post.
- **q688.** January 2026's $11,330 is the top month of 2026, but every month of 2026 earned a small fraction of 2018 to 2023's months (August 2023 alone $219,944). The post keeps to the answer: January's share of January to October. A model of a battery, not what any battery earned.
- **q684.** The question asked winter against summer. The answer's own figures carry the stronger line: last winter Canada bought back 7.7 of the 9.1 TWh it sold, a net of 1.4 TWh against about 10.5 TWh in the average winter of 2016 to 2025 (three times the mean winter month, 30 months). No cause is in the table.
- **q697.** Only 2025 is read, so the post does not say "not Quebec" or "for the first time".
- **q689.** No share of the year's hours is said: the table's last month is part of December. The constraint's name is the table's; "a phase shifter" is what its name says (PHSHFT), and no place is named.
- **q687, q682, q694, q690:** checked as said. q687's "sold" is the cleared energy of the offers held.
- **Not sent:** q685, q686, q691 and q696 (refused as asked); q693 (above); q681 (one small area's rise, a measure readers would have to learn); q692 (SPP's reserves +6%: flat); q698 (Brazil's new plants: abroad, and 155 carry no date); q699 (the UK's imports, provisional, +3%); q700 (Luxembourg's solar: abroad and small).

**The readers.** Nine fresh readers: the three personas of rounds Y8 to Y34 (investor, engineer, outsider), word for word, with `batch34.md` changed to `batch35.md`, in three draws of three (`runs/c920/y35_<persona>.txt`). Each reads only `batch35.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q683, Texas's reserve prices in the cold week.
  - T3: q688, January's share of a battery's year.
  - T4: q687, batteries' offers at high prices.
  - T6: q682, last winter's coldest hour by grid.
  - T7: q684, Canada's power trade last winter.
  - T8: q697, Ontario's exports.
  - T10: q689, the most binding constraint.
  - T11: q694, the balancing areas' generation in 2025.
  - T12: q690, battery sites' prices against the hub.
- **Positive controls**, word for word as in rounds Y8 to Y34: T2 (Thanksgiving) and T9 (the queue).
- **Negative control:** T5 (eleven weeks).

**The rules, unchanged from round Y29.**
- **R0:** every reader of draw 1 stops, and none writes "cannot say".
- **R4:** the draws in which the outsider stops and nobody writes "cannot say".
- **Valid round:** Thanksgiving passes R4 in at least 2 of 3 draws, and the negative control in at most 1.
- **Kept:**
  - A candidate that survives R0 is kept for every reader.
  - Failing that, a candidate is kept for the trade when every professional stops in at least two draws and at least two pass it on.
- Every fault a reader names is checked against the tables before anything is kept.
