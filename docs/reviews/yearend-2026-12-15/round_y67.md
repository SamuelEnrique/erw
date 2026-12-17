# Round Y67: nine readers on Part BQ's candidates (chain 920, session 25001, 17 December 2026, about 04:55 UTC)

**T3 (the states where the average customer went without power for more than eight hours) survives R0: every reader of draw 1 stopped and none wrote "cannot say". Its faults, checked, turn it into finding H1 (q110, Part H), already kept: the batch re-found it. No new finding is kept, and no other candidate meets the trade rule.**
- T3: eight of nine readings stopped (every investor, every engineer, the outsiders of draws 1 and 2), and four passed it on (every engineer, the investor of draw 2).
- It is finding H1 re-found (q1326 = q110). H1 already has its specs (`outage_run`, `outage_map`, `outage_wo_map` in `build_specs_h.py`); `build_specs_bq.py` adds the one chart H1 lacks (`outage_average_map`, each state's average year 2015 to 2025) and checks the round's new facts. The next finding is still Y69.
- T11 (batteries of 1 GW in service) had every investor and two engineers stop, but one pass-on; T8 (solar over coal by country) and T7 (power CO2 below 2005) had every engineer stop but the investor in one draw or none; T4 the same. None is kept.

**Setup.**
- The round was registered in `preregistered_y67.md` before any reader answered, with the rules of round Y28 restated. The batch is `batch67.md`.
- Every answer is kept word for word in `answers/y67_d<draw>_<persona>.md` (`runs/c920/save_y67.py`). The tally is `runs/c920/tally_y67.py` (`runs/c920/tally_y67.out`).
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q1325 homes' energy per person below 2004 | n n n | n Y Y | n n n | 0 | none | 0 | dies |
| T2 | control: Thanksgiving | Y Y Y | Y n n | Y Y Y | 4 | none | 3 | survives |
| T3 | q1326 customers out over eight hours | Y Y Y | Y Y Y | Y Y n | 4 | none | 2 | survives |
| T4 | q1329 wind and solar over half | Y n n | Y Y Y | n n n | 0 | none | 0 | dies |
| T5 | negative control: eleven weeks | n Y Y | Y n n | Y Y Y | 3 | every investor, every engineer | 0 | dies |
| T6 | q1336 1,000 public charging locations | n n n | n n n | n n n | 0 | none | 0 | dies |
| T7 | q1330 power CO2 below 2005 | n n n | Y Y Y | n n n | 0 | none | 0 | dies |
| T8 | q1337 solar over coal, by country | n Y n | Y Y Y | n n n | 0 | none | 0 | dies |
| T9 | control: the queue | Y Y Y | n n n | Y Y Y | 2 | every outsider | 0 | dies |
| T10 | q1338 under half with electricity, by country | n n n | n n Y | n Y n | 0 | none | 1 | dies |
| T11 | q1331 batteries of 1 GW in service | Y Y Y | Y n Y | n n n | 1 | every outsider | 0 | dies |
| T12 | q1321 low-income homes' energy over a tenth of income | n n n | n n Y | Y Y Y | 0 | none | 3 | dies |

**The round is valid.** Thanksgiving passes R4 in 3 draws of 3, and the negative control in none.

T12 drew every outsider (R4 in 3 draws) and one engineer, and no pass-on; R4 alone keeps nothing.

## The faults the readers named, checked

The checks are in `runs/c920/faults_y67.py` (`faults_y67.out`), against `answersBQ.json` and the tables. Both routes now carry the run of every year (500 figures, 0 differ).

### T3: "two single years with major events counted measure storm luck" (every investor, every engineer)

Right, and it turns the post round. With major event days counted, the average customer was out 3.5 hours in 2015, 4.5, 8.4, 5.8, 4.9, 7.6, 7.9, 5.6, 6.1, 11.0 in 2024 and 4.5 in 2025; the states over eight hours ran 4, 4, 11, 11, 5, 14, 12, 10, 13, 19 and 6. 2025 was one of the calmest years of the eleven, and 2024 the worst. Leaving major event days out, the average stayed between 1.9 and 2.2 hours in every year. The batch read two end years as a rise; the kept finding is the run: everyday outages held steady, and the storms decide the year.

### T3: "the customers counted grew from 114 to 131 million, so the two years are not alike" (every investor, every engineer)

Partly right. Over the 528 utilities that reported under the IEEE standard in both 2015 and 2025, the average went from 3.4 hours to 4.4, and the states over eight hours from 4 to 7 (Alaska, Arkansas, Michigan, Missouri, Mississippi, Virginia and West Virginia in 2025); their customers grew from 105.8 million to 118.8 million. The kept finding gives the run for all utilities reporting each year and says how many customers each year counts.

### T3: "I want the trend with and without major event days" (the engineer of draw 3)

Given above; the kept finding draws both.

### T3: "Ohio isn't named" (every outsider)

A map gives each state. Ohio's customers were out 2.8 hours in 2015, 8.5 in 2024 and 3.4 in 2025. West Virginia's were out more than eight hours in every year from 2015 to 2025 (10.1 to 19.4), the only state that was.

### T10: "52 minus 40 is not 15" (the investor of draw 3)

Right that the page did not add up: of the 52 countries under half in 2000, 40 crossed and 12 are still under; the other 3 of 2024's 15 (Guinea-Bissau, Liberia and South Sudan) have no figure for 2000. The batch named them only in its source line. T10 is dead.

### T8: "counting countries flatters solar: Norway, Sweden, Singapore burn almost no coal" (every investor, every engineer)

Right: Austria and Belgium made 0.02 TWh from coal in 2024, Norway 0.01. The worldwide totals the post gave beside (coal 10,387 TWh, solar 2,090) are what the professionals read. T8 is dead.

### T7: "Idaho's +159% is on a tiny base; states that import power look cleaner" (every engineer, every investor)

Right on both counts; the post gave a state's own plants. T7 is dead.

### T11: "nameplate power, no hours of storage" (every engineer)

Right; the table holds each battery's MWh, and a later post could give both. Every outsider wrote "cannot say" for GW and MW. T11 is dead.

### T12: "a 2018 to 2022 survey with modelled costs, labelled 2022" (every investor, every engineer)

Right: DOE labels the data 2022, and the post said how it was built, but led with "2022". T12 is dead for the trade; it drew every outsider ("families at my school"), none of whom passed it on.

### T1: "trillion Btu means nothing" (every outsider); "a mild 2024 flatters the fall" (every professional)

Both right. T1 is dead.

### T3 re-found H1: why the repeat check missed it

q110 (Part H) asked hours without power state by state from the same table, and was kept as H1 with the run and the maps. Part BQ's repeat check counted earlier questions by table name in `runs/c920/all_q_titles.txt`, and the titles of Parts A to Z carry no table name; the subject-word check did not include "without power". The kept facts the round adds to H1: the 528 utilities of both end years (3.4 and 4.4 hours; 4 and 7 states), the states over eight hours each year (4 to 19), West Virginia over eight hours in every year, Ohio's 2.8, 8.5 and 3.4 hours.

## Lessons for round Y68

- **Give the run, not two end years, for anything the weather moves:** every professional asked for it on T3, and the run reverses the batch's reading.
- **A count's parts must add up on the page, every part named:** T10's 52, 40 and 15 did not without its source line (round Y66's lesson, missed again).
- **A count of countries needs a floor:** a country that burns 0.01 TWh of coal counts the same as China.
- **Say a survey's years as its years:** "2018 to 2022", not "2022".
- **Outages, and money at home, reach the outsider; totals in Btu, GW or TWh do not.**
- **Check repeats by subject words in every part, and against candidates.md's kept findings:** the early titles carry no table name, and H1 was re-found.
- **Check a variable's span, not only a table's:** four of Part BQ's twenty were refused on a variable that ends in 2019 or is not held.
