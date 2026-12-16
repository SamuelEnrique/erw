# Round Y13: nine readers on Part O's candidates (chain 920, session 25001, 16 December 2026, about 00:45 to 00:50 UTC)

**Setup.** The round was registered in `preregistered_y13.md` before any reader answered (commit 7f44f3029). The batch is `batch13.md`. Every answer is kept word for word in `answers/y13_d<draw>_<persona>.md`, copied from the session's own record by `runs/c920/save_y13.py`. The persona prompts are those of round Y12 with `batch12.md` changed to `batch13.md` (`runs/c920/y13_<persona>.txt`); the tally is `runs/c920/tally_y13.py` and its output `tally_y13.out`.

**The R4 count** gives the draws, of three, in which the outsider stopped and no reader wrote "cannot say". Whether each reader said correctly what a post means is the editor's judgment, written under "Faults" below.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q258 how many power plants are solar farms | n Y n | n n n | n n n | 0 | O d3 | 0 | dies |
| T2 | control: Thanksgiving | Y n Y | Y Y Y | Y Y Y | **7** | none | 3 | survives |
| T3 | q260 capacity switched on since 2021 against capacity 50 years old | Y Y Y | Y Y Y | n n n | 4 | O d1, O d2, O d3 | 0 | dies (O) |
| T4 | q251 Hawaii's oil, 2016 against 2026 | Y Y Y | Y Y Y | n Y n | 3 | none | 1 | dies (O) |
| T5 | negative control: eleven weeks | Y n n | Y n n | Y Y Y | 0 | I every draw; E every draw | 0 | dies |
| T6 | q256 the largest plant by size against by electricity made | n n n | n Y n | n n n | 0 | none | 0 | dies |
| T7 | q245 the years the household price fell | Y Y Y | n n n | Y Y Y | 4 | none | **3** | dies (E) |
| T8 | q254 the states that made no electricity from coal | n n n | Y n n | n n n | 0 | none | 0 | dies |
| T9 | control: the queue | n n Y | n n n | Y Y Y | 0 | O every draw | 0 | dies |
| T10 | q242 homes' gas, January against July | n n n | n n n | Y n n | 0 | none | 1 | dies |
| T11 | q246 the dearest and cheapest utilities | Y Y Y | Y n n | n n n | 3 | none | 0 | dies (O) |
| T12 | q248 gasoline in 2026 against 2019 | n n n | n n Y | n n n | 0 | none | 0 | dies |

**No candidate survives R0.** T7 came nearest: the investor and the outsider stopped in draw 1, the engineer did not ("rising rates are old news").

**T7 passes R4 in every draw, on the outsider, with every investor beside it.**
- The outsider stopped in all three draws and said correctly what it means ("My electric bill per unit has gone up seven years straight and has hardly ever gone down since 2001", O d2).
- Four would pass it on: "in an investment committee note on affordability and rate-case risk for regulated utilities" (I d1), "to coworkers in the break room who complain about their electric bills" (O d2), "to a colleague talking about the political risk of utility affordability" (I d3), "to coworkers in the nurse's office complaining about their electric bills" (O d3).
- Every professional, and two outsiders, named the same fault: the prices are not adjusted for inflation (see "Faults"). Five professionals named a second: 2026's January to September was set beside whole years.

**T4 stopped all six professionals, and the outsider once.** Three would pass it on, all engineers, all about coal retirements: "to someone who argues that coal retirement automatically cuts fossil use" (E d1), "to colleagues arguing about coal retirements with no firm replacement" (E d2), "to a planning colleague, as an example of a coal retirement that backfilled with oil" (E d3). Seven readers named one fault, the mixed bases (the 76% left out rooftop panels and the 25% counted them); it is true, and the mended line below uses one base.

**T3 and T11 are for the trade.** All six professionals stopped for T3 (four pass-ons, "to the deal team, as a neat framing of the coming retirement and replacement wave", I d2), and every one named nameplate against firm capacity; the outsider could not say what it means in any draw. T11 stopped every investor (three pass-ons, all about California's investor-owned utilities).

## Is the round valid?

Yes:
- Thanksgiving passed 3 of 3 draws: the outsider stopped in every draw and no reader wrote "cannot say" for it. Seven readers would pass it on, the most of any post.
- The negative control passed 0 of 3: the investor and the engineer wrote "cannot say" in every draw.
- The queue passed 0 of 3 (the outsider wrote "cannot say" in every draw). It is reported, not required, as registered.

## Faults named, each checked against the tables

The checks are `runs/c920/faults_y13.py` (csv module only) and its output `runs/c920/faults_y13.out`, beside route 1 (`answersO.json`) and route 2 (`count_check_o.txt`).

| Post | Fault (who) | Checked | Done |
|---|---|---|---|
| T7 | Not adjusted for inflation (I d1, I d2, I d3, E d1, E d2, E d3, O d2, O d3; "in dollars of each year" unclear, O d1) | **True.** No price index is held in the warehouse, so the price cannot be put in today's dollars; the post said "in dollars of each year" in brackets, which the outsider did not understand | The line says "the price on the bill, not adjusted for inflation", in words, not brackets. It claims nothing about real prices |
| T7 | 2026's January to September set beside whole years, summer-heavy (I d1, I d2, E d1, E d2, E d3) | True: the months weigh differently | The line sets January to September 2026 (18.19 cents) against January to September 2025 (17.14) |
| T7 | "Hardly ever fell" depends on the start year | EIA SEDS's residential price (USD per million Btu, from 1990) also fell in 1996, 1998, 1999, 2002, 2016 and 2018 | The line says "since 2001" |
| T4 | The 76% leaves out rooftop panels while the 25% counts them (I d1, I d2, I d3, E d2, E d3, O d2; "76% and 25% come to more than 100%", O d3) | **True.** On one base, rooftops counted: oil 62.4% (2016) and 63.5% (2026), coal 13.9% and none, the sun 8.2% and 24.6% (rooftops 7.3% and 16.2%), January to September | The mended line uses that one base |
| T4 | Oil's power may have fallen while its share rose (E d1, E d2) | **False.** Oil's MWh rose 6.5%: 5,013,511 (2016) to 5,339,048 (2026), January to September | The line says it |
| T4 | Coal's closure caused it, and the headline hides that (I d2) | The tables give the timing: Hawaii's last coal power was in 2022; oil's share of the plants' power went from 68.3% (2022) to 77.5% (2023), January to September | The line leads with it, without a cause the tables do not give |
| T3 | Nameplate solar and batteries set against old firm capacity (I d1, I d2, I d3, E d1, E d2, E d3) | True: the tables hold nameplate MW, not accredited capacity or energy delivered | For the trade, said as nameplate |
| T3 | "Gigawatts", "capacity" (O d1, O d2, O d3) | The outsider could not say what it means | Not for the public |
| T11 | "Large utility" undefined (I d2, I d3, E d1, E d2, E d3) | True in the post: at least 100,000 homes in a state, bundled service, power marketers left out | Said in the line |
| T11 | An investor-owned utility set against a municipal one; an average is not a tariff (I d1, E d1, I d3) | True: revenue over sales, every rate class of homes together | For the trade |
| T8 | In-state generation is not what a state uses (I d2, E d2, E d3); DC makes little power (I d2); several never had much coal (E d2) | True: the tables count coal power made in each state | Dead |
| T8 | New Hampshire's coal unit may have run in a January cold snap (E d1) | The table holds a zero for New Hampshire's coal in every month from November 2025 to September 2026; its last year with coal power is 2025 | Dead |
| T1 | Counting plants one by one is meaningless (I d1, I d2, I d3, E d1, E d2, E d3) | A judgment; the post gave capacity beside the count | Dead |
| T6 | Trivia; "homes powered" a tired equivalence (E d2, E d3) | A judgment; two engineers found Vogtle passing Palo Verde new | Dead |
| T10 | Mixes 2026 months with 2025's share of the year (I d2, E d2) | True | Dead |
| T12 | Product supplied is a proxy for use (E d3) | True: EIA's measure of what is used | Dead |
| T2 | "Ovens" is a guess (most readers) | As in Y1 to Y12 | The control's words are not changed |
| T9 | The divorce figure is a dated cliché (most readers) | As in Y4 to Y12 | Not changed |
| T5 | "$1.01 a gallon" reads as the price (every reader) | As in Y1 to Y12: the negative control | Not changed |

## What goes forward

**T7, the household price of electricity, mended: the price on the bill, same months against same months.**
- What the readers stopped for is their own bill and a belief they hold: the price only goes up. The tables say it nearly always has, in dollars of each year.
- The mended line, for Samuel's words: "The price of electricity on American homes' bills has gone down from one year to the next only three times since 2001: in 2002, 2016 and 2018, the last time by 0.1%. It has risen every year since, to 17.2 cents a kilowatt-hour in 2025. From January to September 2026 homes paid 18.2 cents, against 17.1 in the same months of 2025. These are the prices on the bill, not adjusted for inflation."
- It takes Part O's first films (O1).

**T4, Hawaii's oil, mended on one base, for the trade and the public both.** Every professional stopped; one outsider. The mended line: "Hawaii's coal power ended in 2022, and oil took its place. Counting rooftop panels, oil made 63.5% of Hawaii's electricity from January to September 2026, against 62.4% in the same months of 2016; coal made 13.9% then, and none now. The sun grew from 8% to 25%. The power made from oil rose 6.5%." It takes Part O's second films (O2).

**T3 (capacity since 2021) and T11 (utilities), for the trade.** Both must say nameplate and "at least 100,000 homes".

**Dead.** T1, T6, T8, T10 and T12: at most two readers stopped in any of them, and no one would pass any on.
