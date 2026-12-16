# Round Y41: nine readers on Part AQ's candidates (chain 920, session 25001, 16 December 2026, about 18:32 UTC)

**Two candidates are kept for the trade:**
- **T7 (q807, the extra price of Texas's evening hours):** every investor and every engineer stopped in all three draws; three readers passed it on.
- **T11 (q819, batteries against gas in ERCOT's winter count):** every professional stopped in all three draws; four readers passed it on.

**None survives R0.** T4 (the EU's gas) stopped every professional, but no one passed it on, so it is not kept.

**The readers' faults changed what both kept findings say** (checked below). Each is kept in its mended form, not as posted.

**Setup.**
- The round was registered in `preregistered_y41.md` before any reader answered. The batch is `batch41.md`.
- Every answer is kept word for word in `answers/y41_d<draw>_<persona>.md` (`runs/c920/save_y41.py`). The tally is `runs/c920/tally_y41.py`.
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q811 a December home's electricity | n n n | n n n | Y Y Y | 0 | none | 3 | dies |
| T2 | control: Thanksgiving | Y n Y | Y n n | Y Y Y | 5 | none | 3 | survives |
| T3 | q815 the oldest generators | n Y n | Y Y Y | Y Y Y | 1 | none | 3 | dies |
| T4 | q802 the EU's gas | Y Y Y | Y Y Y | n n n | 0 | none | 0 | dies |
| T5 | negative control: eleven weeks | n Y Y | n n n | Y Y Y | 0 | every investor, every engineer | 0 | dies |
| T6 | q803 coal taken in | n n n | n n n | n n n | 0 | none | 0 | dies |
| T7 | q807 Texas's evening premium | Y Y Y | Y Y Y | n n n | 3 | every outsider | 0 | dies |
| T8 | q816 capacity growth by state | n n n | Y Y Y | n n n | 0 | one outsider | 0 | dies |
| T9 | control: the queue | n n n | n n n | Y Y Y | 0 | two outsiders | 1 | dies |
| T10 | q814 factories in EIA's outlook | n n n | n Y n | n n n | 0 | none | 0 | dies |
| T11 | q819 ERCOT's winter count | Y Y Y | Y Y Y | n n n | 4 | every outsider | 0 | dies |
| T12 | q817 nuclear on New Year's Day | n n n | n n n | n n n | 0 | one outsider | 0 | dies |

**The round is valid.** Thanksgiving passes R4 in 3 draws of 3; the negative control in none.

T1 and T3 stopped the outsider in every draw. But R4 alone keeps nothing (rounds Y35 to Y40), and T3 had one pass-on.

## The faults the readers named, checked (`runs/c920/faults_y41.py`)

### T7: "2023 was a scarcity year, and a few spike hours drive these averages" (every engineer, two investors)

This is right, and it changes the finding. The figures are year to date, ERCOT's hub average, real time.

| Year | Peak block (4 to 9 pm) less all hours, by mean | By median | Intervals at or above $1,000/MWh |
|---:|---:|---:|---:|
| 2023 | $82.69 | $7.05 | 236 |
| 2024 | $24.90 | $7.75 | 32 |
| 2025 | $16.09 | $11.82 | 9 |
| 2026 | $13.36 | $8.95 | 4 |

The mean fell 84% from 2023, but the median hour's premium is higher in 2026 than in 2023. What fell is the spikes.

**The finding as kept:**
- Texas's evening price spikes have nearly gone: 236 intervals at $1,000 or more in 2023, 4 in 2026.
- The typical evening hour's premium has not gone: $8.95 by the median, against $7.05 in 2023.

The posted sentence ("got cheaper against the rest of the day") holds for the mean only, so it is not used.

### T11: "counting batteries at 63% is generous for a long winter peak" (every engineer, two investors)

The 63% is a blend, and the readers' reading of it does not hold:
- **Operating batteries:** ERCOT counts 15,333 MW for winter 2026/27, 98.3% of their 15,593 MW installed.
- **Planned batteries:** 8,752 MW of 22,966 MW, 38.1%, the units it expects in service by then.
- **Gas, the same split:** operating 92.8% of installed, planned 34.3%.

So operating batteries are counted at nearly their full nameplate for the winter peak, a higher share than operating gas. That is the engineers' question put as a figure.

**The finding as kept:** ERCOT's December 2025 report counts its operating batteries at 98% of their nameplate for winter 2026/27, against 93% for its operating gas units.

### T11: "a December 2025 report, quoted on 31 December 2026, is stale" (four readers)

The ERW holds the December 2025 report only. A post must say "the newest report the ERW holds" and must not say "this winter" as if the report were current. The date of a post is chosen when the stills are made.

### T12: "New Year's Day 2026, posted on 2 January 2027, is a year old" (every professional, and outsiders)

Right. The nuclear table is held to 21 October 2026. Not kept.

### T4: "counting trade between members waters Russia's share down" (every professional)

Right. The post named it, but the readers read it as hiding the fall. A share of imports from outside the EU would need the partners' list. Not kept, as no one passed it on.

### T6: "receipts are not burn" (every professional)

Right. The headline said "burn". Not kept.

### T8: "net growth, not new capacity built" (every professional)

Right. The headline said "built a third of America's new capacity". Not kept.

## Kept

- **Y30 (q807):** Texas's evening spikes have nearly gone, but its typical evening premium has not. Kept for the trade.
- **Y31 (q819):** ERCOT counts its operating batteries at 98% of nameplate for the winter peak, against 93% for operating gas. Kept for the trade.

The answers are extended for the charts (route 2 first), and specs are built from them. No still or film is made until the render gate opens.
