# Round Y29: nine readers on Part AE's candidates (chain 920, session 25001, 16 December 2026, about 10:47 UTC)

**Three findings are kept for the trade: Y10, ERCOT's reserve price (q577); Y11, gas at the head of SPP's queue (q571); Y12, California's curtailment (q561).** Each is kept with the fault its readers named mended in its line, after the fault was checked against the tables.

**No candidate survives R0.** In draw 1 the outsider stopped for no candidate, and wrote "cannot say" on T3, T4 and T6.

**Setup.**
- The round was registered in `preregistered_y29.md` before any reader answered. The batch is `batch29.md`.
- Every answer is kept word for word in `answers/y29_d<draw>_<persona>.md`, copied from the session's own record by `runs/c920/save_y29.py`.
- The persona prompts are those of round Y28, with `batch28.md` changed to `batch29.md` (`runs/c920/y29_<persona>.txt`).
- The tally is `runs/c920/tally_y29.py`, and its output is `runs/c920/tally_y29.out`.
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q572 Belgium's nuclear | n n n | Y Y Y | n n n | 0 | none | 0 | dies |
| T2 | control: Thanksgiving | Y n Y | n Y Y | Y Y Y | 6 | none | 3 | dies (E) |
| T3 | q561 California's curtailment | Y Y Y | Y n Y | n n n | 3 | the outsiders of draws 1 and 3 | 0 | dies |
| T4 | q571 SPP's queue by kind | Y Y Y | Y Y Y | n n n | 3 | every outsider | 0 | dies (O) |
| T5 | negative control: eleven weeks | n n n | n n n | Y Y Y | 2 | every investor, every engineer | 0 | dies |
| T6 | q577 ERCOT's reserve price | Y Y Y | Y Y Y | n n n | 5 | every outsider | 0 | dies (O) |
| T7 | q574 Canada's wind and solar | n n n | n n n | n n n | 0 | none | 0 | dies |
| T8 | q565 CO2 avoided by region | n n n | n n Y | n n n | 0 | none | 0 | dies |
| T9 | control: the queue | n n n | n n n | Y Y Y | 0 | none | 3 | dies |
| T10 | q566 Northern Ireland's winter wind | n n n | n n n | n n n | 0 | none | 0 | dies |
| T11 | q576 the EU's crude streams | n n n | Y Y Y | n n n | 0 | none | 0 | dies |
| T12 | q562 coal received | Y n Y | Y n Y | n n n | 1 | none | 0 | dies |

## Is the round valid?

Yes:
- Thanksgiving passed 3 of 3 draws.
- The negative control passed 0 of 3: the outsider stopped in every draw, but every investor and every engineer wrote "cannot say" ("is $1.01 the price or the fall?").
- The queue passed 3 of 3 R4 draws. It is reported, not required.

## Faults named, each checked against the tables

The checks are `runs/c920/faults_y29.py` (csv module only) and its output `runs/c920/faults_y29.out`.

| Post | Fault (who) | Checked | Done |
|---|---|---|---|
| T6 | 2023 was a scarcity or spike year, so the fall is flattered (I d1, E d1, E d2, E d3) | Not so in this table. The responsive reserve's mean of 1 January to 30 October was $19.05 in 2018, $31.68 in 2019, $11.30 in 2020, $19.90 in 2022 and $24.52 in 2023; only 2021 ($372.73, the February storm) stands out. 2026's $1.57 is 92% below 2022 and 92% below the mean of 2018, 2019, 2020 and 2022 | Kept as Y10; the line gives 2022 as well |
| T6 | The responsive reserve is one service, not "keeping power in reserve" as a whole (E d3) | True of the words. Regulation up fell 93% over the same days (from $31.06 to $2.06), non-spinning reserve 81% ($21.81 to $4.17) | Mended: the line names the service and gives regulation up |
| T6 | A lower price is not a lower total cost (E d2) | True: the table holds prices only (mean, minimum, maximum and hours a day), no quantity bought | Mended: the line says price, not cost |
| T6 | It does not say why: batteries, readers say (I d2, E d3) | The table holds no cause | Not added: no cause is held |
| T4 | "Gas leads" depends on the kinds: batteries with the hybrids, or solar, wind and hybrids together, exceed gas (I d1, I d2, I d3, E d1, E d2, E d3) | True. Batteries and hybrids together are 49.7 GW against 34.9 GW of fuel-burning plants; solar, wind and hybrids 68.6 GW. Gas alone (31.8 GW) is the largest single kind | Mended: the line says "largest single kind" and gives storage with hybrids, 50 GW |
| T4 | No trend against last year (I d3) | True: the table is the queue as of one day (the run of 7 December 2026); no earlier queue is held | Kept as Y11 without a trend; for Samuel's eye |
| T3 | 2021 looks chosen for a big multiple; 2025 is the fair base (I d1, I d2, I d3, E d1, E d2, E d3) | The figures hold on any base: 2026 to 3 December is 1.5 times the same days of 2025 (3.74 million MWh) and more than any whole year held (2025: 3.77 million) | Mended: the line leads with the record and gives 2025 |
| T3 | No share of solar output (E d1, I d3) | True: the table holds curtailment only, no output | Kept as Y12 without a share |
| T12 | Coal received is not coal burned; stockpiles (I d1, I d2, I d3, E d1, E d2, E d3) | Not checkable for 2025: EIA-923's annual plant table ends in 2024 (coal burned 7,127 TBtu in 2024, against 7,356 in 2023) | Dead (one pass-on) |
| T11 | Eleven months of 2021 against twelve of 2025; CPC Blend loads at a Russian port (I d1, I d2, I d3, E d1, E d2, E d3) | Over the same eleven months, CPC Blend gave 401 million barrels in 2025 against Urals' 396 in 2021. The table does not say by what route a stream travels | Dead (no investor stopped) |
| T1 | "Now" rests on January to March 2026 (I d1, I d3, E d1, E d2) | True: Energy-Charts gives a nuclear figure in only some hours of April to October 2026 (none in May and August) | Dead (no investor stopped) |
| T1 | The headline hides a collapse (I d1, E d3, O d1, O d2) | A matter of words | Dead |
| T10 | Winter joins two winters (I d1, E d1, E d2) | True, as registered | Dead |
| T8 | Modelled 2023 rates, dated (I d1, I d2, I d3, E d1, E d3) | True: the model year is 2023 | Dead |
| T7 | Capacity, not energy, in a hydro system (I d2, E d1, E d2, E d3) | True of capacity | Dead |

## What is kept

- **Y10, for the trade: ERCOT's reserve price (q577).** Line: "The price Texas's grid pays a day ahead for its responsive reserve averaged $1.57 a MW for each hour from 1 January to 30 October 2026: 94% below the same days of 2023 ($24.52) and 92% below 2022 ($19.90). It has fallen every year since 2023, to $6.40 in 2024 and $2.79 in 2025; regulation up fell 93% over the same span."
- **Y11, for the trade: gas at the head of SPP's queue (q571).** Line: "Gas is the largest single kind of project waiting to connect to the Southwest Power Pool's grid: of the 134 GW in SPP's queue in December 2026, fuel-burning plants, nearly all gas, are 35 GW, just ahead of batteries at 30 GW. Projects with storage come to 50 GW if the hybrids, mostly solar or wind with storage, are counted with the batteries. A place in the queue is a request, not a plant."
- **Y12, for the trade: California's curtailment (q561).** Line: "From 1 January to 3 December 2026 California's grid operator curtailed 5.6 million MWh of solar and wind power, more than in any whole year since at least 2019, and 1.5 times the same days of 2025; 92% of it was solar."

**Dead:** T1, T7, T8, T10, T11 and T12.

## For Samuel's eye

- **No candidate stopped the outsider.** The outsiders read T1, T7, T10, T11 and T12 rightly and scrolled on; "curtailed", "MWh", "queue", "GW" and "responsive reserve" lost them on T3, T4 and T6.
- **Four readers took gas returning to SPP's queue as the point of T4** (E d1, E d2, E d3, I d2). The queue table is a single day's snapshot, so no change over time can be shown; a second snapshot a year apart would be needed.
- **Y10's readers named batteries as the cause.** The table holds prices only; the post names no cause.
