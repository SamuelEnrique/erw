# queue_fuel_shares: a queue's MW by fuel, as shares (chain 910, session 23015)

Written at 13:40 to 13:50 UTC on 14 December 2026 for the thirty's i03, refused until then: "What share of the MW in ERCOT's and CAISO's interconnection queues is battery storage, against solar and against gas?"

## What it is

- `warehouse/analysis/research/q_queue_fuel_shares.py`, registered last in `engine.MODULES`. No model.
- It asks the queue card (`q_queue_mw`) once for every active project of each grid named and once for each fuel, and divides. The tables, the words that make a technology a fuel and the counting of a hybrid are that card's, written once.
- One to three grids (ERCOT, CAISO, the Southwest Power Pool, Berkeley Lab's non-ISO West and Southeast); the fuels named, or all five (battery storage, solar, wind, gas, nuclear). Active projects only.
- The first sentence gives the share of the MW, or of the projects when the question asks for projects and not MW.
- The CSV holds each grid's active projects once under `counted_as` "all" and once more under each fuel they name. The Python file reprints every number of the card from it (54 for i03). The Stata do-file is written and not run: no machine has Stata.

## What the first asking showed, and what was changed before the second

Fifteen questions (`runs/c910/ask_fuel_shares.py`): i03, two more wordings of it, the example, and eleven near neighbours written before the answer was run on any. `queue_fuel_shares/first_asking.txt` and `second_asking.txt` hold both rounds.

- **CAISO's shares overlap heavily, and the first sentence did not say how much.** 153 of CAISO's 258 active projects name two technologies, and its report gives a hybrid one MW figure. Battery storage is named by projects holding 95.1 percent of the MW and solar by 57.8 percent. The first sentence now says "in CAISO's, 153 of 258 projects name two technologies and each is counted with its whole MW under every fuel it names", and the second paragraph gives the MW of the projects that name each fuel alone (battery storage 23,272 MW, 31.6 percent; solar 784 MW, 1.1 percent).
- **ERCOT's report as held lists no project with two technologies**, and the card says the fuels' shares there do not overlap.
- **The Southwest Power Pool's hybrids are all unsplit in Berkeley Lab's file** (4 of the wind projects, 80 of the solar): the first sentence says they are counted with their whole MW.
- **"The queues are read from reports of different days"** was said of two reports of the same day (7 December 2026). It is now said only when the days differ.
- **A near neighbour caught the queue outcomes answer** (`q_queue_outcomes`): "What share of the MW withdrawn from CAISO's interconnection queue was solar?" was given, of the solar projects that left, the share that withdrew. It is now refused by name: the fuel as what the share is, not as whose share it is.
- **"renewable"** went to the queue card's refusal about shares. It is now refused by this answer by name: a group of fuels is not added up.

## The figures for i03, on this machine's tables (both reports read 7 December 2026)

| | Active, all technologies | Battery storage | Solar | Gas |
|---|---:|---:|---:|---:|
| ERCOT, MW | 430,233 | 152,389 (35.4%) | 140,923 (32.8%) | 88,178 (20.5%) |
| ERCOT, projects | 1,639 | 815 (49.7%) | 555 (33.9%) | 139 (8.5%) |
| CAISO, MW | 73,700 | 70,096 (95.1%) | 42,592 (57.8%) | 295 (0.4%) |
| CAISO, projects | 258 | 238 (92.2%) | 139 (53.9%) | 4 (1.6%) |
| CAISO, MW of the projects that name the fuel alone | | 23,272 (31.6%) | 784 (1.1%) | 55 (0.1%) |

Checked by another route, the `csv` module over the two tables with none of the answer's code (`runs/c910/handcheck_fuel_shares.py`, output in `queue_fuel_shares/handcheck.txt`): every figure above agrees. The words that make a technology a fuel are the queue card's in both routes: they are the definition, not a thing checked.

## Gates

- `tests/test_session23015_research_queue_fuel_shares.py`: 12 tests on made-up tables, the figures worked by hand in its comments.
- Every Research test file (16 of this chain, 9 earlier): 324 passed, 4 skipped, 0 failed.
- `runs/c910/pick_regress.py`: 0 of 192 earlier test questions picked by a different answer.
- The thirty asked again: i03 answered, the other 29 unchanged in outcome, answer and number (`docs/state/c910/thirty_after_fuel_shares.json`): 23 of the 24 the warehouse can answer. The first twenty, the second twenty and the ten side-by-side neighbours: 0 of 50 differ.

## What it does not do

- It does not split a hybrid's MW between its fuels in ERCOT's or CAISO's report: the reports as held give one figure.
- It does not read a queue as of a past year, what left a queue, or a group of fuels ("renewable").
- CAISO's table names technologies, not fuels: 5 steam-turbine projects (389.3 MW) are not counted as gas, as the queue card says.
- A share of a queue is not a share of what will be built.
