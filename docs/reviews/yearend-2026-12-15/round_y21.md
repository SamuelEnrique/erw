# Round Y21: nine readers on Part W's candidates (chain 920, session 25001, 16 December 2026, about 05:20 UTC)

**No fault of ours was named this round.** Two faults were found before the batch was sent, and both were mended then (`preregistered_y21.md`: T11's "eight of ten" and T3's eight structures without a district). The words were checked as well as the figures (`runs/c920/check_batch21.py`, 22 checks).

**One word in the trade line was ours and is not in the table, though no reader caught it:** T7's "Companies". Berkeley Lab's table names no buyer (no buyer column is held), and three professionals took it to mean corporate buyers. The kept line below says "buyers".

**Setup.**
- The round was registered in `preregistered_y21.md` before any reader answered. The batch is `batch21.md`.
- Every answer is kept word for word in `answers/y21_d<draw>_<persona>.md`, copied from the session's own record by `runs/c920/save_y21.py`.
- The persona prompts are those of round Y20 with `batch20.md` changed to `batch21.md` (`runs/c920/y21_<persona>.txt`).
- The tally is `runs/c920/tally_y21.py`, and its output is `runs/c920/tally_y21.out`.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q417 the fuel's energy turned into power | n n n | n n n | n n n | 0 | none | 0 | dies |
| T2 | control: Thanksgiving | Y Y Y | Y n Y | Y Y Y | 6 | none | 3 | survives |
| T3 | q413 Gulf platforms | n Y Y | Y Y Y | n n n | 0 | none | 0 | dies (I, O) |
| T4 | q407 oil by train | n n n | n n n | n n n | 0 | O d1 | 0 | dies |
| T5 | negative control: eleven weeks | Y Y n | Y n Y | Y Y Y | 2 | every investor, every engineer | 0 | dies |
| T6 | q419 Brazil's water | n n n | n n n | n n n | 0 | none | 0 | dies |
| T7 | q415 contract prices | Y Y Y | Y Y Y | n n n | **4** | every outsider | 0 | dies (O) |
| T8 | q416 utilities' output | Y Y n | n Y Y | n n n | 0 | O d1 | 0 | dies |
| T9 | control: the queue | Y n n | Y n n | Y Y Y | 0 | O d2 | 2 | survives |
| T10 | q401 reservoirs above Lake Powell | n n n | Y Y n | n n n | 0 | none | 0 | dies |
| T11 | q410 the largest emitter | n n n | n n n | Y n Y | 0 | none | 2 | dies |
| T12 | q414 toxic releases | n n n | n n n | Y Y Y | 0 | none | **3** | dies |

**No candidate survives R0.** The nearest:
- **T7, solar and wind contract prices, for the trade.** Every professional stopped, in every draw, and four would pass it on: "to our renewables deal team, for the 'back to 2015 levels' point" (I d2), "to a colleague in resource procurement, with a caveat" (E d2), "to a colleague working on procurement" (E d1), "to a colleague in procurement or resource planning" (E d3). Every outsider wrote "cannot say" ("long contracts" and "a megawatt-hour").
- **T12, toxic releases.** It passes R4 in every draw on the outsiders' stops alone, but no reader would pass it on, and every professional scrolled past: "coal retirements again under another name" (E d3). The tables do not bear that out (below).
- **T3, Gulf platforms.** Five of six professionals stopped, but no reader would pass it on, and four said a count of structures is not output.

## Is the round valid?

Yes:
- Thanksgiving passed 3 of 3 draws: the outsider stopped in every draw, and no reader wrote "cannot say".
- The negative control passed 0 of 3: the investor and the engineer wrote "cannot say" in every draw.
- The queue passed 2 of 3 (O d2 wrote "cannot say"). It is reported, not required.

## Faults named, each checked against the tables

The checks are `runs/c920/faults_y21.py` (csv module only) and its output `runs/c920/faults_y21.out`, with two short reads of the same tables written into the window's log.

| Post | Fault (who) | Checked | Done |
|---|---|---|---|
| T7 | "Companies" suggests corporate buyers; the sample is mostly utilities (I d1, I d2, I d3, E d1, E d2, E d3) | **The word is ours:** the table names no buyer, so neither reading can be checked | The kept line says "buyers" |
| T7 | Five wind contracts prove nothing (I d1, I d2, I d3, E d1, E d2, O d2) | True: 5 wind contracts signed in 2024 (1,055 MW), against 12 to 36 a year from 2013 to 2023 | The kept line is solar only |
| T7 | 2021 may be an unusually low year (E d3; E d2 "measuring from the low") | Not borne out: solar averaged $25.2 in 2019, $26.4 in 2020 and $23.2 in 2021, the bottom of a fall from $96.4 in 2012 | The line gives 2015 beside 2021 |
| T7 | The newest contracts are old (I d1) | Partly true, and the batch did not say it: the newest year held is 2025, with 5 solar contracts averaging $37.1; 2024 is the newest year with more than a handful (24) | The kept line names 2025's five |
| T12 | The drop is mostly coal plants closing (I d1, I d2, I d3, E d1, E d2, E d3; O d1, O d2, O d3 ask it) | **Mostly not:** the 346 plants that reported in both 2015 and 2023 released 337.0 million lb in 2015 and 187.8 million in 2023, -44%. Of the fall of 238 million lb, about 149 million came from plants still reporting | Dead (no pass-on); the check is for any later post |
| T12 | "Released" is mostly coal ash put into landfills and ponds on site (E d2, E d3) | Partly checked: 162.3 of 194.6 million lb in 2023 (83%) are on-site releases, which in TRI include air, water and land; the table does not split them. Barium compounds are 92.5 million lb (two rows of chemical names), 48% | Dead |
| T8 | One month, mostly weather (I d1, I d2, I d3, E d1, E d2, E d3) | **True:** utilities' output against the same month of 2025 was -1.6% to +2.2% from January to July 2026; the rise is August (+6.4%) and September (+8.7%) | Dead |
| T10 | The data are two months old, and the post does not tie them to Lake Powell or hydropower (I d2, I d3, E d2, E d3) | True: the newest day held is 22 October 2026. **The words undersold it:** on 22 October, Blue Mesa held less than on that day in any of the 57 other years held (1969 to 2025); Flaming Gorge less than in any year since 1977 | Dead in this form; the stronger line is offered for a later round (below) |
| T3 | A count of structures is not output; deepwater output holds up (I d1, I d2, I d3, E d1, E d3) | Partly checked: of the 1,312 standing, 666 are marked as producing and 1,011 stand in under 200 feet of water. Output is not in this table | Dead |
| T3 | "Platforms" counts caissons and well protectors (E d2) | True that BOEM's file is of every structure; 637 of the 1,312 are marked as not producing | Dead |
| T1 | A fleet average hides new combined cycles (I d1, E d1, E d3); "America's power plants" leaves out wind and solar (I d3) | True: the table gives one heat rate for each fuel a year, not for each plant type; wind, solar and hydro have none | Dead |
| T11 | 2023 is old for a post in late 2026 (I d2, E d3) | True: 2023 is the newest year held | Dead |
| T4 | Canadian crude by rail is left out (I d1, I d2, E d3) | True, and the post said so | Dead |

## What is kept

- **W1, for the trade: solar contract prices (q415).** Four pass-ons, all professionals, to deal teams and procurement colleagues. The mended line: "Solar power sold on long contracts costs buyers more than twice what it did in 2021. Contracts signed in 2024 averaged $53 a megawatt-hour in 2024 dollars, against $23 in 2021, after a fall from $96 in 2012, and close to the $51 of 2015. (Berkeley Lab's sample: 24 contracts of 2024; the 5 of 2025 so far averaged $37.)" Two charts: the average by year signed, 2012 to 2024 (a run), and 2012, 2015, 2021 and 2024 (bars).

**Offered for a later round, not kept:** T10 with the stronger words: "On 22 October the Blue Mesa reservoir, on the upper Colorado River system, held 140 thousand acre-feet of water, less than on that day in any year since 1969, the first year held." The tables give no description of the reservoir beyond its name and river system, so the line gives none.

**Dead:** T1, T3, T4, T6, T8, T10 in this form, T11, T12.
