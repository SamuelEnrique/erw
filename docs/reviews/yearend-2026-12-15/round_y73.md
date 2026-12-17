# Round Y73: nine readers on Part BW's candidates (chain 920, session 25001, 17 December 2026, about 07:35 UTC)

**No candidate survives R0. One meets the trade rule and is kept after its faults were checked against the tables.**
- **Y82 (T1, q1453), mended to name the industry as the Census Bureau does and given its run of years:** over 2024 America's data processing and hosting firms took in $375 billion, 65% of what its electric power companies took in ($579 billion); in 2010, the first year the table holds both, it was 20% ($85 billion against $428 billion). In the last quarter of 2024 alone it was 73% ($99.8 billion against $136.4 billion). Every professional stopped in every draw; two investors passed it on.

**Setup.**
- The round was registered in `preregistered_y73.md` before any reader answered, with the rules of round Y28 restated. The batch is `batch73.md`.
- Every answer is kept word for word in `answers/y73_d<draw>_<persona>.md` (`runs/c920/save_y73.py`). The tally is `runs/c920/tally_y73.py`.
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q1453 data-centre industry's revenue against the power companies' | Y Y Y | Y Y Y | n n n | 2 | none | 0 | dies |
| T2 | control: Thanksgiving | n n n | n n n | Y Y Y | 3 | none | 3 | dies |
| T3 | q1454 coal plants 241 against 622 | n n n | n n Y | n n n | 0 | none | 0 | dies |
| T4 | q1460 California's batteries, autumn | Y Y Y | Y Y Y | n n n | 1 | every outsider | 0 | dies |
| T5 | negative control: eleven weeks | n n n | n n Y | Y Y Y | 2 | every investor, every engineer, one outsider | 0 | dies |
| T6 | q1451 winter-peaking states | n n n | Y Y Y | n n n | 1 | two outsiders | 0 | dies |
| T7 | q1450 the Permian's emissions | n n n | n n Y | n n n | 0 | none | 0 | dies |
| T8 | q1455 utilities' mercury | n n n | n n n | Y Y Y | 0 | none | 3 | dies |
| T9 | control: the queue | n n Y | n n n | Y Y Y | 0 | one outsider | 2 | dies |
| T10 | q1445 the UK's solar on local networks | n Y n | Y Y Y | n n n | 2 | two outsiders | 0 | dies |
| T11 | q1441 EU gas import concentration | n n n | n n n | n n n | 0 | two outsiders | 0 | dies |
| T12 | q1459 November's CO2 per MWh | n n n | n n n | n n n | 0 | none | 0 | dies |

**The round is valid.** Thanksgiving passes R4 in 3 draws of 3, and the negative control in none.

**R0:** no post survives; T1 and T4, stopped by every professional of draw 1, lose the outsider.

**The trade rule:** T1 (I YYY, E YYY, 2 pass-ons) meets it. T4 (I YYY, E YYY) has one pass-on; T10 (E YYY) has one investor; T6 has no investor.

**R4 alone keeps nothing:** T8 (mercury) was stopped by every outsider, with no professional.

## The faults the readers named, checked

The checks were made against the tables, and every figure the kept finding gives is in both routes (577 figures, 0 differ): q1453 gains the revenue of both industries for every whole year the table holds (518 from 2004, 2211 from 2010).

### T1: "'the industry that runs data centres' overstates; 518 includes cloud and hosting services" (three investors, three engineers)

Right that the gloss was the post's, not the table's: the table names NAICS 518 "data processing and hosting" and says nothing more of what it holds. The kept finding uses the table's name and no gloss.

### T1: "nominal dollars" (two engineers)

True of each figure, and said in the post ("dollars of each year"). The finding is a ratio of two industries' revenue in the same year's dollars, which inflation does not move; the kept finding leads with the ratio.

### T1: "the data ends in 2024, stale by late 2026" (three investors, two engineers)

Right: the ERW's copy is the Census Bureau's 2024 benchmark, which ends with the quarter from October 2024; later quarters are in the current release, not in the table. The kept finding names the last quarter and gives the run from 2010.

### T1: "revenue says nothing about megawatts or margins" (two investors, three engineers)

Right, and the kept finding claims neither: it compares two industries' size by revenue only.

### T4: "25% more output without the growth in installed capacity cannot say whether each battery works harder" (three investors, three engineers)

Right: the battery table gives output, not installed MW. T4 does not meet the trade rule; a retest would set the output beside EIA-860's operating battery MW in California for the same months.

### T4: "the missing days fall on different dates" (one investor)

True (2 November 2025 and 1 November 2026, the days of 25 hours) and said in the post; each year's sum is over 90 days.

### T7: "Permian output roughly tripled, so emissions per barrel likely fell" (one investor, one engineer)

Not checked: the ERW's basin production table holds no series named for the Permian under that name, and the post gave no production figure. T7 is dead (one reader stopped).

### T12: "the 29-day month may not match earlier Novembers" (two investors, two engineers)

False: every year is 1 to 29 November, 29 days each (`check_batch73.py`). The post should have said so. T12 is dead (no reader stopped).

### T3: "counting any plant that made any coal power is loose" (three investors, three engineers)

Fair: a plant counts with any coal net generation; the TWh beside the count carry the finding. T3 does not meet the trade rule.

### T6: "three single years mostly track each winter's weather" (three investors, three engineers)

Fair: 21, 6 and 16 states in 2015, 2020 and 2025 swing more than any fleet change would. T6 does not meet the trade rule.

### T8: "fewer sites reporting may mean less reporting, not less mercury" (two outsiders)

Fair: the table counts the sites that report; it cannot say whether a site stopped releasing or stopped reporting. T8 is kept by R4 alone, which keeps nothing.

### T11: "the recorded origin may be a transit country" (three investors, three engineers)

The table's own wording is "the origin each country records"; whether that is the producer is not in the table. T11 is dead (no reader stopped).

### T5 and T9, the controls

Every professional again wrote "cannot say" on the negative control, as designed; the queue control was stopped by every outsider and one investor.

## What round Y73 teaches

- **A gloss is a claim.** "The industry that runs data centres" was the post's, not the table's, and every professional caught it; use the publisher's name for what a table counts.
- **A ratio of two revenues needs no deflator.** Lead with the ratio when the readers' first fault would be "nominal dollars".
- **Output growth asks for capacity growth beside it.** An energy figure for a fleet that is growing needs the fleet's size for the same months.
- **Say the like-for-like span in the post** ("1 to 29 November, every year"), or readers assume it is not.
