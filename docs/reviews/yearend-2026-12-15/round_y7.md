# Round Y7: nine readers on Part I's candidates (chain 920, session 25001, 15 December 2026, about 19:57 to 19:59 UTC)

**Setup.** The round was registered in `preregistered_y7.md` before any reader answered, and the batch is `batch7.md`. Every answer is kept word for word in `answers/y7_d<draw>_<persona>.md`. The persona prompts and their common tail are those of rounds Y1 to Y6, word for word. Every reader was a new subagent that saw nothing of the earlier rounds.

**The R4 count** gives the draws, of three, in which the outsider stopped and no reader wrote "cannot say". Whether each reader said correctly what a post means is the editor's judgment, written under "Faults" below.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q127 Christmas the quietest day of last winter | n n n | n n n | Y Y Y | 0 | none | **3** | dies (I, E) |
| T2 | control: Thanksgiving | n n n | Y Y n | Y Y Y | 3 | none | 3 | dies (I) |
| T3 | q121 the price of crude oil | Y n Y | n n n | n n n | 0 | none | 0 | dies |
| T4 | q122 Henry Hub's dearest day | Y Y Y | Y Y Y | n n n | 0 | O every draw | 0 | dies (O) |
| T5 | negative control: eleven weeks | Y n n | n n n | Y Y Y | 0 | I every draw; E every draw | 0 | dies |
| T6 | q123 gasoline at Christmas against summer | n n n | n n n | Y Y Y | 0 | none | **3** | dies (I, E) |
| T7 | q130 home energy as a share of income | Y n n | n Y Y | Y Y Y | 2 | none | **3** | dies (E d1) |
| T8 | q131, q132 coal plants and their age | Y Y Y | n n n | n n n | 1 | none | 0 | dies (E, O) |
| T9 | control: the queue | n Y n | n n n | n Y Y | 0 | O every draw | 0 | dies |
| T10 | q134 wind's share by state | n n n | n n n | Y Y Y | 0 | none | **3** | dies (I, E) |
| T11 | q135 hours over a third, wind and sun | n n n | Y Y Y | n n n | 1 | O d1, O d2 | 0 | dies (I, O) |
| T12 | q137 the US a net seller of oil | n n n | n n n | n n Y | 0 | none | 1 | dies |

No candidate survived R0. T7 came closest: six of nine stops, and the only candidate two readers would pass on, both outsiders, "to the school social worker" (O d2, O d3). Thanksgiving passed R4 in every draw but did not survive R0 this time: the investor stopped in no draw, three weeks after the holiday.

## Is the round valid?

Yes:
- Thanksgiving passed 3 of 3 draws.
- The negative control passed 0 of 3: the investor and the engineer wrote "cannot say" in every draw.
- The queue passed 0 of 3, as in Y5 and Y6: the outsider wrote "cannot say" in every draw. It is reported, not required, as registered.

## What goes forward

**T7, home energy as a share of income.**
- It passed R4 in 3 of 3 draws, with six of nine stops: the outsider every draw, the engineer twice, the investor once.
- Two readers would pass it on, both outsiders, to a school social worker.
- The engineer's point is the sharpest reading: "the richest pay only 40% more in dollars" (E d2). That is a figure of the table: $2,813 against $1,999, 41% more.
- Every reader named 2022 as old. It is the newest year the table holds, and the post says so.

**T1, Christmas the quietest day of last winter.**
- It passed R4 in 3 of 3 draws, the outsider only. No professional stopped: "holidays are the low-load days" (E d1).
- It goes forward for its day, Christmas, as Thanksgiving did: the outsider stopped every draw, and the post is about her own day.

**T6, gasoline at Christmas against the summer.**
- It passed R4 in 3 of 3 draws, the outsider only: "a small comfort for the drive to my parents" (O d2).
- Every professional called it old news. It goes forward for the holiday driver.

**T10, wind's share by state.** It passed R4 in 3 of 3 draws, the outsider only ("huh, really?", O d1). Kept as a still, a map, not a film: three candidates already take the films.

**Dead.**
- T4, Henry Hub: every professional stopped, but the outsider could not say what it means in every draw ("Henry Hub" and "million Btu").
- T11, hours over a third: the engineer stopped every draw and one would pass it on, but the outsider could not say in two draws, and every professional named the threshold effect.
- T8, coal plants: the investor stopped every draw and one would pass it on ("to our deal team"), but neither the engineer nor the outsider stopped.
- T3, crude oil: two investor stops, nothing else.
- T12, net exporter: one outsider stop.

## Faults named, each checked against the tables

| Post | Fault (who) | Checked | Done |
|---|---|---|---|
| T7 | 2022 is old by late 2026 (I d1, I d2, I d3, E d1, O d1, O d2, O d3) | True: LEAD's 2022 update is the newest the table holds | Kept; the year stays in the post and the title |
| T7 | "Richest" overstates a group at 150% of area median income and over (I d1, E d1, E d3) | True: it is the top bracket LEAD has, 35.0 million households, not the rich | **Mended:** "households at 150% of their area's median income or more"; no "richest" |
| T7 | "About $2,000" against an exact $2,813 is uneven precision (I d3) | Fair | **Mended:** $1,999 and $2,813, both as the table gives them |
| T7 | How was the share averaged? Near-zero incomes inflate a mean of shares (E d2) | The share is not a mean of shares: it is the group's summed energy cost over its summed income, each state's averages times its households (`q130`: ami_0_30_ch, ami_0_30_ih) | Kept; the key says how |
| T1 | "Typical winter day" is undefined (E d1, I d3) | It is the median of the 90 days | **Mended:** "the median winter day" |
| T6 | "Summer" is undefined (E d2, E d3) | June to August | **Mended:** "June to August" |
| T10 | California at 7% is a jab: its renewables are mostly solar (E d1, E d2, E d3, O d3) | True: California's solar is not in a wind post | **Mended:** California is left out of the post; the map shows every state |
| T10 | A share of generation is not a share of use (E d1, E d2) | True: EIA-923 counts what plants in the state make | **Mended:** "of the electricity made in Iowa" |
| T4 | 23 January was a Friday: its trade covers the weekend, so "for a day" is loose (E d1) | True: 23 January 2026 was a Friday. Around it: $8.42 on the 22nd, $30.72 on the 23rd, $25.01 on the 26th, $17.19 on the 27th, $9.34 on the 28th (`eia_fuel_spot_prices`) | Dead; if used, "a week of the January cold" |
| T8 | "40 states" counts small industrial units (E d1, E d3) | True: of the 211 plants, 32 are factory or campus plants (industrial, commercial and IPP CHP); 179 belong to utilities and independent power producers | Dead; if used, "179 coal power plants of utilities and power producers" |
| T11 | A threshold count makes a two-point rise look fivefold (I d1, I d2, E every draw) | True: the average share rose from 16.3% to 17.9% over the same hours | Dead |
| T12 | "First whole year" reads as a first ever; the US was a net exporter before 1949 (I d2) | The table begins in 2010; 1949 is not in it | Dead; if used, "the first whole year since at least 2010" |
| T12 | Netting crude and products hides crude imports (E d1, E d2, E d3) | True: crude alone was a net import of 1.7 million barrels a day (`q137`: c26) | Dead |
| T3 | The benchmark is not named (I every draw, E every draw) | WTI at Cushing | Dead; if used, "WTI" |
