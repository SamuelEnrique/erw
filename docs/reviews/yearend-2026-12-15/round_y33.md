# Round Y33: nine readers on Part AI's candidates (chain 920, session 25001, 16 December 2026, about 12:46 UTC)

**One is kept, for the trade: T3 (q650, Texas's evening price against midday's), with its measure changed after the faults were checked.**
- Every investor and every engineer stopped in every draw, and three would pass it on (every pass-on came from an investor: "to our storage deal team").
- The readers' main fault holds: the dollar gap is not new (2022 was as wide), and dollars across years with different gas prices blur it. The table answers the fault better than the post did. As a ratio, the evening's median price over midday's was within 4% of even in every year from 2015 to 2020, and has widened each year since 2023: 26%, 45%, 61% and 68% above midday. The ratio takes out the price level, and it holds over the same days of each year and at four of ERCOT's five hubs. The kept finding is the ratio. The readers saw the dollar version.

**Setup.**
- The round was registered in `preregistered_y33.md` (12:43 UTC) before any reader answered. The batch is `batch33.md`.
- Every answer is kept word for word in `answers/y33_d<draw>_<persona>.md`, copied from the session's own record by `runs/c920/save_y33.py`.
- The persona prompts are those of round Y32, with `batch32.md` changed to `batch33.md` (`runs/c920/y33_<persona>.txt`).
- The tally is `runs/c920/tally_y33.py`, and its output is `runs/c920/tally_y33.out`.
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q653 Austria a net exporter | n n n | n n n | n n n | 0 | none | 0 | dies |
| T2 | control: Thanksgiving | Y Y Y | n n Y | Y Y Y | 4 | none | 3 | dies |
| T3 | q650 Texas's evening against midday | Y Y Y | Y Y Y | n n n | 3 | every outsider | 0 | dies |
| T4 | q642 last winter's gas withdrawal | n n n | n n n | n n n | 0 | none | 0 | dies |
| T5 | negative control: eleven weeks | n n Y | n n n | Y Y Y | 3 | every investor, every engineer | 0 | dies |
| T6 | q651 Canada's industry's own power | n n n | n n n | n n n | 0 | none | 0 | dies |
| T7 | q644 Texas's batteries' winter morning | n Y Y | Y Y Y | n n n | 1 | every outsider | 0 | dies |
| T8 | q656 France's reactors | n n n | n n n | n n n | 0 | none | 0 | dies |
| T9 | control: the queue | Y Y Y | n n n | Y Y Y | 0 | none | 3 | dies |
| T10 | q647 California's solar forecast in winter | n n n | n n Y | n n n | 0 | none | 0 | dies |
| T11 | q654 German industry's electricity | n Y Y | n n n | n n n | 0 | none | 0 | dies |
| T12 | q657 the UK's solar by region | n n n | n n n | n n n | 0 | the outsiders of draws 1 and 2 | 0 | dies |

## Is the round valid?

Yes:
- Thanksgiving passed 3 of 3 R4 draws.
- The negative control passed 0 of 3: every investor and every engineer wrote "cannot say" ("is $1.01 the price or the fall?").
- The queue passed 3 of 3 R4 draws. It is reported, not required.

## Faults named, each checked against the tables

The checks are `runs/c920/faults_y33.py` and its output `runs/c920/faults_y33.out`; the precheck's output is `runs/c920/precheck_y33.out`.

| Post | Fault (who) | Checked | Done |
|---|---|---|---|
| T3 | "Now" suggests it is new or widening, but 2022 was as wide (I d1, I d2, I d3, E d1, E d3) | True in dollars: $13.68 in 2022, $5.68 in 2023, $8.28 in 2024, $13.65 in 2025, $13.80 in 2026. As a ratio of the two medians it is wider every year from 2023: 1.26, 1.45, 1.61, 1.68 (2022 1.30) | The finding is now the ratio |
| T3 | Nominal dollars across years of different gas prices (E d1) | True: the medians of 2022 ($59.50 and $45.82) are twice those of 2024. A ratio takes the level out | The ratio (above) |
| T3 | 2023 and 2024 left out; 2021 left out (E d1, E d2) | 2021: $2.98 (ratio 1.10). The chart draws every year | Every year from 2015 drawn |
| T3 | "Typical" is undefined; a median hides the spikes batteries earn on (I d1, I d2, E d2, E d3) | True: each figure is the median of the year's 15-minute real-time prices at ERCOT's hub average, by Central clock hour (midday from noon to 4 pm, evening from 4 to 9 pm). The table holds the means too; spikes are not this finding | "Median" said; spikes named as left out |
| T3 | 2026 is partial | Held to 14 December (the last interval 15 December 05:45 UTC). Over the same days of each year the ratio is 1.27 (2022), 1.24, 1.44, 1.62 and 1.68 (2026) | Holds |
| T3 | (not named; checked) Does one hub carry it? | 2026 against 2025, by hub: North 1.71 against 1.57, South 1.72 against 1.71, West 2.14 against 1.91, hub average 1.67 against 1.64; Houston 1.40 against 1.48 (lower). Every hub was 0.97 to 1.06 from 2015 to 2020 | "At four of five hubs" said |
| T7 | The fleet grew between February and summer (E d1, E d2, E d3) | True: 323 resources in February 2026 and 339 in August; the summed high limit at the median hour went from 14,925 MW to 18,362 MW (+23%) | The summer peak's size is confounded; the morning shape is not (the morning was smaller in summer with the larger fleet). Dead (one pass-on) |
| T7 | One February is thin for "winter" (I d1, I d2, I d3, E d1, E d2) | True: the table begins on 1 February 2026 | Dead |
| T10 | A share of the smaller winter output overstates the miss (E d1, E d2, E d3) | True: the miss in energy was larger in summer: 1.41 TWh (summer 2025) and 1.80 TWh (summer 2026) against 1.07 TWh (last winter) | Dead; "furthest off in winter" would need "as a share" |
| T10 | Whose forecast is it? (I d2, E d1, E d3) | CAISO's day-ahead forecast at its three trading hubs (the table) | Dead (one stop) |
| T6 | "For itself" is wrong: Alberta's industrial cogeneration sells into the pool (E d1, E d2, E d3, I d1) | True of the words: StatCan's class "industries" is producers whose main business is not electricity. The table says nothing of own use | Dead (no stop); the words were wrong |
| T6 | The table does not say oil sands (I d1, E d3 assumed it) | Left out of the post, as registered | Dead |
| T1 | "Over fifty years" is where the record begins; one wet year (E d1, E d2, I d3) | True: 1970 is the first year held; 2023 was a net export of 0.07 TWh | Dead |
| T4, T8, T11 | Old news: last winter, 2024 (I, E, every draw) | True: the newest week of gas held is 16 October 2026; Eurostat's newest year is 2024 | Dead |

## What is kept

- **T3, q650, for the trade (Y15):**
  - The sentence: in Texas, power in the evening now costs two thirds more than at midday; until 2020 the two cost the same.
  - The number: 68%. In 2026 to 14 December the median real-time price from 4 to 9 pm was $33.97 a MWh against $20.17 from noon to 4 pm. In every year from 2015 to 2020 the two were within 4%. Since 2023 the gap has widened every year (26%, 45%, 61%, 68%).
  - Source: ERCOT real-time settlement point prices (NP6-905-CD and NP6-785-ER), ERCOT's hub average, by Central clock hour, via ERW's peak premium method.

**Dead:** T1, T4, T6, T7, T8, T10, T11 and T12.

## For Samuel's eye

- **The kept finding is not the sentence the readers read.** They stopped for the dollar gap and faulted its "now". The ratio answers the fault, but no reader saw it. A later round can test it if Samuel wants.
- T7 (the batteries' winter morning) drew every engineer and two investors but only one pass-on. With a second winter month (February 2027) it could be asked again.
