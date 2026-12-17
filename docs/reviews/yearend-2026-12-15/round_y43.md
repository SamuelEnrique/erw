# Round Y43: nine readers on Part AS's candidates (chain 920, session 25001, 16 December 2026, about 19:35 UTC)

**Two candidates are kept for the trade:**
- **T3 (q852, Texas's real-time prices):** every investor and every engineer stopped in all three draws; three readers passed it on.
- **T4 (q853, gas in ERCOT's queue):** every professional stopped in all three draws; six readers passed it on.

**None survives R0.** T1 (nuclear out of service) stopped every professional, but no one passed it on: every one asked which reactors, and whether planned or forced. T8, T11 and T12 stopped most engineers and no investor, or one.

**Setup.**
- The round was registered in `preregistered_y43.md` before any reader answered. The batch is `batch43.md`.
- Every answer is kept word for word in `answers/y43_d<draw>_<persona>.md` (`runs/c920/save_y43.py`). The tally is `runs/c920/tally_y43.py`.
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q857 nuclear out | Y Y Y | Y Y Y | n n n | 0 | none | 0 | dies |
| T2 | control: Thanksgiving | n n n | n n n | Y Y Y | 3 | none | 3 | dies |
| T3 | q852 Texas's real-time prices | Y Y Y | Y Y Y | n n n | 3 | none | 0 | dies |
| T4 | q853 gas in ERCOT's queue | Y Y Y | Y Y Y | n n n | 6 | every outsider | 0 | dies |
| T5 | negative control: eleven weeks | n n n | n n n | Y Y Y | 3 | every investor, every engineer | 0 | dies |
| T6 | q842 Texas's dearest node | n n n | n n n | n n n | 0 | every outsider | 0 | dies |
| T7 | q859 the Midwest's imports | n n n | n Y n | n n n | 0 | two outsiders | 0 | dies |
| T8 | q847 California's solar forecast | n n n | Y Y Y | n n n | 0 | none | 0 | dies |
| T9 | control: the queue | Y Y Y | n n n | Y Y Y | 0 | none | 3 | dies |
| T10 | q858 Texas's evening premium | Y Y Y | n n n | n n n | 1 | every outsider | 0 | dies |
| T11 | q860 the darkest, calmest hour | n Y n | Y Y Y | n n n | 0 | none | 0 | dies |
| T12 | q851 gas passing coal | n n n | Y Y n | n n n | 0 | none | 0 | dies |

**The round is valid.** Thanksgiving passes R4 in 3 draws of 3; the negative control in none.

## The faults the readers named, checked (`runs/c920/faults_y43.py`)

### T3: "'power in Texas costs half' reads as home bills; twelve days of real-time prices; Houston fell only 20%" (every investor, every engineer, every outsider)

**Right on the words.** The prices are wholesale real-time prices, not bills, and the headline should say so. Houston, a fifth lower, should not sit under "half".

**Not only a few spikes**, which a reader could suspect from means. The medians of the 15-minute prices, 1 to 12 December (Central), fell nearly as far as the means:

| Load zone | Median 2025 | Median 2026 | Mean 2025 | Mean 2026 | Quarter-hours above $100, 2025 / 2026 (of 1,152) |
|---|---:|---:|---:|---:|---|
| West | $46.23 | $26.95 | $55.32 | $26.37 | 100 / 7 |
| South | $40.52 | $21.21 | $49.71 | $23.70 | 77 / 0 |
| North | $35.50 | $20.73 | $45.14 | $22.43 | 74 / 0 |
| Houston | $37.05 | $28.48 | $38.19 | $30.60 | 3 / 0 |

**Not checked:** the price of gas (no daily gas price is held to December 2026) and the wind (EIA-930's Texas fuel rows for 1 to 11 December 2025 hold 206 of 264 hours, too few to set beside 2026's).

**The finding as kept:** ERCOT's wholesale real-time price in its West, North and South load zones was about half on 1 to 12 December 2026 what it was on the same days of 2025 (West $26.37 against $55.32 on average; the medians fell about 40%), and December 2025's spikes above $100 nearly vanished; Houston fell a fifth. Twelve days; a wholesale price, not a bill.

### T4: "2025's entrants have had a year longer to withdraw; the headline speaks of the whole queue but counts only new entrants" (every engineer, every investor)

**Right on both.**
- **Survivors.** ERCOT's queue as held lists active and completed projects only, so a 2025 request since withdrawn is missing, and 2025 has had longer to lose them. The 2025 figures are lower bounds; the doubling of gas (23.4 to 46.3 GW) is an upper bound. The size of the bias cannot be measured from this table.
- **The headline.** It is this year's new requests, not the queue. Among all active and completed projects of every year, the largest kind is not checked here, and the headline must not claim it.

**The finding as kept:** of the projects that asked to connect to ERCOT from 1 January to 14 December 2026 and are still in its queue, gas is the largest kind, 46.3 GW, against 23.4 GW of 2025's (survivors to date); new battery requests fell from 31.8 to 16.7 GW and solar from 28.4 to 22.7 GW. A request is not a plant.

### The rest, not kept

| Post | Fault named | Checked |
|---|---|---|
| T1 | Which reactors; planned or forced | Right: the table does not split them. 29 reactors had some outage; six of them, each out 747 to 1,146 MW on average, 5,700 MW together (Salem 1, Waterford 3, North Anna 2, Peach Bottom 2, Palisades, Watts Bar 2), carry most of the 7,314 MW. The same days of 2007 to 2025 ran from 3.1% (2019) to 13.2% (2012) out: 2026's 7.3% is ordinary in that run; 2025's 3.3% was low. |
| T6 | One node out of 293 is cherry-picking | Right. |
| T7 | "More than ten times" from a near-zero base; 13 days against 14 | Right. |
| T8 | Two weeks of December weather | Right; not checked against cloud. |
| T10 | October to November is the season | Right: the table holds no November 2025. |
| T11 | Solar is zero at 6 pm in December; the average includes midday | Right. |
| T12 | "Gas passed coal" may not be new | Right: on 1 to 17 November gas gave off more than coal in 2024 too (29.9 against 24.7 Mt); in whole months gas passed coal in 2020, 2023, 2024, 2025 and 2026. |

## Kept

- **Y35 (q852):** ERCOT's wholesale real-time price in its West, North and South zones was about half on 1 to 12 December 2026 what it was a year before, medians down about 40%, December 2025's spikes nearly gone; Houston down a fifth. Kept for the trade.
- **Y36 (q853):** gas is the largest kind among this year's still-active requests to connect to ERCOT, 46.3 GW against 23.4 GW of 2025's survivors; batteries and solar fell. Kept for the trade.
