# Round Y11: nine readers on Part M's candidates (chain 920, session 25001, 15 December 2026, about 22:53 to 22:57 UTC)

**Setup.** The round was registered in `preregistered_y11.md` before any reader answered (commit e2ed8f74b). The batch is `batch11.md`. Every answer is kept word for word in `answers/y11_d<draw>_<persona>.md`, copied from the session's own record by `runs/c920/save_y11.py`. The persona prompts and their common tail are those of rounds Y1 to Y10, word for word. Every reader was a new subagent that saw nothing of the earlier rounds. The table below was counted by a script from the nine files (`runs/c920/tally_y11.py`), not by hand.

**The R4 count** gives the draws, of three, in which the outsider stopped and no reader wrote "cannot say". Whether each reader said correctly what a post means is the editor's judgment, written under "Faults" below.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q204 electricity sold per resident, by state | n n n | n n n | n n n | 0 | none | 0 | dies |
| T2 | control: Thanksgiving | Y Y Y | Y Y Y | Y Y Y | 7 | none | 3 | all three stopped |
| T3 | q205 homes' gas price against power plants' | n n n | n n n | Y Y Y | 0 | none | **3** | dies (I, E) |
| T4 | q207 propane abroad against propane at home | Y Y Y | Y Y Y | n n n | 2 | none | 0 | dies (O) |
| T5 | negative control: eleven weeks | Y n n | n n n | Y Y Y | 3 | I every draw; E every draw | 0 | dies |
| T6 | q208 homes' spending on gas, January to July | n n n | n n n | Y n n | 0 | none | 1 | dies |
| T7 | q211 Texas's share of US crude | n n n | Y n n | n n n | 0 | none | 0 | dies |
| T8 | q212 the bill for imported crude | n Y n | n n n | n n n | 0 | none | 0 | dies |
| T9 | control: the queue | Y n Y | n n n | Y Y Y | 1 | O every draw | 0 | dies |
| T10 | q214 grid batteries against pumped storage | Y Y Y | Y n Y | n n n | 1 | O every draw | 0 | dies (O) |
| T11 | q217 the share of US coal shipped abroad | n n n | n Y n | n n n | 0 | none | 0 | dies |
| T12 | q219 household price rises against business growth | Y Y Y | Y Y Y | Y Y n | **6** | none | **2** | **survives** |

**T12 survives R0, the eighth candidate of this chain to do so,** after the map (Y1, Y2), diesel (Y3), the household price since 2020 and heating oil (Y5), the emergency oil reserve (Y8), the reserve in days (Y9) and homes' electricity bill (Y10).
- In draw 1 all three readers stopped. The investor and the engineer said correctly what it means: household prices rose less in the states where business use grew most (I d1, E d1). The outsider said it too, and added that Virginia confused her (O d1).
- Over the three draws eight readers of nine stopped (not O d3); six would pass it on, all professionals ("to our data center and power team, as a counterpoint in the ratepayer-cost debate", I d1; "to colleagues on the rates side who are arguing about data center cost shifts", E d1).
- Every professional named the same fault: a correlation across states, with other causes mixed in. Five named Virginia, above the US average. The tables bear out a further one that only two readers hinted at: the ten states where business use grew least started far dearer (see "Faults").

**T3 passes R4 in every draw, but on the outsider alone.** The outsider stopped in all three draws and said correctly what it means ("families pay about four times as much for natural gas as power plants and factories do", O d3), but would pass it on in none ("it makes me grumpy about my gas bill, but I cannot do anything about it", O d1). No professional stopped: each called the comparison a delivered price against a bulk one, and two said the average is not weighted. Both are true (see "Faults").

## Is the round valid?

Yes:
- Thanksgiving passed 3 of 3 draws; all nine readers stopped for it.
- The negative control passed 0 of 3: the investor and the engineer wrote "cannot say" in every draw.
- The queue passed 0 of 3 (the outsider wrote "cannot say" in every draw). It is reported, not required, as registered.

## What goes forward

**T12, household price rises against business growth, mended: said plainly, with the starting prices and the middle states.**
- What the readers stopped for is the answer to a belief they hold: "it cuts against the claim that data centers drive up bills" (I d1, E d1, I d3). The tables do not name data centers: "businesses" is EIA's commercial sector.
- What the tables hold firmly: from 2021 to 2026 (January to September) the household price rose 29% on average in the ten states where business use grew most, 30% in the 31 states in between, and 49% in the ten where it grew least. The rise did not climb with business growth. The ten where it grew least started far dearer, 18.5 cents a kWh in 2021 against 11.8.
- The pattern weakens without the dearest corners: the rank correlation is -0.37 across all 50 states and DC, and -0.27 without New England, DC, Hawaii, Alaska and California.
- Virginia, fifth by business growth (+54%), saw its household price rise 42%, more than the US (34%). A post must not hide it.
- The mended line, for Samuel's words: "Did household electricity get dearer faster where businesses used much more of it? Not on the record of 2021 to 2026. In the ten states where business use grew most, the household price rose 29%; in the 31 states in between, 30%; in the ten where business use grew least, 49%. Those ten were already the dearest: 18.5 cents a kWh in 2021, against 11.8. Virginia, where business use rose 54%, saw its household price rise 42%, above the US 34%."
- It takes Part M's films (M1).

**T3, homes' gas price, mended to weighted prices: for Samuel, a public post that will be read but not shared.**
- Weighted by what each bought each month, January to July 2026: homes $16.27 per thousand cubic feet, power plants $4.66, 3.5 times (unweighted, 4.1). The price at the city gate, before local delivery, averaged $5.37: the gap is mostly the cost of the local pipes to the door.
- The mended line: "From January to July 2026, American homes paid on average $16.27 for a thousand cubic feet of natural gas. Power plants paid $4.66, and gas reaching the city gates, before the local pipes, $5.37. Most of what a home pays is getting the gas to its door."
- It takes Part M's second films (M2), since the outsider stopped in every draw.
- **Mended again while filming (23:20 UTC).** $5.37 is the plain mean of the months, while homes' $16.27 is weighted by their purchases, heaviest in January, when the city-gate price was highest ($6.74). Weighted like homes' purchases, the city-gate price is $5.87 (`q205` figure `gate_w_res_2026`, both routes). That is the fair figure beside $16.27, and the film draws it. The line, mended: "... Power plants paid $4.66, and gas reaching the city gates, before the local pipes, $5.87 for the same months' purchases. Most of what a home pays is getting the gas to its door."

**T4, propane, for the trade.** All six professionals stopped; two would pass it on ("to our midstream team looking at LPG export terminals", I d1; I d3). No outsider stopped. "Used at home" must read "used in the US" (see "Faults").

**T10, batteries against pumped storage, for the trade, weaker.** Five of six professionals stopped, one pass-on (I d3); every one faulted power without energy, which the tables cannot answer for pumped storage. The outsider wrote "cannot say" in every draw.

**Dead.**
- **T1, T6, T7, T8 and T11.** At most one reader stopped in any draw, and none would pass any on.

## Faults named, each checked against the tables

The checks are `runs/c920/faults_y11.py` (csv module only) and its output `runs/c920/faults_y11.out`. The T12 figures used in the mended line are also figures of `answersM.json`, recounted by route 2 (`count_check_m.txt`, 211 figures, 0 differ, after the city-gate price weighted like homes' purchases was added).

| Post | Fault (who) | Checked | Done |
|---|---|---|---|
| T12 | A correlation across states, other causes mixed in; no controls (I d1, I d2, I d3, E d1, E d2, E d3) | True: the tables hold no cause. The rank correlation is -0.37 over 51; -0.27 without New England, DC, Hawaii, Alaska and California (41 states) | Said: "not on the record of 2021 to 2026", not "business growth lowers prices" |
| T12 | Dear coastal states sit among the slow growers (I d2, E d2) | **True, and it matters.** The ten slowest growers averaged 18.5 cents a kWh in 2021 against 11.8 for the ten fastest; business growth and the 2021 price have a rank correlation of -0.61. In cents the gap is wider still: +8.5 against +3.4 | **Mended:** the starting prices are in the line |
| T12 | Virginia, the case everyone watches, rose faster than the US (I d1, I d2, E d1, E d2, E d3; O d1 confused by it) | True: Virginia is fifth by business growth (+54%); its household price rose 42%, the US 34% | Kept in the line, said plainly |
| T12 | (no reader) Is the top ten against the bottom ten a fair cut? | The 31 states in between rose 29.8%, the same as the top ten (29.0%); the two halves, 29.0% against 38.3%. The difference is the ten slowest growers | **Mended:** three groups, not two |
| T12 | "Business" is not defined (I d3); cannot show data centers do not raise bills (E d3) | True: EIA's commercial sector; the table does not single out data centers | The line says "business use"; no data-center claim |
| T12 | The point is unclear (O d1, O d2, O d3) | The post led with figures, not the answer | **Mended:** the line opens with the question and its answer |
| T12 | The period is unclear (E d1) | The post said "2021 to 2026 (January to September)" | Kept |
| T3 | A delivered price against a bulk one (I d2, I d3, E d1, E d2, E d3; O d1, O d2, O d3 call it unfair) | True. The table also holds the city-gate price, before local delivery: $5.37 on average, January to July 2026 | **Mended:** the city-gate price is in the line |
| T3 | The average is not weighted by volume (E d2, E d3; I d1 by implication) | **True.** Weighted by each month's volume: homes $16.27, power plants $4.66, 3.5 times (unweighted 4.1). Homes bought 34% of their January-to-July gas in January and 4% in July | **Mended:** weighted prices |
| T3 | July's 7.6 times is fixed charges spread over little gas (I d1, I d3, E d1, E d2, O d3) | The table gives prices and volumes, not charges; July's homes' volume is 3.8% of their seven months | The monthly ratio is dropped from the line |
| T3 | July is stale in late December (I d1) | True: July 2026 is the newest month held | Said in the source line |
| T4 | "Used at home" reads as households (I d1, E d1, E d2) | True: product supplied is all US use, petrochemical plants included | "used in the US" |
| T10 | Power without energy; pumped storage holds more hours (I d1, I d2, I d3, E d1, E d2, E d3) | True that the post compares power only; the tables hold no energy figure for pumped storage, so whether it still holds more cannot be checked here | For the trade, with the limit said |
| T8 | The US is a net exporter (I d1, I d2, I d3, E d1, E d2, E d3) | Of all petroleum, yes: 2026 weekly means, total exports 11.75 million barrels a day, total imports 7.70. Of crude, no: net imports 1.98 million a day | Dead |
| T11 | 2024 is stale (I d1, I d2, I d3, E d2, E d3, O d3) | True: 2024 is the newest year held | Dead |
| T11 | A share rising because the total fell (E d2, E d3) | True: exports were 108 million short tons in 2024, below 2012's 125 million; the share rose because mining fell 55% | Dead |
| T6 | A record before inflation (I d1, I d2, I d3, E d1, E d2, E d3, O d1, O d2, O d3) | True: no price index is held | Dead |
| T1 | Industry included; rooftop solar is not a sale (I d1, I d2, I d3, E d1, E d2, E d3) | True: retail sales of all sectors | Dead |
| T2 | "Ovens" is a guess (most professionals) | As in Y1 to Y10 | The control's words are not changed |
| T9 | The divorce figure is a dated cliché (most readers) | As in Y4 to Y10 | Not changed |
| T5 | "$1.01 a gallon" reads as the price (every reader) | As in Y1 to Y10: the negative control | Not changed |
