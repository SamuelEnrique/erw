# Round Y61: nine readers on Part BK's candidates (chain 920, session 25001, 17 December 2026, about 02:44 UTC)

**No candidate survives R0, and none meets the trade rule. Nothing is kept from this round.**
- The outsider of draw 1 stopped for no candidate.
- The trade rule needs every professional to stop in at least two draws, and at least two pass-ons. T3 (the world's lithium) came nearest: both investors and engineers stopped in at least two draws, but no one passed it on. T4 (Réunion) was passed on twice, both times by engineers, but no investor stopped for it. T12 (South Dakota's wind) had two investor stops and one engineer stop, and no pass-on.

**Setup.**
- The round was registered in `preregistered_y61.md` before any reader answered. The batch is `batch61.md`.
- Every answer is kept word for word in `answers/y61_d<draw>_<persona>.md` (`runs/c920/save_y61.py`). The tally is `runs/c920/tally_y61.py` (`runs/c920/tally_y61.out`).
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q1203 July's gas burn | n n n | n n n | n n n | 0 | none | 0 | dies |
| T2 | control: Thanksgiving | Y Y Y | n Y n | Y Y Y | 6 | the engineer of draw 3 | 2 | dies |
| T3 | q1214 the world's lithium | Y n Y | Y Y Y | n n n | 0 | none | 0 | dies |
| T4 | q1220 France's island grids | n n n | Y Y Y | n n n | 2 | the outsiders of draws 1 and 3 | 0 | dies |
| T5 | negative control: eleven weeks | Y Y Y | Y n n | Y Y Y | 2 | every investor and every engineer | 0 | dies |
| T6 | q1209 the EU's coal | n n n | n n n | n n n | 0 | none | 0 | dies |
| T7 | q1215 WAPA's sales | n n n | n n n | n n n | 0 | the outsiders of draws 1 and 3 | 0 | dies |
| T8 | q1218 Belgium's sun | n n n | n n n | n n n | 0 | none | 0 | dies |
| T9 | control: the queue | Y Y Y | n n n | Y Y Y | 2 | the outsiders of draws 1 and 2 | 1 | dies |
| T10 | q1216 Austria's hydropower | n n n | n n n | n n n | 0 | none | 0 | dies |
| T11 | q1204 Britain's other renewable fuel | n n n | Y n n | n n n | 0 | every outsider | 0 | dies |
| T12 | q1210 where wind ran hardest | Y Y n | n n Y | n n n | 0 | none | 0 | dies |

**The round is valid.** Thanksgiving passes R4 in 2 draws of 3, and the negative control in none.

## The faults the readers named, checked

The checks are in `runs/c920/faults_y61.py` (`faults_y61.out`), against `answersBK.json` and the tables.

### T4: "the jump came from switching thermal plants to biomass; readers will picture sun and wind" (every engineer, the investors of draws 1 and 2)

Right, and the table shows it. Réunion's bioenergy made 0.21 TWh in 2018 and 2.07 TWh in 2024, 7.1% of supply against 67.5%. Coal fell from 1.06 TWh to 0.04 (35.9% to 1.3%) and diesel from 0.80 TWh to 0.03. Hydro, solar and wind together made 29.3% of supply in 2018 and 25.0% in 2024. The table does not say where the bioenergy's fuel came from, so "imported pellets" is not checkable here. A post would have to lead with the fuel switch, not the share.

### T7: "a hydro series measured between two years is mostly weather" (every engineer, every investor)

Partly right, and the table shows a larger part the readers did not name. Of the fall from 36.45 TWh in FY 2008 to 27.82 TWh in FY 2025, the Central Arizona Project accounts for 4.44 TWh, about half: it sold 4.44 TWh in FY 2008 and none in FY 2022 or FY 2025. The water-driven projects moved as the readers said: the Central Valley Project sold 7.01 TWh in FY 2008, 8.10 in FY 2011 and 4.59 in FY 2022; Salt Lake City's projects 6.22, 7.87 and 4.94. The table holds no reason for the Central Arizona Project's end.

### T12: "a median of plants mixes old small turbines with new large ones" (every engineer, the investor of draw 3)

Partly right. South Dakota's median plant began commercial operation in 2019, the country's in 2015; Massachusetts's in 2011. But among plants from 2015 on, South Dakota's median still ran at 45.4% against 37.9% for the country's. Plant size is not weighted, as the reader of draw 3 said.

### T12: "a capacity factor is not revenue: curtailment, congestion, low local prices" (the investors of draws 1 and 2)

Right as a caution; the table holds no prices and no curtailment.

### T11: "a share of fuel energy is not a share of electricity; 'renewable fuel' hides the wood pellets" (every investor, every engineer)

Right on the measure: 116.8 TWh of fuel energy is 21.4% of the 545.1 TWh of fuel burned, not of the electricity made. The table does not split 'other renewables', so what the fuel was is not checkable in it.

### T10: "is pumped storage counted in hydropower?" (the engineers of draws 1 and 3)

Not checkable: the table's hydropower rows are by plant size and owner only; it holds no pumped storage line.

### T3: "the USGS figures came out early in 2026; stale in December" (the investors of draws 2 and 3); "'the ERW's copy' reads like an internal note" (the investors of draws 2 and 3, the engineer of draw 2)

Right on both. The table is Mineral Commodity Summaries 2026, and the post's last line was a note to the reader of the record, not to a reader of the feed.

### T1: "summer gas burn peaks are old news; 'not in winter' sells a known fact as a surprise" (every investor, every engineer)

Right. No professional stopped.

### T6: "2024 data at the end of 2026; the coal decline is well known" (every professional, in some form)

Right in the readers' terms: 2024 is Eurostat's newest year held.

### Faults on the controls

T5 and T9: as in every round since Y8 ("$1.01 a gallon"; the divorce figure).

## Lessons for round Y62

- **A share that rose because a plant changed its fuel is a story about the fuel:** lead with what was burned, give the share second.
- **A total over projects can fall because one project left:** check each part before naming endpoints.
- **No note to the record in a post:** "the ERW's copy holds..." belongs in the careful line, not in the text.
- **A known pattern sold as a surprise stops no one:** summer gas burn, Europe's coal decline and the Plains' wind were each called old news.

## Kept

Nothing from this round.
