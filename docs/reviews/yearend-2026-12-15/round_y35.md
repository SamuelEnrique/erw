# Round Y35: nine readers on Part AK's candidates (chain 920, session 25001, 16 December 2026, about 14:21 UTC)

**Two are kept, both for the trade: T7 (q684, Canada's power trade last winter) and T3 (q688, January's share of a battery's year).** None survives R0: no outsider stopped for any candidate.
- T7: every investor and every engineer stopped in every draw; six pass-ons.
- T3: every investor stopped in every draw and the engineer in two of three; three pass-ons.

**Setup.**
- The round was registered in `preregistered_y35.md` (committed at 14:20 UTC) before any reader answered. The batch is `batch35.md`.
- Every answer is kept word for word in `answers/y35_d<draw>_<persona>.md`, copied from the session's own record by `runs/c920/save_y35.py`.
- The persona prompts are those of round Y34, with `batch34.md` changed to `batch35.md` (`runs/c920/y35_<persona>.txt`).
- The tally is `runs/c920/tally_y35.py` (output `tally_y35.out`). The faults are checked by `runs/c920/faults_y35.py` (output `faults_y35.out`).
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q683 Texas's reserve prices in the cold week | Y Y n | Y Y Y | n n n | 0 | every outsider | 0 | dies |
| T2 | control: Thanksgiving | n n Y | n n n | Y Y Y | 4 | none | 3 | dies |
| T3 | q688 January's share of a battery's year | Y Y Y | n Y Y | n n n | 3 | every outsider | 0 | dies |
| T4 | q687 batteries' offers at high prices | Y n Y | Y Y Y | n n n | 1 | every outsider | 0 | dies |
| T5 | negative control: eleven weeks | n n n | n n n | Y Y Y | 2 | every investor, every engineer | 0 | dies |
| T6 | q682 last winter's coldest hour by grid | n n n | n n n | n n Y | 0 | none | 1 | dies |
| T7 | q684 Canada's power trade last winter | Y Y Y | Y Y Y | n n n | 6 | the outsider of draw 2 | 0 | dies |
| T8 | q697 Ontario's exports | n n n | Y n Y | n n n | 0 | none | 0 | dies |
| T9 | control: the queue | n n n | n n n | Y Y Y | 0 | none | 3 | dies |
| T10 | q689 the most binding constraint | n n n | Y Y Y | n n n | 0 | every outsider | 0 | dies |
| T11 | q694 the balancing areas in 2025 | n n n | n n n | n n n | 0 | every outsider | 0 | dies |
| T12 | q690 battery sites against the hub | n n n | n n n | n n n | 0 | every outsider | 0 | dies |

**The round is valid.** Thanksgiving passes R4 in 3 draws of 3 (at least 2 needed); the negative control in none (at most 1 allowed).

## The faults the readers named, checked against the tables

- **T7, "no cause: drought?":** the table holds no cause. Every reader who stopped guessed low water at the dams; the finding names none.
- **T7, "one-off or lasting?":** the table answers part of it. Canada's net sales to the US in each winter held (deliveries less purchased receipts, December to February):
  - 2008-09 to 2022-23: 5.7 to 16.5 TWh;
  - 2023-24: 2.3 TWh;
  - 2024-25: 6.5 TWh;
  - 2025-26: 1.4 TWh, the least of the 18 winters held.
  - Two of the last three winters are the two least held. The finding says so (q684 extended in both routes, 485 figures, 0 differ).
- **T7, "'sold' is physical flow":** Statistics Canada's deliveries and purchased receipts. The finding says "delivered" and "bought back", as the post did.
- **T3, "a quarter of its year is ten months":** right. The table ends with October 2026, and the finding says "of January to October".
- **T3, "perfect foresight?":** the model has two strategies. The day-ahead schedule, used here, is not the perfect-foresight upper bound; with perfect foresight January is $11,334, nearly the same. The finding names the schedule.
- **T3, "$41k a MW over ten months looks thin" (I d1):** the table bears it out. January to October 2026 is the least of the nine years held (2018 to 2026):
  - 2026: $41,330;
  - 2025: $46,887;
  - 2024: $98,015;
  - 2023: $403,871, so 2026 is 90% below it;
  - 2021: $3.3 million, with February's storm.
  - The finding carries this as its second line (q688 extended in both routes).
- **T1, "19 times off a near-zero base; a few hours carry the mean":** right, and it dies with no pass-on. The week's seven dearest hours carry 62% of its responsive reserve sum; the median hour rose from $0.55 to $4.00.
- **T4, "'hold back' reads a strategy into offer curves":** fair, and it dies with one pass-on.
- **T6, "Texas's 0.4 F is a tie, not milder; one hour is a thin measure":** fair, and it dies.
- **T8, "Quebec's fall is the real story, buried":** the table bears it out. Quebec's exports to the US were 27.6 TWh in 2017, 22.6 TWh in 2022 and 4.2 TWh in 2025. The figures for years before 2025 are the precheck's (`faults_y35.out`), not the answer's.
  - It is the same story as T7 from another table. T7 is kept, so T8 is not sent again.
  - "39% is 40%" (E d2): 12.48 of 31.64 TWh is 39.4%; the reader divided rounded figures.
- **T10, "hours without shadow prices say nothing of cost; 2026 is not finished":** fair, and it dies with no pass-on.

## Kept

- **Y20 (q684), for the trade:** Canada sold the US hardly any power on balance last winter: 1.4 TWh net, the least of 18 winters held, against about 10.5 TWh in the average winter of 2016 to 2025.
- **Y21 (q688), for the trade:** last January paid a modelled Texas battery more than a quarter of its January to October; and that ten months' total, $41,330 a MW, is the least of nine years held.

The two are written up in `docs/state/c920/candidates.md` (Part AK).
