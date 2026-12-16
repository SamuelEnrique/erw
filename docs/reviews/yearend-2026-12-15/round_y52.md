# Round Y52: nine readers on Part BB's candidates (chain 920, session 25001, 16 December 2026, about 23:30 UTC)

**One candidate survives R0 and is kept for every reader: T1 (q1021, Lake Mead's lowest day).**
- Every reader of every draw stopped for it (nine of nine), and none wrote "cannot say". Six passed it on: every investor and every engineer, to colleagues on western hydro and Hoover Dam's output.
- It passes R4 in all three draws.
- It is kept as Y45 in `candidates.md`. Lake Mead appears in no earlier kept finding; the only earlier question on it, q341 (Hoover Dam's power), died in round Y18, on Part T (no engineer stopped).

**T10 (q1027, reactor licences) also survives R0 and is not kept: the readers' fault is right.**
- Every reader of every draw stopped, and two passed it on. But six readers named the same fault: a reactor past its listed date runs under the NRC's timely renewal rule, and the post never says so.
- The check went further than the readers: the NRC's list of renewed licences (`nrc_license_actions`) shows all four renewed already. Perry 1 on 7 July 2025, Clinton on 16 December 2025, Diablo Canyon 1 and 2 on 2 April 2026. The reactor list's dates come from the NRC's dataset of 2022, which its own header calls older than the list.
- So the post was wrong, not merely unexplained. q1027 was mended, route 2 first (`4fadf2e6e`), then route 1 (`bd0451bd9`: 1,031 figures, 0 differ), and its answer now says the list's dates are out of date.
- **The writer's fault.** The reactor table's header says its licensing dates come from a dataset updated in 2022. The question was answered from those dates without reading the renewals table beside it. From Part BC, a date a table carries from an older dataset is checked against any newer table of the same publisher before it is sent.

**Close, but not kept:**
- **T3 (gas burned for power in July):** every investor stopped, one engineer; no one passed it on. Six readers called a 0.2% margin a tie, not a record.
- **T7 (the wind by grid):** every engineer stopped, no investor; no one passed it on; every outsider "cannot say" (SPP, TWh).

**Setup.**
- The round was registered in `preregistered_y52.md` before any reader answered. The batch is `batch52.md`.
- Every answer is kept word for word in `answers/y52_d<draw>_<persona>.md` (`runs/c920/save_y52.py`). The tally is `runs/c920/tally_y52.py`.
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q1021 Lake Mead's lowest day | Y Y Y | Y Y Y | Y Y Y | 6 | none | 3 | survives |
| T2 | control: Thanksgiving | n n n | n n n | Y Y Y | 3 | none | 3 | dies |
| T3 | q1034 gas burned for power in July | Y Y Y | n Y n | n n n | 0 | the outsider of draw 1 | 0 | dies |
| T4 | q1037 the EU's jet fuel | n n n | n n n | n n n | 0 | none | 0 | dies |
| T5 | negative control: eleven weeks | n n Y | Y n n | Y Y Y | 3 | two investors, every engineer | 0 | dies |
| T6 | q1038 the EU's diesel | Y n n | n n n | n n n | 0 | none | 0 | dies |
| T7 | q1023 the wind by grid | n n n | Y Y Y | n n n | 0 | every outsider | 0 | dies |
| T8 | q1036 Poland's hard coal | n n n | Y n n | n n n | 0 | none | 0 | dies |
| T9 | control: the queue | Y Y n | n n n | Y Y Y | 0 | every outsider | 0 | dies |
| T10 | q1027 reactor licences | Y Y Y | Y Y Y | Y Y Y | 2 | none | 3 | survives, not kept (fault) |
| T11 | q1031 renewable diesel | n n n | n n n | n n n | 0 | the outsider of draw 1 | 0 | dies |
| T12 | q1028 carbon dioxide by plant | n n n | n n n | n n n | 0 | none | 0 | dies |

**The round is valid.** Thanksgiving passes R4 in 3 draws of 3, and the negative control in none.

## The faults the readers named, checked (`runs/c920/faults_y52.py`, `faults_y52.out`, `faults_y52b.out`)

### T1: "posted on 17 December with a reading from 22 October; what is the level now?" (seven readers)

Right. The table's newest day is 22 October 2026 (retrieved 24 October). No connector is run in this window, so no newer day can be read. The kept form says "on 22 October, the newest day held" in its first sentence, and the source line gives the retrieval date.

Checked beyond the readers:
- **"Since the lake first filled."** Reclamation's record begins on 2 February 1935, with the lake at 670 feet. It passed 1,037 feet during 1937 (1,021.9 to 1,102.9 feet that year), and no day from 1938 is lower than 22 October 2026. The kept form says "lower than on any day since 1937, when the lake was still filling".
- **The earlier low.** 28 July 2022, 1,040.58 feet; the days around it are 1,040.63 to 1,040.93 feet. 2026 fell below it on 6 August and stayed below on all 78 days to 22 October. The days from 1 August 2026 range from 1,037.16 to 1,041.06 feet.
- **Days missing.** No year from 1936 to 2025 holds fewer than 360 days.
- **The elevation is Reclamation's, provisional** (the table's header).

### T10: "timely renewal"; "end dates are not retirement dates"; "it scares people for nothing" (six readers)

Right, and more than right: see above. The four were renewed, and the list's dates come from 2022. The count of 30 licences ending before 2035 rests on the same old dates and is not used.

### T3: "0.2% is a tie, not a record" (six readers)

Right in substance. July 2026 (1,531,221 million cubic feet) and July 2024 (1,527,648) are 0.2% apart. EIA revises the monthly figures, and the table holds the figures as last published. No claim of a record is kept.

### T6: "leaving out the blended biofuel overstates the fall" (six readers)

Eurostat's series is diesel and gas oil without the biofuel portion (the table's header). The table holds no blended total, so the share that blending explains cannot be measured here. Every one of the 27 countries holds all six months of both years. Germany took 3.4 million tonnes less than in 2025, and France 1.8 million less.

### T7: "a windier year, not new turbines"; "27 grids" undefined (five readers)

Right. The table holds generation, not capacity, and the 27 are the balancing areas holding nine in ten of the span's hours in both years. Nothing kept.

### T8: "deliveries, not burned; hard coal includes coking coal" (two readers)

Right. Eurostat's flow is gross inland deliveries calculated, and hard coal (C0100) includes coking coal. Nothing kept.

### T12: "2023 is old"; "Miller tops it every year" (five readers)

Right: eGRID's newest year is 2023. Nothing kept.

## What is kept

**Y45 (q1021), for every reader.** On 22 October 2026, the newest day held, Lake Mead stood at 1,037.16 feet above sea level: lower than on any day since 1937, when the lake was still filling. It was 3.4 feet under the earlier low of 28 July 2022 and 20.5 feet under 22 October 2025, and it held 18% less water than a year before. The full entry, the two charts and the source line are in `candidates.md`, round Y52.
