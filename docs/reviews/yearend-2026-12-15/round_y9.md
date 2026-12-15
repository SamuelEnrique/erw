# Round Y9: nine readers on Part K's candidates (chain 920, session 25001, 15 December 2026, about 21:11 to 21:15 UTC)

**Setup.** The round was registered in `preregistered_y9.md` before any reader answered (commit 3e3d2f68c). The batch is `batch9.md`. Every answer is kept word for word in `answers/y9_d<draw>_<persona>.md`, copied from the session's own record by `runs/c920/save_y9.py`. The persona prompts and their common tail are those of rounds Y1 to Y8, word for word. Every reader was a new subagent that saw nothing of the earlier rounds.

**The R4 count** gives the draws, of three, in which the outsider stopped and no reader wrote "cannot say". Whether each reader said correctly what a post means is the editor's judgment, written under "Faults" below.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q176 wind and solar against nuclear | Y Y Y | Y Y Y | n n n | **6** | none | 0 | dies (O) |
| T2 | control: Thanksgiving | n n n | n Y n | Y Y Y | 3 | none | 3 | dies (I, E) |
| T3 | q167 the emergency oil reserve in days of use | Y Y Y | Y Y Y | Y Y Y | 2 | none | **3** | **survives** |
| T4 | q177 Texas's price by hour, December | Y Y Y | n Y n | n n n | 0 | O d1 ("Cannot say for sure"), O d2 | 0 | dies (E, O) |
| T5 | negative control: eleven weeks | n n n | n n n | Y Y Y | 0 | I every draw; E every draw | 0 | dies |
| T6 | q165 a home's winter use against its summer use | n n n | Y Y Y | n n n | 0 | none | 0 | dies (I, O) |
| T7 | q166 the average home's use, 2025 against 2015 | n n n | n n n | n n n | 0 | none | 0 | dies |
| T8 | q162 diesel against regular gasoline | n n n | Y Y Y | n n n | 2 | none | 0 | dies (I, O) |
| T9 | control: the queue | n Y Y | n n n | Y Y Y | 0 | O d1, O d3 | 1 | dies |
| T10 | q164 the gallon against the household kilowatt-hour since 2016 | n n n | n n n | Y Y Y | 2 | none | 3 | dies (I, E) |
| T11 | q171 nuclear units 50 years old or more | n n Y | n n n | Y n n | 0 | none | 1 | dies (I, E) |
| T12 | q174 natural gas produced, January to August | n n n | n n n | n n n | 0 | none | 0 | dies |

**T3 survives R0, the sixth candidate of this chain to do so,** after the map (Y1, Y2), diesel (Y3), the household price since 2020 and heating oil (Y5), and the emergency oil reserve at its lowest since 1982 (Y8).
- In draw 1 all three readers stopped and each said what it means. The outsider read "35 days" as the reserve's cover in 2010 ("down from 35 days back in 2010", O d1); the post says 35 days at today's use. That is close but not exact. The editor counts it as correct, and the mend below takes the 2010 comparison out.
- Over the three draws, nine readers of nine stopped; two would pass it on, both outsiders ("to my husband", O d1, O d3).
- Every professional, in every draw, named the same fault: days of total use is the wrong measure for a country that exports more oil than it imports. **The table says they are right** (see "Faults").

## Is the round valid?

Yes:
- Thanksgiving passed 3 of 3 draws.
- The negative control passed 0 of 3: the investor and the engineer wrote "cannot say" in every draw.
- The queue passed 1 of 3 (draw 2, where the outsider stopped without writing "cannot say"). It is reported, not required, as registered.

## What goes forward

**T3, the reserve in days, as a second line of Part J's reserve (J1), not as a finding of its own.**
- It is the same stock as J1, counted in another unit, and the unit the post chose is the one every professional faulted.
- The tables give a fairer one. In 2026 the US exported more crude oil and petroleum products than it imported in every week, 4.0 million barrels a day net on average. But it imported 2.0 million barrels a day of crude oil net, and the reserve holds crude: 267 million barrels is about 136 days of that.
- q167 now carries both figures (route 2 recounts them).
- If Samuel wants a line on the reserve's cover, it is: "about 136 days of the crude oil the US imports, net of what it exports; the US exports more oil and products than it imports". The 13 days of total use are not offered.
- No films of its own: J1's four films carry the reserve.

**T1, wind and solar against nuclear, for the trade.**
- Every professional stopped, in every draw, and all six would pass it on ("to my investment team and maybe an LP letter", I d1; "to planning colleagues and my old grid-operator team", E d1).
- No outsider stopped. "Million megawatt-hours is just a giant number to me" (O d3). R4 kills it as a post for everyone.
- It is Part K's one finding, offered as a post for professionals under Samuel's rulings, and it takes Part K's films, both chart types.

**Dead.**
- **T10, the gallon against the kilowatt-hour.** The outsider stopped in every draw, R4 3 of 3 and two pass-ons. But every professional, and two outsiders, said 2016 was a low year for gasoline. The table bears them out: the answer turns on the start year (see "Faults"). A finding whose sign turns on the start year is not a finding.
- **T4, Texas by the hour.** Every investor stopped; two outsiders could not say what it means ("wholesale market" and "megawatt-hour").
- **T6, winter homes**, and **T8, diesel.** Engineers only, in every draw; no investor and no outsider.
- **T11, nuclear units.** Its count was wrong (see "Faults"); mended in the answers, dead as a post.
- **T7 and T12.** No reader stopped.

## Faults named, each checked against the tables

The checks are `runs/c920/faults_y9.py` and `faults_y9b.py` (csv module only), and the status check run inline. They are recorded in `progress_c920.md`.

| Post | Fault (who) | Checked | Done |
|---|---|---|---|
| T3 | Days of total use misleads for a net exporter: the reserve covers lost imports (I d1, I d2, I d3, E d1, E d2, E d3) | **True in the tables.** EIA's weekly net imports of crude oil and petroleum products (eia:WTTNTUS2) were below zero in all 48 weeks dated in 2026, a mean of -4.0 million barrels a day. Net imports of crude oil alone (eia:WCRNTUS2) averaged +2.0 million barrels a day, and 267 million barrels is about 136 days of that | **Mended** in q167 and in "What goes forward"; the 13 days are not offered |
| T3 | "I had it near 400" (I d1, E d1, E d2, E d3) | The reserve held 415 million barrels in March 2026 and 267 million in the week to 4 December (Part J, J1) | J1's mend already says "In March it held 415 million." |
| T3 | The reserve cannot be drawn at 20.7 million barrels a day (E d2, E d3) | The tables hold no draw rate | Not offered |
| T1 | Two sources set against one (I d3, E d2, E d3) | True; the post names both | Kept for the trade, as a framing a professional sees at once |
| T1 | Rooftop solar left out? (I d1, E d1) | Yes: utility-scale solar only. With EIA's estimate of rooftop solar, 738 million MWh, 24% above nuclear (q176) | If used, the post says "not counting rooftop solar" |
| T1 | January to September may not hold for the whole year (E d3) | The table ends with September 2026. For 2025 the whole-year ratio (0.970) was just below January to September (0.978) | If used, the post keeps "January to September" |
| T1 | Energy, not firm capacity (E d1, E d2) | True | Kept: the post claims energy only |
| T4 | No hub or market named; two weeks of averages hide the spikes (I d1, I d2, I d3, E d1, E d2, E d3) | True: the hub average, day-ahead, in the words table only | Dead |
| T6 | "Across the US they use 11% less" is unclear: less than what? (I d1, I d2, O d1, O d2, O d3) | True: the line means a US home uses 11% less from December to February than from June to August | Dead |
| T7 | Two single years, no weather adjustment; rooftop solar lowers what is bought (I d3, E d1, E d2, E d3) | True: EIA-861M counts retail sales, not use | Dead |
| T8 | $5.29 minus $3.46 is $1.83, not $1.82 (I d3) | The table gives $5.286 and $3.464, a gap of $1.822: the rounded prices do not subtract to the rounded gap | Dead; if used, "$5.29 against $3.46, a gap of about $1.82" |
| T10 | 2016 was a low year for gasoline; nothing is adjusted for inflation (I d1, I d3, E d1, E d2, E d3, O d1, O d3) | **True in the tables.** Of the start years 2001 to 2025, gasoline rose more than the household kilowatt-hour to 2026 from 12, and the kilowatt-hour more from 13 (January to September means) | Dead |
| T11 | 96 running units is more than I count (I d2, E d1, E d2, E d3) | **True.** The table holds 96 nuclear generators: 94 with EIA status OP (operating), Palisades OA (out of service, expected back next year) and Crane OS (out of service, not expected back next year). q171 counted all three statuses | **Mended:** q171 to q173 now count status OP only. q171 gives 33 of 94 (first operating in 1976 or before), q172 20% (277 of 1,401 GW), q173 1,438 generators first operating before 1940; route 2 recounts them |
| T11 | "First ran" could mean first criticality or commercial operation (E d1, E d2, E d3) | The table gives EIA's operating year and month | Dead |
| T12 | "Since 1973" reads as if 1973 was higher (I d1, I d2, I d3, E d1, E d2, E d3, O d1, O d3) | 1973 is the table's first year; 2026 ranks first of 54 | Dead; if used, "the most in those months since EIA's monthly count began, in 1973" |
| T2 | "Ovens" is a guess (I d1, I d2, I d3, E d1, E d2, E d3, O d1, O d2, O d3) | As in Y1 to Y8 | The control's words are not changed |
| T9 | The divorce figure is a dated cliché (every reader) | As in Y4 to Y8 | The control's words are not changed |
| T5 | "$1.01 a gallon" reads as the price (every reader) | As in Y1 to Y8: the negative control | Not changed |

**A fault found in Part J by the same check.** q155 (batteries switched on in 2021 and 2026) counted every status too. Its 2021 figure includes four units no longer operating (3,132 MW in all; 3,006 MW with status OP). q155 was not kept, so it is noted here and not mended. q154 is unchanged: its plants all have status OP.
