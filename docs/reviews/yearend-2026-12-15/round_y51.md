# Round Y51: nine readers on Part BA's candidates (chain 920, session 25001, 16 December 2026, about 22:45 UTC)

**No candidate survives R0.** In draw 1 the outsider stopped for Thanksgiving, the queue, the negative control (eleven weeks), and one candidate: T6 (the price homes paid for gas). No professional of draw 1 stopped for T6.

**Two candidates met the rule for the trade, and both repeat findings kept earlier. Nothing new is kept.**
- **T3 (q1016, Texas's large loads):** every investor and every engineer stopped in every draw, and all six passed it on. It is V2 again (q391, Part V, kept for the trade): 8.9 GW approved to switch on, 3.7 GW drawn at once, from the same report of 19 June 2026.
- **T10 (q1015, generators retired):** every investor and every engineer stopped in every draw, and five passed it on. It is Q3 again (q281, Part Q, kept for the trade): 2025's 5.7 GW of retirements, half of 2024's.
- **The writer's fault.** Part BA's questions were checked against the earlier questions by subject and by table, and against the titles of the kept findings. q1016 was judged new because q391 asked what was requested, not what was switched on; q1015 because q922 asked 2026 by state. But the bodies of V2 and Q3 already held the figures (8.9 GW approved, 3.7 GW drawn; 2025's 5.7 GW). From Part BB each question is also checked against the numbers in the kept findings' bodies (`candidates.md`), not their titles alone.
- What the round adds to V2 and Q3 is recorded under them in `candidates.md` (Part BA), from the readers' faults below.

**Close, but not kept:**
- **T8 (US exports to Japan):** every investor and every engineer stopped, and no one passed it on.
- **T1 (the Gulf of America's oil):** every engineer stopped and one investor; no one passed it on.
- **T6 (the price homes paid for gas):** every outsider stopped, no professional; it passes R4 in three draws, which alone keeps nothing (rounds Y35 to Y50).

**Setup.**
- The round was registered in `preregistered_y51.md` before any reader answered. The batch is `batch51.md`.
- Every answer is kept word for word in `answers/y51_d<draw>_<persona>.md` (`runs/c920/save_y51.py`). The tally is `runs/c920/tally_y51.py`.
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q1007 the Gulf of America's oil | Y n n | Y Y Y | n n n | 0 | none | 0 | dies |
| T2 | control: Thanksgiving | n Y Y | n n n | Y Y Y | 5 | none | 3 | dies |
| T3 | q1016 Texas's large loads | Y Y Y | Y Y Y | n n n | 6 | every outsider ("GW", "large loads", "ERCOT") | 0 | dies |
| T4 | q1019 southeast Europe's sun | n n n | n n n | n n n | 0 | none | 0 | dies |
| T5 | negative control: eleven weeks | n Y Y | Y n n | Y Y Y | 3 | every investor, every engineer | 0 | dies |
| T6 | q1002 the price homes paid for gas | n n n | n n n | Y Y Y | 0 | none | 3 | dies |
| T7 | q1003 pipeline gas to Mexico | Y n n | n n n | n n n | 0 | none | 0 | dies |
| T8 | q1012 US exports to Japan | Y Y Y | Y Y Y | n n n | 0 | none | 0 | dies |
| T9 | control: the queue | Y Y Y | n n n | Y Y Y | 0 | none | 3 | dies |
| T10 | q1015 generators retired | Y Y Y | Y Y Y | n n n | 5 | none | 0 | dies |
| T11 | q1020 the UK's power stations | n n n | n n n | n n n | 0 | none | 0 | dies |
| T12 | q1011 refinery input by region | n n n | n n n | n n n | 0 | none | 0 | dies |

**The round is valid.** Thanksgiving passes R4 in 3 draws of 3, and the negative control in none.

**A wording fault of the writer's own:** "the 31 years held" (T1) read to three readers as "a database talking". The kept wording of every later post says "since 1996" or "in BOEM's record from 1996", not "held".

## The faults the readers named, checked (`runs/c920/faults_y51.py`, `runs/c920/faults_y51.out` and the extended q1015 and q1016)

### T3: "41% is the ramp, not phantom demand"; "crypto cuts back at peaks"; "June data in December" (all six professionals)

q1016 was extended, route 2 first, with each report's three measures (1,193 figures, 0 differ between the routes).
- **The ramp.** The table cannot say which loads are still ramping. But it holds the measure ERCOT itself calls what it believes is operational: the sum of each approved load's own highest hour (the non-simultaneous peak). From the report of 28 May 2025 to that of 19 June 2026, approved load rose 2.05 GW (6.87 to 8.93 GW, 30%) and that measure rose 0.41 GW (3.49 to 3.90 GW, 12%). In every report from July 2025 it stayed between 3.69 and 4.19 GW; its highest was 4.19 GW, in the report of 19 November 2025. So the share of approved load running fell from 51% to 44%. A ramp would make it rise in time; over thirteen months it has not.
- **Crypto curtailing at peaks.** The gap between the two measures is small: 3.68 GW drawn at once against 3.90 GW, the sum of each load's own peak, in June 2026. Curtailment at the system peak cannot explain the gap to 8.9 GW.
- **June in December.** Right: the report of 19 June 2026 is the newest the table holds (retrieved 16 December 2026). Every figure names its report.
- **Months as ERCOT wrote them.** ERCOT's reports of January to March 2026 name their month as "January 2025", "February 2025" and "March 2025". The figures are dated by each report's first page.
- **Every outsider "cannot say"** (GW, ERCOT, large loads): the post was written for the trade.

These additions are recorded under V2 in `candidates.md`. V2 already named the non-simultaneous measure and the ramp; what is new is the series: running load flat near 4 GW since July 2025 while approved load rose.

### T10: "since 2008 is where the chart starts"; "26.2 GW in 2018 is more than EIA reported"; "planned but delayed?"; "why 2025 and not 2026?" (five professionals)

q1015 was extended, route 2 first, with net summer capacity each year and by fuel from 2005.
- **"Since 2008."** The list holds earlier years. 2008's retirements were 3.0 GW of nameplate (2.6 GW of net summer capacity), less than 2025's; 2005 to 2007 were 3.8 to 4.9 GW of net summer capacity. A chart from 2005 shows 2008 as the lower year.
- **"26.2 GW in 2018."** That is nameplate capacity. In net summer capacity, as EIA usually counts retirements, 2018 is 23.3 GW, still the most of any year held; 2025 is 5.1 GW, 46% less than 2024's 9.5 GW, and still the least since 2008. The list is EIA-860M's of August 2026, by the month each generator retired; figures EIA published in earlier years may differ, and the table does not hold them.
- **"Planned but delayed."** EIA-860M's list of operating generators (October 2026) holds no generator still planned to retire in 2025 or earlier: EIA moves a delayed date forward. It holds 5.8 GW of net summer capacity planned for 2026, 9.6 GW for 2027 and 14.7 GW for 2028. The table holds no reason for a delay.
- **"Why not 2026?"** January to August 2026 holds 0.7 GW of net summer capacity (40 generators). Q3 already gives 2026 to October from the October vintage.
- **Federal orders and load growth.** The table holds no reason; none is given.

These additions are recorded under Q3 in `candidates.md`.

### The rest, not kept

| Post | Fault named | Checked |
|---|---|---|
| T1 | "31 years held" reads like a database; new deepwater fields were expected | The wording is the writer's fault (above). The table gives production by lease, not by field age. |
| T4 | Four countries chosen by what is held; Hungary is not southeast Europe | Right: the table holds these four countries alone; the post said "of the four southeast European countries held". |
| T6 | A simple mean of monthly prices weights summer months too much; nothing about Ohio | Right on both: the table holds no volumes, and Ohio is left out because 2026 holds only January to May (15 states left out in all). |
| T7 | A record by 1.7% is a plateau; "54 years" while the chart starts in 2000 | Right: the post's own figures show it; the earlier years are small. |
| T8 | Much of Japan's rise is probably propane; the Netherlands is a transit hub | **Wrong on propane.** Japan's crude oil rose from 19.0 to 102.5 million barrels (January to July), its propane from 90.3 to 103.4 million: crude made 83.5 of the 101.9 million barrels added. On the Netherlands, right: the table holds the first destination EIA records. |
| T11 | Old news since 2024; nameplate says nothing of output | Right: the table holds one list (31 May 2026) and capacity only. |
| T12 | Stale by December; the West Coast's fall is the California closures | July is the newest month held; the table holds runs by district, not refineries, so no closure is named. |
| T5 | "$1.01 a gallon" reads as the price | The negative control, as in every round. |

## Kept

Nothing new. T3 and T10 met the rule for the trade but repeat V2 (q391) and Q3 (q281); what the readers' faults added is recorded under those two.
