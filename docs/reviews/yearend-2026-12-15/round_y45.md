# Round Y45: nine readers on Part AU's candidates (chain 920, session 25001, 16 December 2026, about 20:30 UTC)

**One candidate is kept for the trade, in the form the readers' faults left it:**
- **T6 (q895, California's curtailment in 2026):** every investor and every engineer stopped in all three draws; three readers passed it on (every investor).

**A second was stopped and passed on enough to be kept, and is not kept, because the fault two engineers named holds and goes further:**
- **T3 (q889, America's grid batteries):** every investor and two engineers stopped; four passed it on. EIA-930's lower-48 battery output leaves out most of California's batteries, and regions joined during the year. See below.

**None survives R0.**
- T1 (jet fuel) and T8 (ERCOT's reserve margins) stopped every professional in all three draws, and each was passed on by one reader only.
- T12 (the low-carbon fuel credit) stopped every investor and no engineer.
- T7 (Texas's record) and T11 (SPP's outages) stopped every engineer and no investor.
- T4 (California's batteries at 5 pm) stopped no one.

**Setup.**
- The round was registered in `preregistered_y45.md` before any reader answered. The batch is `batch45.md`.
- Every answer is kept word for word in `answers/y45_d<draw>_<persona>.md` (`runs/c920/save_y45.py`). The tally is `runs/c920/tally_y45.py`.
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q891 jet fuel and heating oil | Y Y Y | Y Y Y | n n n | 1 | none | 0 | dies |
| T2 | control: Thanksgiving | n n n | n n n | Y Y Y | 3 | none | 3 | dies |
| T3 | q889 America's grid batteries | Y Y Y | n Y Y | n n n | 4 | every outsider | 0 | dies |
| T4 | q886 California's batteries at 5 pm | n n n | n n n | n n n | 0 | two outsiders | 0 | dies |
| T5 | negative control: eleven weeks | n Y Y | Y n n | Y Y Y | 3 | every investor, every engineer | 0 | dies |
| T6 | q895 California's curtailment | Y Y Y | Y Y Y | n n n | 3 | every outsider | 0 | dies |
| T7 | q893 Texas's wind and solar record | n n n | Y Y Y | n n n | 1 | none | 0 | dies |
| T8 | q897 ERCOT's reserve margins | Y Y Y | Y Y Y | n n n | 1 | every outsider | 0 | dies |
| T9 | control: the queue | n Y Y | n n n | Y Y Y | 0 | none | 3 | dies |
| T10 | q881 forecasts moving | n n n | n n n | Y n Y | 0 | none | 2 | dies |
| T11 | q890 SPP's plants out | n n n | Y Y Y | n n n | 0 | two outsiders | 0 | dies |
| T12 | q899 the low-carbon fuel credit | Y Y Y | n n n | n n n | 2 | every outsider | 0 | dies |

**The round is valid.** Thanksgiving passes R4 in 3 draws of 3; the negative control in none.

## The faults the readers named, checked (`runs/c920/faults_y45.py`)

### T6: "no share of output, so the rise may be fleet growth; 'turned away' sounds like refusal, much curtailment is economic" (every professional)

**Answered by the table.** On the ten months both years hold a share (January to October; November 2026 has none, short of the 95% rule):
- **Output:** CAISO's wind and solar output rose 6.7%.
- **Curtailment:** it rose 43%, from 3.71 to 5.29 million MWh.
- **Share:** 6.52% of what wind and solar could have given was curtailed, against 4.96%.
- **Conclusion:** fleet growth does not explain the rise.
- **One caveat, named:** 2026's output is CAISO's Today's Outlook and 2025's its workbook. The method note finds the two within 1% (solar) and 0.1% (wind) from June to December 2025.

**On the reasons.** CAISO names two kinds. "Local" (a line or area at its limit) was 82% of 2026's curtailment, against 84% in 2025; "system" (more supply than the whole grid could use) was the rest. The table does not split economic from manual cuts for CAISO, so the post should say "cut back", not "turned away".

**Why now: the year.** January to November 2026 (5.6 million MWh) is the most of the twelve years held from 2015: 0.18 million in 2015, 1.53 million in 2020, 3.74 million in 2025.

**The finding as kept:** California's grid operator cut back 5.6 million MWh of wind and solar from January to November 2026, the most of any year since at least 2015 and 50% more than in 2025. Over the ten months both years hold, 6.5% of what wind and solar could have given was cut, against 5.0%, while their output rose 6.7%. CAISO's reported curtailments, mostly for local limits (82%).

### T3: "73% is fleet growth, not performance; EIA-930 battery reporting has been filling in across balancing authorities" (two engineers, every investor)

**Right, and further than the readers said.** EIA's regional file (`eia930_region_fuel_hourly`, 1 to 14 December):
- **California is nearly absent.** The region CAL shows a daily high of 104 MW (2025) and 135 MW (2026), while CAISO's own battery output peaked at 6,896 MW a day on average (q886). The lower-48 figure leaves out most of the country's second-largest battery fleet.
- **Regions joined during the year.** In December 2024 three regions reported battery output, in December 2025 nine (CAR newly), and in June 2026 ten (CENT newly).
- **Fleet growth is less than the post implied.** EIA-860M (the October 2026 inventory) counts 40.2 GW of battery nameplate operating in the lower 48 by November 2025 and 56.2 GW now, +39.7%.
- **The two EIA-930 tables disagree on Texas's December 2025:** the regional file gives 2,272 MW, ERCO's own series about 4,400.

**Not kept.** "America's grid batteries" cannot be said of a total that leaves out California, and the 73% mixes new hardware with regions that began reporting. A Texas-only form would be a different post, and these readers did not read it.

### The rest, not kept

| Post | Fault named | Checked |
|---|---|---|
| T1 | Six trading days; wholesale fuel is not the fare | Right on both; the post did not claim fares. |
| T4 | 5 pm is what the trade knows; MW, not energy | Right. |
| T7 | A spring hour of low load; "since 2019" is only the table's start | Right: the table begins in 2019. |
| T8 | A year-old report when a newer one is due; out-year margins count only contracted plants against large loads | Right on the date (the table holds the report posted 19 December 2025 only); the method's counting is ERCOT's, not checked here. |
| T10 | A revision between forecasts, not an error against the weather | Right, and the post said so; no one stopped for it. |
| T11 | Planned maintenance not split from forced outages | Right: the table splits forced and planned for CAISO only. |
| T12 | "The weeks of November 2026 held" is unclear | Right: two weeks (2 and 9 November). |

## Kept

- **Y39 (q895):** California's grid operator cut back 5.6 million MWh of wind and solar from January to November 2026, the most of any year since 2015 and 50% more than in 2025; over the ten months both hold, 6.5% of what wind and solar could have given, against 5.0%, while output rose 6.7%. Kept for the trade.
