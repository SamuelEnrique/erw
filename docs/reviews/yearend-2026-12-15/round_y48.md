# Round Y48: nine readers on Part AX's candidates (chain 920, session 25001, 16 December 2026, about 21:35 UTC)

**No candidate survives R0.** In draw 1 the outsider stopped only for the two controls (Thanksgiving and the queue) and the negative control (eleven weeks).

**One candidate met the rule for the trade:**
- **T1 (q949, Norway's power trade):** every investor and every engineer stopped in every draw; four passed it on. **It is kept for the trade as Y42**, in the form the readers' faults leave it. No earlier question asked it: q422 read the same table for January against July, and no kept finding is about Norway.

Close, but not kept:
- **T3 (Ontario's gas):** five professionals of six stopped, and one passed it on.
- **T11 (Spain's sun passing the wind):** five stopped, and one passed it on.
- **T6 (Denmark's offshore wind):** four stopped, and one passed it on.

**Setup.**
- The round was registered in `preregistered_y48.md` before any reader answered. The batch is `batch48.md`.
- Every answer is kept word for word in `answers/y48_d<draw>_<persona>.md` (`runs/c920/save_y48.py`). The tally is `runs/c920/tally_y48.py`.
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q949 Norway's power trade | Y Y Y | Y Y Y | n n n | 4 | one outsider ("TWh") | 0 | dies |
| T2 | control: Thanksgiving | n n n | n n n | Y Y Y | 3 | none | 3 | dies |
| T3 | q954 Ontario's gas | n Y Y | Y Y Y | n n n | 1 | none | 0 | dies |
| T4 | q947 Italy's gas | n n n | n n n | n n n | 0 | none | 0 | dies |
| T5 | negative control: eleven weeks | n n n | n Y Y | Y Y Y | 3 | every investor, every engineer | 0 | dies |
| T6 | q960 Denmark's offshore wind | Y Y Y | n Y n | n n n | 1 | none | 0 | dies |
| T7 | q942 the autumn's heating degree days | n n n | n n n | n n n | 0 | none | 0 | dies |
| T8 | q950 Finland's nuclear | n n n | n n n | n n n | 0 | none | 0 | dies |
| T9 | control: the queue | Y Y Y | n n n | Y Y Y | 1 | every outsider | 0 | dies |
| T10 | q956 renewable fuel credits | n n n | n n n | n n n | 0 | every outsider | 0 | dies |
| T11 | q946 Spain's sun and wind | Y Y n | Y Y Y | n n n | 1 | none | 0 | dies |
| T12 | q944 France's net exports | n n n | n n n | n n n | 0 | none | 0 | dies |

**The round is valid.** Thanksgiving passes R4 in 3 draws of 3; the negative control in none.

**A fault common to the batch:** seven readers called "this year" stale for spans that end in June, August, September or October, posted in late December. Every candidate post named its span, and the readers still read "this year" in the title as the whole year. From Part AY on, a title names the span ("from January to September") and not "this year".

## The faults the readers named, checked (`runs/c920/faults_y48.py`, `runs/c920/faults_y48.out` and the extended q949)

### T1: "'sold far less' is net, not gross; why, a dry year?; data to September" (every investor, two engineers)

**Right on "sold".** The figure was net. Both parts moved, January to September:
- **Exports:** 25.3 TWh in 2025, 17.3 in 2026, 32% less.
- **Imports:** 7.9 TWh in 2025, 13.5 in 2026, 70% more.

**The table holds every year from 1993, and the extended answer reads them all (q949, 472 figures, 0 differ between the routes).**
- **Imports:** Norway imported 13.5 TWh from January to September 2026, the most of the 34 years held. The next highest is 2010, with 11.4 TWh.
- **Use:** gross use was 104.8 TWh, also the most of the 34 years. The next highest is 2021, with 101.6 TWh.
- **Net exports:** 3.8 TWh is the lowest since 2019 (1.3 TWh).
- **Months:** Norway was a net importer in February, March and April 2026, and in no month of January to September 2025.
- **Hydro output:** 95.9 TWh against 106.7, 10% less, the least since 2022 (93.8 TWh).

**Not in the table:** the reservoirs, the rain and the prices. The kept form says hydro output fell. It does not say why.

**"Data to September":** this is the newest month Statistics Norway's table holds here. The kept form names the span in its title.

**The finding as kept:** "From January to September 2026 Norway imported 13.5 TWh of electricity, the most in those months of any year since 1993 (7.9 TWh in 2025), and used 104.8 TWh, also the most. Its hydro plants made 10% less, and its net exports fell from 17.3 TWh to 3.8. It took in more than it sent out in February, March and April."

### The rest, not kept

| Post | Fault named | Checked |
|---|---|---|
| T3 | No reason given for nuclear's fall; data to 21 October | The table holds output by fuel, not outages. Nuclear made 62.8 million MWh against 63.9 (1.7% less); total output rose 3.4%. |
| T6 | New farms or a windier year? A share of use flatters an exporter | Onshore wind rose 7.6% (7.32 to 7.88 TWh) while offshore rose 28%; the table holds no capacity, so it cannot say. The post named consumption as its base. |
| T7 | A small early-autumn base; stale by 23 December | Right: 155 against 140 degree days, 15 more. |
| T8 | Six-month-old data; outage timing | Right: the table holds January to June 2026. |
| T11 | Nine months flatter solar; wind's fourth quarter could reverse it | Right on the risk. Spain's wind made 15.8 to 18.7 TWh in each fourth quarter from 2020 to 2025, and solar 2.9 to 9.4. A 2026 fourth quarter like 2025's (wind 17.2 TWh, solar 9.4) would put wind back ahead for the whole year, 59.2 TWh against 58.4. "Passed the wind this year" was not safe; the readers were right. |
| T12 | France's exports are known; through August | Right. |

## Kept

- **Y42 (q949):** from January to September 2026 Norway imported more electricity, and used more, than in those months of any of the 34 years held (since 1993). Its net exports fell from 17.3 TWh to 3.8, and it was a net importer from February to April. Kept for the trade.
