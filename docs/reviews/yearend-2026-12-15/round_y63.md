# Round Y63: nine readers on Part BM's candidates (chain 920, session 25001, 17 December 2026, about 03:21 UTC)

**No candidate survives R0: the outsider of draw 1 stopped for none of them. T1 (what America spends building power plants and lines, against data centres) meets the trade rule and is kept for the trade, after its faults were checked.**
- T1: every investor and every engineer stopped in all three draws, and six of them passed it on; no outsider stopped.
- Every professional who stopped stopped for the data centres, not for the 78%. The kept finding is their ratio (below).
- It is finding Y62 (q1246).

**Setup.**
- The round was registered in `preregistered_y63.md` before any reader answered, with the rules of round Y29 restated. The batch is `batch63.md`.
- Every answer is kept word for word in `answers/y63_d<draw>_<persona>.md` (`runs/c920/save_y63.py`). The tally is `runs/c920/tally_y63.py` (`runs/c920/tally_y63.out`).
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q1246 power construction and data centres | Y Y Y | Y Y Y | n n n | 6 | none | 0 | dies |
| T2 | control: Thanksgiving | Y n Y | n n n | Y Y Y | 3 | none | 3 | dies |
| T3 | q1255 Britain's LNG | n n n | Y n Y | n n n | 0 | every outsider | 0 | dies |
| T4 | q1259 the EU's gas | n n n | Y n n | n n n | 0 | the outsider of draw 2 | 0 | dies |
| T5 | negative control: eleven weeks | Y n n | n n n | Y Y Y | 3 | every investor and every engineer | 0 | dies |
| T6 | q1257 Malaysia's homes | n n n | n n n | n n n | 0 | none | 0 | dies |
| T7 | q1260 Germany's lignite | n n n | n n n | n n n | 0 | every outsider | 0 | dies |
| T8 | q1256 Swiss nuclear | n n n | n Y Y | n n n | 0 | none | 0 | dies |
| T9 | control: the queue | Y Y Y | n n n | Y Y Y | 1 | none | 3 | dies |
| T10 | q1254 the UK's solar | n n n | n n n | n n n | 0 | none | 0 | dies |
| T11 | q1243 Northern Ireland's links | n n n | n n n | n n n | 0 | every outsider | 0 | dies |
| T12 | q1252 the price of America's LNG | Y n Y | Y n Y | n n n | 0 | every outsider | 0 | dies |

**The round is valid.** Thanksgiving passes R4 in 3 draws of 3, and the negative control in none.

## The faults the readers named, checked

The checks are in `runs/c920/faults_y63.py` (`faults_y63.out`), against `answersBM.json` and the tables.

### T1: "seven years of construction inflation are left in, so the 78% overstates the real rise" (every investor, every engineer)

Right, and the table holds no price index to take it out. A ratio of two spends of the same months is not moved by a price level both share: from January to August 2026 America spent 44 cents building data centres for every dollar it spent building power plants and power lines ($45.2 billion against $102.9 billion); in the same months of 2019, 11 cents ($5.6 billion against $53.3 billion); in 2014, the first year the line is held, 2 cents. The kept finding is the ratio. (Construction costs need not have risen alike for the two kinds of building; the table cannot say, and the finding claims no real growth.)

### T1: "one month, not seasonally adjusted, is a thin basis" (the investors of draws 1 and 3, the engineer of draw 3)

Right. January to August of each year answers it: power 53.3 (2019) to 102.9 (2026) billion dollars, data centres 5.6 to 45.2. The cents rose every year from 2021 (9.9, 11.9, 15.2, 22.4, 32.5, 44.0); 2020 was below 2019 (9.5 against 10.5).

### T1: "the parts add to $13.44 billion, not $13.7" (the engineer of draw 1)

Right that the post named two parts only. Federal power, $0.22 billion in August 2026, is the third: 11.88 + 1.56 + 0.22 = 13.66. The kept finding names power as private electric and public power (state, local and federal).

### T1: not named by a reader, found in the check

The table was read on 24 October 2026; August 2026 is the newest month it holds. The Census Bureau has published later months since. The kept finding says "the newest month held" and gives its reading date in the source line.

### T3: "spring 2019 was a record LNG glut" (every investor, the engineers of draws 1 and 3)

Partly right. Britain's LNG in April to June ran 53.2 TWh in 2019, 59.0 in 2020, 70.1 in 2022, 65.8 in 2023, then 14.7 (2024), 15.7 (2025) and 12.3 (2026); 2019 was not the highest, but any year from 2019 to 2023 gives a fall of three quarters or more. The fall is from 2024, not since 2019.

### T4: "2021 was a high pre-crisis base; no weather adjustment" (every investor, the engineers of draws 2 and 3)

Right that 2021 was among the highest: the EU's January to September use was 3,097.7 TWh in 2021 and 3,081.3 in 2019. France fell every year from 2021 (321.1, 303.9, 265.6, 240.0, 234.5, 219.4 TWh). The table holds no weather; "France's nuclear fleet coming back" (the engineer of draw 3) is not in it.

### T7: "May and June 2026 carry the same figure" (every investor, every engineer)

Right, and the post said so: 5,795,047 tonnes in both months, as Eurostat's file gives them. The readers took it as an estimate and doubted the total. A figure the source repeats is a reason not to lead with that year.

### T8: "Mühleberg closed at the end of 2019" (every investor, every engineer)

The table holds the fleet, not each plant, so the closure is not in it. What it shows: Swiss nuclear made 16.1 TWh from January to August 2019 and 14.7 in 2020; from May 2025 each month held about 1.1 to 1.5 TWh, against 1.9 to 2.4 TWh in most months of 2019, and only April, July and August 2026 came back above 1.7. The post gave no cause, as the rule says, and the readers supplied one; a fall the readers can explain by a known closure is not news to them.

### T10: "April to June is solar's best quarter" (the investors of draws 2 and 3, the engineers of draws 1 and 3)

Right: the post compared the same quarter of two years, so the season is in both, but the share is not the year's. The second quarter's share was 12.6% in 2025 and 12.3% in 2026: no rise in the last year.

### T11: "44% more imports oversells a flow that is nearly balanced" (the investor of draw 2, the engineers of draws 1 and 3)

Right: the net was 0.12 TWh, 2.8% of supply.

### T12: "'sold for' overstates a declared export value" (every engineer, the investors of draws 1 and 2)

Right that EIA's export price is the value declared at the terminal. The weighted price moved between $7.08 (September 2025) and $11.34 (February 2026) over the months held; one month against one month is noise.

### Faults on the controls

T5 and T9: as in every round since Y8 ("$1.01 a gallon"; the divorce figure).

## Lessons for round Y64

- **Prices across years need a ratio, not a sum:** every professional named inflation against the 78%; a ratio of two spends of the same months answers it.
- **A part's total must add up in the post:** name every part, or say "of which".
- **A source's repeated figure is not news's lead:** say it, and do not lead with that year.
- **A fall the trade can explain by a known event is not news to the trade:** Swiss nuclear, Mühleberg.
- **Choose the base year by the run, not the question:** Britain's LNG fell in 2024; a run of years shows where the change was.
- **The outsider stops for the household, not for countries abroad:** seven of nine candidates abroad drew no outsider; every round needs candidates about the reader's own bills, drive or home.
