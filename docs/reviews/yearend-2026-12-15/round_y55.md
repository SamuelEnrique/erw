# Round Y55: nine readers on Part BE's candidates (chain 920, session 25001, 17 December 2026, about 00:21 UTC)

**No candidate survives R0, and none meets the trade rule. Nothing is kept.**
- **Closest, T6 (America's energy jobs):** every engineer stopped and two investors, so every professional stopped in at least two draws; but one reader would pass it on (an engineer, to a colleague on lineworker hiring). Six professionals named the same fault, a true one (below).
- **T8 (the batteries added):** every investor stopped and passed it on (to a storage deal team, for the names), but one engineer stopped. Every outsider "cannot say" (MW).
- **T1 (the warm autumn on the grids):** every engineer stopped and no one else; no one passed it on. Four readers called eight years a short record.

**Setup.**
- The round was registered in `preregistered_y55.md` before any reader answered. The batch is `batch55.md`.
- Every answer is kept word for word in `answers/y55_d<draw>_<persona>.md` (`runs/c920/save_y55.py`). The tally is `runs/c920/tally_y55.py` (`runs/c920/tally_y55.out`).
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q1082 the warm autumn on the grids | n n n | Y Y Y | n n n | 0 | none | 0 | dies |
| T2 | control: Thanksgiving | Y Y Y | n n n | Y Y Y | 5 | none | 3 | dies |
| T3 | q1085 the refineries' crude run | Y n n | n n n | n n n | 0 | none | 0 | dies |
| T4 | q1097 Britain's own gas | n n n | n n n | n n n | 0 | the outsider of draw 2 | 0 | dies |
| T5 | negative control: eleven weeks | Y n Y | Y n n | Y Y Y | 2 | every investor, every engineer | 0 | dies |
| T6 | q1100 America's energy jobs | Y Y n | Y Y Y | n n n | 1 | none | 0 | dies |
| T7 | q1089 New Mexico's federal gas | n n n | Y n n | n n n | 0 | every outsider | 0 | dies |
| T8 | q1087 the batteries added | Y Y Y | n Y n | n n n | 3 | every outsider | 0 | dies |
| T9 | control: the queue | Y Y Y | n n n | Y Y Y | 2 | none | 3 | dies |
| T10 | q1096 Britain's offshore wind | n n n | Y n n | n n n | 0 | none | 0 | dies |
| T11 | q1099 Quebec's capacity | n n n | n n n | n n n | 0 | none | 0 | dies |
| T12 | q1095 Austria's solar | n n n | n n n | n n n | 0 | none | 0 | dies |

**The round is valid.** Thanksgiving passes R4 in 3 draws of 3, and the negative control in none.

## The faults the readers named, checked

All checks are in `runs/c920/faults_y55.py` and `faults_y55.out`.

### T6: "counting motor vehicle jobs as energy jobs makes the headline decline mostly a car-industry story" (all six professionals)

Right. The report's six national sectors include motor vehicles and their parts, and they lost 50,308 of the 86,277 jobs, 58.3% of the fall. Without them America's energy jobs fell from 5,833,571 to 5,797,602, 0.62%. The post named the sector's loss but led with the total. All six also took transmission and distribution's gain (+25,971) as what mattered to them.

### T8: "2.3 GW in a quarter looks low against the build pace; perhaps a reporting lag" (five professionals); "'as the ERW totals them' is unexplained" (three)

- **The pace cannot be checked from this table:** `storage_owners_monthly` holds August, September and October 2026 only (54,488.9, 56,120.7 and 56,772.2 MW: +1,631.8 in September, +651.5 in October). The doubt is fair; the table cannot answer it.
- **Right on the wording:** "as the ERW totals them" names the ERW's own table, which means nothing to a reader. The source line should name EIA's form and say "operating batteries, by the company that reports them".
- Two engineers said the company ranking mixes building with transfers. The post said so for IPX Power USA; it is why the post gave the 100 MW new beside the 1,292.

### T1: "eight years is a short record for 'warmest'" (four readers); "area-averaged station temperatures are not population-weighted" (one engineer); "1 September to 5 November is an odd window" (three)

- **Right on the record:** the table begins in 2019, and the post said "of the eight years held". Eight years cannot carry "warmest" for a stranger.
- **Wrong about the table, right about the post's words.** The ERW's grid temperature is weighted: five NOAA airport stations a grid, each weighted by its metro area's 2020 population (`noaa_grid_weather_stations`: LaGuardia 0.7763 of New York's, Dallas-Fort Worth 0.3726 of Texas's). The post said "averaged by day over each grid's area", which is not what the table does. The fault is the post's.
- **The window** was the newest day the table held less a margin, as the question said; the table now runs to 6 December.

### T3: "4,000 barrels a day below 2018 is a tie, so 'second most' overstates" (one engineer); "the same crude at higher use means capacity shrank" (three readers)

- **Right on the tie:** 16,818 against 16,822 thousand barrels a day is 0.02%. The post should have said "level with 2018, the most since".
- **Right on capacity:** EIA's weekly operable capacity in the same weeks was 18,599 thousand barrels a day in 2018 and 18,032 in 2026, 3.0% less; EIA's annual count on 1 January, 18,598 and 18,160. The post gave the two utilisations and left the reader to infer it.
- One investor called the window two months old in December: the weekly table runs later, and the post chose a fixed span.

### T4: "64% comes from a low-demand spring quarter and flatters Britain's self-sufficiency" (four professionals)

Right. Britain's own gas covered 64.0% of demand from April to June 2026, but 34.9% from January to March, and 48.8% over the whole of 2025 (50.0% in 2024). A quarter's share is not a year's, and the post did not say so.

### T12: "January to July flatters solar's share against a whole year" (four professionals)

Right. Solar was 16.3% of Austria's use from January to July 2025 and 14.7% over the whole of 2025. The post gave the January to July share without saying it is the sunnier part of the year.

### Others

- **T10:** six readers said the record came from the wind, not new farms (capacity flat), and five called "24.4 times 2010" padding. Both are fair; the post gave capacity beside output and named no cause, but its comparison with 2010 added nothing.
- **T7:** every outsider "cannot say" (trillion cubic feet, federal land). One engineer said ONRR's volumes are reported for royalties, not measured production: true, the table is ONRR's reported production.
- **T11:** one engineer said capacity says nothing of the energy made or sold. True; the table holds capacity alone.
- **T5 and T9 (controls):** the same faults as in every round since Y8 ($1.01 read as the price; the divorce line).

## What it teaches

- **A total that includes a sector the reader does not count as energy** (motor vehicles) leads with that sector: give the total without it, or lead with the part that moved (T6).
- **A quarter's or part year's share** of a seasonal thing (gas demand, solar) is given beside the whole year's (T4, T12).
- **A rank within 0.1%** is a tie: say "level with" (T3).
- **Describe the table's measure as its method says** (weighted, by what), not in words of one's own (T1).
- **The source line names the publisher's form**, not the ERW's table, when the table is the ERW's sum (T8).

## Not kept

Nothing from round Y55. Part BE's dead are listed in `candidates.md`.
