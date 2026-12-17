# Round Y62: nine readers on Part BL's candidates (chain 920, session 25001, 17 December 2026, about 03:10 UTC)

**T1 (what cut power in 2025) survives R0 and is kept for every reader, after its faults were checked. T4 (the utility whose sales to businesses grew most) meets the trade rule and is kept for the trade.**
- T1: every reader of every draw stopped; one passed it on (the engineer of draw 3). The attack figure is what stopped most of them, so the kept finding names the three reports it rests on and drops the comparison with 2016 (below).
- T4: every investor and every engineer stopped in all three draws, and six of them passed it on; no outsider stopped.
- They are findings Y60 (q1228) and Y61 (q1224).

**Setup.**
- The round was registered in `preregistered_y62.md` before any reader answered. The batch is `batch62.md`.
- The rules are those of round Y29, unchanged and written out in `preregistered_y60.md` (R0, R4, the valid round, the trade rule, "R4 alone keeps nothing"). `preregistered_y61.md` and `preregistered_y62.md` did not restate them; they apply as written there.
- Every answer is kept word for word in `answers/y62_d<draw>_<persona>.md` (`runs/c920/save_y62.py`). The tally is `runs/c920/tally_y62.py` (`runs/c920/tally_y62.out`).
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q1228 what cut power in 2025 | Y Y Y | Y Y Y | Y Y Y | 1 | none | 3 | survives |
| T2 | control: Thanksgiving | n n Y | n n n | Y Y Y | 4 | none | 3 | dies |
| T3 | q1240 southeast Europe's coal | n n n | n n n | n n n | 0 | the outsiders of draws 2 and 3 | 0 | dies |
| T4 | q1224 Virginia Electric & Power | Y Y Y | Y Y Y | n n n | 6 | every outsider | 0 | dies |
| T5 | negative control: eleven weeks | n n n | n n n | Y Y Y | 2 | every investor and every engineer | 0 | dies |
| T6 | q1236 what Scotland sends England | n n n | n n n | n n n | 0 | the outsiders of draws 1 and 3 | 0 | dies |
| T7 | q1239 the Dutch gas | n n n | Y Y Y | n n n | 0 | every outsider | 0 | dies |
| T8 | q1227 the oldest generator retired | n n n | Y Y Y | Y Y Y | 1 | none | 3 | dies |
| T9 | control: the queue | Y n Y | n n n | Y Y Y | 0 | none | 3 | dies |
| T10 | q1230 the areas that made less | n n n | Y Y Y | n n n | 0 | every outsider | 0 | dies |
| T11 | q1222 wind's best December hour | n n n | n n n | n n n | 0 | the outsider of draw 3 | 0 | dies |
| T12 | q1225 Texas batteries a day ahead | Y Y Y | Y n Y | n n n | 0 | every outsider | 0 | dies |

**The round is valid.** Thanksgiving passes R4 in 3 draws of 3, and the negative control in none.

T8 passes R4 in every draw (the outsider stopped, no one wrote "cannot say") but no investor stopped and one reader passed it on; R4 alone keeps nothing.

## The faults the readers named, checked

The checks are in `runs/c920/faults_y62.py` (`faults_y62.out`), against `answersBL.json` and the tables.

### T1: "the attack total probably comes from a few reports" (the engineers of draws 1 and 2, the investor of draw 2)

Right. 57 reports of 2025 list a physical attack first; 10 of them give customers. Three reports of 14 and 15 October 2025 give 690,000 of the 832,003 (82.9%): El Paso County, Colorado, 280,000; Pima County, Arizona, 250,000; Creek County, Oklahoma, 160,000. A fourth, of 19 November (Oregon and Utah), gives 123,408. DOE's criterion for the Pima County report is an attack "that could potentially impact electric power system adequacy or reliability", the other two "that causes major interruptions or impacts". The customers are as each report gives them; the table does not say how many lost power, or for how long. The kept finding names the three reports and says "affected", not "cut power to".

### T1: "141 reports against 426: the two years are not comparable" (the engineers of draws 2 and 3; the investor of draw 3: "the 2016 total was higher")

Right, and the table shows more. Reports a year run 141 (2016), 383 (2020), 622 (2024), 426 (2025). DOE's names for the kinds of event changed too: in 2016 weather is split across "severe weather" (3.43 million), "weather" (1.81 million) and "weather or natural disaster" (85,263), so the post's 41% for 2016 understated weather's share that year. The kept finding drops 2016.

### T1: "one event can be counted twice" (the investors of draws 1 and 3, the outsider of draw 3)

Right, and the post said so. It stays in the source line.

### T4: "it never says data centres" (every investor, every engineer)

Right that it does not, and it cannot from this table: EIA-861M gives sales by sector, not by customer. The readers inferred it themselves. Two checks the table allows: Virginia Electric & Power's industrial sales fell only 1.24 TWh over the same months (4.51 to 3.27 TWh), so the rise is not a move of customers from industrial to commercial; and its commercial sales rose every year from 2020 (25.2 TWh) to 2026 (37.9 TWh). The kept finding gives the run of years and names no customer.

### T4: "a monthly sample of 346 is not every utility" (the engineer of draw 3)

Right, and the post said so. The largest utilities are in EIA's monthly sample; the rise is ranked among them.

### T12: "August against December is mostly the season" (every investor, every engineer)

Right. The table begins on 6 December 2025, so no month can be set against the same month a year before.

### T10: "2023 was a wet hydro year in the West" (every engineer)

Not checkable in this table, which holds each area's net generation without its fuel; EIA-923's plant table by fuel ends in 2024. The base year was the question's.

### T3: "'fell most' only in points" (the investor of draw 2)

Right. Bulgaria's share fell 15.9 points (43% of its share); Greece's fell 65% and Hungary's 65% of theirs. The sun rose as coal fell: the four countries' solar share went from 5.7% to 20.9% over the same spans, and passed coal's in 2024.

### T6: "flat since 2020" (every investor)

Right: 19.1 TWh in 2020, 19.0 in 2022, 18.5 in 2025.

### T7: "did the extra production go abroad?" (the engineer of draw 1, the investor of draw 3)

Yes, mostly. From January to July the Netherlands exported 18.9 TWh in 2026 against 9.2 in 2016 and imported 10.0 against 15.4; its own net consumption rose from 63.6 to 67.8 TWh. Solar made 18.8 TWh against 1.0, wind 18.0 against 4.5.

### T11: "a best share at 2 a.m. reflects low load" (every engineer)

Right: the hour's total was 445.7 GW, and the share is of that.

### Faults on the controls

T5 and T9: as in every round since Y8 ("$1.01 a gallon"; the divorce figure).

## Lessons for round Y63

- **A figure that rests on a few reports must name them:** the attack total was three reports; a reader in the trade will ask which.
- **A comparison across years of a register must check that the register's own names held still:** DOE's kinds of event did not.
- **The readers fill in a cause the post will not give:** T4 was passed on six times as data-centre growth though it never said so. Keep giving none the table does not hold; the run of years carries it.
- **A season against another is not growth:** say so, or compare the same months.
- **A trade fact sold as a share needs what moved the total:** T7 and T3 drew "what took its place?" each time.
