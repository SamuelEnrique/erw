# Round Y30: nine readers on Part AF's candidates (chain 920, session 25001, 16 December 2026, about 11:12 UTC)

**Nothing is kept.** No candidate survives R0, and none passes the rule for the trade. The nearest is T11, Texas's wind lull (q600): every investor and every engineer stopped in every draw, but no reader would pass it on.

**No candidate survives R0.** In draw 1 the outsider stopped for no candidate.

**Setup.**
- The round was registered in `preregistered_y30.md` before any reader answered. The batch is `batch30.md`.
- Every answer is kept word for word in `answers/y30_d<draw>_<persona>.md`, copied from the session's own record by `runs/c920/save_y30.py`.
- The persona prompts are those of round Y29, with `batch29.md` changed to `batch30.md` (`runs/c920/y30_<persona>.txt`).
- The tally is `runs/c920/tally_y30.py`, and its output is `runs/c920/tally_y30.out`.
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q581 Britain's gas in winter | n n n | n n n | n n n | 0 | the outsider of draw 3 | 0 | dies |
| T2 | control: Thanksgiving | n Y Y | Y Y Y | Y Y Y | 6 | none | 3 | dies (I) |
| T3 | q583 the EU's hard coal in winter | n n n | n n n | n n n | 0 | the outsider of draw 3 | 0 | dies |
| T4 | q593 Botswana's own electricity | n n n | n n n | n n n | 0 | the outsider of draw 3 | 0 | dies |
| T5 | negative control: eleven weeks | n Y Y | n n Y | Y Y Y | 2 | every investor, every engineer | 0 | dies |
| T6 | q594 Britain's grid batteries | Y Y Y | n n n | n n n | 0 | the outsiders of draws 2 and 3 | 0 | dies |
| T7 | q595 Germany's new solar | n n n | n n n | n n n | 0 | the outsider of draw 3 | 0 | dies |
| T8 | q590 southeast Europe's December sun | n n n | n n n | n n n | 0 | the outsider of draw 3 | 0 | dies |
| T9 | control: the queue | Y Y Y | n n n | Y Y Y | 2 | the outsider of draw 1 | 2 | dies |
| T10 | q588 the Faroe Islands' wind and water | n n n | n n Y | n n n | 0 | the outsider of draw 3 | 0 | dies |
| T11 | q600 Texas's wind lull | Y Y Y | Y Y Y | n n n | 0 | the outsider of draw 3 | 0 | dies |
| T12 | q582 the EU's gas imports, winter and summer | n n n | Y n Y | n n n | 0 | the outsider of draw 3 | 0 | dies |

The outsider of draw 3 wrote "cannot say" on all nine candidates ("TWh", "GW", "MW", places not followed).

## Is the round valid?

Yes:
- Thanksgiving passed 3 of 3 R4 draws.
- The negative control passed 0 of 3: the outsider stopped in every draw, but every investor and every engineer wrote "cannot say" ("is $1.01 the price or the fall?").
- The queue passed 2 of 3 R4 draws (the outsider of draw 1 wrote "cannot say"). It is reported, not required.

## Faults named, each checked against the tables

The checks are `runs/c920/faults_y30.py` (csv module only) and its output `runs/c920/faults_y30.out`; the precheck's output is `runs/c920/precheck_y30.out`.

| Post | Fault (who) | Checked | Done |
|---|---|---|---|
| T11 | The line moves with each year's peak (E d1) | The longest runs hold under one fixed line: below 2,627 MW (2023's tenth) they are 24, 33 and 17 hours; below 2,826 MW (2025's tenth), 24, 33 and 18 | Dead (no pass-on) |
| T11 | "Went quiet" overstates: under a tenth is still a few GW (I d1, I d2, I d3, E d2, E d3) | In the 33 hours of November 2024 output ran from 530 to 2,547 MW, a mean of 1,489 MW, against a year's highest hour of 27,667 MW | Dead; the words would need "fell below a tenth" |
| T11 | 2024 leads in late 2026; 2026 is left out (I d2, I d3, E d1, E d2) | True: ERCOT's public list keeps the yearly workbooks of 2023 to 2025 only; 2026 is not held | Dead |
| T6 | MW without MWh: pumped storage holds far more energy (I d1, I d2, I d3, E d1, E d2, E d3) | The table holds power capacity, energy in and energy out, not the energy a store holds. In 2025 grid batteries gave out 2,274 GWh, pumped storage 1,437 | Dead (no engineer stopped) |
| T7 | Poland ahead of Spain and Italy is odd; the source's method (E d1, E d2, E d3) | Eurostat's own line: Poland 6.64 GW, Spain 6.24, Italy 6.09. Eurostat's two lines beside it differ: on the AC line Poland gained 7.73 GW, on the DC line (panel ratings) 5.29, behind Italy (6.68) and France (6.13) | Dead; for Samuel's eye |
| T7 | Other trackers put the EU's 2024 total above 59 GW (I d3) | Eurostat's EU27 line: 59.1 GW of net capacity held (new less retired) | Dead |
| T8 | A share also moves with winter demand (E d1) | True: load rose from 14,304 GWh in June 2025 to 17,243 in December while solar fell from 3,420 to 1,125 GWh | Dead |
| T8 | "Shortest days" dresses up a monthly figure (E d2, E d3) | True of the words: the figure is the whole of December | Dead |
| T10 | "Make less" reads as a fall in output; only the share fell (I d1, E d2) | True: wind and water made 189 GWh in 2015 and 250 GWh in 2025; fuel-burning plants doubled, 126 to 250 GWh | Dead |
| T10 | Two single years; a dry year for hydro (E d3) | 2015 was a high year (60%; 51% in 2014, 55% in 2024), as registered | Dead |
| T4 | "Now" rests on six months (I d1, I d2, I d3, E d1, E d2, E d3) | True: January to June 2026, 82%; the months run from 74% to 91%, and the whole of 2017 was 80% | Dead |
| T12 | The largest winter month against the summer's mean (I d1, I d2, E d3) | July 2025 (305 TWh) was above December 2025 (294 TWh); against the summer's months one by one the claim holds the more | Dead |
| T3 | The base is the first winter held, a convenience (E d1) | The early winters were 61.3, 56.5 and 55.2 million tonnes; against any of them last winter's 28.1 is about half | Dead |
| T3 | Hard coal includes coking coal for steel (E d2) | True: coke ovens took 7.9 of last winter's 28.1 million tonnes, power and heat plants 13.0 | Dead |

## What is kept

Nothing.

**Dead:** T1, T3, T4, T6, T7, T8, T10, T11 and T12.

## For Samuel's eye

- **No candidate stopped the outsider in any draw.** The outsiders read most candidates rightly and scrolled on as far from their life (Britain, Europe, Botswana, the Faroe Islands); units lost them on T6 and, in draw 3, on every candidate.
- **The professionals stopped for one thing only: T11, a wind lull longer than a day,** for what it says of batteries that run four hours. No one would pass it on: the year (2024, the newest held) read as stale in late 2026.
- **Eurostat ranks Poland ahead of Spain and Italy** on its own line for 2024; on its DC line (panel ratings) Italy is second. Every engineer doubted the order.
