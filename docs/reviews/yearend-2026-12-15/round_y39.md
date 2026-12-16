# Round Y39: nine readers on Part AO's candidates (chain 920, session 25001, 16 December 2026, about 17:55 UTC)

**Three are kept, all for the trade: T1 (q763, the wires between neighbouring grids in Uri and Elliott), T4 (q768, EIA's hourly count of generation against its annual count) and T10 (q777, Waterford 3 below full power).** None survives R0: the outsider stopped for no candidate but T7, and R4 alone keeps nothing.
- T1: every professional stopped in every draw; three pass-ons, all investors.
- T4: the investors stopped in two draws, every engineer in every draw; five pass-ons.
- T10: every professional stopped in every draw; three pass-ons.

**Setup.**
- The round was registered in `preregistered_y39.md` (committed at 17:49 UTC) before any reader answered. The batch is `batch39.md`.
- Every answer is kept word for word in `answers/y39_d<draw>_<persona>.md`, copied from the session's own record by `runs/c920/save_y39.py`.
- The persona prompts are those of round Y38, with `batch38.md` changed to `batch39.md` (`runs/c920/y39_<persona>.txt`).
- The tally is `runs/c920/tally_y39.py` (output `tally_y39.out`). The faults are checked by `runs/c920/faults_y39.py` (output `faults_y39.out`).
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q763 the wires between grids in Uri and Elliott | Y Y Y | Y Y Y | n n n | 3 | every outsider | 0 | dies |
| T2 | control: Thanksgiving | Y n Y | n n n | Y Y Y | 3 | none | 3 | dies |
| T3 | q767 yesterday's mix | n n n | n n n | n n n | 0 | none | 0 | dies |
| T4 | q768 EIA's hourly count against its annual count | Y n Y | Y Y Y | n n n | 5 | every outsider | 0 | dies |
| T5 | negative control: eleven weeks | n Y n | n Y n | Y Y Y | 1 | every investor, every engineer | 0 | dies |
| T6 | q771 Christmas week, 2024 against 2019 | n n n | n n n | n n n | 0 | none | 0 | dies |
| T7 | q774 the states split among the most utilities | n n n | Y Y Y | Y Y Y | 0 | none | 3 | dies |
| T8 | q776 ERCOT's plant price points by planned voltage | Y Y Y | n n n | n n n | 0 | two engineers, every outsider | 0 | dies |
| T9 | control: the queue | n n Y | n n n | Y Y Y | 0 | none | 3 | dies |
| T10 | q777 the reactor below full power on the most days | Y Y Y | Y Y Y | n n n | 3 | none | 0 | dies |
| T11 | q779 jobs per MW, wind against solar | n n n | n n n | n n n | 0 | one outsider | 0 | dies |
| T12 | q765 power from Canada in early December | n n n | n n n | n n n | 0 | none | 0 | dies |

**The round is valid.** Thanksgiving passes R4 in 3 draws of 3 (at least 2 needed); the negative control in none (at most 1 allowed).

T7 (Iowa's 182 utilities) passes R4 in 3 draws, the outsider alone, with no pass-on; by the rule registered for rounds Y35 to Y39, R4 alone keeps nothing.

## The faults the readers named, checked against the tables

- **T10, "below full power counts 99%, coastdowns and refuelling the same as a real derate" (every professional):** right about the measure, and the table shows something sharper behind it. Waterford 3 has reported no day at 100% in 2025 or 2026: when running it ran at a median 94% (2024 to 2026), and it reported below full power on all 365 days of 2025, against 198 for the next reactor (Clinton). In 2025 it was the one reactor of 95 still reporting whose median on its running days was below 100%, Palisades apart (shut). By the days at zero it is fourth (415; Callaway 576), and by the mean shortfall fifth. The finding is rewritten to the running level, which is what the engineers asked for. The NRC's reports give no reason, and none is given.
- **T10, "Hurricane Ida explains a lot of it" (two investors):** the table shows 12 days at zero in 2021; Waterford 3's long zero stretches are of 2020, 2022 to 2024, 2025 and October to December 2026 (36 to 111 days). No reason is in the table.
- **T4, "do not agree makes it sound like an error; the two forms count different things" (four readers):** right. The table's own likely reason for ERCOT: EIA-930 counts what the balancing authority meters, EIA-923 each plant's own net generation (industrial self-generation used on site among it), or plants coded to ERCOT scheduled into a neighbour; EIA-930 also lacks 48 of 2025's hours. The finding says "count different things" and gives that reason as the table's.
- **T4, "the years are mixed and look picked" (three readers):** right; the finding gives every ISO's gap in one year, 2025.
- **T1, "1.69 million either way is unclear" (five readers):** right. It is the mean over the other years of the pair's net flow over the same window, whichever way it ran. The finding says so; the chart shows each year.
- **T1, "an 18-day total hides the peak hours" (two engineers):** right; the windows are the ERW's event windows (Uri 7 to 24 February 2021, Elliott 19 to 29 December 2022), and the finding names them.
- **T8, "131, 342 and 24 leave 72 nodes out" (every investor, every engineer):** right: 57 are in counties where the highest is 138 kV and 15 where it is 69 kV. The post left them out; it dies.
- **T12, "twice November's, but October was higher" (most readers):** right; it dies.

## Kept

- **Y27 (q763), for the trade:** the wires between neighbouring grids in the worst winter storms.
- **Y28 (q768), for the trade:** EIA's hourly generation for ERCOT summed to 10.5% less than its plants' annual total in 2025.
- **Y29 (q777), for the trade:** Waterford 3 has reported no day at full power since 2024's last.

The three are written up in `docs/state/c920/candidates.md` (Part AO), after their answers are extended for the charts (route 2 first).
