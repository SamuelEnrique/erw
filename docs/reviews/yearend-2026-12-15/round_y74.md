# Round Y74: nine readers on Part BX's candidates (chain 920, session 25001, 17 December 2026, about 07:50 UTC)

**No candidate survives R0. Four meet the trade rule. One of them, T3, dies on a fault the readers suspected and the tables confirm. Three are kept after their faults were checked and mended.**
- **Y83 (T1, q1463), mended to lead with the share:** from 1 to 14 December 2026 SPP curtailed 11.7% of the wind power its turbines could have made (630 GWh curtailed, 4,753 GWh made), the highest share of any year from 2018, level with 2022's 11.6% and twice 2025's 5.7%; in 2018 it was 1.7%. Every professional stopped in every draw; five passed it on.
- **Y84 (T10, q1476), mended to give the battery's size:** in solar-plus-battery contracts signed from 2022 the battery's adder was a median $8,998 per MW of battery a month, 44% above the $6,267 of those signed before (22 and 53 contracts, 2024 dollars); the batteries were also larger against their solar plants (a median battery-to-solar ratio of 0.64 against 0.50), so the adder per MWh of solar more than doubled, $31.82 against $14.78. Every professional stopped in every draw; four passed it on.
- **Y85 (T11, q1469), mended to give the bases:** average demand grew 10% or more from 2019 to 2025 in 10 of the 71 EIA sub-regions held, and fell in 35; the Grand River Dam Authority's area grew 42% (673 MW to 958 MW on average), the Omaha Public Power District's 39% (1,360 MW to 1,894 MW) and the Dominion Virginia Power zone 32% (11.7 GW to 15.4 GW). Weather is not removed. Every professional stopped in every draw; six passed it on.

**Setup.**
- The round was registered in `preregistered_y74.md` before any reader answered, with the rules of round Y28 restated. The batch is `batch74.md`.
- Every answer is kept word for word in `answers/y74_d<draw>_<persona>.md` (`runs/c920/save_y74.py`). The tally is `runs/c920/tally_y74.py`.
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q1463 SPP's December wind curtailment | Y Y Y | Y Y Y | n n n | 5 | every outsider | 0 | dies |
| T2 | control: Thanksgiving | n n n | n n n | Y Y Y | 3 | none | 3 | dies |
| T3 | q1462 California's imports, December | Y n Y | Y Y Y | n n n | 5 | two outsiders | 0 | dies |
| T4 | q1467 and q1460 CAISO's battery MW beside the autumn output (Y73's T4 retested) | n n n | n n n | n n n | 0 | every outsider | 0 | dies |
| T5 | negative control: eleven weeks | n n n | n n n | Y Y Y | 3 | every investor, every engineer | 0 | dies |
| T6 | q1480 America's December battery days | n n n | n n n | n n n | 0 | every outsider | 0 | dies |
| T7 | q1471 months to connect | Y Y Y | n n n | n n n | 3 | two outsiders | 0 | dies |
| T8 | q1470 queue withdrawals | n n n | Y Y Y | n n n | 0 | every outsider | 0 | dies |
| T9 | control: the queue | Y Y Y | n n n | Y Y Y | 0 | none | 3 | dies |
| T10 | q1476 the battery's adder in hybrid contracts | Y Y Y | Y Y Y | n n n | 4 | every outsider | 0 | dies |
| T11 | q1469 sub-region demand growth | Y Y Y | Y Y Y | n n n | 6 | two outsiders | 0 | dies |
| T12 | q1461 ERCOT's December hub price | n n n | n n n | n n n | 0 | one outsider | 0 | dies |

**The round is valid.** Thanksgiving passes R4 in 3 draws of 3, and the negative control in none.

**R0:** no post survives; T1, T3, T10 and T11, stopped by every professional of draw 1, lose the outsider.

**The trade rule:** T1 (I YYY, E YYY, 5 pass-ons), T3 (I Y n Y, E YYY, 5), T10 (I YYY, E YYY, 4) and T11 (I YYY, E YYY, 6) meet it. T7 has no engineer and T8 no investor.

**R4 alone keeps nothing:** no candidate was stopped by an outsider.

## The faults the readers named, checked

The checks were made against the tables, and every figure the kept findings give is in both routes (436 figures, 0 differ): q1463 gains SPP's wind output from EIA-930 and the share curtailed; q1476 the battery-to-solar ratio and the adder per MWh stored and per MW a month; q1469 the 2019 bases; q1462 CAISO's imports beside EIA-930's net imports.

### T3: "a drop this sharp makes me suspect a change in how CAISO counts imports" (one engineer; another asked whether the column is net imports or includes transfers)

Confirmed by a second publisher. Set beside EIA-930's net imports for CAISO (`eia930_daily_total_interchange`), CAISO's own imports column was 93% and 97% of EIA-930's a day in November and December 2025, and 51% and 50% in November and December 2026. By EIA-930 (Part BW's q1457, the same days each year) net imports were 133.4 GWh a day from 1 to 14 December 2026 (13 days held, the 6th lacking) against 161.1 GWh in 2025, 17% lower; by CAISO's column the imports of 1 to 15 December were 58% lower. Most of the fall the post gave is the column moving against EIA-930's, and the tables do not say why. **T3 is dead**, and q1462's answer now says so.

### T3: "it never says why imports fell" (every professional)

Right, and the post gave no cause by design; the check above shows the cause the readers most suspected, a count, was the larger part.

### T1: "comparing GWh with 2014 is unfair; curtailment as a share of available wind would be honest" (three engineers, two investors)

Right. EIA-930 gives SPP's wind output each hour from July 2018 (`eia930_ba_wind_solar_hourly`, SWPP). Over 1 to 14 December, Central days, SPP made 4,753 GWh of wind in 2026 and curtailed 630 GWh: 11.7% of the 5,383 GWh it could have made, against 11.6% in 2022, 10.0% in 2021, 5.7% in 2025 and 1.7% in 2018. The record in GWh is a share level with 2022's; the kept finding leads with the share and says so. The share is the ERW's sum of two publishers' figures, not a figure either gives.

### T1: "two weeks of December could be a weather fluke" (three investors)

Right that two weeks are two weeks; the span is the same 14 days every year, and the share takes out the wind's volume, not the weather. The kept finding names the span.

### T10: "a bigger adder may mean bigger batteries, not costlier ones" (every professional)

Right in part. The table gives each battery's size against its solar plant: the median battery-to-solar ratio rose from 0.50 to 0.64. Per MW of battery a month the median adder rose 44% ($6,267 to $8,998), and per MWh stored 42% ($52.12 to $73.91): less than the 115% per MWh of solar. The kept finding leads with the adder per MW of battery and gives the ratio.

### T10: "22 contracts is a thin sample" (two investors, two engineers)

True, and the kept finding gives both counts.

### T11: "sub-region boundaries and reporting may have changed since 2019" (three investors, three engineers)

Not checkable in the table, which gives no boundary history. What it gives: the three sub-regions hold 8,664 to 8,735 of 8,760 hours in both years, so neither year is short. The kept finding uses EIA's sub-region names and says the figures are EIA-930's as reported.

### T11: "percentages from small bases overstate" (two engineers)

Right for the Grand River Dam Authority (673 MW on average in 2019). The kept finding gives each base and each 2025 average.

### T11: "two single years with no weather adjustment" (one engineer)

True: the table's header says weather is not removed. The kept finding says so.

### T12: "I doubt 2025 beat early December 2022" (one engineer)

The post was right: 1 to 15 December averaged $42.98 in 2025 against $40.47 in 2022. T12 is dead (no reader stopped).

### T4, T6, T7 and T8, dead

- T4 (Y73's near miss, retested with the fleet's size beside its output): no reader stopped. Every professional called California's battery growth known; four said the 51% over two years beside 25% over one year mismatches the periods (capacity rose 9% in the last year).
- T6: no reader stopped; every engineer suspected EIA-930's battery reporting widened, which was not checked.
- T7: no engineer stopped ("Queued Up has said this for years").
- T8: no investor stopped; every professional read SPP's spike as its queue clean-up, which the table does not say.

### T5 and T9, the controls

Every professional again wrote "cannot say" on the negative control, as designed; the queue control was stopped by every outsider and every investor.

## What round Y74 teaches

- **A publisher's own dashboard column can move under a finding.** Before sending a share from one column, set it beside a second publisher's count of the same thing (T3 died on it).
- **A record in volume asks for a share.** The readers' first fault on T1 was the fleet's growth; lead with the share and say when it is level with an earlier year.
- **A price per unit of output asks for the size it buys.** T10's adder per MWh of solar more than doubled, half of it from larger batteries.
- **A retest that answers the fault can still fail on news value:** T4 now set capacity beside output, and the professionals called it known.
