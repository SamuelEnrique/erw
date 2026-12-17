# Round Y37: nine readers on Part AM's candidates (chain 920, session 25001, 16 December 2026, about 15:35 UTC)

**Two are kept, both for the trade: T7 (q735, the wait to connect, batteries against gas) and T10 (q738, the government's outlook of electricity sales to 2030).** None survives R0: no outsider stopped for any candidate but T11, and R4 alone keeps nothing.
- T7: every investor and every engineer stopped in every draw; four pass-ons.
- T10: every investor stopped in every draw, the engineers in two of three; four pass-ons.

**Setup.**
- The round was registered in `preregistered_y37.md` (committed at 15:25 UTC) before any reader answered. The batch is `batch37.md`.
- Every answer is kept word for word in `answers/y37_d<draw>_<persona>.md`, copied from the session's own record by `runs/c920/save_y37.py`.
- The persona prompts are those of round Y36, with `batch36.md` changed to `batch37.md` (`runs/c920/y37_<persona>.txt`).
- The tally is `runs/c920/tally_y37.py` (output `tally_y37.out`). The faults are checked by `runs/c920/faults_y37.py` (output `faults_y37.out`).
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q723 the Christmas dip, 2019 against 2024 | n n n | Y Y Y | n n n | 0 | none | 0 | dies |
| T2 | control: Thanksgiving | Y n n | n n n | Y Y Y | 4 | none | 3 | dies |
| T3 | q722 the part that emptied most on Christmas Day | n n n | n Y n | n n n | 0 | none | 0 | dies |
| T4 | q730 ERCOT's nodes around the hub | Y Y Y | Y Y Y | n n n | 0 | every outsider | 0 | dies |
| T5 | negative control: eleven weeks | Y n n | n n n | Y Y Y | 2 | two investors, every engineer | 0 | dies |
| T6 | q726 and q727 home gas from other suppliers | n n n | Y Y Y | n n n | 0 | none | 0 | dies |
| T7 | q735 the wait to connect | Y Y Y | Y Y Y | n n n | 4 | the outsider of draw 1 | 0 | dies |
| T8 | q733 California's most binding limit | n n Y | Y Y Y | n n n | 1 | every outsider | 0 | dies |
| T9 | control: the queue | Y n n | n n n | Y Y Y | 0 | none | 3 | dies |
| T10 | q738 the outlook to 2030 | Y Y Y | Y Y n | n n n | 4 | none | 0 | dies |
| T11 | q734 the energy of one AI question | n n n | n n n | Y Y Y | 0 | none | 3 | dies |
| T12 | q739 small utilities' cents a kWh | n n n | n n n | n n n | 0 | none | 0 | dies |

**The round is valid.** Thanksgiving passes R4 in 3 draws of 3 (at least 2 needed); the negative control in none (at most 1 allowed).

T11 (one AI question) passes R4 in 3 draws, the outsider alone, with no pass-on: every outsider asked for a comparison the post did not give ("like a light bulb"), and every professional called the figures self-reported and already known. By the rule registered for rounds Y35 to Y37, R4 alone keeps nothing; it is not kept. T4 is stopped for by every professional in every draw, and passed on by none; it is not kept.

## The faults the readers named, checked against the tables

- **T7, "fifteen early projects is a thin base" (every investor, two engineers):** said in the post and kept: 15 batteries began running in 2016 to 2020, 88 in 2021 to 2025.
- **T7, "grouping by the year of operation means the early finishers are the ones that waited little" (E d2):** partly right, and the table shows how. The 15 early batteries' waits imply requests from 2013 at the earliest, and none waited over 52 months; of the 88 later ones, 33% waited over 60 months. Gas plants of 2016 to 2020, whose queue is older, waited up to 146 months, and their median still rose, 38 to 45 months. The finding keeps both groups and says the first is small and young.
- **T7, a mix of grids (not named by a reader, found in the check):** 8 of the 15 early batteries are PJM's; of the 88 later, 37 are ERCOT's and 22 CAISO's. The finding names the mix.
- **T7, "completed projects only leaves out the ones still stuck or withdrawn" (I d2, E d3):** right; the finding says completed projects.
- **T10, "use" where the table is sales (E d1, E d3):** right. AEO2026's Table 54 is electricity sales to customers by region; the finding says sales.
- **T10, "EIA's Texas region may not be ERCOT" (E d3):** the region is the Electricity Market Module's Texas Reliability Entity region; the finding names it so.
- **T10, "far below the utilities' and grid operators' own forecasts" (four readers):** no table the ERW holds carries those forecasts beside it; the finding makes no comparison.
- **T8, "last December" (I d1, E d1):** right: on 4 January 2027 last December is 2026's, and the table's is 2025's. "Limited California's grid" overstates one local 69 kV limit (five readers). It dies.
- **T12, "Alaska's revenue may include the state's Power Cost Equalization payments" (E d1, E d3):** the table holds revenue over sales and says nothing of who paid; it is not kept.
- **T3, "Eastern days" (five readers):** the post's own words tripped them; it dies.
- **T1, "the weather is left out" (every engineer):** fair, and said in the post; no pass-on.

## Kept

- **Y25 (q735), for the trade:** batteries that began running in 2021 to 2025 had waited a median 50 months from asking to connect to the grid, against 26 months for those of 2016 to 2020 (88 and 15 completed projects); gas plants 45 against 38.
- **Y26 (q738), for the trade:** EIA's 2026 outlook, in its baseline case, has US electricity sales rising 5.4% from 2025 to 2030, from 4,069 to 4,290 TWh; the Texas Reliability Entity region adds the most, 41 TWh.

The two are written up in `docs/state/c920/candidates.md` (Part AM).
