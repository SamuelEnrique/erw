# Round Y19: nine readers on Part U's candidates (chain 920, session 25001, 16 December 2026, about 04:37 UTC)

**Two of the batch's figures were wrong, and the readers found both.**
- **T3, the UK's coal.** "In 2012 coal was 22% of the fuel burned" should read 44%, and "0.5%" in 2024 should read 0.9%. Route 1 summed every `desnz_fuel:all:` row, and DESNZ's total row is one of them, so the denominator was counted twice. Route 2 copied the same denominator, so the recount agreed with the error. Four professionals named it (I d2, E d1, E d2, E d3: "coal was nearer 40% in 2012"). Mended in `da6a19495`.
- **T11, home solar.** "About half ... 38% to 69% less" should read "about 41% less ... 24% to 46%", over 11 states, not 10. Route 1's filter on `_res` also took the `_non_res` rows. Route 2 recounted only California, whose figure was right. The readers' fault ("about half", yet California fell 38%; I d1, I d2, I d3, E d1, E d2, E d3) pointed at the range. The check in `faults_y19.py` found the cause. Mended in `48b893f58`; route 2 now recounts every state (61 figures, 0 differ).
- **Neither post was kept**, and no reader stopped for either because of the error. The scoring below is of the batch as sent.
- **The lesson** is that a recount must recount the headline over every unit, by a definition written apart from route 1's. A recount of one state, or one that copies the denominator, checks nothing. Part V's route 2 will be written from the question before route 1's code is read.

**Setup.**
- The round was registered in `preregistered_y19.md` before any reader answered. The batch is `batch19.md`.
- Every answer is kept word for word in `answers/y19_d<draw>_<persona>.md`, copied from the session's own record by `runs/c920/save_y19.py`.
- The persona prompts are those of round Y17 with `batch17.md` changed to `batch19.md` (`runs/c920/y19_<persona>.txt`).
- The tally is `runs/c920/tally_y19.py`, and its output is `runs/c920/tally_y19.out`.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q365 the El Nino index | n Y Y | Y Y Y | n Y n | **4** | none | 1 | dies (I, O) |
| T2 | control: Thanksgiving | n n n | n n n | Y Y Y | 3 | none | 3 | dies |
| T3 | q379 the UK's coal (22% wrong, see above) | n n n | n n n | n n n | 0 | none | 0 | dies |
| T4 | q363 winter-storm declarations | n Y n | n Y n | n Y Y | 0 | none | 2 | dies |
| T5 | negative control: eleven weeks | n n Y | n Y n | Y Y Y | 2 | I every draw; E every draw | 0 | dies |
| T6 | q378 world fuel prices | Y n Y | n n Y | n n n | 0 | O d3 | 0 | dies |
| T7 | q373 turbine height | n n n | n n n | n n n | 0 | none | 0 | dies |
| T8 | q380 Germany against the US | Y n n | n n n | n n n | 0 | none | 0 | dies |
| T9 | control: the queue | Y Y Y | n n n | n Y Y | 1 | O every draw | 0 | dies |
| T10 | q377 home energy tax credits | n n n | n Y Y | Y Y Y | 3 | none | **3** | dies (I, E) |
| T11 | q374 home solar (range wrong, see above) | n n n | n n n | n n Y | 0 | none | 1 | dies |
| T12 | q362 billion-dollar disasters | n n n | n n n | Y Y Y | 0 | none | **3** | dies (I, E) |

**No candidate survives R0.**
- **T10, the home energy tax credits.** It passes R4 in every draw, and every outsider stopped. All three pass-ons are the outsiders' own: "to my husband, and maybe whoever does our taxes, about the windows we replaced" (O d1), "to ask our tax preparer whether insulation counts for us" (O d2), and "to ask whether we could claim it" (O d3). Two engineers stopped (E d2, E d3); no investor did. Seven readers asked whether the credits can still be claimed (all three outsiders; I d1, I d2, I d3, E d3), and four of them (I d1, I d2, I d3, E d3) said the credits ended after 2025. The tables hold tax years to 2023 and no law, so that claim is not checked here (below).
- **T12, billion-dollar disasters.** It passes R4 in every draw on the outsider. No professional stopped, and no reader would pass it on: "a familiar number in every climate-risk deck" (I d1). Every professional named exposure, meaning more property in harm's way, as the reason for much of the rise.
- **T1, El Nino.** It stops every engineer and two investors, and it has the most pass-ons (4): "to the load forecasting and gas desk people, as a mild-winter signal" (E d1), "to our gas and power desk" (I d2, I d3), and "to our load forecasting and gas supply people" (E d3). Only one outsider stopped. A trade post.
- **T4, winter-storm declarations.** It passes R4 in two draws, with no pass-on. Its fault is true and large (below).

## Is the round valid?

Yes:
- Thanksgiving passed 3 of 3 draws: the outsider stopped in every draw, and no reader wrote "cannot say".
- The negative control passed 0 of 3: the investor and the engineer wrote "cannot say" in every draw.
- The queue passed 0 of 3: the outsider wrote "cannot say" in every draw. It is reported, not required.

## Faults named, each checked against the tables

The checks are `runs/c920/faults_y19.py` (csv module only) and its output `runs/c920/faults_y19.out`. They sit beside route 1 (`answersU.json`) and route 2 (`count_check_u.txt`).

| Post | Fault (who) | Checked | Done |
|---|---|---|---|
| T3 | Coal was nearer 40% of UK power in 2012, not 22% (I d2, E d1, E d2, E d3) | **True, and the error was ours:** coal 399,257,900 MWh over DESNZ's total of 898,183,737 is 44.45%; the batch divided by the fuels plus the total (22.22%). 2024: 0.91%, not 0.45% | Route 1 and route 2 mended. Dead |
| T3 | "Since at least 1996" undersells a first since the 1880s (I d1, I d3, E d1, E d2, E d3) | The table starts in 1996, so it holds no earlier year | Dead |
| T11 | "About half", yet California fell 38% (I d1, I d2, I d3, E d1, E d2, E d3) | **True, and the range was ours:** homes only, the 11 states with 100 priced systems in both years fell 24% (Colorado) to 46% (Delaware); the middle is New York, 41%. California is 38% | Route 1 and route 2 mended. Dead |
| T10 | Can the credits still be claimed? (O d1, O d2, O d3, I d1, I d2, I d3, E d3) | **Not held.** The table ends at tax year 2023 and holds no law. Four readers say both credits ended after 2025; the tables can neither confirm nor deny it | Samuel checks it before any post. The line says "tax year 2023, the newest the IRS has published", and says nothing about claiming now |
| T10 | Dollars of each year; the rules changed in 2022 and 2023 (E d1, E d2, E d3) | True that the amounts are not adjusted: 2015 $2.169 billion, 2019 $3.444, 2021 $5.030, 2022 $7.984, 2023 $10.115. The rules are not in the tables. Most of the rise came before 2023 ($2.2 billion to $8.0 billion from 2015 to 2022) | The line drops the 2015 comparison and gives 2021 to 2023 in dollars of each year |
| T10 | "Most of it for rooftop solar" (I d1, I d2, E d1, E d2) | The IRS splits the 2023 total only into the two credits: the clean energy credit $7.791 billion, the home improvement credit $2.324 billion. What was bought is not in the table | The line names the two credits and not what was bought |
| T12 | More property in harm's way, not only the weather (all six professionals; O d1, O d3) | The tables cannot separate exposure from weather. Near the line: 12 of 33 events in the 1980s cost under $2 billion (CPI-adjusted), against 87 of 190 in 2015 to 2024, and 12 of 27 in 2024 | Dead: no professional stopped, and no reader would pass it on |
| T12 | The series stops at 2024 (I d1, I d3, O d2) | True: NOAA retired the product in 2025; the newest event begins 2024-10-09 | Dead |
| T1 | "The Pacific" is one zone (I d1, I d2, I d3, E d1, E d2, E d3) | True: the Oceanic Nino Index is the Nino 3.4 region | The line says "the El Nino zone of the Pacific" |
| T1 | "This time of year" in December, on July to September (O d1, O d2, O d3, I d2, E d2, E d3) | True: JAS 2026 is the newest season held (the season centred on August) | The line says "this summer" and names the months |
| T1 | Records predate 1950 (E d2) | The index begins with DJF 1950 | The line says "since the index began in 1950" |
| T4 | One storm across many states makes many declarations (I d2, I d3, E d1, E d2, E d3) | **True:** 17 of 2026's 21 were for a storm that began 21 to 23 January 2026, in 12 states (Kentucky, Louisiana, Mississippi, South Carolina and Tennessee have two each: an emergency and a major disaster). Of 2021's 12, 11 began in February 2021 | Dead. The line, if ever used, says "one storm in January 2026" |
| T6 | "American gas" is not what I pump (O d1, O d2, O d3) | True: the World Bank's US series is natural gas at Henry Hub | Dead |
| T8 | January to September flatters the solar share (I d1, I d2, E d1, E d2) | Small: for 2025, Germany 48.14% January to September against 47.21% for the whole year; the US 18.89% against 18.92% | Dead |

## What is kept

**Kept for films:**
- **U1, the home energy tax credits (q377).** It passes R4 in every draw, and all three pass-ons are outsiders'.
  - The mended line: "In tax year 2023, the newest the IRS has published, 2.6 million returns claimed the home improvement credit, about $890 each, and 1.5 million the clean energy credit, about $5,100 each: $10.1 billion together, against $5.0 billion in 2021."
  - **For Samuel's ruling:** whether the credits can still be claimed. Four readers say they ended after 2025, and the tables cannot say. If they did, the outsiders' pass-on ("ask whether we qualify") would mislead, and the post should say so.
- **U2, for the trade: the El Nino index (q365).** It stops every engineer, and it has the most pass-ons (4), all to gas and power desks.
  - The mended line: "This summer the El Nino zone of the Pacific ran 2.16 C above normal, July to September, the most for those months since the index began in 1950. The next was 1997, at 1.79."

**Dead:**
- T12, billion-dollar disasters: familiar, no pass-on, and exposure cannot be answered from the tables.
- T4, winter-storm declarations: one storm.
- T3, the UK's coal, and T11, home solar: the figures were wrong, and they are now mended.
- T6, T7 and T8.
