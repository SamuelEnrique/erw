# Round Y42: nine readers on Part AR's candidates (chain 920, session 25001, 16 December 2026, about 19:00 UTC)

**Three candidates are kept for the trade:**
- **T3 (q827, gas in Europe and Asia):** every investor and every engineer stopped in all three draws; three readers passed it on.
- **T4 (q833, wind held back in the central plains):** every professional stopped in all three draws; five readers passed it on.
- **T7 (q830, West Texas's electricity use):** every professional stopped in all three draws; six readers passed it on, the most of any candidate since round Y29.

**None survives R0.** T6 (California's curtailment) stopped every professional, but no one passed it on: every one of the six named a real fault in it (below). T1 (jet fuel) stopped every professional but had one pass-on. T11 stopped every engineer and no investor.

**Setup.**
- The round was registered in `preregistered_y42.md` before any reader answered. The batch is `batch42.md`.
- Every answer is kept word for word in `answers/y42_d<draw>_<persona>.md` (`runs/c920/save_y42.py`). The tally is `runs/c920/tally_y42.py`.
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q821 jet fuel | Y Y Y | Y Y Y | n Y n | 1 | none | 1 | dies |
| T2 | control: Thanksgiving | Y n n | n n n | Y Y Y | 3 | none | 3 | dies |
| T3 | q827 gas in Europe and Asia | Y Y Y | Y Y Y | n n n | 3 | two outsiders | 0 | dies |
| T4 | q833 SPP's wind held back | Y Y Y | Y Y Y | n n n | 5 | every outsider | 0 | dies |
| T5 | negative control: eleven weeks | n n n | Y n n | Y Y Y | 3 | every investor, every engineer | 0 | dies |
| T6 | q834 California's curtailment | Y Y Y | Y Y Y | n n n | 0 | every outsider | 0 | dies |
| T7 | q830 West Texas's use | Y Y Y | Y Y Y | n n n | 6 | none | 0 | dies |
| T8 | q822 funds' bets on gas | n n n | n n n | n n n | 0 | two outsiders | 0 | dies |
| T9 | control: the queue | Y Y n | n n n | Y Y Y | 0 | none | 3 | dies |
| T10 | q838 Texas's price adder | n n n | Y n Y | n n n | 0 | every outsider | 0 | dies |
| T11 | q835 SPP's outages | n n n | Y Y Y | n n n | 0 | none | 0 | dies |
| T12 | q831 California's batteries | Y n Y | n n n | n n n | 0 | none | 0 | dies |

**The round is valid.** Thanksgiving passes R4 in 3 draws of 3; the negative control in none.

## The faults the readers named, checked (`runs/c920/faults_y42.py`)

### T6: "curtailment up 52% while its share nearly doubles means potential output fell a fifth" (all three investors, all three engineers)

**The readers were right, and the fault was mine.** CAISO's daily table holds curtailment for every day of 2026 to 14 December. Its generation rows miss 67 of those 348 days (July 2026 holds 9 days of generation against 31 of curtailment). The share was counted over all the days, so the 2026 denominator was short.

q834 is mended in both routes (`a82d6486b`, then route 1). The share is now taken over the days holding both:
- 2026: 7.3% on 281 days;
- 2025: 4.6% on 348 days.

Route 1 and route 2 agree on 626 figures. Not kept: no reader passed it on.

### T4: "raw MWh with no share of available wind; more turbines or a windier fortnight" (every engineer, two investors)

**In part right.**
- **More turbines does not explain it.** SPP's wind and solar output, January to November, was 113.3 TWh in 2026 against 101.7 TWh in 2025 (+11%), while the wind curtailed on 1 to 15 December doubled.
- **The share is held for one year only.** EIA-930 holds SPP's wind output from 26 August 2026. For 1 to 14 December 2026, 630 thousand MWh was curtailed against 4.79 million MWh produced: 11.6% of what the wind could have made.
- **The year before.** The ERW's own monthly share for December 2025 was 9.2%. That is a whole month, against two weeks, so it is not the same comparison.
- **A windier fortnight cannot be ruled out** from these tables.

**The finding as kept:** SPP curtailed 2.1 times as much wind on 1 to 15 December 2026 as on the same days of 2025, the most for those days in 13 years. Its wind and solar output over the year rose 11%, so more turbines do not explain it. The share for 2026 (11.6%) is given; the share for 2025's same days is not held.

### T7: "'West Texas' suggests the Permian, which is ERCOT's Far West zone, not West; the headline buries North Central" (two engineers, two investors)

**Right.** ERCOT's West weather zone and its Far West zone are separate zones in the table, and the two grew very differently.

| Zone | 2026 against 2025, month by month, January to November |
|---|---|
| West | +8% in January, rising to +52% in September, +47% in October and in November |
| Far West | +2% in January, falling to −2% in October and in November |

**The finding as kept:**
- ERCOT's West weather zone used 31% more electricity from January to November 2026 than in 2025, rising to 47% more in October and November.
- Its Far West zone, ERCOT's other western zone, used 2% more.
- North Central (Dallas and Fort Worth) added the most energy, 9.3 TWh.
- The post names the zone as ERCOT names it and does not say "West Texas". No weather adjustment is made: a hotter year raises every zone, and these differ widely.

### T3: "one month against one month can exaggerate" (one investor)

The chart is the monthly series from January 2019, so the rise is seen in its run and against 2022's peak. Nothing else was named against it.

### The rest, not kept

| Post | Fault named | Checked |
|---|---|---|
| T1 | Nominal dollars | Right; the post said so. |
| T8 | 1 December data posted on 28 December, with newer reports out | Right; stale on its date. |
| T10 | A rule change (ORDC to real-time co-optimisation), not a change in scarcity | Right. |
| T11 | Planned and forced outages not split | Right: the table splits them for CAISO only. |
| T12 | 15% may lag the batteries' growth | Not checked: no fleet size is held beside it. |

## Kept

- **Y32 (q827):** gas in Europe and LNG in Asia cost 2.7 and 2.6 times their November 2025 price in November 2026, below 2022's peak. Kept for the trade.
- **Y33 (q833):** SPP curtailed 2.1 times as much wind in the first half of December 2026 as a year before, the most for those days in 13 years, while its output rose 11%. Kept for the trade.
- **Y34 (q830):** ERCOT's West weather zone used 31% more electricity than in 2025, 47% more by October and November, while the Far West zone grew 2%. Kept for the trade.

The answers are extended for the charts (route 2 first), and specs are built from them. No still or film is made until the render gate opens.
