# Round Y59: nine readers on Part BI's candidates (chain 920, session 25001, 17 December 2026, about 02:05 UTC)

**No candidate survives R0.** The outsider of draw 1 stopped for no candidate. **Two meet the trade rule and are kept for the trade**, each mended:
- **T6 (Texas's winter peak against its summer peak):**
  - Every professional stopped in every draw, and two passed it on, both investors to an ERCOT deal team.
  - Every professional and one outsider were right that "winter is catching up" is not what the five winters show: 86%, 87%, 91%, 96%, then 83%. The kept form drops the claim and gives all five.
- **T12 (demand response):**
  - Every engineer stopped in every draw and two investors of three, and four passed it on: three to colleagues weighing flexibility and virtual power plants, one to a resource-planning colleague.
  - Five professionals were right that the table holds the utilities' own programs, not demand response sold in the grid operators' markets by others. Three were right that what the programs cut depends on how often they were called, not on a shortfall. The kept form says both.

**Setup.**
- The round was registered in `preregistered_y59.md` before any reader answered. The batch is `batch59.md`.
- Every answer is kept word for word in `answers/y59_d<draw>_<persona>.md` (`runs/c920/save_y59.py`). The tally is `runs/c920/tally_y59.py` (`runs/c920/tally_y59.out`).
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q1176 the UK's CO2 a kWh | n n n | n n n | n n n | 0 | none | 0 | dies |
| T2 | control: Thanksgiving | Y Y Y | n n Y | Y Y Y | 6 | none | 3 | dies |
| T3 | q1165 Canada's pipeline gas by month | n n n | n n n | n n n | 0 | the outsiders of draws 1 and 2 | 0 | dies |
| T4 | q1170 British homes' gas | Y n Y | n n Y | n n n | 0 | none | 0 | dies |
| T5 | negative control: eleven weeks | Y Y Y | Y n Y | Y Y Y | 3 | every investor and every engineer | 0 | dies |
| T6 | q1161 Texas's winter peak | Y Y Y | Y Y Y | n n n | 2 | every outsider | 0 | dies |
| T7 | q1177 the EU's import dependency | n n n | Y Y n | n n n | 0 | none | 0 | dies |
| T8 | q1172 coal mines | n n n | n Y Y | n n n | 0 | none | 0 | dies |
| T9 | control: the queue | Y Y Y | n n n | Y Y Y | 1 | the outsiders of draws 2 and 3 | 1 | dies |
| T10 | q1174 hydropower relicensing | n n n | Y Y Y | n n n | 0 | none | 0 | dies |
| T11 | q1168 net-metered solar | n n n | n n n | n n n | 0 | the outsider of draw 2 | 0 | dies |
| T12 | q1167 demand response | Y n Y | Y Y Y | n n n | 4 | none | 0 | dies |

**The round is valid.** Thanksgiving passes R4 in 3 draws of 3, and the negative control in none.

## The faults the readers named, checked

The checks are in `runs/c920/faults_y59.py` (`faults_y59.out`), against `answersBI.json` and the tables.

### T6: "'catching up' is undercut by its own 83%" (every professional, one outsider)

Right. ERCOT's winter peak as a share of its summer peak, by the winter it falls in: 2022 86.3%, 2023 86.6%, 2024 91.4%, 2025 95.9%, 2026 83.0%. The rise stopped in 2026. The kept form gives all five years, says 2025 came closest, and makes no claim of a trend.

### T6: "seven operators over five years makes 35, not 33" (one engineer)

The count is right, and the post did not say why. New England's summer peaks of 2025 and 2026 are not held, so New England has three grid years and the others five each: 33. The kept form says so.

### T6: "2023 is skipped" (one investor)

Right. The post gave four of the five years. The kept form gives all five.

### T6: "load shed in a crisis is not counted" (one investor)

Right, and it is not in the table's span either: the table holds the winters of 2022 to 2026, so February 2021 is not among them. The peaks are metered demand; demand that was cut is not counted. The kept form says the years held.

### T12: "utility programs only, not market-run or third-party demand response" (five professionals)

Right. EIA-861's demand response file is each utility's report of its own programs, summed. Demand response sold in the grid operators' markets by others is not in it, and EIA's state adjustments (its aggregate rows 88888 and 99999) are left out of the ERW's table. The kept form names the utilities' programs in its first line and says what is not counted.

### T12: "what was cut depends on how often events were called" (three engineers)

Right. The table holds what the programs cut at the peak, not how often they were called. Over 2015 to 2025, the cut was 33% to 45% of what could have been called, with no steady direction. The kept form gives the cut as what the programs did when called, not as a shortfall.

### T12: what the readers did not see

Enrolment grew while the peak that could be cut did not: 11.7 million customers in 2025 against 9.1 million in 2015 (+29%), for 32.0 GW against 32.9 GW. The kept form gives both.

### Faults on the posts not kept (recorded, not mended)

- **T3:** its "winter" is January, February and December of one calendar year, not one winter (one engineer): right. October's low may be maintenance (one engineer): not in the table.
- **T4:** "a home" is a domestic meter (four professionals): right; the post should have said per meter. The 2015 change of area (one engineer): right, and said in the post.
- **T7:** Estonia's 5% rests on oil shale (two engineers): the table holds no fuels; not checked here. 1990 hides the shifts since 2022 (one investor): right as a framing.
- **T8:** "two in three are gone" is a net count (one engineer): right; mines open and close. The closures were mostly in Kentucky (480 producing mines in 2001, 94 in 2024), West Virginia (310, 166), Pennsylvania (277, 112) and Virginia (158, 37) (one engineer said small Appalachian mines: the counts agree). "The coal they dug" mixes all mines with the survivors (one engineer): right.
- **T10:** the years before the application are left out (every investor): said in the post. The years 2016 to 2020 left out of the comparison (one engineer): right.
- **T11:** solar outside net metering, such as California's net billing, is not counted (four professionals): right; the table holds net metering only.
- **T5 and T9:** the controls' faults, as in every round since Y8 ("$1.01 a gallon"; the divorce figure).

## Kept

- **Y55 (q1161), for the trade, mended:** Texas's winter peak came within 4% of its summer peak in 2025; 86%, 87%, 91%, 96%, 83% over the five winters held.
- **Y56 (q1167), for the trade, mended:** the utilities' demand response could cut 32.0 GW from the peak in 2025, 3% less than in 2015, with 29% more customers enrolled.

The findings, their charts and their careful lines are in `docs/state/c920/candidates.md`, "Round Y59".
