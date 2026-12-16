# Round Y49: nine readers on Part AY's candidates (chain 920, session 25001, 16 December 2026, about 21:52 UTC)

**No candidate survives R0.** In draw 1 the outsider stopped only for the controls: Thanksgiving, the queue and the negative control (eleven weeks).

**One candidate met the rule for the trade:**
- **T1 (q964, the world's crude oil):** every investor and every engineer stopped in every draw, and two passed it on. **It is kept for the trade as Y43**, in the form the readers' faults leave it.
- No earlier question asked it. q141 and q50 are about the US. No kept finding reads `eia_world_oil_monthly` for 2026.

**Close, but not kept:**
- **T10 (India's propane):** four professionals of six stopped, and none passed it on.
- **T7 (December's reactors):** five stopped, and none passed it on. Every reader who stopped saw that its "twice" rests on a low 2025.
- **T8 (natural gas liquids):** two investors stopped, and one passed it on.

**Setup.**
- The round was registered in `preregistered_y49.md` before any reader answered. The batch is `batch49.md`.
- Every answer is kept word for word in `answers/y49_d<draw>_<persona>.md` (`runs/c920/save_y49.py`). The tally is `runs/c920/tally_y49.py`.
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q964 the world's crude oil | Y Y Y | Y Y Y | n n n | 2 | none | 0 | dies |
| T2 | control: Thanksgiving | Y Y Y | n n n | Y Y Y | 5 | none | 3 | dies |
| T3 | q969 the price of crude | n Y n | n n n | n Y Y | 0 | none | 2 | dies |
| T4 | q961 Canada's share | n n n | n n n | n n n | 0 | none | 0 | dies |
| T5 | negative control: eleven weeks | Y n Y | n Y n | Y Y Y | 3 | every investor, every engineer | 0 | dies |
| T6 | q974 BPA's dams | n n n | n n n | n n n | 0 | one outsider ("MWh") | 0 | dies |
| T7 | q971 December's reactors | Y Y Y | n Y Y | n n n | 0 | one outsider ("GW") | 0 | dies |
| T8 | q966 natural gas liquids | n Y Y | n n n | n n n | 1 | none | 0 | dies |
| T9 | control: the queue | Y Y Y | n n n | Y Y Y | 1 | two outsiders | 1 | dies |
| T10 | q963 propane to India | n Y Y | Y Y n | n n n | 0 | none | 0 | dies |
| T11 | q979 Northern Ireland's wind | n n n | n n n | n n n | 0 | none | 0 | dies |
| T12 | q978 Switzerland's trade | n n n | Y n n | n n n | 0 | none | 0 | dies |

**The round is valid.** Thanksgiving passes R4 in 3 draws of 3, and the negative control in none.

T3 passes R4 in two draws. Under the rule since round Y35, R4 alone keeps nothing. The outsiders who stopped for T3 asked only whether the price reaches the pump, and the post does not say.

**Naming the span worked.** No reader called a span stale for being "this year", which seven readers did in round Y48. Two still called first-half data "old news" by December (T1).

## The faults the readers named, checked (`runs/c920/faults_y49.py`, `runs/c920/faults_y49.out` and the extended q964)

### T1: "4.7%, not 4.8%"; "no cause given"; "first-half data is old news by December"; "early estimates" (four investors and engineers)

**"4.7%":** this is the reader's own rounding. The table gives 79,163.5 against 83,128.5 thousand barrels a day, a fall of 3,965.0, or 4.77%. Rounded half up, that is 4.8%. The kept form gives the change in barrels, so no one has to subtract.

**The cause.** The table holds no cause, and the kept form gives none. It does hold the timing, and the timing changes the finding (q964 extended, 698 figures, 0 differ between the routes):
- **January and February:** the world produced more than a year before, +2.5 and +4.3 million barrels a day.
- **March to June:** the fall is entirely in these months. In March world output fell 10.4 million barrels a day below February's. Only May 2020 has a larger one-month fall in the record (−11.1 million).
- **February to May 2026:** world output fell from 86.8 to 74.0 million barrels a day, 12.8 million less. That is the largest fall over any three months in EIA's record from January 1973. The largest fall of any other year is March to June 2020, 12.1 million.
- **Where it fell:** the eight Gulf producers (Iraq, Saudi Arabia, Kuwait, the UAE, Qatar, Iran, Oman, Bahrain) together went from 28.5 to 15.6 million barrels a day, 12.8 million less. The rest of the world changed by 22 thousand barrels a day.
  - Oman alone of the eight rose (1,025 to 1,088).
  - Qatar went from 1,263 to 190, and Kuwait from 2,660 to 605.
- **The low:** May 2026, at 74.0 million, is the lowest month since October 2020.
- **June:** a partial recovery, to 78.4 million. The Gulf eight reached 19.5 million, and the UAE (4,170) was back above February.

**"Old news by December":** true of the general story; June is the newest month the table holds. The record and the country split were new to the engineers who stopped ("gives me the size of the Gulf loss by country, which I had only roughly"). The kept form leads with the record and the three months, not the half-year.

**"Early estimates":** right. EIA's international statistics for 2026 are subject to revision, and the source line names the release retrieved.

**The half-year as a whole:** 2026's first-half fall, −3,965 thousand barrels a day against 2025, is the third largest of 53 years compared. Only 1975 and 1982 fell further; 2020 fell 3,554.

**The finding as kept:** "From February to May 2026 the world's oil wells cut their output by 12.8 million barrels a day, from 86.8 million to 74.0 million, more than in any three months since EIA's records begin in 1973 (2020's largest: 12.1 million). All of it was in eight Gulf producers, from 28.5 million to 15.6 million; the rest of the world was unchanged. By June they were back to 19.5 million."

### The rest, not kept

| Post | Fault named | Checked |
|---|---|---|
| T3 | "American crude" rests on one stream; does it reach the pump? | The headline is WTI at the wellhead; every one of the 28 streams rose 20% to 33%. The table holds no retail price. |
| T4 | Half a point is not news; the share can rise because imports fell | Right: Canada's barrels rose to 4.0 million a day, while total imports were 6.3 million. |
| T6 | Against a dry 2025; BPA's area is not all the Northwest's dams | Right on both: 2026 is below 2020 and 2022. |
| T7 | "Twice" rests on a low 2025 | Right: 7.2 GW against a mean of 6.7 GW for 2007 to 2025; 2026 ranks 15th lowest of 20. |
| T8, T11 | "Since 1981" and "since 2018" are where the tables begin | Right: the kept wording since Y20 is "of the N years held", and these posts said "since". |
| T10 | A small base | Right: India took 9.1 million barrels in 2025 and 31.8 million in 2026, against Japan's 103.4 million. |
| T12 | 0.24 TWh is nearly balanced | Right. |

## Kept

- **Y43 (q964):** from February to May 2026 the world's crude oil output fell 12.8 million barrels a day, the largest three-month fall in EIA's record from 1973. All of it was in the eight Gulf producers. Kept for the trade.
