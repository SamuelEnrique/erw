# Round Y69: nine readers on Part BS's candidates (chain 920, session 25001, 17 December 2026, about 05:45 UTC)

**No candidate survives R0: the engineer of draw 1 passed T1 by, and the outsider of draw 1 stopped for T1 and T6 only. Two meet the trade rule, and both are kept after their faults were checked against the tables; each fault, checked, made the finding stronger and changed its words:**
- **Y73 (T7, q1361), mended:** what American homes pay for a kilowatt-hour rose 9.6% on the year in January 2026 and 0.7% in September; over the twelve months to September they still paid 5.9% more than the twelve before, a tenth or more in 10 states and DC. Every professional stopped in every draw; six passed it on.
- **Y74 (T8, q1368), mended:** at 8 of the 20 largest grid operators, last winter's busiest day used more electricity than the summer's, against 2 of 21 in the winter of 2019 to 2020; the lower 48's busiest winter day came within 5.5% of summer's, against 14.2%. Every professional stopped in every draw; three passed it on.

**Setup.**
- The round was registered in `preregistered_y69.md` before any reader answered, with the rules of round Y28 restated. The batch is `batch69.md`.
- Every answer is kept word for word in `answers/y69_d<draw>_<persona>.md` (`runs/c920/save_y69.py`). The tally is `runs/c920/tally_y69.py` (`runs/c920/tally_y69.out`).
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q1364 gasoline dearer than a year before in every region | Y n Y | n Y n | Y Y Y | 3 | none | 3 | dies |
| T2 | control: Thanksgiving | n n n | n n n | Y Y Y | 3 | none | 3 | dies |
| T3 | q1366 Christmas Day the grid's quietest December day | n n n | n n n | n n n | 0 | none | 0 | dies |
| T4 | q1369 large utilities' customers out a full day | Y Y Y | Y Y Y | n Y Y | 0 | none | 2 | dies |
| T5 | negative control: eleven weeks | n n n | n n n | Y Y Y | 0 | every investor, every engineer, the outsiders of draws 1 and 2 | 0 | dies |
| T6 | q1371 all 48 states warmer than the 20th-century average | n n n | Y Y n | Y Y n | 0 | none | 2 | dies |
| T7 | q1361 homes' price up a tenth in a year in 4 states | Y Y Y | Y Y Y | n n n | 6 | none | 0 | dies |
| T8 | q1368 winter's busiest day over summer's | Y Y Y | Y Y Y | n n n | 3 | every outsider | 0 | dies |
| T9 | control: the queue | Y n n | n n n | Y Y Y | 0 | every outsider | 0 | dies |
| T10 | q1377 batteries the largest new plants in 8 states | Y Y Y | n Y Y | n n n | 1 | the outsider of draw 2 | 0 | dies |
| T11 | q1374 100 MW solar farms in 36 states | n n n | n n n | n n n | 0 | none | 0 | dies |
| T12 | q1376 electric cars tripled in every state | n n n | n n n | Y Y Y | 0 | none | 3 | dies |

**The round is valid.** Thanksgiving passes R4 in 3 draws of 3, and the negative control in none.

**The trade rule:** T7 (I YYY, E YYY, 6 pass-ons) and T8 (I YYY, E YYY, 3) meet it. T4 had every professional stop in every draw and no pass-on; T10 one pass-on.

**R4 alone keeps nothing:** T1 drew every outsider, and every outsider would pass it on ("to my husband, while we plan the drive"), the first candidate in many rounds to do so; T12 drew every outsider and no pass-on.

## The faults the readers named, checked

The checks are in `runs/c920/faults_y69.py` (`faults_y69.out`), with the csv module against the tables. Every figure a kept finding gives is in both routes (523 figures, 0 differ).

### T7: "one month against one month is noisy; twelve months would carry the claim" (every engineer, every investor)

Right, and the run turns the reading. The US price to homes on the same month a year before, 2026: +9.6% (January), +7.6%, +9.2%, +9.7%, +6.4%, +5.2%, +5.3%, +3.4%, +0.7% (September); in 2025 it ran from +1.9% to +7.3%. The states up a tenth on the year: 20 in January, 20, 20, 18, 12, 9, 14, 10 and 4 in September. Over the twelve months October 2025 to September 2026, weighted by what homes bought, homes paid 5.9% more than in the twelve months before (4.3% the year before), and a tenth or more in 10 states and DC (DC, Hawaii, Idaho, Maryland, Maine, New Hampshire, New York, Ohio, Pennsylvania, Virginia and Washington); they paid less in 2 (Connecticut, Nevada); Colorado and New Mexico lack months. September's +0.7% is where a year of slowing rises ended, not a flat year: the kept finding gives the run and the twelve months, and no longer reads as "prices are flat".

### T7: "nominal dollars" (two investors, one engineer)

Dollars as paid, no price index held (as Y64 and Y72); a change on the year carries little inflation.

### T7: "Hawaii's rise is oil; Connecticut's fall is a policy change" (two engineers, one investor)

The tables give no cause; the kept finding gives none.

### T7: "Ohio isn't mentioned" (every outsider)

Ohio's homes paid 19.09 cents a kilowatt-hour in September 2026 against 17.53 a year before, and 11.5% more over the twelve months, one of the 10 states. A map gives each state.

### T8: "daily energy is not the peak hour" (every engineer, two investors)

Right, and checked. In EIA-930's hourly demand, 16 of the 23 operators with a busier winter day also had a higher winter hour; ERCOT did not (its highest winter hour was 9.6% below summer's). Of the 8 large operators of the kept finding, 6 also peaked in winter by the hour (all but ERCOT and LG&E and KU). The hourly table holds hours an operator reported wrongly (round Y68), so the kept finding counts days, says "the whole day's electricity", and gives the hourly check beside.

### T8: "one cold snap drives the whole result" (every engineer, every investor)

Right that 22 of the 23 winter days fell between 22 January and 1 February 2026, and the run answers it: operators whose winter day beat the summer before, each winter from 2019 to 2020: 17, 23, 17, 28, 24, 27 and 23. Among the operators whose summer's busiest day was 100,000 MWh or more (20 or 21 a year): 2, 6, 6, 9, 10, 10 and 8. The lower 48's busiest winter day against summer's: -14.2%, -7.9%, -8.2%, -5.2%, -3.3%, +2.0% (2024 to 2025) and -5.5%. Every winter brings its cold days; what moved is how many large operators' winter days now pass their summer's.

### T8: "tiny operators count as much as TVA" (the engineer of draw 2)

Right; the kept finding counts the 20 operators whose summer's busiest day was 100,000 MWh or more.

### T8: "ERCOT's +0.8% is a rounding error" (two engineers, one investor)

Right, and by the hour ERCOT's winter was lower; the kept finding names it as the exception.

### T4: "SAIDI is a mean; 2024 against 2025 is hurricane luck" (every engineer, every investor)

Right on both counts: the minutes are each utility's total customer-minutes over its customers, and no post can say a typical customer lost a day. T4 is dead on the pass-on (none). Cleveland Electric Illuminating, in Ohio, was one of the 14 of 2024.

### T6: "starting at 2000 looks chosen" (every professional who read it)

The table as held starts in 2000; NOAA's series goes back to 1895, which the ERW does not hold. T6 is dead.

### T1: "one week against one week" (every investor, two engineers)

Checked: the US price was dearer than the same week a year before in 41 of the 50 weeks of 2026, every week from 9 March. T1 is dead for the trade; every outsider stopped and would pass it on, which R4 alone does not keep.

### T3: "it never names Winter Storm Elliott" (every engineer, one investor)

The table gives no storm names; the post gave no cause. T3 is dead.

### T10, T11, T12

Nameplate MW mixes power and energy (T10, every engineer); the database's phases decide the count (T11); multiples from small bases flatter (T12). All dead.

### T5, the negative control

"$1.01 a gallon" lost eight of nine readers, as in earlier rounds.

## Lessons for round Y70

- **Christmas travel and the pump price reach the outsider:** every outsider stopped for T1 and would pass it on; the trade did not.
- **The trade stops for a story about prices and bills, then asks for twelve months:** give the run of the change on the year, and the twelve months, not one month.
- **A season against a season needs every year:** one winter reads as one storm; the run answers it.
- **Count the large ones, and give the hour beside the day.**
- **"The average customer" for SAIDI reads as the typical one:** say "outages added up to".
- **Name the reader's state when a map is not in the post:** every outsider asked for Ohio.
