# Round Y40: nine readers on Part AP's candidates (chain 920, session 25001, 16 December 2026, about 18:13 UTC)

**Nothing is kept.** No candidate survives R0, and none meets the rule for the trade: no candidate was passed on by any reader.
- T12 (ERCOT's summer peaks) stopped every investor, no engineer.
- T8 (Belgium) and T11 (Florida's grids) stopped every engineer, no investor.

**Setup.**
- The round was registered in `preregistered_y40.md` (committed at 18:11 UTC) before any reader answered. The batch is `batch40.md`.
- Every answer is kept word for word in `answers/y40_d<draw>_<persona>.md`, copied from the session's own record by `runs/c920/save_y40.py`.
- The persona prompts are those of round Y38, with `batch38.md` changed to `batch40.md` (`runs/c920/y40_<persona>.txt`). The tally is `runs/c920/tally_y40.py` (output `tally_y40.out`).
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q781 California's curtailment, December against April | n n n | n n n | n n n | 0 | none | 0 | dies |
| T2 | control: Thanksgiving | n Y Y | n n n | Y Y Y | 5 | none | 3 | dies |
| T3 | q782 the batteries' peak hour | n n n | n n n | n n n | 0 | two outsiders | 0 | dies |
| T4 | q783 Texas's wind against its sun | n n n | n n n | n n n | 0 | none | 0 | dies |
| T5 | negative control: eleven weeks | Y Y Y | n Y n | Y Y Y | 2 | every investor, every engineer | 0 | dies |
| T6 | q785 Brazil's homes, December against June | n n n | n n n | n n n | 0 | none | 0 | dies |
| T7 | q786 Ireland's biggest month | n n n | n n n | n n n | 0 | two outsiders | 0 | dies |
| T8 | q787 Belgium between Christmas and New Year | n n n | Y Y Y | n n n | 0 | none | 0 | dies |
| T9 | control: the queue | Y Y Y | n n n | Y Y Y | 0 | one outsider | 2 | dies |
| T10 | q790 Texas's cheapest day for reserves | n n n | n n Y | n n n | 0 | every outsider | 0 | dies |
| T11 | q795 the state split among the most grids | n n n | Y Y Y | n n n | 0 | none | 0 | dies |
| T12 | q788 ERCOT's four summer peaks | Y Y Y | n n n | n n n | 0 | every outsider | 0 | dies |

**The round is valid.** Thanksgiving passes R4 in 3 draws of 3 (at least 2 needed); the negative control in none (at most 1 allowed).

## The faults the readers named, checked

- **T12, "seven years held, but 2018 to 2025 is eight" (every investor and every engineer):** right as written: 2021 is not held (the table's header: on neither of ERCOT's lists), and the post did not say so. Five readers also asked why 2025's peak stayed below 2023's; the table holds the peaks, not a reason.
- **T7, "December has a day more than June" (two engineers):** right: per day, December is 20.4% above June, not 24%. "Output, not use" (four readers): the post said "made".
- **T8, "no control for temperature" (every engineer, two investors):** not checked here: the ERW holds no Belgian weather table.
- **T1, "the ratio falls because April's curtailment grew" (most professionals):** right; the post put December first.
- **T4, "gas carries the Texas winter" (two readers):** the post compared wind with solar only.
- **T10, "five products' prices summed are no price anyone pays" (every investor, two engineers):** right; the sum was a ranking device.
- **T11, "a balancing authority is not a grid" (most professionals):** right; the post's first words called them grids.

## Kept

Nothing. No stills, films or review items are made for Part AP.
