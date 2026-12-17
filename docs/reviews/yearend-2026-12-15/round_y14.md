# Round Y14: nine readers on Part P's candidates (chain 920, session 25001, 16 December 2026, about 01:50 UTC)

**Setup.** The round was registered in `preregistered_y14.md` before any reader answered (commits 41f0cc833 and 971fa7de2). The batch is `batch14.md`. Every answer is kept word for word in `answers/y14_d<draw>_<persona>.md`, copied from the session's own record by `runs/c920/save_y14.py`. The persona prompts are those of round Y13 with `batch13.md` changed to `batch14.md` (`runs/c920/y14_<persona>.txt`). The tally is `runs/c920/tally_y14.py` and its output `runs/c920/tally_y14.out`.

**The R4 count** gives the draws, of three, in which the outsider stopped and no reader wrote "cannot say". Whether each reader said correctly what a post means is the editor's judgment, written under "Faults" below.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q267 the months a home's electricity bill passed $200 | Y Y Y | Y n Y | Y Y Y | 3 | none | **3** | **survives** |
| T2 | control: Thanksgiving | n n n | Y n n | Y Y Y | 3 | none | 3 | dies |
| T3 | q263 the most gas drawn from storage in one week | Y n Y | n Y Y | n n n | 0 | O d2 | 0 | dies (O) |
| T4 | q261 Christmas week against the quietest week | n n n | n n n | n n n | 0 | none | 0 | dies |
| T5 | negative control: eleven weeks | Y Y Y | Y Y Y | Y Y Y | 0 | I every draw; E every draw; O d1 | 0 | dies |
| T6 | q266 the states where homes pay more than 20 cents | Y n n | n Y Y | n n n | 0 | none | 0 | dies |
| T7 | q268 with q270, electricity's share of homes' energy spending | n n n | Y Y Y | n Y n | 1 | none | 1 | dies |
| T8 | q276 the states that run most on gas | n n Y | Y Y n | Y Y Y | 0 | none | **3** | dies (I) |
| T9 | control: the queue | Y Y n | n n n | Y Y n | 0 | O every draw | 0 | dies |
| T10 | q277 the largest plant planned for 2027 | n Y Y | Y Y Y | n n n | 0 | none | 0 | dies (O) |
| T11 | q279 batteries planned for 2027 against those running | Y Y Y | Y n Y | n n n | 4 | O every draw | 0 | dies (O) |
| T12 | q280 the states where one kind of plant makes over half | n n n | n n n | n n n | 0 | none | 0 | dies |

**T1 survives R0 and passes R4 in every draw, the tenth candidate of this chain to survive R0,** after the map (Y1, Y2), diesel (Y3), the household price since 2020 and heating oil (Y5), the emergency oil reserve (Y8), the reserve in days (Y9), homes' electricity bill (Y10), household price rises against business growth (Y11) and a year's bill, the South against New England (Y12).
- In draw 1 every reader stopped. The outsider stopped in all three draws and said what it means ("Home electricity bills keep rising, and more states now reach $200 a month than last year", O d1).
- The outsider would pass it on in every draw: "to my husband and coworkers in the break room, grumbling about bills" (O d1), "to my husband and the nurses at lunch, griping about our own bill" (O d2), "to my husband and the coworkers who complain about the electric bill" (O d3).
- Every professional who named a fault named the same two: a single summer month makes high bills look more widespread than they are, and nine months of 2026 were set beside twelve of 2025 (see "Faults").

**T8 passes R4 in every draw** on the outsider, who stopped each time and named no fault, but the investors stopped only in draw 3, and no one would pass it on. Every professional named the same fault: share against volume ("Texas burns far more gas", E d1, I d1, I d3, E d2, E d3).

**T11 is for the trade.** Five professionals stopped, and four would pass it on, three investors to "our storage deal team" (I d1, I d2, I d3) and an engineer "as the size of the 2027 storage pipeline, mainly the under-construction figure" (E d1). The outsider could not say what it means in any draw ("gigawatts").

## Is the round valid?

Yes:
- Thanksgiving passed 3 of 3 draws: the outsider stopped in every draw and no reader wrote "cannot say" for it.
- The negative control passed 0 of 3: the investor and the engineer wrote "cannot say" in every draw.
- The queue passed 0 of 3 (the outsider wrote "cannot say" in every draw). It is reported, not required, as registered.

## Faults named, each checked against the tables

The checks are `runs/c920/faults_y14.py` (csv module only) and its output `runs/c920/faults_y14.out`, beside route 1 (`answersP.json`) and route 2 (`count_check_p.txt`).

| Post | Fault (who) | Checked | Done |
|---|---|---|---|
| T1 | A single summer month makes the state count overstate how widespread high bills are (I d1, I d2, I d3, E d1, E d2, E d3) | **True.** The US average month was $150.67 over all of 2025; only Connecticut and Hawaii had an average month over $200 | The line gives the year's average month beside July, and the chart draws every month |
| T1 | Nine months of 2026 against twelve of 2025 (E d1, I d3, E d3) | **True.** On the same months, January to September: 25 states in 2025 (DC not among them) and 34 states and DC in 2026; the average month $155.43 and $167.55 | The line compares January to September with January to September |
| T1 | Nominal; air conditioning plus inflation (E d2, E d3) | No price index is held in the warehouse. July's use was the same in both years: 1,162 kWh a home in July 2025 and 1,160 in July 2026; the price went from 17.39 to 18.31 cents | The line says the July rise is the price, not the use; "not adjusted for inflation" in the source line |
| T1 | Whether Ohio is among them (O d3) | Ohio had a month over $200 in both 2025 and 2026 (January to September) | Kept for the post text, Samuel's |
| T8 | Share against volume: Texas burns far more gas (I d1, I d3, E d1, E d2, E d3) | **True.** Power plants burned 2,077,381 million cubic feet of gas in Texas in 2025, 15.9% of the country's and 30 times Rhode Island's 68,547 | The mended post draws both: the share, and the gas burned |
| T8 | In-state generation is not what a state uses; small states import (I d2, E d1, E d2, E d3) | True that the share is of electricity made in the state. The table's net interstate trade gives signs that cannot be read with confidence (Delaware shows 7.86 million MWh against 4.80 million generated), so no import share is stated | The title says "the electricity made in each state"; the source line says a state can also buy power from its neighbours |
| T10 | Sunstone's 2,400 MW adds batteries to solar (I d1, I d2, I d3, E d1, E d2, E d3) | **True.** Two units: batteries 1,200 MW and solar 1,200 MW, status L (planned), for December 2027 | For the trade only, with the two units named |
| T10 | Nameplate puts wind on a par with gas; plans slip; CVOW comes in phases (E d1, E d2, I d2, E d3, I d3) | True: the tables hold nameplate MW. CVOW is 2,640 MW, status U (under construction), planned January 2027 | For the trade |
| T11 | Plans slip; the 15.7 GW under construction is the honest figure; a full planned year against ten months of 2026 (I d1, I d2, I d3, E d1, E d2, E d3) | True: 27.4 GW planned for 2027 in 226 units, 15.7 GW of it under construction; 13.1 GW added in January to October 2026 | For the trade, leading with the 15.7 GW |
| T11 | "Gigawatts" (O d1, O d2, O d3) | The outsider could not say what it means | Not for the public |
| T12 | "Half the states" is really 24 and DC (I d1, E d1) | **True** | Dead |
| T12 | DC generates almost nothing (E d2); check Idaho and Vermont hydro (E d2, E d3) | DC made 198,159 MWh in 2025, 56.5% of it from gas. Idaho's hydro was 43.6% and Vermont's 49.7%, both under half | Dead |
| T7 | Wood left out; Vermont's low share is heating oil (E d3); spending share read as energy share (E d2); gasoline left out (I d2) | Wood is 0.5% of US homes' energy spending (2024); Vermont's petroleum is 42.8%. The figure is home energy, not cars' fuel | For the trade, saying home energy |
| T6 | A fixed 20-cent line in nominal money (I d1, I d2, I d3, E d1, E d2, E d3) | True: no price index is held | Dead |
| T3 | A tie (I d3), and old news (I d2, E d3); the series starts in 2010 (E d2) | True: 359 Bcf in the weeks to 5 January 2018 and 30 January 2026 | For the trade |
| T2 | "Ovens" is a guess (most readers) | As in Y1 to Y13 | The control's words are not changed |
| T9 | The divorce figure is a dated cliché (most readers) | As in Y4 to Y13 | Not changed |
| T5 | "$1.01 a gallon" reads as the price (every reader) | As in Y1 to Y13: the negative control | Not changed |

## What goes forward

**T1, the home electricity bill, mended: same months against same months, and the July rise is the price.**
- What the readers stopped for is their own bill, at the season they are paying it. The outsider stopped and would pass it on in every draw.
- It overlaps finding 10 of the review page (q48, `bill_run`: $168 a month against $155, January to September). What is new is the July peak (the price, not the use) and the count of states, drawn as a map. The two are one post for Samuel to choose between, not two.
- The mended line, for Samuel's words: "In July 2025 the average American home paid $202 for its electricity, and in July 2026 $212: it used about the same (1,160 kWh) at a price up from 17.4 to 18.3 cents. Over all of 2025 the average month was $151. From January to September, 25 states had a month over $200 in 2025, and 34 states and DC in 2026." Electricity only, not gas, and not adjusted for inflation.
- It takes Part P's first films (P1): `mbill_run` (each month, January 2025 to September 2026) and `mbill_map` (the months of 2025 over $200, by state).

**T8, the states that run most on gas, mended on share against volume.**
- The mended line: "Rhode Island's power plants make 88% of the state's electricity from gas, the largest share; Delaware 86%. Texas, 15th at 48%, burns the most: its power plants burned 30 times Rhode Island's gas, 16% of the country's." The share is of the electricity made in the state.
- P2: `ngshare_bars` and `ngshare_map` (the share), `ngburn_map` (the gas burned). Stills only unless P1's films are done with time to spare.

**T11 (batteries, leading with the 15.7 GW under construction), T7, T3 and T10, for the trade.** T10 must name Sunstone's two units.

**Dead.** T4, T6 and T12: no outsider stopped for any of them, and no one would pass any on.
