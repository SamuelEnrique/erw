# Round Y60: nine readers on Part BJ's candidates (chain 920, session 25001, 17 December 2026, about 02:23 UTC)

**No candidate survives R0.** The outsider of draw 1 stopped for T1 and T7 only, and no professional of draw 1 stopped for either. **Three meet the trade rule and are kept for the trade**, each mended:
- **T4 (Britain's batteries against its pumped storage):**
  - Every professional stopped in every draw, and six passed it on: every investor to a storage team and to colleagues on British batteries or assets, every engineer to storage and planning colleagues.
  - Five professionals were right that pumped storage's weakest year of the 30 flatters the crossover. Checked: the batteries' 2.27 TWh is also above pumped storage's 2015 to 2024 mean (2.22 TWh) and above its output in every year from 2019. The kept form gives the low year and the mean.
- **T6 (the gas used to move gas):**
  - Every professional stopped in every draw, and four passed it on, all to gas and pipeline colleagues.
  - Three professionals were right that "of the gas delivered to consumers" leaves out exports. Checked against US dry production, the share rose from 2.5% in 2015 to 3.3% in 2025, but 3.3% is no record: it was 3.5% in 2002 and 2022 and 3.4% in 2013. The kept form keeps the volume, the most of the 25 years, and gives the share of production with its history.
- **T10 (the cost of running nuclear and gas turbine plants):**
  - Every professional stopped in every draw, and two passed it on, both investors to colleagues working on nuclear deals.
  - Three professionals were right that "gas turbine plants" is EIA's group "gas turbine and small scale", whose members the table does not list. The kept form uses EIA's name, says running costs only (no capital), and keeps "dollars as paid".

**Setup.**
- The round was registered in `preregistered_y60.md` before any reader answered. The batch is `batch60.md`.
- Every answer is kept word for word in `answers/y60_d<draw>_<persona>.md` (`runs/c920/save_y60.py`). The tally is `runs/c920/tally_y60.py` (`runs/c920/tally_y60.out`).
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q1186 meters still read by hand | n n n | Y n Y | Y Y Y | 0 | none | 3 | dies |
| T2 | control: Thanksgiving | Y Y Y | n n n | Y Y Y | 4 | none | 3 | dies |
| T3 | q1181 last December's cold | n n n | n n n | n n n | 0 | none | 0 | dies |
| T4 | q1185 Britain's batteries against pumped storage | Y Y Y | Y Y Y | n n n | 6 | the outsiders of draws 1 and 2 | 0 | dies |
| T5 | negative control: eleven weeks | n Y Y | Y Y n | Y Y Y | 2 | every investor, the engineers of draws 1 and 2, the outsider of draw 1 | 0 | dies |
| T6 | q1195 the gas used to move gas | Y Y Y | Y Y Y | n n n | 4 | the outsider of draw 2 | 0 | dies |
| T7 | q1196 electricity for everyone | n n n | n n n | Y Y Y | 0 | none | 3 | dies |
| T8 | q1183 coal and gas plants, how hard each ran | Y Y Y | n Y Y | n n n | 1 | every outsider | 0 | dies |
| T9 | control: the queue | n n n | n n n | Y Y Y | 0 | none | 3 | dies |
| T10 | q1184 running nuclear and gas turbine plants | Y Y Y | Y Y Y | n n n | 2 | every outsider | 0 | dies |
| T11 | q1197 the EU's solar added in 2024 | n n n | n n n | n n n | 0 | none | 0 | dies |
| T12 | q1190 California's coal | n n n | n n n | n n n | 0 | none | 0 | dies |

**The round is valid.** Thanksgiving passes R4 in 3 draws of 3, and the negative control in none.

T1 and T7 pass R4 in every draw: the outsider stopped for both each time, and no one wrote "cannot say". R4 alone keeps nothing (rounds Y35 to Y59), and neither was passed on by anyone.

## The faults the readers named, checked

The checks are in `runs/c920/faults_y60.py` (`faults_y60.out`), against `answersBJ.json` and the tables.

### T4: "pumped storage's weakest year flatters the crossover; outages or dispatch, perhaps" (every investor, the engineers of draws 1 and 3)

Partly right. Pumped storage gave back 1.44 TWh in 2025, 35% below its 2015 to 2024 mean (2.22 TWh) and its least of the 30 years held; the table holds no reason (no outage, no dispatch). But the crossover does not rest on the low year alone: the batteries' 2.27 TWh is above that mean, and above pumped storage's output in every year from 2019 (1.57 to 2.06 TWh). It is below pumped storage's 2015 to 2018 years (2.50 to 2.96 TWh). The kept form gives the low year and the mean.

### T4: "energy, not capacity; 'first of 30 years' overstates a technology that barely existed" (the engineer of draw 2)

Right on both. The table holds the batteries' output as zero to 2016; 2017 is the first year above zero (454 MWh). The kept form says "the first year they did" and gives both capacities: grid batteries 7.5 GW in 2025, pumped storage 2.7 GW, the same in every year since 2015.

### T6: "the share leaves out exports" (the engineers of draws 1 and 2, the investor of draw 3)

Right. "Delivered to consumers" leaves out exports, and gas moved to export terminals is moved by the same pipelines. Against US dry production (EIA's supply and disposition table, now in q1195's answer, both routes): 2.51% in 2015, 3.30% in 2025. The rise holds, but 2015 was the low of the 25 years: the share was 3.52% in 2002, 3.44% in 2013 and 3.45% in 2022. The kept form keeps the volume (1.30 trillion cubic feet, the most of the 25 years, +91% on 2015 while production rose 45%) and gives the share of production with its history; it makes no claim of falling efficiency.

### T6: "EIA's figures are partly estimated; a jump this large could be reporting" (the investors of draws 1 and 3, the engineer of draw 3)

Not checkable in the table: it carries no flag of estimation. The jump is real in the series: 0.72 trillion cubic feet in 2017, 1.02 in 2019 (+41% in two years), while production rose 24%. The kept form names EIA's estimate in its careful line.

### T6: "no cause given: longer hauls to LNG terminals" (the investor of draw 2, the engineer of draw 3)

The table holds no cause, and the kept form gives none.

### T10: "'gas turbine' lumps peakers with combined cycle" (the investor of draw 1, the engineers of draws 2 and 3)

Right that the post's name was loose. EIA's group is "Gas Turbine and Small Scale"; the table holds only the name, not the plants in it. The kept form uses EIA's name.

### T10: "capital left out; investor-owned utilities only; nominal dollars" (every professional, in some form)

Right, and the post said two of the three. The kept form says running costs (operation, maintenance and fuel) only, of the major investor-owned utilities, in dollars as paid. No deflator is applied; the fall of 8% would be larger in real terms.

### T10: "a peaker's few running hours distort a cost per MWh" (the investor of draw 3)

Right as a caution: a cost a MWh depends on the MWh made, and the table holds no hours. The kept form says so.

### Faults on the posts not kept (recorded, not mended)

- **T1:** "California's are opt-outs" (the engineers of draws 1 and 2): the table shows 936,726 of California's 1.06 million standard meters at one utility, the Los Angeles Department of Water and Power; it holds no reason. "Read by hand stretches it" (the engineer of draw 3): right; "standard meter" is EIA's term.
- **T3:** seven Decembers is a short record (six readers): right. "Weighted by what" (the engineer of draw 2): the post did not say.
- **T7:** Afghanistan's figure is modelled (five readers): the series bears the doubt out: 89.5% in 2014, 71.5% in 2015, 97.7% from 2016, 85.3% in 2022.
- **T8:** retirements shrink the fleet and lift its factor (every engineer, the investors of draws 1 and 3): right in part. Coal's time-adjusted capacity was 176.0 GW in 2024 and 169.9 GW in 2025 (-3.5%), while its factor rose from 42.6% to 48.8%: the energy made rose about 11%, so the fleet did run harder.
- **T11:** net additions understate gross, and industry tallies differ (every engineer and every investor, in some form): right on net; industry tallies are not in the warehouse.
- **T12:** nearly all imported (the engineers of draws 1 and 3): right. In-state coal made 0.24 of the 4.69 TWh in 2025 (3.74 of 24.05 in 2009).
- **T5 and T9:** the controls' faults, as in every round since Y8 ("$1.01 a gallon"; the divorce figure).

## Kept

- **Y57 (q1185), for the trade, mended:** Britain's grid batteries gave back more electricity than its pumped storage in 2025, the first year they did: 2.27 TWh against 1.44 TWh, pumped storage's weakest year of 30.
- **Y58 (q1195), for the trade, mended:** America used 1.30 trillion cubic feet of gas in 2025 to move gas, the most of the 25 years held, 91% more than in 2015 while production rose 45%.
- **Y59 (q1184), for the trade, mended:** the major investor-owned utilities' nuclear plants cost $23.89 a MWh to run in 2025, fuel included, against $28.22 for EIA's "gas turbine and small scale" plants.

The findings, their charts and their careful lines are in `docs/state/c920/candidates.md`, "Round Y60".
