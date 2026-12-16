# Round Y44: nine readers on Part AT's candidates (chain 920, session 25001, 16 December 2026, about 19:58 UTC)

**Two candidates are kept for the trade:**
- **T6 (q872, a Texas battery's earnings):** every investor and every engineer stopped in all three draws; three readers passed it on (every investor).
- **T7 (q878, gas pipeline capacity due in 2027):** every professional stopped in all three draws; two readers passed it on.

**None survives R0.** T8 (the West's capacity margin) stopped every professional, but only one passed it on. T1 (Henry Hub) stopped every outsider and most professionals, and no one passed it on. T11 (EIA's 2027 outlook) stopped every outsider and no professional. T10 (the ten-year yield) stopped no one.

**Setup.**
- The round was registered in `preregistered_y44.md` before any reader answered. The batch is `batch44.md`.
- Every answer is kept word for word in `answers/y44_d<draw>_<persona>.md` (`runs/c920/save_y44.py`). The tally is `runs/c920/tally_y44.py`.
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q868 Henry Hub | n Y Y | Y n Y | Y Y Y | 0 | none | 3 | dies |
| T2 | control: Thanksgiving | n n n | n n n | Y Y Y | 3 | none | 3 | dies |
| T3 | q871 California's limits binding | n Y n | Y Y Y | n n n | 0 | every outsider | 0 | dies |
| T4 | q869 Texas's evening premium since 2015 | Y Y Y | n Y Y | n n n | 0 | none | 0 | dies |
| T5 | negative control: eleven weeks | n n n | Y Y n | Y Y Y | 3 | every investor, every engineer | 0 | dies |
| T6 | q872 a Texas battery's earnings | Y Y Y | Y Y Y | n n n | 3 | two outsiders | 0 | dies |
| T7 | q878 pipelines due in 2027 | Y Y Y | Y Y Y | n n n | 2 | none | 0 | dies |
| T8 | q876 the West's capacity margin | Y Y Y | Y Y Y | n n n | 1 | none | 0 | dies |
| T9 | control: the queue | Y n n | n n n | Y Y Y | 0 | none | 3 | dies |
| T10 | q879 the ten-year yield | n n n | n n n | n n n | 0 | none | 0 | dies |
| T11 | q875 EIA's 2027 outlook | n n n | n n n | Y Y Y | 0 | none | 3 | dies |
| T12 | q877 ERCOT's new circuit miles | n n n | Y n Y | n n n | 0 | none | 0 | dies |

**The round is valid.** Thanksgiving passes R4 in 3 draws of 3; the negative control in none.

## The faults the readers named, checked (`runs/c920/faults_y44.py`)

### T6: "a modelled day-ahead arbitrage figure with no ancillary services; 2021 is an outlier base; Texas's October against California's November" (every engineer, every investor)

**Wrong on the ancillary services, and the post caused it.** The ERW's battery stack co-optimizes energy and ancillary services (regulation up and down, responsive reserve, ECRS, non-spin) at day-ahead prices; it is not perfect foresight (that is the other strategy, the upper bound). The post said "trading ERCOT's day-ahead market" and never said reserves were in it. Split, the fall is almost all in the reserves:

| October, ERCOT hub average, 4-hour, day-ahead strategy | Total | Energy | Ancillary services |
|---|---:|---:|---:|
| 2018 | $15,385 | $-103 | $15,488 |
| 2021 | $29,486 | $1,939 | $27,547 |
| 2023 | $15,529 | $2,852 | $12,677 |
| 2024 | $8,001 | $5,867 | $2,135 |
| 2025 | $6,243 | $4,602 | $1,641 |
| 2026 | $5,831 | $3,988 | $1,843 |

USD per MW of battery in the month. October 2026 holds 30 days (31 October left out: its ancillary prices are not all held).

**Right on 2021 as the base.** October 2021 is the largest October held. The fair frame: October 2026 earned less than half of every October from 2018 to 2023 (median of the Octobers 2018 to 2025, $14,578).

**Right on the months.** California's line (November) is dropped from the finding; CAISO's SP15 Octobers are $11,833 (2023), $7,566, $6,783 and $7,528 (2026), not a fall.

**The finding as kept:** in the ERW's model of a four-hour battery at ERCOT's hub average (day-ahead energy and reserve prices, no capacity payment, which ERCOT does not have), October's earnings, $13,661 to $29,486 a MW in each year from 2018 to 2023, fell to $5,831 in October 2026, the least of the nine Octobers held; the reserves' part fell from $27,547 in 2021 to $1,843, while buying low and selling high earned about twice as much as in 2021 ($3,988 against $1,939). A model on public prices, not a battery's books.

### T7: "'would carry' confuses capacity with flow; 2027's dates will slip, while 2026's list is nearly built; segments in series may count twice" (every engineer, every investor)

**Right on "carry":** the figure is capacity, not flow; the post must say "add capacity".

**Partly right on the dates, and the table answers it:** of 2027's 28.8 billion cubic feet a day, 18.5 billion is under construction already (EIA's status), more than all of 2026's 16.8 billion of every status. The rest is approved (6.0), applied (1.9), on hold (2.1) or announced (0.3). The list is EIA's tracker of August 2026.

**Not checked:** whether projects in series count the same gas twice (the table holds no route).

**The finding as kept:** gas pipeline projects due in service in 2027 would add 28.8 billion cubic feet a day of capacity, against 16.8 billion due in 2026, and 18.5 billion of 2027's is already under construction; 20.8 billion of 2027's serves LNG export. Capacity, not flow; EIA's tracker of August 2026, cancelled and denied projects left out.

### The rest, not kept

| Post | Fault named | Checked |
|---|---|---|
| T1 | Six trading days; set against a cold, dear week of 2025; nominal dollars | Right: 1 to 8 December 2025 was the dearest since 2008 on those days ($5.01); prices are nominal. |
| T3 | CAISO models more limits now; "five times" partly measures more limits | Right: the table lists 59 limits binding in November 2015 and 100 in November 2026; on the 5 limits named in both, 177 hours against 257. Per limit, 12.8 against 42.8 hours. On the 28 named in both 2025 and 2026, 1,622 against 2,054 (+27%). |
| T4 | "Now costs far more" hides that the gap shrank a little from 2025 | Right: $23.53 against $24.82. |
| T8 | WECC blends unlike subregions; a nameplate margin overstates solar at the evening peak | Right on the blend (the table holds WECC whole); the margin's basis is EIA-411's, not checked. |
| T10 | A 14 December figure posted on 29 December is stale; projects price off swaps and spreads | Right on the date. |
| T11 | The November outlook quoted on 30 December, after the December outlook | Right: the table holds the releases of October and November 2026 only (retrieved 28 November). |
| T12 | Dates in a project list fill in later years and slip | Right; not measurable from one list. |

## Kept

- **Y37 (q872):** in the ERW's battery model at ERCOT's hub average, a four-hour battery's October earnings fell to $5,831 a MW in 2026, the least of nine Octobers and under half of every October from 2018 to 2023; almost all of the fall is in reserve services ($27,547 in 2021, $1,843 in 2026), while energy trading earned twice 2021's. Kept for the trade.
- **Y38 (q878):** gas pipeline capacity due in 2027 is 28.8 billion cubic feet a day against 16.8 billion due in 2026, and 18.5 billion of 2027's is already under construction; 20.8 billion serves LNG export. Kept for the trade.
