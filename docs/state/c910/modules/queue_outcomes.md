# queue_outcomes: what became of the projects that left a grid's interconnection queue

Energy Research Warehouse (ERW), chain 910, session 23012 (builder 3), 14 December 2026. Not committed, not pushed.

- Module: `warehouse/analysis/research/q_queue_outcomes.py` (NAME `queue_outcomes`). Test: `tests/test_session23012_research_queue_outcomes.py`.
- Table: `lbnl_interconnection_queue` (Berkeley Lab's Queued Up data file, 2026 edition: the queues at the end of 2025; CC BY 4.0, public in `coverage.csv`, no line in `license_status.csv`). Read from `C:\Users\lossa\Documents\erw\runs\c910\in`, read-only.
- Outputs beside this file, in `queue_outcomes/`: `prove.out`, `three_wordings.json`, `engine_log.txt`, `handcheck.out`, and the stored files of the EXAMPLE question. Scripts (git-ignored): `runs/c910/b3_prove.py`, `runs/c910/handcheck_queue_outcomes.py`.

## What it gives

For ERCOT, CAISO, the Southwest Power Pool, or Berkeley Lab's non-ISO West or Southeast: of the requests whose status is operating (Berkeley Lab's "operational") or withdrawn, the count and the MW of each and each share, by count and by MW (`capacity_mw` summed as the file gives it). The requests still active, suspended or of unknown status are counted beside them and are in neither share. A fuel if named (Berkeley Lab's own types: Solar; Wind with Offshore Wind; Gas; Battery; Nuclear). A year only when the question says the projects entered the queue in it (`q_year`).

The card says the file's vintage ("by the end of 2025", "the queues as they stood at the end of 2025, not today's"), that a project still active is in neither share, and that a share of the projects that left is not the chance that a project entering the queue today is built.

## 1. Three wordings agree: PASS

| Wording | Picked by | Python file |
|---|---|---|
| Of the projects that have left ERCOT's interconnection queue, what share reached operation and what share withdrew? | queue_outcomes | 17 numbers, all matched |
| What percent of the projects no longer active in ERCOT's interconnection queue are operating, and what percent withdrew? | queue_outcomes | 17 numbers, all matched |
| In Texas, what fraction of the interconnection queue requests that exited the queue were built, and what fraction were withdrawn? | queue_outcomes | 17 numbers, all matched |

The three cards' numbers are equal (`queue_outcomes/three_wordings.json`). No figure of `numbers` is left unprinted by the Python file.

Headline (ERCOT, the queues at the end of 2025): 1,771 projects had left; 613 operating (34.6%) and 1,158 withdrawn (65.4%). By MW: 95,296 MW operating (26.7%) and 261,975 MW withdrawn (73.3%). In neither share: 1,796 still active and 190 suspended, 447,325 MW together.

## 2. The question of the thirty (l06, expected "unsure"): answered as typed

"Of the projects that have left ERCOT's interconnection queue, what share reached operation and what share withdrew?" is wording 1 and the module's EXAMPLE. Before this module no written answer took it.

## 3. Refusals (all in `queue_outcomes/prove.out`)

| Question (the l06 wording, changed as shown) | Outcome |
|---|---|
| NYISO's, MISO's, New England's queue | refused by the engine before any module: a held grid |
| PJM's queue | refused by the engine: PJM's prices and queues are not in the tables the ERW answers from. The module never reads the file's PJM rows, as `q_queue_mw.py` and `q_interconnection_time.py` do not |
| Florida's queue | refused by the engine: a place the answer does not cover |
| "projects that left ERCOT's queue in 2023" | refused by the module: the year is not said to be the year of entry; it reads the file as it stands, not the year a project left and not the queue as of a year |
| hydro projects | refused by the module: it reads battery, solar, wind, gas and nuclear, or all |
| ERCOT's and CAISO's queues | refused by the module: more than one grid |
| "What is the chance that a project ... gets built, as a share?" | not taken (AVOID: a share of what left is not a chance); no module matches |
| "... what share reached operation, and how long did they wait?" | left to `interconnection_time` (AVOID "how long"); that card answers the wait only, as it did before |
| `q_queue_mw`'s own questions (its EXAMPLE; "How many MW of solar projects have withdrawn from CAISO's interconnection queue?") | stay with `queue_mw` |
| "How long did projects take from interconnection request to commercial operation in ERCOT?" | stays with `interconnection_time` |

Also read from a question (each reproduced by its Python file): solar in ERCOT (549 left, 23.5% operating); batteries in CAISO (1,102 left, 6.1% operating); the projects that entered ERCOT's queue in 2018 (122 left, 36.9% operating); the Southwest Power Pool (2,145 left, 13.9% operating); the West outside the ISOs (6,240 left, 15.4% operating).

## 4. Hand check by another route: 13 of 13 match

`runs/c910/handcheck_queue_outcomes.py` (the csv module only, no code of the module): the card reads the ERW's `status` and `capacity_mw`; the check reads Berkeley Lab's own `q_status` and adds `mw_1` + `mw_2` + `mw_3` itself as exact decimals, for the region ERCOT. Counts, MW and shares match to the card's rounding (`queue_outcomes/handcheck.out`).

## 5. It steals no question

`runs/c910/pick_regress.py` at the end of the session: "questions: 192 | modules now: 46 | picks that moved: 0" (`b3_pick_regress.out` beside this file). The module has four word groups, so it outranks `queue_mw` (three) only on a question that also holds a share word (share, percent, fraction, proportion, rate) and a word of leaving.

## 6. Tests

`tests/test_session23012_research_queue_outcomes.py`: 8 tests, 8 passed. The pick for the three wordings and the refusals, `queue_mw` and `interconnection_time` keeping their questions, the question read or refused by name, and on a made-up table of 14 requests written into a temporary folder: the numbers, a hybrid's own part, the year of entry, the other regions' rows not read, and the Python file reprinting every figure. `RESEARCH_GENERAL` is set in `setUp` with `patch.dict` and put back, not at import (the main session's correction). With the two other new files: 24 passed. `tests/test_session15210_research.py` and `tests/test_session23000_research_read_day.py`: 22 passed, 0 failed.

## 7. The method line (for `docs/methods/research_typed_questions.md`, not written there)

- **What became of the projects that left a grid's interconnection queue** (`q_queue_outcomes`): `lbnl_interconnection_queue` (Berkeley Lab's Queued Up, 2026 edition, the queues at the end of 2025, said so), the rows of one region only: ERCOT, CAISO, SPP or Berkeley Lab's West or Southeast. A request has left when its status is operating or withdrawn: the count and the MW (`capacity_mw`) of each and each share, by count and by MW; the requests still active or suspended are counted beside them and are in neither share. A fuel if named (Berkeley Lab's own types; a hybrid under each technology it names, with that technology's MW where the file splits it), and a year only when the question says the projects entered the queue in it (`q_year`). A year a project left, a queue as of a year, and a chance of being built are refused. Left out: how long each took, what each cost and why a request withdrew; a share of what left is not the chance that a request made today is built.

## 8. The stored files

`queue_outcomes/erw_2026_research_queue_outcomes.csv` (3,757 rows: every ERCOT request with its status), `queue_outcomes.py`, `queue_outcomes.do`, `queue_outcomes.json`, written by the engine for the EXAMPLE question. The Python file was run by the engine and matched. Stata is not on this machine: the do-file is written and was not run.

## Decisions and things seen

- **Battery is Berkeley Lab's type Battery only.** `q_queue_mw.py` reads the word "storage" too, so it counts the file's "Other Storage" (88 type entries across the five regions) as battery; this card does not, and says so. A battery count can therefore differ between the two cards.
- **Negative capacities.** One withdrawn ERCOT request carries a negative `capacity_mw` in the file; it is summed as given and the card says so.
- **`READS`** is declared as `{"lbnl_interconnection_queue": ["Berkeley Lab"]}`: the publisher of every row is Berkeley Lab, and only the region asked is read (`keep` on `region` at read time).
- **No diff is needed in a shared file** (`engine.py`, `research_common.py`, `engine_places.py` untouched).
- Not done: nothing of the brief is left out.
