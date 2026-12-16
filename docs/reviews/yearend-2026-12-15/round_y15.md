# Round Y15: nine readers on Part Q's candidates (chain 920, session 25001, 16 December 2026, about 02:25 UTC)

**Setup.**
- The round was registered in `preregistered_y15.md` before any reader answered. The batch is `batch15.md`.
- Every answer is kept word for word in `answers/y15_d<draw>_<persona>.md`, copied from the session's own record by `runs/c920/save_y15.py`.
- The persona prompts are those of round Y14 with `batch14.md` changed to `batch15.md` (`runs/c920/y15_<persona>.txt`).
- The tally is `runs/c920/tally_y15.py` and its output `runs/c920/tally_y15.out`.

**The R4 count** gives the draws, of three, in which the outsider stopped and no reader wrote "cannot say". Whether each reader said correctly what a post means is the editor's judgment, written under "Faults" below.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q282 new capacity still due in November and December | Y Y Y | Y n n | n n n | 0 | none | 0 | dies (O) |
| T2 | control: Thanksgiving | n n n | n n n | Y Y Y | 3 | none | 3 | dies |
| T3 | q285 grid batteries for each resident | n n n | Y Y Y | n n n | 1 | O d2, O d3 | 0 | dies |
| T4 | q290 January's gas bill against the electricity bill | n n n | n n Y | Y Y Y | 1 | none | **3** | dies (I, E) |
| T5 | negative control: eleven weeks | Y Y n | Y n Y | Y Y Y | 1 | I every draw; E every draw | 0 | dies |
| T6 | q296 Texas's share of the country's electricity | n n n | n n n | n n n | 0 | none | 0 | dies |
| T7 | q297 homes pay more than businesses in every state | n n n | n n n | Y Y Y | 2 | none | **3** | dies (I, E) |
| T8 | q299 2026's busiest day against 2025's | Y Y Y | Y Y Y | n n n | 2 | O d2, O d3 | 0 | dies (O) |
| T9 | control: the queue | Y Y n | n n n | Y Y Y | 0 | none | 3 | dies |
| T10 | q281 capacity set to close in December | Y n Y | Y Y Y | n n n | 0 | none | 0 | dies (O) |
| T11 | q300 the first working day after New Year | n n n | n n n | n n n | 0 | none | 0 | dies |
| T12 | q289 co-ops and town utilities against investor-owned | n n n | Y Y Y | n Y n | 1 | none | 1 | dies |

**No candidate survives R0.** The count of this chain's candidates to survive R0 stays at ten (the last, Y14's T1).
- In draw 1 the professionals stopped for T1, T8 and T10, and the outsider for none of the three.
- The outsider stopped for T4 and T7, and no professional did in draw 1.

**T4 passes R4 in every draw** on the outsider, the January gas bill.
- The outsider said in every draw what it means ("In winter a home's gas bill can be higher than its electric bill, and much higher in some cold states", O d2).
- One pass-on: "my husband, or coworkers in the break room complaining about heating bills" (O d2). Two outsiders would budget for it ("I'll expect January's gas bill to be the big one and budget for it", O d2).
- Every reader who named a fault named the same one, the base: homes with gas against all homes (all nine).
- Every outsider asked for Ohio.

**T7 passes R4 in every draw** on the outsider, homes against businesses. Two pass-ons: "a coworker at school, as a 'did you know we pay more than they do'" (O d2), and "grumbled about it to my husband or coworkers" (O d3). Every reader who named a fault named the same one: it does not say why (eight of nine).

**T8 is dead.** Six professionals stopped and two would pass it on, as "a check on data-centre demand hype" (I d1) or "a counterpoint" (I d3). Every one of them named the fault, and the tables show it is worse than they said (see "Faults").

## Is the round valid?

Yes:
- Thanksgiving passed 3 of 3 draws: the outsider stopped in every draw and no reader wrote "cannot say" for it.
- The negative control passed 0 of 3: the investor and the engineer wrote "cannot say" in every draw.
- The queue passed 3 of 3. It is reported, not required, as registered.

## Faults named, each checked against the tables

The checks are `runs/c920/faults_y15.py` (csv module only) and its output `runs/c920/faults_y15.out`, beside route 1 (`answersQ.json`) and route 2 (`count_check_q.txt`).

| Post | Fault (who) | Checked | Done |
|---|---|---|---|
| T4 | The gas bill of homes with gas against the electricity bill of all homes, two different groups (all nine) | **True.** 73.7 million homes bought gas (2024, the newest year held), 51% of the 144.6 million electricity accounts of January 2026. The tables do not hold the electricity bill of gas homes alone | The mended line names each group and makes no claim about one household; it says about half of homes have gas |
| T4 | No Ohio (O d1, O d2, O d3) | Ohio, January 2026: gas $200.67 for a home with gas, electricity $195.28 for the average home; gas the bigger | Ohio is named in the line and drawn in the bars |
| T4 | Last January's numbers (O d1) | True: January 2026 is the newest January held | The line says January 2026 |
| T7 | Hints at unfairness without saying why: the cost of serving homes (I d1, I d2, I d3, E d1, E d2, E d3, O d2, O d3) | The tables hold no costs. They hold use: the average business account used 76.9 MWh in 2025, 7.3 times a home's 10.5 | The mended line gives the use beside the price; the reason is for Samuel's words |
| T7 | Demand charges are left out of the comparison (E d2) | **Not so.** The price is the year's revenue over its kWh, so fixed and demand charges are inside both | The source line says so |
| T7 | No Ohio (O d1, O d3) | Ohio 2025: homes 16.9 cents, businesses 11.6 | Ohio is named in the line and drawn in the bars |
| T8 | One day is weather; a 0.4% miss says little about growth (I d1, I d2, I d3, E d1, E d2, E d3) | **True, and the post misleads.** The average day of January to November was 12.13 million MWh in 2026 against 11.77 in 2025 (+3.1%); June to August 13.86 against 13.36 (+3.7%); the ten busiest days averaged 15.00 against 14.90 | Dead: its point (no growth) is the opposite of what the year shows |
| T8 | "Million megawatt-hours" (O d2, O d3) | The outsider could not say what it means | Dead |
| T1 | Stale on 21 December; plans slip; the year-end rush is known (I d1, I d2, I d3, E d1, E d2, E d3) | True that it is usual: November and December took 25% to 43% of each year's capacity from 2015 to 2025, counting the units still on the operating sheet of October 2026 | For the trade, as the usual year-end rush, with the planned figure as plans |
| T10 | Plans against actuals; emergency orders keep coal open (I d1, I d2, I d3, E d2, E d3) | No table holds emergency orders. One vintage cannot show slips: no operating unit carries a planned retirement month already past. December took 4.4% of 2025's closures, the least since 2012; retirements fell from 17.3 GW (2023) to 11.5 (2024) and 5.7 (2025), and 2.2 to October 2026 | For the trade, leading with the low year ("the low 2.2 GW to October is the real story", E d2) |
| T3 | Watts per resident is a weak yardstick; batteries serve markets (I d1, I d2, I d3, E d1, E d2, E d3); rooftop batteries are left out (E d2) | True that EIA-860M counts utility-scale units (1 MW and over) only. Texas 19.6 GW, California 16.3 (E d3 noticed) | For the trade, by state in GW, not per resident |
| T3 | "Grid batteries", "watts" (O d2, O d3) | The outsider could not say what it means | Not for the public |
| T12 | The national gap is mostly geography (I d1, I d2, I d3, E d1, E d2, E d3); 14.1 twice looks like a typo (O d1, I d3) | True: the national gap is 3.7 cents, the median state's 0.7. 14.10 and 14.09 | For the trade, leading with the state-by-state gap |
| T12 | Fixed charges, capital credits, transfers to city budgets (E d2, E d3) | Fixed charges are inside revenue over kWh. The tables hold no capital credits or transfers | For the trade |
| T11 | Weather, and a Friday (I d1, I d2, I d3, E d1, E d2, E d3); "obvious" (O d2, O d3) | True that the days are not weather-adjusted | Dead |
| T2 | "Ovens" is a guess (most readers) | As in Y1 to Y14 | The control's words are not changed |
| T9 | The divorce figure is a dated cliché (most readers) | As in Y4 to Y14 | Not changed |
| T5 | "$1.01 a gallon" reads as the price (every reader) | As in Y1 to Y14: the negative control | Not changed |

## What goes forward

**Q1, T4: the January gas bill, mended on the base and with Ohio.**
- The mended line, for Samuel's words: "In January 2026 the 74 million American homes with gas, about half of all homes, paid about $184 each for it; the average home's electricity bill that month was $175. In 24 states and DC the gas bill was the bigger one: Ohio $201 against $195, Massachusetts $402 against $223. In Texas it went the other way, $144 against $170."
- Why now: the January bills arrive in the first weeks of the new year.
- Films: `gbill_bars` (the US, Ohio and Massachusetts, gas and electricity) and `gbill_gap_map` (gas minus electricity, by state).

**Q2, T7: homes pay more for a kilowatt-hour than businesses, with the use beside it.**
- The mended line: "In 2025 homes paid more for a kilowatt-hour of electricity than shops, offices, schools and hospitals in all 50 states and DC: 17.2 cents against 13.4 across the US; Ohio 16.9 against 11.6, Massachusetts 30.4 against 23.1. The average business account used 7.3 times as much electricity as a home."
- Films: `hvb_bars` and `hvb_gap_map`.

**T10, T1, T3 and T12, for the trade.**
- T10 leads with 2026's low retirements.
- T1 is the usual year-end rush, as plans.
- T3 gives batteries by state in GW.
- T12 leads with the state-by-state gap.

**Dead.**
- T8: its point is the opposite of what the year shows.
- T6 and T11: no reader stopped for either.
