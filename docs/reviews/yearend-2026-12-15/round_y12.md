# Round Y12: nine readers on Part N's candidates (chain 920, session 25001, 15 to 16 December 2026, about 23:56 to 00:06 UTC)

**Setup.** The round was registered in `preregistered_y12.md` before any reader answered (commit 8f1b210e8). The batch is `batch12.md`. Every answer is kept word for word in `answers/y12_d<draw>_<persona>.md`, copied from the session's own record by `runs/c920/save_y12.py`. The persona prompts and their common tail are those of rounds Y1 to Y11, word for word. Every reader was a new subagent that saw nothing of the earlier rounds. The table below was counted by a script from the nine files (`runs/c920/tally_y12.py`), not by hand.

**The R4 count** gives the draws, of three, in which the outsider stopped and no reader wrote "cannot say". Whether each reader said correctly what a post means is the editor's judgment, written under "Faults" below.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q240 the month new solar is switched on | n Y Y | Y n n | n n n | 0 | none | 0 | dies |
| T2 | control: Thanksgiving | n n n | n n Y | Y Y Y | 4 | none | 3 | dies (I, E) |
| T3 | q233 gas shipped abroad by sea against homes' gas | Y Y Y | Y Y Y | n n Y | **6** | none | 1 | dies (O) |
| T4 | q221 a year's electricity bill, the South against New England | Y Y Y | Y Y Y | Y Y Y | 3 | none | **3** | **survives** |
| T5 | negative control: eleven weeks | n n Y | Y Y n | Y Y Y | 0 | I every draw; E every draw; O d1, O d2 | 0 | dies |
| T6 | q226 Christmas Eve against Christmas Day | n n n | n n n | Y Y Y | 1 | none | **3** | dies (I, E) |
| T7 | q227 coal on last winter's coldest day | Y Y Y | Y Y Y | n n n | **5** | none | 0 | dies (O) |
| T8 | q232 where imported crude comes from | n n n | n n n | Y Y Y | 2 | none | **3** | dies (I, E) |
| T9 | control: the queue | n n n | n n n | n Y Y | 0 | O every draw | 0 | dies |
| T10 | q235 electricity sold for each American since 2001 | n Y Y | n n n | n n n | 0 | none | 0 | dies |
| T11 | q238 power plants' CO2 for each American | n n n | n n n | n n n | 0 | none | 0 | dies |
| T12 | q225 the wholesale part of a Texas home's price | Y Y Y | Y Y Y | n n n | 3 | O d3 | 0 | dies (O) |

**T4 survives R0, the ninth candidate of this chain to do so, and the first that every one of the nine readers stopped for.** The others were the map (Y1, Y2), diesel (Y3), the household price since 2020 and heating oil (Y5), the emergency oil reserve (Y8), the reserve in days (Y9), homes' electricity bill (Y10) and household price rises against business growth (Y11).
- In draw 1 all three readers stopped and said correctly what it means: "Southern homes pay about half New England's price per kilowatt-hour but use far more power, so their yearly bills end up similar" (I d1); "New England's power price is about double the South's, but Southern homes use so much more that yearly bills come out close, with Alabama above Massachusetts" (E d1); "New England pays almost double per unit of electricity, but Southern homes use more, so their yearly bills end up about the same" (O d1).
- Three would pass it on: "to a Massachusetts friend who complains about rates" (E d1), "to a friend in Boston who complains about rates, especially the Alabama-beats-Massachusetts line" (E d2), "to colleagues working on utility affordability and rate-case risk" (I d3). No outsider would; all three wanted Ohio ("it skips Ohio, so I can't tell where I stand", O d2).
- Four professionals named one fault: electricity alone leaves out heating fuel, since New England homes heat with oil and gas (I d1, E d1, E d2, E d3). **The tables bear it out** (see "Faults"): counting all the energy a home buys in 2024, New England homes spent $3,529 and Southern homes $2,173. The finding holds for the electricity bill and must say so plainly.

**T6 and T8 pass R4 in every draw, on the outsider alone.**
- T6 (Christmas Eve): the outsider stopped in all three draws and said correctly what it means ("The country uses a bit more electricity on Christmas Eve than on Christmas Day, and both use less than a normal December day", O d2); she would pass it on once ("mentioned to my parents over Christmas dinner, a 'huh, really' kind of fact", O d2). No professional stopped: "Christmas Day as the load trough is standard forecasting knowledge" (E d2).
- T8 (imported crude): the outsider stopped in all three draws and said correctly what it means ("Most of the oil America buys from abroad now comes from Canada, and very little comes from the Middle East", O d2); she would pass it on twice, both to a father ("he still thinks it all comes from Saudi Arabia", O d3). No professional stopped: "everyone in energy knows Canada dominates US crude imports" (E d2).

**T3, T7 and T12 are for the trade.** All six professionals stopped for each; no outsider stopped for T7 or T12, and one for T3 (O d3).
- T3 (LNG against homes' gas): six pass-ons, the most of the round ("to our midstream and LNG deal team, as a line for a deck", I d2; "to a gas-planning colleague and a friend who asks why heating bills follow world prices", E d2).
- T7 (coal on the coldest day): five pass-ons, every one about coal retirements and winter reliability ("to resource-adequacy colleagues arguing over coal retirements, with caveats attached", E d2). Every professional faulted the Carolinas left out.
- T12 (Texas wholesale share): three pass-ons; every engineer and two investors said the spot average understates what a retailer pays for power.

## Is the round valid?

Yes:
- Thanksgiving passed 3 of 3 draws: the outsider stopped in every draw and no reader wrote "cannot say" for it. Of the professionals only E d3 stopped; in round Y11 all nine readers did. The control's R4 holds, which is what the validity rule asks.
- The negative control passed 0 of 3: the investor and the engineer wrote "cannot say" in every draw.
- The queue passed 0 of 3 (the outsider wrote "cannot say" in every draw). It is reported, not required, as registered.

## Faults named, each checked against the tables

The checks are `runs/c920/faults_y12.py` (csv module only) and its output `runs/c920/faults_y12.out`. The figures used in the mended lines are also figures of `answersN.json`, recounted by route 2.

| Post | Fault (who) | Checked | Done |
|---|---|---|---|
| T4 | Electricity alone leaves out heating fuel; New England heats with oil and gas (I d1, E d1, E d2, E d3) | **True, and it matters.** EIA SEDS, 2024, over residential customers: New England homes spent $3,529 on all energy (electricity $1,998, gas $584, petroleum $916), Southern homes $2,173 (electricity $1,833, gas $260, petroleum $75). Electricity is 57% of New England's spending and 84% of the South's | **Mended:** the line says "electricity bill" and adds all energy, 2024 (both routes) |
| T4 | "The South" is not defined (I d2, I d3) | True: the post did not list it | The source line names the Census Bureau's South and the six New England states |
| T4 | A region's average hides its states (I d3) | True: Southern bills run from Alabama's $2,212 down; the map carries every state | The map is the second chart |
| T4 | Ohio is not in it (O d1, O d2, O d3) | The post gave regions; the map carries Ohio | The map |
| T6 | The headline makes Christmas Eve sound big, though both days are below an ordinary day (O d2) | True: Eve -13%, Day -18% against the median of 1 to 23 December 2025; the post said both | The line leads with both against an ordinary day |
| T6 | Single days follow the weather; Christmas Eve is partly a working day (E d2, E d3) | Eve above Day in 6 of 7 years, 2019 to 2025; the exception is 2020 (Eve a Thursday). 2022's Eve (14.02 million MWh, a Saturday) was the highest of the seven, in the cold of 23 and 24 December 2022 | Said: "6 of the last 7 years" |
| T8 | The US is a net petroleum exporter (I d1, E d2) | As in round Y11: of all petroleum, yes; of crude, no (net crude imports 1.96 million barrels a day, 2026 weekly mean) | The line is about where imports come from; no claim on dependence |
| T8 | Stale: everyone in energy knows (I d2, I d3, E d1, E d2, E d3) | A judgment, not a fault of the figures | For the public, not the trade |
| T3 | Homes' use swings with the weather, so "first year" depends on the winter (E d1, E d2, E d3) | Partly true: 2024 was a near tie (0.995); 2025 was colder (CONUS heating degree days 4,175 against 3,829) and homes burned 10% more, but LNG grew 26%. January to July 2026, winter included: 1.28 times | For the trade, with 2024's near tie said |
| T3 | Against homes alone, not all US demand (I d1) | True: the comparison is the post's frame, not a share of demand | For the trade |
| T7 | The Carolinas are left out, on a cold-snap day (every professional; O d1, O d2, O d3 trust it less) | True: EIA-930 has no rows for the Carolinas on 25 January 2026; the three days are compared over the same 12 regions | For the trade, the gap said; not filmed |
| T7 | "Ordinary winter day" is undefined (I d1, E d2, E d3); "coldest" too (E d1) | True in the post: it is the median of the 90 days by heating degree days, 9 and 22 February 2026 | Said in the line |
| T12 | The spot average understates what retailers pay (hedging, shaping, ancillary services) (I d1, I d2, I d3, E d1, E d2, E d3) | True: the tables hold the hub's real-time price, not retailers' costs; "the power itself" overstated the claim | For the trade: "the hub's average wholesale price", not "the power itself" |
| T12 | Texas's price includes homes outside ERCOT (E d3) | True: about a tenth of the state (route 1's note) | Said |
| T11 | Total emissions peaked in 2007, not 2000 (E d1, E d2, E d3; I d1, I d2 unsure which year 2.47 billion was) | **True.** Total power-plant CO2 was most in 2007 (2.547 billion metric tons); per person, in 2000. The post's "down from 2.47 billion" was 2000's total | Dead; the fault is recorded |
| T11 | Short or metric tons (E d1, E d2) | Metric tons | Dead |
| T10 | Retail sales leave out rooftop solar and on-site power (I d2, E d1, E d2, E d3) | True: route 1's note says so | Dead |
| T1 | The cause, year-end tax and contract deadlines, is not said; "switch on" is EIA's month of first operation (I d1, I d2, I d3, E d1, E d2, E d3) | True that the tables hold the month, not the cause | Dead |
| T2 | "Ovens" is a guess (most readers) | As in Y1 to Y11 | The control's words are not changed |
| T9 | The divorce figure is a dated cliché (most readers) | As in Y4 to Y11 | Not changed |
| T5 | "$1.01 a gallon" reads as the price (every reader) | As in Y1 to Y11: the negative control | Not changed |

## What goes forward

**T4, a year's electricity bill, mended: said as the electricity bill, with all home energy beside it.**
- What the readers stopped for is a belief they hold: a cheap kilowatt-hour means a cheap bill. On the electricity bill alone, it does not: Southern homes paid 14.9 cents a kWh in 2025, New England homes 28.8, but the Southern home used 13.1 MWh against 7.4, so its year's bill came to $1,952 against $2,133. Alabama's homes paid $2,212, more than Massachusetts' $2,173.
- Counting every fuel a home buys (EIA SEDS, 2024, the newest year held), New England homes spent more: $3,529 against $2,173. The line must carry both.
- The mended line, for Samuel's words: "A cheap kilowatt-hour does not make a cheap electricity bill. In 2025 a kilowatt-hour cost Southern homes 14.9 cents and New England homes 28.8, nearly twice as much. But a Southern home used 1.8 times as much electricity, so its year's bill came to $1,952, against $2,133 in New England, and Alabama's homes paid more than Massachusetts'. Counting heating oil and gas too, New England homes still spent more on energy: $3,529 a year against $2,173 (2024)."
- It takes Part N's films (N1).

**T6, Christmas Eve, for Samuel: a public post for 24 December, read but seldom shared.** The outsider stopped in every draw; it takes Part N's second films (N2), since it is the season's own.

**T8, imported crude, for Samuel: a public post, read and passed on to fathers.** The outsider stopped in every draw and would pass it on twice; it takes Part N's third films (N3).

**T3 (LNG) and T7 (coal on the coldest day), for the trade.** All six professionals stopped for each; six and five pass-ons. Both must carry their limits: 2024's near tie for T3, the Carolinas for T7.

**T12, the Texas wholesale share, for the trade, weaker.** Six stops, three pass-ons, and every professional's same fault: the hub's spot average is not what a retailer pays.

**Dead.**
- **T1, T10 and T11.** At most two readers stopped in any draw, and none would pass any on. T11 carried a fault (2000 named as the peak of the total).
