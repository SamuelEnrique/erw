# Round Y8: nine readers on Part J's candidates (chain 920, session 25001, 15 December 2026, about 20:36 to 20:40 UTC)

**Setup.** The round was registered in `preregistered_y8.md` before any reader answered (commit d03468a1f). The batch is `batch8.md`. Every answer is kept word for word in `answers/y8_d<draw>_<persona>.md`. The persona prompts and their common tail are those of rounds Y1 to Y7, word for word. Every reader was a new subagent that saw nothing of the earlier rounds.

**The R4 count** gives the draws, of three, in which the outsider stopped and no reader wrote "cannot say". Whether each reader said correctly what a post means is the editor's judgment, written under "Faults" below.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q141 the emergency oil reserve at its lowest since 1982 | Y Y Y | Y Y Y | Y Y Y | **8** | none | **3** | **survives** |
| T2 | control: Thanksgiving | n n n | n n n | Y Y Y | 3 | none | 3 | dies (I, E) |
| T3 | q143 diesel and heating oil in storage | n n n | n n n | n n n | 0 | none | 0 | dies |
| T4 | q146 jet fuel, 2026 against 2025 | Y Y Y | Y Y Y | n n n | 4 | none | 0 | dies (O) |
| T5 | negative control: eleven weeks | Y Y n | Y n n | Y Y Y | 2 | I every draw; E every draw; O d1 | 0 | dies |
| T6 | q149 electricity bought, 2026 against 2016 | n n n | n n n | n n n | 0 | none | 0 | dies |
| T7 | q151 Virginia's business electricity | Y Y Y | Y Y Y | n n n | 6 | O d1 ("cannot say much") | 0 | dies (O) |
| T8 | q152 coal mined | n n n | n n n | n n n | 0 | none | 0 | dies |
| T9 | control: the queue | Y n Y | n n n | Y Y Y | 0 | O every draw | 0 | dies |
| T10 | q153 geothermal by state | n n n | n n n | n n n | 0 | none | 0 | dies |
| T11 | q154 the largest plant of 2026 | Y Y Y | Y Y Y | n n n | 0 | O d1 | 0 | dies (O) |
| T12 | q157 electricity from Canada | Y n Y | Y Y Y | n n n | 1 | none | 0 | dies (O) |

**T1 survives R0, the fifth candidate of this chain to do so,** after the map (Y1, Y2), diesel (Y3), and the household price since 2020 and heating oil (Y5). (The commit of this round, c407b1ef0, called it the first: that was wrong.)
- In draw 1 all three readers stopped and each said correctly what it means.
- Over the three draws, nine readers of nine stopped.
- Eight would pass it on: to "our oil and midstream colleagues" (I d1), "a colleague on the fuels and markets side" (E d1), and "to my husband on the drive" (O d1).

The outsiders' two "I can't tell" readings of T5 (O d2, O d3) are not "cannot say" in the registered words. T5 fails R4 in every draw on the investor's and the engineer's "cannot say" alone.

## Is the round valid?

Yes:
- Thanksgiving passed 3 of 3 draws.
- The negative control passed 0 of 3: the investor and the engineer wrote "cannot say" in every draw.
- The queue passed 0 of 3, as in Y5 to Y7: the outsider wrote "cannot say" in every draw. It is reported, not required, as registered.

## What goes forward

**T1, the emergency oil reserve, alone.**
- It passed R0 and R4 in 3 of 3 draws, with nine stops of nine and eight pass-ons.
- Every reader but one asked why it fell or whether that matters. Under "Faults", the table answers when it fell, not why.
- It takes Part J's films, both chart types.

**Dead.**
- **T7, Virginia.** Six pass-ons of nine, every professional in every draw ("to our data-center team, as something to check, not a conclusion", I d1). But the outsider stopped in no draw: "I don't live in Virginia" (O d1). R4 kills it. It is offered under Samuel's rulings as a post for professionals only.
- **T4, jet fuel.** Every professional stopped and four would pass it on; the outsider stopped in no draw ("I'm driving, not flying", O d1, O d2, O d3).
- **T11, SunZia** and **T12, Canada.** Professional stops only; no pass-on for T11, one for T12. Every professional named a fault in both; see below.
- **T3, T6, T8 and T10.** No reader stopped.

## Faults named, each checked against the tables

The checks are `runs/c920/faults_y8.py` (csv module only; output in `runs/c920/faults_y8.out`) and `runs/c920/spr_path.py`.

| Post | Fault (who) | Checked | Done |
|---|---|---|---|
| T1 | It never says why the reserve fell (I d1, I d2, I d3, E d1, E d3, O d1, O d2, O d3) | The table gives no cause. It gives the when: 415.4 million barrels in the weeks to 6, 13 and 20 March 2026, the most of 2026, and 267.1 million in the week to 4 December. That is 148 million barrels, 36%, gone in under nine months; the fall began in the week to 27 March (`eia_petroleum_stocks_weekly`, eia:WCSSTUS1) | **Mended:** "In March it held 415 million." The post names no cause |
| T1 | "Since August 1982" (the editor's own check) | The table's first week, 20 August 1982, held 270.5 million, more than now. 267.1 million is the least of all 2,306 weeks the table holds, its first included | **Mended:** "the least in any week since EIA's weekly count began, in August 1982" |
| T1 | It feels alarming, with nothing to act on (O d1, O d2, O d3) | The post says nothing about danger, and the tables say nothing about it | Kept: no word of danger is added |
| T1 | How many days of imports is 267 million barrels? (E d2) | Not computed | Left to Samuel's post text, if he wants it |
| T2 | "Ovens" is a guess; Thanksgiving's own data cannot be in a post on Thanksgiving (I d1, I d2, I d3, E d1, E d2, E d3) | As in Y1 to Y7 | The control's words are not changed |
| T3 | "Less than in any one of those five years" makes a modest gap sound alarming (I d3, O d2) | True: 112.7 million against the lowest of the five, 113.5 million | Dead |
| T4 | No cause and no crude comparison (I d1, I d2, I d3, E d2, E d3) | The tables give no cause | Dead |
| T6 | The base year is arbitrary and nothing is weather-adjusted (I d2, I d3, E d1, E d2, E d3) | True: EIA-861M sales are not weather-adjusted | Dead |
| T7 | Some data centers may buy as industrial customers, so commercial sales undercount them (I d1, I d2, I d3, E d1, E d2, E d3) | Virginia's industrial sales fell 1.7% (10.2 to 10.0 TWh, January to September). A move to the industrial class would not hide growth there. All of Virginia's sales rose 2.8%, against 2.4% for the US. Power that buyers make for themselves is not in the table | Dead; if used, the post leads with "slower than the country" and gives all sectors |
| T7 | The post hides its own point (E d1, E d3) | True: it gives both growth rates and leaves the comparison to the reader | Dead |
| T8 | Measuring against 2008, near the peak, exaggerates the fall (E d1, E d3) | 2008 is the third most of the 54 years, 1% under 1998's most | Dead |
| T10 | "Of its own power" is the electricity made in the state, not used there (E d2) | True: EIA-923 counts what plants in the state make | Dead; if used, "of the electricity made in California" |
| T10 | 2025 data in January 2027 is stale (I d1, I d3) | 2025 is the newest whole year the table holds | Dead |
| T11 | SunZia South and North are one project split in two (I d1, I d3, E d2, E d3) | True: EIA-860M lists them as two plants, 2,561 and 1,089 MW, 3,650 MW together | Dead |
| T11 | Nameplate MW of wind and of gas are not equal in energy (I d1, I d2, E d1, E d2, E d3) | True | Dead |
| T12 | 2025 was a low, drought year, so "almost three times" flatters a recovery; 20.6 million is still below the years before 2023 (I d1, I d2, I d3, E d1, E d2, E d3) | **True in the table.** Net from Canada, January to November, in million MWh:<br>• 42.4 in 2019, 52.9 in 2020, 43.5 in 2021, 45.9 in 2022;<br>• then 21.9 in 2023, 9.8 in 2024 and 7.1 in 2025;<br>• 20.6 in 2026.<br>The drought is not in the table | Dead; if used, "back to 2023's level, under half of 2019 to 2022" |
| T9 | The divorce figure is a dated cliché, and queue withdrawals include speculative entries (I d1, I d2, I d3, E d1, E d2, E d3, O d1, O d2, O d3) | As in Y4 to Y7 | The control's words are not changed |
| T5 | "$1.01 a gallon" reads as the price (every reader) | As in Y1 to Y7: the negative control | Not changed |
