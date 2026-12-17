# Round Y56: nine readers on Part BF's candidates (chain 920, session 25001, 17 December 2026, about 00:55 UTC)

**No candidate survives R0. Three meet the trade rule and are kept for the trade, each after its fault was checked and mended.**
- **T4 (New York's old gas):** every professional stopped in every draw, and six passed it on (every investor, to whoever covers New York; every engineer, to a colleague on New York's reliability). Five named the same fault, partly right (below).
- **T1 (pumped storage in development):** every professional stopped in every draw; every engineer passed it on (to planning colleagues who quote the pipeline). All six said the lead, "2.7 times what is running", oversells it.
- **T3 (Texas's and California's batteries):** every investor stopped and passed it on (to a storage deal team, for the duration), and two engineers stopped. One engineer's fault, patchy MWh, does not hold (below).

**Setup.**
- The round was registered in `preregistered_y56.md` before any reader answered. The batch is `batch56.md`.
- Every answer is kept word for word in `answers/y56_d<draw>_<persona>.md` (`runs/c920/save_y56.py`). The tally is `runs/c920/tally_y56.py` (`runs/c920/tally_y56.out`).
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q1113 pumped storage in development | Y Y Y | Y Y Y | n n n | 3 | every outsider | 0 | dies |
| T2 | control: Thanksgiving | n n n | n n n | Y Y Y | 3 | none | 3 | dies |
| T3 | q1108 Texas's and California's batteries | Y Y Y | n Y Y | n n n | 3 | every outsider | 0 | dies |
| T4 | q1112 New York's old gas | Y Y Y | Y Y Y | n n n | 6 | every outsider | 0 | dies |
| T5 | negative control: eleven weeks | Y n n | n n n | Y Y Y | 3 | every investor, every engineer | 0 | dies |
| T6 | q1115 the size of solar projects | n n n | n n n | n n n | 0 | every outsider | 0 | dies |
| T7 | q1118 Canada's electricity sold to the US | n n n | Y Y Y | n n n | 0 | the outsider of draw 1 | 0 | dies |
| T8 | q1107 gas that can switch to oil | n n n | Y Y Y | n n n | 1 | every outsider | 0 | dies |
| T9 | control: the queue | Y Y n | n n n | Y Y Y | 1 | none | 3 | dies |
| T10 | q1117 coal's sulphur scrubbers | n n n | Y n n | n n n | 0 | the outsiders of draws 1 and 3 | 0 | dies |
| T11 | q1110 bifacial solar | n n n | n n n | n n n | 0 | the investor of draw 3, the outsider of draw 1 | 0 | dies |
| T12 | q1101 the year's strongest storm | n n n | n n n | n n n | 0 | every outsider | 0 | dies |

**The round is valid.** Thanksgiving passes R4 in 3 draws of 3, and the negative control in none.

## The faults the readers named, checked

All checks are in `runs/c920/faults_y56.py` and `faults_y56.out`; the figures added for the mends are in both routes (434 figures, 0 differ).

### T4: "'fuels include natural gas' sweeps in old dual-fuel steam units that may mostly burn oil" (five professionals); "steam units and peakers lumped together" (one investor)

Partly right. NEEDS' 9.4 GW of New York gas units on line in 1975 or before holds 3.9 GW of steam units whose fuels list oil beside gas (3.7 GW residual, 0.2 GW distillate), 4.6 GW of steam units listing gas alone, and 1.0 GW of combustion turbines. But "mostly burn oil" is not what EIA says: in EIA-860M of October 2026, all 10.4 GW of New York's natural gas group on line in 1975 or before give natural gas as their primary energy source, 42.8% of the state's 24.2 GW (Texas 15.5 of 84.1 GW, 18.4%; America 82.6 of 583.4 GW, 14.2%). The kept form leads with EIA-860M's figure and gives NEEDS beside it, the oil-listing steam units named.

### T1: "leading with 2.7 times what is running oversells a pipeline that is 80% preliminary permits" (all six professionals)

Right, as framing: the figures are as the tables give them (47.4 of 59.3 GW, 79.9%, holds only a preliminary permit), but the lead set permits against plants running. The kept form leads with the 0.05 MW under construction and gives the running capacity last, for scale.

### T3: "nameplate MW is not what can be delivered at once" (one engineer, one investor); "owner-reported MWh in EIA-860M is patchy" (one engineer)

The first is right in words: the post said the batteries "could deliver 19.8 GW at once"; the kept form says nameplate power. The second does not hold: every one of Texas's 271 batteries in EIA-860M of October 2026 reports its energy, and one of California's 313 (17.5 MW) does not; in the whole country, two of 1,168 (22.4 MW). EIA-860 for 2025 gives the same order (Texas 14.1 GW and 21.8 GWh, California 14.9 GW and 50.6 GWh).

### T6: "it skips 2022" (three readers); "data ending in 2024 is stale" (five)

Right. LBNL's median of 2022 was 49.75 MW, between 2021's 70.1 and 2023's 70.0; the post named 2020, 2021 and 2023 only. The data update ends with 2024. Not kept.

### T12: "'one third below the top' reads as 33% weaker" (every professional)

Right: it meant one third of a Kp step. The years whose highest Kp from 1 January to 21 October was 9 are 1938, 1940, 1941, 1946, 1957 to 1960, 1967, 1970, 1972, 1982, 1986, 1989, 2000 and 2024; those at 9-, like 2026, are 16 more. Not kept.

### T8: "being able to switch says nothing about oil on site or permits" (three engineers, one investor)

Right in kind: EIA-860's multifuel file holds the generators' reported ability and the factors that limit switching, not their oil in store. Not kept.

### T10: "'none' may be units that comply by burning low-sulphur coal" (one engineer)

The table holds each boiler's compliance strategy as EIA's codes, not the coal's sulphur. Of the 87 operating coal boilers with no operating SO2 control, 29 name the code SS and 30 the code WA among their strategies; 12 give none. Not kept.

### T11: "a floor counting blanks as no says little" (every professional)

Right: 501 of 7,999 generators answer the question. Not kept.

### T7: "data to July is old by late December"; "'sold' is physical trade" (engineers)

The CER's monthly table ends in July 2026. Its volumes are trade in MWh; "sold" is loose. Not kept (no investor stopped).

## What is kept

**Y47 (q1113), for the trade.** Of the 59.3 GW of pumped storage hydropower in Oak Ridge National Laboratory's 2026 list of US hydropower in development (68 projects), 0.05 MW is under construction; 47.4 GW holds only a preliminary permit, which reserves a site for study. 22.2 GW of pumped storage was running in October 2026.

**Y48 (q1108), for the trade.** In October 2026 Texas's batteries had 19.8 GW of nameplate power, 20% more than California's 16.5 GW, but held 33.2 GWh of energy against California's 56.5 GWh: 1.7 hours at full power against 3.4.

**Y49 (q1112), for the trade.** 10.4 GW of New York's natural gas capacity running in October 2026 came on line in 1975 or before: 42.8% of the state's 24.2 GW, against 18.4% in Texas and 14.2% across America.

The full entries, their charts and source lines are in `docs/state/c920/candidates.md`, "Round Y56". Their stills and films wait for the render gate.

## Lessons for the next round

- **Lead with what is built, not with what is proposed:** a pipeline set against plants running reads as an oversell even when the post names the permits (T1).
- **"Nameplate" where the figure is nameplate:** "could deliver at once" claims more than the form holds (T3).
- **A list that counts a fuel among several:** name the primary fuel from a list that gives it, beside the one that does not (T4).
- **Name every year of a run of medians, or none:** a skipped year reads as a choice (T6).
- **A scale's steps in words a stranger reads one way:** "9-, the second-highest step" and not "one third below the top" (T12).
