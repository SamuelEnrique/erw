# Round Y10, registered before any reader answers (chain 920, session 25001, 15 December 2026)

The batch is `batch10.md`, twelve posts, from Part L's answers (`docs/state/c920/questions_l.md`, `answers/q181` to `q200`).

**The readers.** Nine fresh readers: the three personas of `docs/reviews/kill-step-2026-12-11/prompts.md` (investor, engineer, outsider), word for word with its common tail, in three draws of three. Each reads only `batch10.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q193, Texas's grid batteries by hour of the day.
  - T3: q200, Henry Hub in December against December.
  - T4: q189, what each kind of plant made against what it could make.
  - T6: q199, no new nuclear reactor under construction.
  - T7: q192, rooftops' share of solar power.
  - T8: q183, homes' electricity against the country's gasoline, in dollars.
  - T10: q184, businesses' electricity by state since 2021.
  - T11: q194, imported crude against what the refineries ran.
  - T12: q191, nuclear's share by state.
- **Positive controls**, word for word as in rounds Y8 and Y9:
  - T2, Thanksgiving.
  - T9, the queue.
- **Negative control:** T5, eleven weeks of falling gasoline.

**Not sent.**
- q181 answers the negative control's own fact: regular gasoline fell 11 weeks in a row to the week of 7 December, $1.01 a gallon. The readers meet that fact as hype in T5 in every round; a plain version beside it would muddy the control. It is kept for Samuel as a candidate of its own (see `candidates.md`).
- q198 (December's first two weeks 6.8% below 2025's): the table holds no temperature, so the post could not say why.
- q186, q187, q188, q190, q196 and q197: see `candidates.md`. q182, q185 and q195 were refused by name.

**Scoring.** As in Y1 to Y9: R0 on draw 1, and R4 over three draws, with every named fault checked against the tables. The round is valid for R4 when Thanksgiving passes at least two draws and the negative control at most one. The queue is reported, not required.

**Where the figures come from.** Every figure in the candidates is a figure of `answers/answersL.json`, recounted by route 2 where it is a headline (`count_check_l.txt`, 89 figures, 0 differ), or a rounding of one. Some words are the editor's, not the tables'.

| Words in the batch | What the table gives |
|---|---|
| "grid batteries", T1 | EIA-930 hourly net generation from storage, EIA's Texas region (ERCOT), MW, 1 January to 14 December 2026, the mean of each Central-time hour; below zero is charging |
| "charge mostly in the late morning, not at night" | the mean is below zero in the hours starting 0 to 4, 8 to 16 and 23; most negative at 10:00 (-4,292 MW), -2,216 MW at noon, -764 MW from midnight to 6 am on average |
| "Henry Hub", T3 | EIA daily Henry Hub spot price, USD per million Btu; 6 trading days of 1 to 8 December 2026 against the same span of 2025 (5.007) |
| "could have made running flat out all year", T4 | EIA-923 net generation, US, 2025, over EIA-860M (October 2026) net summer capacity of each generator operating or on standby, times the hours of 2025 it stood, units retired in 2025 counted to their retirement month |
| "Solar farms", T4 | utility-scale solar (SUN) and solar generators of the 860M |
| "No new nuclear reactor is being built", T6 | EIA-860M of October 2026, planned generators: of the five nuclear units, none has a construction status (U, V, TS); Kemmerer is L, the four of Project Matador are P |
| "The last to switch on was Vogtle's newest unit, in 2024" | q171: the newest operating nuclear unit first ran in 2024 (Vogtle) |
| "Rooftop panels", T7 | EIA's small-scale solar (DPV, under 1 MW, an estimate), against utility-scale (SUN); January to September |
| "homes paid ... for electricity", T8 | EIA-861M residential sales times the residential average price, each month, January to July |
| "The gasoline the country used ... at the price of regular" | EIA product supplied of finished motor gasoline (households and businesses), times the month's mean weekly retail price of regular; a floor, since dearer grades are not held |
| "businesses", T10 | EIA-861M commercial sector retail sales, January to September of 2021 and 2026 |
| "imported ... crude", T11 | EIA weekly estimates: crude imports (WCRIMUS2), net imports (WCRNTUS2) and refiners' net input of crude (WCRRIUS2), the means of the weeks dated in 2016 and 2026 (to 27 November) |
| "In 22 states and DC, none", T12 | EIA-923, 2025: 28 of the 51 (states and DC) made any nuclear power |
