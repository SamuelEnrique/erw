# Round Y26: nine readers on Part AB's candidates (chain 920, session 25001, 16 December 2026, about 08:55 UTC)

**No figure of the batch was wrong, and no reader named one.** The words were checked as well as the figures (`runs/c920/check_batch26.py`, 9 checks). The faults readers were likely to name were checked before the batch was written (`runs/c920/precheck_y26.py`).

**No candidate survives R0.** In draw 1 no candidate stopped all three readers. No candidate stopped the outsider in more than one draw.

**Kept for the trade:**
- **Y6, federal drilling permits against wells (T1).** Every investor and every engineer stopped in every draw, and six of the nine readers pass it on: every investor and every engineer, each to colleagues who read permits as a sign of drilling. No figure was faulted. Two readers said fiscal 2025 spans two administrations; the post gives the months.
- **Y7, Britain's undersea cables (T8).** Every investor stopped in every draw, and the engineer in two of three; the three investors pass it on (teams on interconnectors and UK power assets). No figure was faulted. The tables give it a sharper line than the batch's: France sent Britain 21.9 TWh on balance in 2025, the most in the 28 years held, three years after Britain sent France 10.0 TWh.

**Setup.**
- The round was registered in `preregistered_y26.md` before any reader answered. The batch is `batch26.md`.
- Every answer is kept word for word in `answers/y26_d<draw>_<persona>.md`, copied from the session's own record by `runs/c920/save_y26.py`.
- The persona prompts are those of round Y25, with `batch25.md` changed to `batch26.md` (`runs/c920/y26_<persona>.txt`).
- The tally is `runs/c920/tally_y26.py`, and its output is `runs/c920/tally_y26.out`.
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q520 drilling permits against wells | Y Y Y | Y Y Y | n n n | 6 | none | 0 | dies (O) |
| T2 | control: Thanksgiving | Y n Y | n n n | Y Y Y | 3 | none | 3 | dies (E) |
| T3 | q518 crude pipelines between the Midwest and the Gulf | Y Y n | Y Y Y | n n n | 0 | none | 0 | dies (O) |
| T4 | q509 the Netherlands' wind and sun against gas | n n n | n n n | n n n | 0 | none | 0 | dies |
| T5 | negative control: eleven weeks | n n n | Y n n | Y Y Y | 3 | every investor, every engineer | 0 | dies |
| T6 | q504 Finland's nuclear share | Y n n | n n n | n n n | 0 | none | 0 | dies |
| T7 | q506 Sweden's net exports | n n n | n n n | n n n | 0 | none | 0 | dies |
| T8 | q508 Britain's undersea cables | Y Y Y | Y n Y | n n n | 3 | none | 0 | dies (O) |
| T9 | control: the queue | Y Y Y | n n n | Y Y Y | 0 | every outsider | 0 | dies |
| T10 | q501 homes sending rooftop solar power back | n n n | n Y n | n n Y | 0 | none | 1 | dies |
| T11 | q511 coal plants without sulfur dioxide equipment | n n n | Y Y Y | n Y n | 0 | none | 1 | dies |
| T12 | q513 the age of hydropower generators | Y n Y | n n n | n n n | 0 | none | 0 | dies |

## Is the round valid?

Yes:
- Thanksgiving passed 3 of 3 draws.
- The negative control passed 0 of 3 (every professional wrote "cannot say").
- The queue passed 0 of 3: every outsider wrote "cannot say" ("capacity", "asked to connect to the grid"), as in round Y25. It is reported, not required.

## Faults named, each checked against the tables

The checks are `runs/c920/faults_y26.py` (csv module only) and its output `runs/c920/faults_y26.out`.

| Post | Fault (who) | Checked | Done |
|---|---|---|---|
| T1 | Fiscal 2025 spans two administrations (E d1, E d3) | True: October 2024 to September 2025; the post gives the months and names no cause. BLM's table is annual: no month is held | Kept for the trade, as written |
| T1 | Fiscal 2025 is stale in January 2027 (I d1, I d3) | Fiscal 2025 is the newest BLM year held (as of 1 October 2025) | Kept; the post's day can be moved nearer the data |
| T1 | Permits banked ahead of a change? (I d3, E d3) | Not in the table. Permits for each well started: 2.43 in fiscal 2025, fifth of the 25 years, below fiscal 2021 (3.01), 2020 (2.84), 2005 (2.63) and 2016 (2.58) | Kept; the ratio is a note, not a cause |
| T8 | "Three times" is of gross flows, the France figure of the net (E d2) | True: both are stated as what they are | Kept; Y7's line uses the net alone |
| T8 | Flows follow prices; "buys" may read as a shortfall (I d2, I d3, E d1) | Prices are not in the table | Kept; Y7's line says "sent", not "bought" |
| T3 | "Midwest" includes Oklahoma and Cushing (I d3, E d3) | True: PADD 2 includes Oklahoma; where the crude was produced is not in the table | Dead (no reader passes it on) |
| T3 | "Run the other way" overstates it; 0.7 million still go north (I d1, E d2) | The post gives both directions | Dead |
| T6 | Wind and demand, not only nuclear, cut imports (E d2, E d3) | Generation rose 9.8 TWh from 2022 to 2025 (69.1 to 78.9), nuclear 7.1 of it; use rose 2.8 TWh (81.7 to 84.5), so demand did not fall | Dead |
| T10 | California moved new homes to net billing; is it in the count? (I d2, E d2, E d3) | California's count kept rising after 2023 (1.93 million in 2023, 2.09 in 2024, 2.24 in 2025), so EIA's file appears to include them under net metering; the file does not say which tariff | Dead |
| T11 | Counting plants hides size (E d1, E d2, E d3) | True: the post counts plants | Dead (no investor stopped) |
| T4 | January to July flatters solar (every professional) | The post compares the same months; the full year 2025 gave 44% (route 1, `q509`) | Dead |
| T7 | Two single years of a hydro system (E d1, E d3) | True: no rainfall is held | Dead |
| T12 | "Typical" is vague (I d1) | It is the median of units; the post gives the capacity share apart | Dead |

## What is kept

- **Y6, for the trade: drilling permits on federal land against wells started (q520).** Line: "Washington approved 73% more permits to drill for oil and gas on federal land in fiscal 2025 than in fiscal 2024: 5,740, the most since 2008. Three in four were in New Mexico. Wells started on federal land did not rise: 2,358, against 2,383. The fiscal year ran from October 2024 to September 2025."
- **Y7, for the trade: France's power to Britain (q508).** Line: "France sent Britain more electricity in 2025 than in any year since at least 1998: 21.9 TWh on balance over the undersea cables between them. In 2022 it ran the other way: Britain sent France 10.0 TWh."

**Dead:** T3, T4, T6, T7, T10, T11 and T12.

## For Samuel's eye

- **No Part AB candidate stopped the outsider in more than one draw.** Every outsider read T1, T3, T4 and T8 correctly and scrolled on: what each meant was clear; it did not touch them.
- **The crude pipelines' reversal (q518, T3)** stopped five of six professionals, and none passed it on: "old news in midstream". The numbers are its strength (2.1 million barrels a day north in 1999, 1.9 million south in 2025), if a post on the shale years is wanted.
