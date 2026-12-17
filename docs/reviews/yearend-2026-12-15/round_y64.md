# Round Y64: nine readers on Part BN's candidates (chain 920, session 25001, 17 December 2026, about 03:42 UTC)

**No candidate survives R0: the outsider of draw 1 stopped only for Con Edison's price (T1), for which the engineer of draw 1 did not stop. T6 (Puerto Rico's home solar) meets the trade rule and is kept for the trade, after its faults were checked.**
- T6: every investor and every engineer stopped in all three draws, and all six passed it on; no outsider stopped.
- The professionals stopped for Puerto Rico, not for the national figures beside it. The kept finding is Puerto Rico against Florida, with capacity beside the count (below).
- It is finding Y63 (q1262).

**Setup.**
- The round was registered in `preregistered_y64.md` before any reader answered, with the rules of round Y28 restated. The batch is `batch64.md`.
- Every answer is kept word for word in `answers/y64_d<draw>_<persona>.md` (`runs/c920/save_y64.py`). The tally is `runs/c920/tally_y64.py` (`runs/c920/tally_y64.out`).
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q1261 Con Edison's price against the US average | Y Y Y | n Y Y | Y n n | 0 | none | 1 | dies |
| T2 | control: Thanksgiving | Y Y Y | n n n | Y Y Y | 5 | none | 3 | dies |
| T3 | q1263 Massachusetts homes' gas | n n n | Y Y n | n n n | 0 | none | 0 | dies |
| T4 | q1267 fast-charging ports | n Y Y | n n n | n n n | 1 | none | 0 | dies |
| T5 | negative control: eleven weeks | Y n n | n Y n | Y Y Y | 3 | every investor and every engineer | 0 | dies |
| T6 | q1262 Puerto Rico's home solar | Y Y Y | Y Y Y | n n n | 6 | none | 0 | dies |
| T7 | q1268 electric vehicles registered | n n n | n n n | n n n | 0 | none | 0 | dies |
| T8 | q1274 the size of a solar farm | n Y Y | Y Y Y | n n n | 0 | every outsider | 0 | dies |
| T9 | control: the queue | Y Y Y | n n n | Y Y Y | 0 | the outsider of draw 1 | 2 | dies |
| T10 | q1280 Canada's gas pipelines | n n n | n n n | n n n | 0 | none | 0 | dies |
| T11 | q1278 Australia's coal | n n n | n n n | n n n | 0 | none | 0 | dies |
| T12 | q1279 Brazil's solar by state | n n n | n n n | n n n | 0 | none | 0 | dies |

**The round is valid.** Thanksgiving passes R4 in 3 draws of 3, and the negative control in none.

T1 and T8 drew stops from most professionals but no pass-on: they fail the trade rule ("at least two pass it on").

## The faults the readers named, checked

The checks are in `runs/c920/faults_y64.py` (`faults_y64.out`), against `answersBN.json` and the tables.

### T6: "installations are not capacity" (the investor of draw 1, the engineer of draw 3)

Right that the post counted installations. Capacity says the same: Puerto Rico's homes on net metering added 413 MW in 2025, second only to California (1,079 MW) and ahead of Florida (318 MW), Illinois (202) and New York (198). The kept finding gives both.

### T6: "a change in which utilities report can move the count" (the engineer of draw 1)

Not here: one utility reports Puerto Rico in every year the table holds, 2015 to 2025. Its installations rose every year: 39,082 (2021), 66,484, 107,504, 141,955, 187,527 (2025), 4.8 times in four years. Puerto Rico added 27,402 (2022, fourth), 41,020 (2023, third), 34,451 (2024, third) and 45,572 (2025, second): 2025 is the first of the four years it added more than Florida (61,077, 61,479, 39,146, 29,637).

### T6: "the table misses states with little net metering, such as Texas" (the engineer of draw 2)

Texas is in the table: 138,081 installations in 2025, 48.8 MW added. What the table cannot hold is a home whose panels never send power back; the post says "that send power back to the grid".

### T6: the battery figure read as Puerto Rico's (the investors of draws 1, 2 and 3, the engineer of draw 3)

The post gave the rise in installations paired with a battery for the country (297,550 to 431,825). Puerto Rico's utility reports none paired, in 2024 or 2025, so the table says nothing of Puerto Rico's batteries, and the readers' "solar plus storage" market is their own reading. A national figure next to a place's is read as the place's: the kept finding drops the batteries.

### T6: "homes leaving an unreliable grid" (the engineers of draws 2 and 3)

A cause the table does not hold. The kept finding gives none.

### T1: "the average of every utility may be a plain mean of small utilities" (every investor, every engineer)

It is weighted: all residential revenue over all residential sales, so a utility counts by the kilowatt-hours it sells. Either way the answer is about twice: leaving Con Edison out, 2.19 times the weighted average in 2026 (17.99 cents) and 2.23 times the plain mean of 340 utilities (17.62); in 2019, 1.95 and 1.87. The table holds one residential revenue and one residential sales a utility and state a month; it does not say how much of Con Edison's revenue is delivery for homes that buy power elsewhere (the engineer of draw 2), so that is not checked.

### T1: "the ratio fell from 2.22 in 2024, so starting from 2019 flatters the trend" (the engineer of draw 1)

Right, and the post gave 2024's 2.22. The ratio was 2.22 (2024), 2.16 (2025) and 2.15 (2026).

### T3: "a plain mean of the months gives summer's small volumes and fixed charges full weight" (every investor, the engineers of draws 1, 2 and 3)

Right, and the post said it. January to March alone: Massachusetts $26.33 (2026) against $14.74 (2019), the US $15.02 against $9.39, so Massachusetts was 1.75 times the US against 1.57; Texas $19.94 against $8.20. July alone: Texas $34.30, Massachusetts $30.57. The table holds no volumes, so no weighted price can be made from it.

### T7: "Louisiana's fastest growth is a small base" (the investors of draws 1, 2 and 3, the engineers of draws 1, 2 and 3)

Right: 2,000 vehicles in 2020, even above the 1,000 floor.

### T8: "2025 is incomplete: 11.3 GW mapped is far below what was built" (the investors of draws 2 and 3, the engineers of draws 1, 2 and 3)

Right, and the post said 2025 may be incomplete. A database still filling is not a year to compare; the mean against the median was the point, and the readers did not trust it on an incomplete year.

### T12: "'Brazil's solar' in the video line overstates it" (the investor of draw 2)

Right: the post's text left out distributed solar, but its video line did not.

### T11: "a nominal price against 2019 ignores inflation" (the engineer of draw 1)

Right; the post led with the year against the year before.

### Faults on the controls

T5 and T9: as in every round since Y8 ("$1.01 a gallon"; the divorce figure).

## Lessons for round Y65

- **The outsider stops for her own bill, not another state's:** of five household candidates, she stopped once, for New York's price, and said "Ohio isn't in it" three times; a national figure about her own bill, drive or home, or her own state's, is the test.
- **A count needs its capacity beside it:** installations and MW together.
- **An average names its weighting:** "all revenue over all sales", or "the plain mean".
- **A national figure beside a place's is read as the place's:** keep them apart, or leave the national one out.
- **A small base makes a cheap superlative:** rank growth by amount, or name the base first.
- **A register still filling is not a year:** compare complete years only.
