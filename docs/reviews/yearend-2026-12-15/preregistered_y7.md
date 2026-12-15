# Round Y7, registered before any reader answers (chain 920, session 25001, 15 December 2026)

The batch is `batch7.md`, twelve posts, from Part I's answers (`docs/state/c920/questions_i.md`, `answers/q121` to `q140`).

**The readers.** Nine fresh readers: the three personas of `docs/reviews/kill-step-2026-12-11/prompts.md` (investor, engineer, outsider), word for word with its common tail, in three draws of three. Each reads only `batch7.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q127, Christmas Day the quietest day of last winter.
  - T3: q121, the price of crude oil, 2026 against 2025.
  - T4: q122, Henry Hub's dearest day of 2026.
  - T6: q123, gasoline at Christmas against the summer, 1991 to 2025.
  - T7: q130, home energy as a share of income, poorest against richest.
  - T8: q131 and q132, coal plants still running and their age.
  - T10: q134, wind's share of each state's power.
  - T11: q135, hours when wind and sun made more than a third.
  - T12: q137, the US a net seller of oil and fuel.
- **Positive controls**, in the words of rounds Y1 to Y6:
  - T2, Thanksgiving.
  - T9, the queue. It passed two draws of three in Y4 and none in Y5 or Y6.
- **Negative control:** T5, eleven weeks of falling gasoline.

**Scoring.** As in Y1 to Y6: R0 on draw 1, and R4 over three draws, with every named fault checked against the tables. The round is valid for R4 when Thanksgiving passes at least two draws and the negative control at most one. The queue is reported, not required.

**Where the figures come from.** Every figure in the candidates is a figure of `answers/answersI.json`, recounted by route 2 (`count_check_i.txt`, 78 figures, 0 differ), or a rounding of one. Some words are the editor's, not the tables'.

| Words in the batch | What the table gives |
|---|---|
| "a typical winter day" | the median of the 90 days of December 2025 to February 2026 (the mean of the 45th and 46th) |
| "electricity use", T1 | EIA-930 daily demand of the lower 48 (US48), each area's own local day |
| "US crude oil" | the WTI spot price at Cushing, Oklahoma |
| "early December" | 8 December 2026, the table's last trading day |
| "its average for the year so far", T4 | the mean of trading days, 1 January to 8 December 2026 |
| "the second half of December" and "the summer" | weeks dated 15 to 31 December, and June to August |
| "about $2,000" | $1,999 |
| "the poorest" and "the richest" households | LEAD 2022 income brackets under 30% and 150% and over of area median income; 50 states and DC |
| "coal power plants" | plant ids with an operating unit of conventional steam coal in EIA-860M of October 2026, industrial plants included |
| "the electricity generated in Iowa" | EIA-923 net generation of Iowa's plants, not what Iowans use |
| "the same hours of 2025" | the 5,691 calendar hours of 1 January to 4 December held whole (every region, every fuel) in both years |
| "sold ... more than it bought" | EIA net imports of crude oil and products below zero, a mean of months |
