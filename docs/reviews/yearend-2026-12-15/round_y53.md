# Round Y53: nine readers on Part BC's candidates (chain 920, session 25001, 16 December 2026, about 23:35 UTC)

**No candidate survives R0. One is kept for the trade: T1 (q1042, California's batteries at their most), after the readers' fault was mended.**
- Every investor and every engineer stopped for it in all three draws (six of six), and three passed it on: every investor, to a storage deal team.
- Every outsider scrolled past and wrote "cannot say" (MW, CAISO).
- It is kept as Y46 in `candidates.md`, for the trade. California's batteries are in one earlier kept finding, G3 (q96: the hour from 7 to 8 pm, batteries against gas). Y46 is their most power in one hour, a new measure.

**Close, but not kept:**
- **T3 (federal acres under lease):** every engineer stopped and one investor; no one passed it on. Six readers named the same fault: fewer acres leased reads as less oil and gas, and the table holds acres, not output.
- **T7 (California and the Northwest):** every engineer stopped, and no one else; no one passed it on; every outsider "cannot say" (TWh).

**Setup.**
- The round was registered in `preregistered_y53.md` before any reader answered. The batch is `batch53.md`.
- Every answer is kept word for word in `answers/y53_d<draw>_<persona>.md` (`runs/c920/save_y53.py`). The tally is `runs/c920/tally_y53.py`.
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q1042 California's batteries at their most | Y Y Y | Y Y Y | n n n | 3 | every outsider | 0 | dies |
| T2 | control: Thanksgiving | Y Y Y | n n n | Y Y Y | 6 | none | 3 | dies |
| T3 | q1049 federal acres under lease | n Y n | Y Y Y | n n n | 0 | none | 0 | dies |
| T4 | q1052 Portugal's sun | n n n | n n n | n n n | 0 | none | 0 | dies |
| T5 | negative control: eleven weeks | Y Y Y | Y n n | Y Y Y | 2 | every investor, every engineer | 0 | dies |
| T6 | q1055 Denmark's sun | n n n | n n n | n n n | 0 | none | 0 | dies |
| T7 | q1060 California and the Northwest | n n n | Y Y Y | n n n | 0 | every outsider | 0 | dies |
| T8 | q1054 Belgium's wind | n n n | n n n | n n n | 0 | none | 0 | dies |
| T9 | control: the queue | Y Y Y | n n n | Y Y Y | 1 | the outsider of draw 1 | 2 | dies |
| T10 | q1050 Alberta's use | n n n | n Y n | n n n | 0 | none | 0 | dies |
| T11 | q1053 Italy's net imports | n n n | n n n | n n n | 0 | none | 0 | dies |
| T12 | q1057 Norway's gas to the EU | n n n | Y n n | n n n | 1 | none | 0 | dies |

**The round is valid.** Thanksgiving passes R4 in 3 draws of 3, and the negative control in none.

## The faults the readers named, checked

### T1: "the 2025 high only counts from 24 August, so 22.2% is against a partial year" (all six professionals)

Right. `caiso_battery_storage` begins on 24 August 2025, and the post compared 2026's whole year with four months of 2025. The ERW holds the same batteries in CAISO's supply by fuel (`caiso_fuel_supply_history` from June 2018, `caiso_fuel_supply` from June 2025, both public): the mean of each hour's five-minute values. q1042 was extended with each year's highest hour, route 2 first (`a10837ab6`), then route 1 (`4135043b2`: 699 figures, 0 differ).
- The highest hour of 2026 (to 13 December): 12,680.5 MW, the hour from 7 pm on 19 August, California time.
- The highest hour of 2025, the whole year: 10,707.3 MW, the hour from 7 pm on 6 August 2025.
- So 18.4% more, not 22.2%: the kept form uses the hours, and the five-minute peak (13,441 MW) only beside them.
- Each year from 2020 is above the year before: 234 MW (2020), 1,362 (2021), 2,963 (2022), 4,781 (2023), 7,849 (2024), 10,707 (2025), 12,681 (2026). 2018 is held from June, so it is left out.

### T1: "figures held here" is jargon; "MW, CAISO" (one investor, every outsider)

Right. The kept form says "California's grid operator (CAISO)" and gives the figures in GW beside MW. It is kept for the trade only.

### T3: "acres leased is not output" (six readers)

Right. The BLM table holds leases and acres, not production. Nothing kept.

### T7: "no cause, such as Northwest hydro"; "trade is loose for physical flows" (five readers)

Right. The region-pair table holds the flows, not their cause. Nothing kept.

### T10: "above 2025's busiest sounds like a record, but the data starts in 2025" (two engineers)

Right. The AESO table is held from January 2025. Nothing kept.

### T12: "Britain's gas to the EU is largely Norway's and LNG passing through"; "the US gain looks small" (four readers)

Eurostat counts the partner a cargo or a pipeline arrives from, which for Britain is not where the gas was produced. The US figure is all gas, pipeline and LNG: 377.6 TWh from January to August 2026, against 366.4 a year before. Nothing kept.

## What is kept

**Y46 (q1042), for the trade.** California's batteries gave the grid 12,681 MW in their highest hour of 2026 (to 13 December), the hour from 7 pm on 19 August: 18.4% more than in the highest hour of 2025, and 54 times the highest hour of 2020. The full entry, the two charts and the source line are in `candidates.md`, round Y53.
