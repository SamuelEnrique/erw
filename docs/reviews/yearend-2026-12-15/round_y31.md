# Round Y31: nine readers on Part AG's candidates (chain 920, session 25001, 16 December 2026, about 11:34 UTC)

**Nothing is kept.** No candidate survives R0, and the one that met the rule for the trade, T4 (q603, PJM's peak against its plants' capacity), dies on the fault every professional named: with solar, wind and batteries left out of the capacity, PJM is not the closest of the seven grids.

**No candidate survives R0.** In draw 1 the outsider stopped for no candidate.

**Setup.**
- The round was registered in `preregistered_y31.md` (11:31 UTC) before any reader answered. The batch is `batch31.md`.
- Every answer is kept word for word in `answers/y31_d<draw>_<persona>.md`, copied from the session's own record by `runs/c920/save_y31.py`.
- The persona prompts are those of round Y30, with `batch30.md` changed to `batch31.md` (`runs/c920/y31_<persona>.txt`).
- The tally is `runs/c920/tally_y31.py`, and its output is `runs/c920/tally_y31.out`.
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q619 Réunion's bioenergy | n n Y | Y Y Y | n n n | 0 | none | 0 | dies |
| T2 | control: Thanksgiving | Y n Y | n n Y | Y Y Y | 5 | none | 3 | dies |
| T3 | q605 Texas's planned power plants | Y Y n | n n n | n n n | 1 | the outsiders of draws 1 and 2 | 0 | dies |
| T4 | q603 PJM's peak against its capacity | Y Y Y | Y Y Y | n n n | 2 | every outsider | 0 | dies |
| T5 | negative control: eleven weeks | n n n | n n Y | Y Y Y | 2 | every investor, every engineer | 0 | dies |
| T6 | q604 the UK's gas power stations | n n n | n n n | n n n | 0 | none | 0 | dies |
| T7 | q606 America's uranium plants | n n n | n n n | n n n | 0 | the outsider of draw 1 | 0 | dies |
| T8 | q607 Texas's share of new capacity | n n n | n Y n | n n n | 0 | none | 0 | dies |
| T9 | control: the queue | Y n n | n n n | Y Y Y | 0 | none | 3 | dies |
| T10 | q602 the UK's peak against the capacity it counts on | Y Y Y | Y Y Y | n n n | 1 | every outsider | 0 | dies |
| T11 | q614 the Åland Islands' wind | n n n | n n n | n n n | 0 | none | 0 | dies |
| T12 | q617 Oman's solar | n n n | n n n | n n n | 0 | none | 0 | dies |

## Is the round valid?

Yes:
- Thanksgiving passed 3 of 3 R4 draws.
- The negative control passed 0 of 3: the outsider stopped in every draw, but every investor and every engineer wrote "cannot say" ("is $1.01 the price or the fall?").
- The queue passed 3 of 3 R4 draws. It is reported, not required.

## Faults named, each checked against the tables

The checks are `runs/c920/faults_y31.py` (csv module only) and its output `runs/c920/faults_y31.out`; the precheck's output is `runs/c920/precheck_y31.out`.

| Post | Fault (who) | Checked | Done |
|---|---|---|---|
| T4 | Solar and wind at summer ratings flatter California; without accredited capacity the ranking is unfair (I d1, I d2, E d1, E d2, E d3) | True, and it turns the ranking. Solar, wind and storage are 52% of California's capacity and 51% of Texas's, 14% of PJM's. Leaving them out, the peak over the rest is ERCOT 104%, CAISO 101%, SPP 91%, PJM 89%, ISO-NE 89%, NYISO 87%, MISO 85%. Leaving out solar and wind only: PJM 89%, ERCOT 89%, SPP 90%, CAISO 74% | Dead: "closer than any other" rests on the measure |
| T4 | Imports and outages are left out (I d3, E d2, E d3) | True, and said in the post; the table holds neither | Dead (above) |
| T4 | "Seven big grids" leaves out ERCOT, MISO and SPP (I d3) | Not true: the seven are CAISO, ERCOT, ISO-NE, MISO, NYISO, PJM and SPP | Reader's misreading |
| T10 | Interconnectors and smaller generators are left out, so the margin looks tighter (I d1, I d2, I d3, E d1, E d2, E d3) | True of DESNZ's own share, which is over the major producers' de-rated capacity (61.9 GW). Over all companies' de-rated capacity (74.5 GW) the 2025 peak was 69.2%, the highest since 2009 (71.0%), against 64.4% in 2024. Interconnectors are not in the table | Dead (one pass-on); the rise holds on either measure |
| T10 | A 9% jump needs the weather behind it (E d2, E d3) | The table holds no weather; the load rose from 47.4 GW (2024) to 51.5 GW (2025), the most since 2017 (52.2 GW) | Dead |
| T1 | "Bioenergy" hides imported wood pellets burned in the old coal units (I d1, I d2, I d3, E d1, E d2, E d3) | The table names no fuel within bioenergy. Coal fell from 581 GWh (2022) to 41 GWh (2024) as bioenergy rose from 251 to 2,069 GWh | Dead (no pass-on); the fuel's origin is not held |
| T1 | 2024 data are stale at the end of 2026 (I d1, I d2, I d3, E d3) | True: 2024 is the newest year EDF's island table holds | Dead |
| T3 | A December 2025 report quoted in January 2027 is stale; the December 2026 report should exist (I d3, E d3) | True of the table: the December 2025 report is the newest held | Dead |
| T3 | Planned is not built; nameplate beside 171 GW operating (E d1, E d2, E d3, I d3) | True: installed MW, ERCOT's planning conditions, not accredited capacity | Dead |
| T8 | 31% is of net growth, inflated by retirements elsewhere (E d2, E d3) | True: the US net growth was 166.4 GW; nine states ended with less. Texas itself lost 7.8 GW of coal and 3.2 GW of gas steam plants while gaining 22.1 GW of solar, 24.3 GW of wind, 7.9 GW of batteries and 3.0 GW of combined cycle gas | Dead |
| T8 | Solar megawatts counted as equal to gas (I d1, I d2, E d1, E d2) | True of net summer capacity | Dead |
| T7 | A quarter set against a year; a count, not pounds produced (E d2, E d3) | True: EIA's status for the year 2025 against the second quarter of 2026; the table holds capacity as printed (Hobson 4.0 and Burke Hollow 1.0 million pounds a year), not output | Dead |
| T7 | "Uranium plants" reads as nuclear power plants (I d1, I d2, I d3, E d1) | A word fault: the post means mills and in-situ recovery plants | Dead |
| T6 | "Less than a third" hides that 2025 rose from 2024's low (E d2, E d3) | True: 27.5% in 2024, 29.7% in 2025; the post names 2024 as the low | Dead |
| T11 | Some wind may be exported in windy hours (E d3) | ASUB counts physical production; the table holds no exports | Dead |

## What is kept

Nothing.

**Dead:** T1, T3, T4, T6, T7, T8, T10, T11 and T12.

## For Samuel's eye

- **T4 met the rule for the trade and was killed by its own readers' fault.** Every professional stopped in every draw and two would pass it on, and five named the same fault: solar and batteries counted at their summer ratings flatter California. The table bears them out: leave solar, wind and storage out of the capacity and Texas's and California's peaks exceed what is left, while PJM sits at 89%. A finding on PJM's tightness would need accredited capacity, which the ERW does not hold.
- **T10 stopped every professional in every draw;** one would pass it on. Its point, that the UK's peak rose 9% in 2025 after years of decline, held on both measures (83% of the major producers' de-rated capacity, 69% of all companies'). Two engineers named the rise as the one thing worth watching.
- **The outsider stopped for no candidate,** as in rounds Y28 to Y30.
