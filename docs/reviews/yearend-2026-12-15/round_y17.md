# Round Y17: nine readers on Part S's candidates (chain 920, session 25001, 16 December 2026, about 03:57 UTC)

**Setup.**
- The round was registered in `preregistered_y17.md` before any reader answered. The batch is `batch17.md`.
- Every answer is kept word for word in `answers/y17_d<draw>_<persona>.md`, copied from the session's own record by `runs/c920/save_y17.py`.
- The persona prompts are those of round Y16 with `batch16.md` changed to `batch17.md` (`runs/c920/y17_<persona>.txt`).
- The tally is `runs/c920/tally_y17.py` and its output `runs/c920/tally_y17.out`. One reader wrote "pass on = maybe no" (E d1, T4); the tally reads it as no.

**The R4 count** gives the draws, of three, in which the outsider stopped and no reader wrote "cannot say". Whether each reader said correctly what a post means is the editor's judgment, written under "Faults" below.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q339 the home price from December to January | n n n | Y n n | n n n | 0 | none | 0 | dies |
| T2 | control: Thanksgiving | Y Y Y | n n n | Y Y Y | 5 | none | 3 | dies |
| T3 | q328 co-op customers' hours without power | Y Y Y | Y Y Y | Y Y Y | 0 | none | **3** | **survives** |
| T4 | q324 the country's oil use against its record year | Y Y Y | Y Y Y | n n n | 3 | none | 0 | dies (O) |
| T5 | negative control: eleven weeks | Y Y n | n n n | Y Y Y | 1 | I every draw; E every draw | 0 | dies |
| T6 | q326 the hours on major event days | n n n | n n n | n n n | 0 | none | 0 | dies |
| T7 | q325 asphalt in December | n n n | n n n | n n n | 0 | none | 0 | dies |
| T8 | q335 the US against China in oil | n n n | n n n | n n n | 0 | none | 0 | dies |
| T9 | control: the queue | Y Y n | n n n | Y n n | 0 | O every draw | 0 | dies |
| T10 | q337 2026's rise in the home price | Y Y Y | Y Y Y | Y Y Y | **6** | none | **3** | **survives** |
| T11 | q330 each home's electricity, by utility | n n n | Y n Y | Y Y n | 0 | none | 2 | dies (I) |
| T12 | q327 outages per customer, by state | n n n | n Y n | n n Y | 0 | none | 1 | dies |

**T10 and T3 survive R0**, the twelfth and thirteenth candidates of this chain to do so, and both pass R4 in every draw: all nine readers stopped for each. No earlier candidate stopped all nine.
- **T10, the price.** Six of nine would pass it on, the most of any candidate in the chain: "to our utilities team, as context for affordability backlash and rate-case risk" (I d1), "to family or friends complaining about their bills" (E d1), "to coworkers in the break room" (O d2). The faults are three, all checked below: nine months set against whole years (I d1, O d1, O d2, E d1, E d2), not adjusted for inflation (I d1, I d2, I d3, E d1, E d2, E d3), and a national average that hides the states (I d2, O d2, "not Ohio").
- **T3, co-op outages.** No reader would pass it on. Every reader named the same fault: co-ops serve sparse country with long lines, so the post blames ownership for what density explains (all nine). Michigan's 40.8 hours may be one storm (I d1, O d2, E d2, E d3). "Waited longer" reads as the time to restore (E d3).

**T4 stops every professional in every draw**, three pass-ons ("the colleague who keeps saying oil midstream is a melting ice cube", I d3); no outsider stopped. Every engineer and investor named the same fault: the liquids include gas liquids used as chemical feedstock, so the total says little about cars. For the trade, with gasoline on its own.

**T11 passes R4 in two draws** on the outsider; every reader who stopped named the fault, vacation cabins and electric heat ("a stunt", O d3).

## Is the round valid?

Yes:
- Thanksgiving passed 3 of 3 draws: the outsider stopped in every draw and no reader wrote "cannot say" for it.
- The negative control passed 0 of 3: the investor and the engineer wrote "cannot say" in every draw. The outsider stopped in every draw, as in earlier rounds.
- The queue passed 0 of 3: the outsider wrote "cannot say" in every draw. It is reported, not required, as registered.

## Faults named, each checked against the tables

The checks are `runs/c920/faults_y17.py` (csv module only) and its output `runs/c920/faults_y17.out`, beside route 1 (`answersS.json`) and route 2 (`count_check_s.txt`).

| Post | Fault (who) | Checked | Done |
|---|---|---|---|
| T10 | Nine months against whole years (I d1, O d1, O d2, E d1, E d2) | **True of the ranking.** Like with like, January to September of each year against the same months a year before: 2026 +6.11%, rank 4 of 25 (2006 +11.26%, 2022 +9.91%, 2023 +7.01%); in cents rank 3 | The mended line ranks January to September against January to September |
| T10 | Not adjusted for inflation; the cents ranking favours recent years (all six professionals) | **True.** No table of the warehouse holds a price index, so the line says "in dollars of each year" and leads with percent | Said in the line |
| T10 | A national average hides the states; "not Ohio" (I d2, O d2, O d3) | **True and useful.** January to September, 2026 against 2025, sales-weighted: the price rose in 48 of the 49 states held (two lack a month); Ohio +12.7%, DC +16.4%, Hawaii +15.6%, New Hampshire +14.1%; Connecticut the only fall (-9.2%); the middle state +6.9%; 13 over 10% | The map film: each state's change |
| T3 | Density: co-ops serve sparse country with long lines (all nine) | The tables hold no line length or customer density. What they hold that answers it: on ordinary days (major event days left out), the co-op customer's hours were longer than the investor-owned utility customer's in every year 2015 to 2025 (2.34 to 3.13 hours against 1.94 to 2.21); with the storms, co-ops were lower in 2019 and 2024 and level in 2020 | The mended line makes no claim about ownership and says the tables do not hold density; it leads with the eleven years of ordinary days |
| T3 | Michigan is one storm (I d1, O d2, E d2, E d3) | **True in the table's terms.** Michigan's co-ops 2025: 40.81 hours with major event days, 4.36 without (seven co-ops) | Michigan is dropped from the line |
| T3 | "Waited longer" reads as restoration time (E d3) | True: SAIDI is total minutes a customer, not the time to restore one outage | "were without power for", not "waited" |
| T4 | The liquids include gas liquids used as feedstock (all six professionals) | **True.** Motor gasoline: the most was 2018 (9,329 thousand barrels a day); 2025 8,935 (-4.2%). Biofuels rose from 270 (2005) to 1,253 (2024) | For the trade, with gasoline on its own |
| T11 | Vacation cabins, electric heat, cheap hydro (every reader who stopped) | The tables hold no occupancy or heating fuel by utility | Dead: the extremes are what the tables cannot explain |
| T12 | One year is luck; Florida had no hurricane (E d2, E d3); "last year" is 2026 in January 2027 (E d2, E d3) | **True.** Hawaii 1.2 to 1.9 outages from 2015 to 2020, 3.9, 4.4 and 3.5 from 2023 to 2025 (2021 and 2022 not held); West Virginia 2.3 to 3.1 in every year; Florida 0.84 to 2.07 | Dead (one stop in three draws); Hawaii's rise is for Samuel |
| T1 | Average revenue per kWh is not a tariff (I d1, E d1, E d2, E d3); "the middle year" (O d1, O d2, O d3, I d3) | True: the price is revenue over sales | Dead |
| T6 | Major event days are set utility by utility, not "the whole grid" (I d1, I d2, I d3, E d1, E d2, E d3) | True: IEEE 1366 by utility | Dead (no reader stopped) |
| T7, T8 | Obvious (most); China per person (O d2, E d2) | The tables hold no population by country | Dead (no reader stopped) |
| T2 | "Ovens" is a guess (most professionals) | As in Y1 to Y16 | The control's words are not changed |
| T9 | The divorce figure is a dated cliche (most readers) | As in Y4 to Y16 | Not changed |
| T5 | "$1.01 a gallon" reads as the price (every reader) | As in Y1 to Y16: the negative control | Not changed |

## What goes forward

**S1, T10: what American homes pay for a kilowatt-hour rose 6.1% in 2026, and in 48 of 49 states.**
- The mended line, for Samuel's words: January to September 2026 against the same months of 2025, 6.1%, the fourth-largest rise of those months since 2002 (after 2006, 2022 and 2023), in dollars of each year. It rose in 48 of the 49 states held; Ohio +12.7%; Connecticut the only fall.
- Why now: the turn of the year, the first bills of winter.
- Films: the yearly change, January to September against January to September, 2002 to 2026 (bars), and each state's change (a map).

**S2, T3: on ordinary days, co-op customers are without power longer, every year from 2015 to 2025.**
- The mended line: on ordinary days, with the major event days left out, a co-op customer was without power longer than an investor-owned utility's customer in every year 2015 to 2025 (2.7 hours against 2.1 in 2025). With the storms, the order changes from year to year. The tables do not hold the length of the lines or how far apart the customers live.
- Why now: winter storms.
- Films: the two lines each year (ordinary days), and the hours with the storms beside.

**T4, for the trade:** gasoline on its own, 4.2% below its 2018 peak, set beside all liquids.

**Dead.** T1, T6, T7, T8 (no reader stopped, or the professionals only for the fault), T11 (the extremes cannot be explained from the tables), T12 (one year).

**For Samuel's ruling.** S1 comes back to the home's price and bill (the review page's ruling "The bill, three times") and S2 to co-ops a third time (its ruling "Co-ops twice"). Both are kept because every reader stopped for each, which no earlier candidate did.
