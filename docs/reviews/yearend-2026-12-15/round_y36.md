# Round Y36: nine readers on Part AL's candidates (chain 920, session 25001, 16 December 2026, about 15:04 UTC)

**Three are kept, all for the trade: T4 (q710, batteries' offers in real time against a day ahead), T7 (q708, a battery's Christmas Eve in Winter Storm Elliott) and T11 (q714, batteries against gas waiting to be built).** None survives R0: no outsider stopped for any candidate but T1, and T1's draw-1 outsider did not.
- T4: every investor and every engineer stopped in every draw; six pass-ons.
- T7: every investor and every engineer stopped in every draw; three pass-ons.
- T11: every investor and every engineer stopped in every draw; four pass-ons.

**Setup.**
- The round was registered in `preregistered_y36.md` (committed at 15:03 UTC) before any reader answered. The batch is `batch36.md`.
- Every answer is kept word for word in `answers/y36_d<draw>_<persona>.md`, copied from the session's own record by `runs/c920/save_y36.py`.
- The persona prompts are those of round Y35, with `batch35.md` changed to `batch36.md` (`runs/c920/y36_<persona>.txt`).
- The tally is `runs/c920/tally_y36.py` (output `tally_y36.out`). The faults are checked by `runs/c920/faults_y36.py` (output `faults_y36.out`).
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q716 New York's and Boston's December | Y n Y | n n Y | n Y Y | 0 | none | 2 | dies |
| T2 | control: Thanksgiving | n Y n | n n n | Y Y Y | 3 | none | 3 | dies |
| T3 | q703 Texas's coldest Christmas Day | n n n | n n n | n n n | 0 | none | 0 | dies |
| T4 | q710 batteries' offers, real time against day ahead | Y Y Y | Y Y Y | n n n | 6 | every outsider | 0 | dies |
| T5 | negative control: eleven weeks | Y Y Y | n n Y | Y Y Y | 2 | every investor, every engineer | 0 | dies |
| T6 | q705 Christmas Day's top exporter | n n n | n n n | n n n | 0 | every outsider | 0 | dies |
| T7 | q708 a battery's Christmas Eve in Elliott | Y Y Y | Y Y Y | n n n | 3 | the outsider of draw 2, the outsider of draw 3 | 0 | dies |
| T8 | q713 California's winter notices | n n n | Y n n | n n n | 0 | none | 0 | dies |
| T9 | control: the queue | Y n n | n n n | Y Y Y | 0 | none | 3 | dies |
| T10 | q712 congestion at the hubs, December against July | n n n | Y n n | n n n | 0 | every outsider | 0 | dies |
| T11 | q714 batteries against gas, planned | Y Y Y | Y Y Y | n n n | 4 | the outsider of draw 3 | 0 | dies |
| T12 | q709 batteries' offers on the coldest day | n n n | n Y n | n n n | 0 | every outsider | 0 | dies |

**The round is valid.** Thanksgiving passes R4 in 3 draws of 3 (at least 2 needed); the negative control in none (at most 1 allowed).

T1 (New York's mild December) passes R4 in 2 draws of 3, the outsider alone, with no pass-on. By the rule registered for rounds Y35 and Y36, R4 alone keeps nothing; it is not kept.

## The faults the readers named, checked against the tables

- **T7, "$20,617 for a 2-hour battery implies a spread above the $5,000 cap" (E d3) and "an energy-only model ignores ancillary services" (E d2):** the table answers both. On 24 December 2022 the modelled battery earned $21,371 a MW from reserves and lost $754 on energy (it held its charge for the reserves); ERCOT's hub average day-ahead price that day ran from $52 to $2,539 a MWh. The finding says it came from reserves (q708 extended in both routes).
- **T7, "the best day against an ordinary month is cherry-picked":** the comparison is the post's frame, and the finding keeps the window: $29,122 over Elliott's eleven days, of which 24 December was 71% and 23 December $5,193; the other nine days $189 to $901.
- **T7, "a model, not a real asset":** said in the post and kept: the ERW's model at the hub average, on the day-ahead schedule.
- **T11, "much of EIA's planned list is early and soft" and "gas still leads nationally":** the table answers it by status. Of what is under construction or built and waiting (EIA-860M statuses U, V and TS), batteries hold 23.3 GW against gas's 13.1 GW; gas's national lead lies in plants planned with no approval sought yet (status P: 39.7 GW of gas against 20.2 GW of batteries). The finding carries this (q714 extended in both routes, 217 figures, 0 differ).
- **T11, "nameplate GW of short batteries is not firm gas; a count of grid areas weighs tiny ones the same":** fair. The finding gives GW by source and says nameplate; the count of areas is dropped.
- **T11, "likely data-centre driven":** the table's data-center column is zero for every planned gas and battery cell, so the finding names no cause.
- **T4, "high day-ahead offers keep the batteries out of day-ahead energy while they carry reserves":** a reading of the offers the table does not test; the finding says offers, not why. "Far cheaper" (three readers): the finding states the shares and drops "far".
- **T4, "one month":** February 2026 is the one winter month both tables hold; the finding names it.
- **T12, "181 GWh is offered MW summed over the hours, more than the fleet can store":** right; the table's MWh is a MW for an hour of offers. T12 dies.
- **T10, "the congestion part is measured against a reference bus; one month against one month":** fair, and it dies with no pass-on.
- **T1, "two sources; last December was cold":** fair; it is not kept.

**A note on the record.** The commit that extended route 1 for these faults (`d5d9ab56e`) lost its two dollar figures to the shell in its message: they are $21,371 and -$754, as above and in `answersAL.json`.

## Kept

- **Y22 (q710), for the trade:** in February 2026 Texas's batteries offered 41% of their real-time energy at $100 a MWh or less, against 9% of their day-ahead offers.
- **Y23 (q708), for the trade:** on Christmas Eve 2022, in Winter Storm Elliott, a modelled 2-hour Texas battery would have earned $20,617 a MW in one day, nearly all from reserves: more than in all of January 2026.
- **Y24 (q714), for the trade:** Texas's grid has more batteries than gas waiting to be built, 24.2 GW against 17.4 GW; across the country, of what is under construction or built and waiting to start, batteries lead 23.3 GW to 13.1 GW.

The three are written up in `docs/state/c920/candidates.md` (Part AL).
