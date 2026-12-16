# Round Y16: nine readers on Part R's candidates (chain 920, session 25001, 16 December 2026, about 03:15 UTC)

**Setup.**
- The round was registered in `preregistered_y16.md` before any reader answered. The batch is `batch16.md`.
- Every answer is kept word for word in `answers/y16_d<draw>_<persona>.md`, copied from the session's own record by `runs/c920/save_y16.py`.
- The persona prompts are those of round Y15 with `batch15.md` changed to `batch16.md` (`runs/c920/y16_<persona>.txt`).
- The tally is `runs/c920/tally_y16.py` and its output `runs/c920/tally_y16.out`.

**The R4 count** gives the draws, of three, in which the outsider stopped and no reader wrote "cannot say". Whether each reader said correctly what a post means is the editor's judgment, written under "Faults" below.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q301 the shortest day against the longest | n n n | n n n | n n n | 0 | none | 0 | dies |
| T2 | control: Thanksgiving | n n n | Y Y Y | Y Y Y | 4 | none | 3 | dies |
| T3 | q319 jet fuel in December | n n n | n n n | n n n | 0 | none | 0 | dies |
| T4 | q318 each home's electricity against 2010 | Y Y Y | Y Y Y | Y n Y | 1 | none | 2 | **survives** |
| T5 | negative control: eleven weeks | n n n | Y n n | Y Y Y | 3 | I every draw; E every draw | 0 | dies |
| T6 | q306 the homes buying natural gas | Y Y n | n Y n | n n n | 1 | none | 0 | dies |
| T7 | q305 New England's oil in January 2026 | Y Y Y | Y Y Y | n n n | 4 | O d1, O d2 | 0 | dies (O) |
| T8 | q310 gas plants planned against built | Y Y Y | Y Y Y | n n n | 4 | O d1, O d2, O d3 | 0 | dies (O) |
| T9 | control: the queue | n n n | n n n | Y Y Y | 0 | O every draw | 0 | dies |
| T10 | q315 the US against Russia in natural gas | n n n | n n n | Y n Y | 0 | none | 2 | dies |
| T11 | q320 small solar against what homes buy | Y n Y | Y Y Y | n n n | 0 | none | 0 | dies (O) |
| T12 | q309 the co-op home's bill against its price | n n Y | Y Y Y | Y Y Y | 3 | none | **3** | dies (I) |

**T4 survives R0**, the eleventh candidate of this chain to do so: in draw 1 every reader stopped and every one said what it means. It passes R4 in two draws of three (the outsider scrolled past in draw 2).
- Every professional named the same fault, the start year: 2010 was a hot, high-use year (all six). **True**: 2010 is the highest year of each home's use the tables hold (2008 to 2025). The mended line below holds from every start year.
- All three outsiders set it against their bill, which has gone up (O d1, O d2, O d3). **True**: the bill rose because the price did. The mended line gives both.
- Use against purchase (E d3): the tables hold what homes buy, and rooftop panels cut it. The mended line says "buys".

**T12 passes R4 in every draw** on the outsider, the co-op bill. Every engineer stopped and three readers would pass it on, "to someone who compares utilities on cents per kilowatt-hour alone" (E d1), "a policy friend" (E d2), "a friend or local official" (E d3). Every reader named one fault: the homes are not alike, rural, larger and more often heated by electricity (all nine).

**T7 and T8 stop every professional in every draw**, four pass-ons each; the outsider could not say what either means in two or three draws. For the trade.

**T10 passes R4 in two draws** on the outsider ("huh, we beat Russia", O d1); no professional stopped ("common knowledge", E d2).

## Is the round valid?

Yes:
- Thanksgiving passed 3 of 3 draws: the outsider stopped in every draw and no reader wrote "cannot say" for it.
- The negative control passed 0 of 3: the investor and the engineer wrote "cannot say" in every draw. The outsider stopped in every draw, as in earlier rounds, and read "$1.01" as a fall in two.
- The queue passed 0 of 3: the outsider wrote "cannot say" in every draw. It is reported, not required, as registered.

## Faults named, each checked against the tables

The checks are `runs/c920/faults_y16.py` (csv module only) and its output `runs/c920/faults_y16.out`, beside route 1 (`answersR.json`) and route 2 (`count_check_r.txt`).

| Post | Fault (who) | Checked | Done |
|---|---|---|---|
| T4 | 2010 was a hot, high-use year; the start flatters the fall (I d1, I d3, E d1, E d2, E d3; I d2 asks for weather) | **True.** Each home's use, US: 2008 11.04 MWh, 2010 11.50 (the most of 2008 to 2025), 2015 10.82, 2020 10.72, 2023 10.26 (the least), 2025 10.49. From each start, 2025 against it: 2008 -5.0%, 2010 -8.8%, 2012 -3.2%, 2015 -3.0%, 2018 -4.4%, 2020 -2.1%; each home bought less in 46, 47, 44, 39, 46 and 38 of 51 (states and DC). The tables hold no weather before 2024 | The mended line gives several start years and the low year; the 2010 line alone is dropped |
| T4 | My bill went up (O d1, O d2, O d3) | **True.** The year's bill a home: $1,327 in 2010, $1,368 in 2015, $1,808 in 2025; the price 11.54, 12.65 and 17.24 cents a kWh, each weighted by its months' sales | The mended line gives the bill beside the use |
| T4 | Bought, not used; rooftop panels cut purchases (E d3) | True: the tables hold sales | "buys" in the line |
| T12 | The homes are not alike: rural, larger, heated by electricity (all nine) | The tables hold no house size, place or heating fuel by utility. They hold use: a co-op home 13.5 MWh in 2025, an investor-owned utility's 9.8 (1.38 times) | The line says the co-op home uses more and makes no claim of the same house on two rates |
| T6 | A count is not a share; it grows with the housing stock (I d3, E d3); use per home (I d1, I d2, E d1, E d2); Maine's small base (I d1, E d1, E d2, E d3) | **True, and the post misleads.** Homes with gas were 52.2% of electricity home accounts in 2014 and 51.5% in 2024: the count rose 9.7%, all homes 11.2%. Maine 27,047 to 42,989 | Dead: "not leaving" overstates it |
| T7 | "Most since 2024" means little when the data starts in 2024 (I d2, I d3, E d1, E d2, E d3); "the middle month" is vague (I d1, I d2, I d3, O d2, O d3) | **True that the cut was the editor's:** the table runs from January 2001. January 2026's 10.98% is the highest month since February 2015 (16.56%); January 2022 10.97%, January 2018 10.77%, January 2014 12.81% | For the trade: "the most in any month since February 2015", set against the Januaries, not a summer month |
| T7 | In-region generation, not load (E d3); posted a year late (I d1, I d3) | True: power made in the six states. January 2026 is the newest January held | Said in the line |
| T8 | Four planned years against six built; plans slip (all six professionals) | True. A year's average: built 6,173 MW (2021 to 2026), planned 16,081 MW (2027 to 2030); 15.1% of the planned under construction | For the trade, leading with the 9.7 GW under construction and a year's average |
| T11 | Business rooftops over homes' purchases; panels also cut the homes' purchases (all who stopped, the outsiders too) | True, as the post said | Dead for everyone; for the trade in GWh by state, not as a ratio |
| T3 | January 2020 as a busiest month (I d1, E d1, E d2, E d3) | True: the pandemic emptied the rest of 2020 | Dead (no reader stopped) |
| T1 | A belief nobody holds (I d2, E d1, E d2); weeks, not days (E d3) | The post compares weeks | Dead (no reader stopped) |
| T10 | Known for a decade (E d1, E d2, E d3); 2024 data (I d1) | 2024 is the newest year held | For everyone if Samuel wants it; no film |
| T2 | "Ovens" is a guess (most readers) | As in Y1 to Y15 | The control's words are not changed |
| T9 | The divorce figure is a dated cliché (most readers) | As in Y4 to Y15 | Not changed |
| T5 | "$1.01 a gallon" reads as the price (every reader) | As in Y1 to Y15: the negative control | Not changed |

## What goes forward

**R1, T4: the American home buys less electricity than it did, and pays more.**
- The mended line, for Samuel's words: "The average American home bought 10.5 MWh of electricity in 2025, less than in 2008 (11.0), 2010 (11.5) or 2015 (10.8); the least was 2023 (10.3). Whatever year from 2008 to 2020 you start from, each home bought less in 2025 in at least 38 of the 50 states and DC. The bill still rose, because the price did: $1,808 a home in 2025, against $1,327 in 2010 (17.2 cents a kWh against 11.5)."
- Why now: the turn of the year, and the new year's resolutions.
- Films: the use and the bill of a home each year (a line) and each state's change in use per home (a map).

**R2, T12: a cheaper kilowatt-hour does not mean a smaller bill.**
- The line, kept: co-op homes 14.1 cents against 17.8, 13.5 MWh against 9.8, $159 a month against $146, the bigger bill in 30 of the 43 states with both. The use is given as the reason the tables hold.
- Films: the US bars (price, use, bill) and the map of each state's co-op bill minus its investor-owned utility's bill.

**T7 and T8, for the trade.**
- T7 leads with "the most since February 2015", set against the Januaries.
- T8 leads with the 9.7 GW under construction and a year's average.

**T10** is for everyone if Samuel wants it; no film.

**Dead.** T6 (its point misleads), T11 (the ratio), T1 and T3 (no reader stopped).
