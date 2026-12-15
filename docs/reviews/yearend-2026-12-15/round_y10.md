# Round Y10: nine readers on Part L's candidates (chain 920, session 25001, 15 December 2026, about 22:03 to 22:06 UTC)

**Setup.** The round was registered in `preregistered_y10.md` before any reader answered (commit 516f0e1e4). The batch is `batch10.md`. Every answer is kept word for word in `answers/y10_d<draw>_<persona>.md`, copied from the session's own record by `runs/c920/save_y10.py`. The persona prompts and their common tail are those of rounds Y1 to Y9, word for word. Every reader was a new subagent that saw nothing of the earlier rounds. The table below was counted by a script from the nine files, not by hand.

**The R4 count** gives the draws, of three, in which the outsider stopped and no reader wrote "cannot say". Whether each reader said correctly what a post means is the editor's judgment, written under "Faults" below.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q193 Texas's batteries by hour | Y Y Y | n Y Y | n n n | 3 | none | 0 | dies (E, O) |
| T2 | control: Thanksgiving | Y n n | Y Y n | Y Y Y | 6 | none | 3 | all three stopped |
| T3 | q200 Henry Hub, December against December | Y Y Y | n Y Y | n n n | 0 | O d3 | 0 | dies (E, O) |
| T4 | q189 output against what plants could make | n n n | n n n | n n n | 0 | none | 0 | dies |
| T5 | negative control: eleven weeks | n n n | Y Y n | Y Y Y | 2 | I every draw; E every draw; O d3 | 0 | dies |
| T6 | q199 no new reactor under construction | Y Y Y | Y Y Y | n n n | 2 | none | 0 | dies (O) |
| T7 | q192 rooftops' share of solar | n n n | n n n | n n n | 0 | none | 0 | dies |
| T8 | q183 homes' electricity against the country's gasoline, in dollars | Y Y Y | Y n Y | Y Y Y | 2 | none | **3** | **survives** |
| T9 | control: the queue | n n n | n n n | Y Y Y | 0 | O every draw | 0 | dies |
| T10 | q184 businesses' electricity by state since 2021 | Y Y Y | Y Y Y | n n n | **6** | O d2 | 0 | dies (O) |
| T11 | q194 imported crude against refinery runs | n n n | n n n | n n n | 0 | O d3 | 0 | dies |
| T12 | q191 nuclear's share by state | n n n | n n n | n n n | 0 | none | 0 | dies |

**T8 survives R0, the seventh candidate of this chain to do so,** after the map (Y1, Y2), diesel (Y3), the household price since 2020 and heating oil (Y5), the emergency oil reserve (Y8) and the reserve in days (Y9).
- In draw 1 all three readers stopped and each said correctly what it means: homes' electricity bill has risen faster since 2017 than the country's gasoline bill (I d1, E d1, O d1).
- Over the three draws eight readers of nine stopped (not E d2); two would pass it on, both outsiders ("to coworkers in the break room when someone complains about their electric bill", O d2; O d3).
- Every professional, in every draw, and two outsiders named the same faults: one sector's electricity against the whole country's gasoline, and growth that mixes price with volume, before inflation. **The tables bear out a further one, which no reader named: the race between the two turns on the start year** (see "Faults").

## Is the round valid?

Yes:
- Thanksgiving passed 3 of 3 draws, and for the first time all three readers stopped for it in draw 1.
- The negative control passed 0 of 3: the investor and the engineer wrote "cannot say" in every draw.
- The queue passed 0 of 3 (the outsider wrote "cannot say" in every draw). It is reported, not required, as registered.

## What goes forward

**T8, homes' electricity bill, mended: the level and its climb, not the race.**
- What every reader stopped for is the bill: "it confirms my electric bill isn't my imagination" (O d3). What the tables hold firmly is the bill: from January to July, homes paid $162 billion for electricity in 2026, the most of the 26 years held, from 2001, and the bill rose in 22 of the 25 years since (in 8 of the 9 from 2018).
- The race is weaker than the post made it. From 2017 homes' electricity rose 59% and the gasoline bill 50%; from 2020 (the pandemic year) and from 2025 gasoline rose more. Electricity rose more from 7 of the 9 start years. A post that says "faster than gasoline" must say "since 2017".
- The split the professionals asked for is in the tables: since 2017 homes used 12% more electricity, at an average price 42% higher; the country used 6% less gasoline, at a price 59% higher. Before inflation; no price index is held.
- The mended line, for Samuel's words: "From January to July 2026, American homes paid $162 billion for electricity, the most in those months of any year since at least 2001: 59% more than in 2017, because they used 12% more at a price 42% higher. The gasoline the whole country used, homes and businesses, cost about $291 billion, below its 2022 peak."
- It takes Part L's films (L1).

**T10, businesses' electricity by state, for the trade.** Every professional stopped in every draw, and all six would pass it on ("to our origination team looking for where load is growing", I d3; "to a load-forecasting colleague, as a state-level view of data-center demand", E d3). No outsider stopped ("megawatt-hours tripped me", O d2). The commercial-only fault is true and changes the numbers (see "Faults"): with industry added, Nebraska is +38%, not +91%.

**T1, Texas's batteries, for the trade, weaker.** Five of six professionals stopped and three would pass it on ("to a planning colleague who still models batteries as charging overnight", E d2). Two said the trade knows it. "Mostly in the late morning" is wrong as worded (see "Faults").

**Dead.**
- **T6, no reactor under construction.** Every professional stopped, but every one named what EIA's list leaves out or calls not under construction. The table cannot settle it; see "Faults". No outsider stopped.
- **T3, Henry Hub.** Professionals only, and the window is unfair (see "Faults").
- **T4, T7, T11 and T12.** No reader stopped in any draw.

## Faults named, each checked against the tables

The checks are `runs/c920/faults_y10.py` (csv module only) and its output `runs/c920/faults_y10.out`, and the q193 hour shares computed from `answersL.json`. They are recorded in `progress_c920.md`.

| Post | Fault (who) | Checked | Done |
|---|---|---|---|
| T8 | Homes' electricity against the whole country's gasoline, business use included (I d1, I d2, I d3, E d1, E d2, E d3, O d1, O d2, O d3) | True, and the post said so ("the gasoline the country used"); no table splits households' gasoline | Kept, said plainly: "the gasoline the whole country used, homes and businesses" |
| T8 | Price and volume mixed; nominal (I d1, I d2, I d3, E d1, E d2, E d3, O d3) | True. Since 2017 homes' electricity: use +12%, average price +42%; gasoline: volume -6%, price +59%. No price index is held | **Mended** in q183 (route 2 recounts) and in the line above |
| T8 | (no reader) Does the race hold from other start years? | **No, not from all.** Electricity rose more from 7 of the 9 start years 2017 to 2025; from 2020 and from 2025 gasoline rose more. Gasoline's bill peaked in 2022 ($327 billion) | **Mended:** the post leads with the bill's level and climb; "faster" only with "since 2017" |
| T8 | "Sounds like my own bill rose 59%" (O d1, O d2) | True: a national total | The mended line says "American homes paid", a total |
| T10 | "Businesses" is the commercial sector only; reclassification can inflate a state (I d1, I d3, E d1, E d2, E d3) | **True, and it matters.** Commercial and industrial together, 2021 to 2026, January to September: Nebraska +38%, Oregon +31%, Wyoming +16%, North Dakota +41%, Virginia +32%, the US +13%. Virginia's industrial sales fell 32% while its commercial rose 54% | For the trade, with both: commercial alone and commercial with industrial |
| T10 | Small states' percentages grow from small bases (I d2, I d3) | Partly: Nebraska nearly doubled from 7.0 to 13.3 million MWh, adding 6.3 million; Texas added 31.4 million (q184 gives the five states that added most) | For the trade, with the five that added most beside the five that grew fastest |
| T10 | 2021 was a COVID base (E d1) | The order holds from 2019: Nebraska +86%, Oregon +75%, Wyoming +68%, North Dakota +66%, Virginia +66%, the US +14% (commercial, January to September) | Noted |
| T1 | An average hour hides the scarcity evenings and the idle days (I d1, I d2, E d2, E d3) | True: the table gives hourly means for the year to date; no day is singled out | Noted |
| T1 | "Mostly in the late morning" stretches one hour (E d1, I d3) | True. Of the charging in the hourly means, 80% falls in the hours 8 am to 5 pm and 46% in 9 am to noon; 19% from midnight to 7 am | If used: "mostly by day, most of all from 9 am to noon" |
| T6 | Kemmerer's site work began in 2024; other projects are missing; Kemmerer is 345 MW with a storage boost (I d1, I d2, I d3, E d1, E d2, E d3) | The table holds EIA-860M of October 2026: Kemmerer Unit 1, 500 MW, status L ("regulatory approvals pending, not under construction"); Project Matador four units, status P. It holds no other nuclear project. The readers' facts are not in the tables and cannot be checked here | Dead; if used, "EIA's list of planned plants shows none under construction" |
| T3 | A week against a cold-snap week (I d1, I d2, I d3, E d1, E d2, E d3) | **True.** 1 to 8 December 2025 averaged $5.01, above that December ($4.26) and November ($3.79). November 2026 was 20% below November 2025 ($3.03 against $3.79); January to November, $3.40 against $3.45 | Dead |
| T7 | Nine months against a whole year (I d2, I d3, E d2, E d3) | The table's 2016 share is January to September too; the post's words did not say so | Dead; if used, "in the same months of 2016" |
| T7 | Rooftop output is an estimate (E d1, E d2, E d3, I d2, I d3) | True: EIA's DPV is an estimate | Dead |
| T4 | Gas mixes peakers with combined cycle; dispatch, not capability (I d1, I d2, I d3, E d1, E d2, E d3) | True: the table counts every gas generator together | Dead |
| T11 | A "2026" figure on 1 January rests on weeks to 27 November (E d1, E d2) | True | Dead |
| T12 | Generation, not use; New Hampshire exports (I d1, I d3, E d1, E d2, E d3) | True: in-state generation | Dead |
| T2 | "Ovens" is a guess (most readers) | As in Y1 to Y9 | The control's words are not changed |
| T9 | The divorce figure is a dated cliché (every reader) | As in Y4 to Y9 | Not changed |
| T5 | "$1.01 a gallon" reads as the price (every reader) | As in Y1 to Y9: the negative control. Its fact is q181's answer (11 weeks of falls to 7 December, 101 cents); runs of 11 weeks or more have happened 15 times since 1990 | Not changed |
