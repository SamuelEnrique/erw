# interconnection_time_states: connection waits by place

Chain 910, session 23028, builder's report. Written 14 December 2026, 22:10 UTC, on the code machine, in the worktree
`erw-c910-research` (branch `wip/c910-research`). Nothing committed, nothing pushed, no model call, no web request,
model spend USD 0. `RESEARCH_GENERAL=off` in every command, script and test.

## What was built

| File | What it is |
|---|---|
| `warehouse/analysis/research/q_interconnection_time_states.py` | The module, NAME `interconnection_time_states` (552 lines) |
| `tests/test_session23028_research_interconnection_time_states.py` | 17 tests on a made-up table in a temp folder |
| `runs/c910/handcheck_interconnection_time_states.py` | The hand check: `csv`, `datetime` and `statistics` only |
| `docs/state/c910/modules/interconnection_time_states/` | The proofs' outputs and the EXAMPLE's stored files |

It reads one table, `interconnection_durations` (Berkeley Lab's Queued Up data file, 2026 edition, 3,098 rows,
read 2026-10-02T09:16:25Z, years of operation 1999 to 2025, license `public` in coverage), and only the rows of the
five regions the one-grid answer reads: CAISO, ERCOT, SPP, West, Southeast (1,358 of the 3,098 rows). The rows of
PJM, MISO and NYISO are dropped as the table is read (`keep=` on `read_table`), so no figure of them is computed.

It answers three things, with the months from interconnection request to commercial operation of completed projects:

1. A ranking of states, longest or shortest first, two to ten of them, five when no number is named.
2. One state named, or two or three set side by side: median months, quartiles, projects, MW, and the rank among
   the states ranked.
3. The counties of one state ranked, or one county named with its median and its rank in the state.

A fuel if named (solar, wind, gas, battery, as the one-grid answer reads them), one year of operation if named, else
the five latest years among the rows read (2021 to 2025).

## Headline numbers (2021 to 2025, all fuels, the five regions read)

641 projects. Seven states reach the floor of 10. Longest first, median months (projects, MW):
California 95.45 (74, 16,116), Kansas 84.2 (11), Oklahoma 71.6 (19), Georgia 64.05 (12), Florida 54.4 (115),
Idaho 53.0 (18), Texas 46.9 (311, 47,699).

Not ranked, under 10 projects, each named on the card with its count: Alabama 2, Arizona 7, Colorado 5, Missouri 3,
Montana 9, Nebraska 9, New Mexico 3, North Carolina 6, North Dakota 4, Oregon 1, South Carolina 1, South Dakota 6.
25 of the 641 projects carry no US state in the file (CAISO 1, ERCOT 16, West 5, Southeast 3) and stand in no
state's figure: the card says so with the count by region.

By fuel: solar California 104.3 (10), Florida 55.2 (103), Texas 54.7 (88); wind Kansas 84.2 (10), Oklahoma 71.6 (15),
Texas 53.15 (58); battery California 84.55 (22), Texas 47.35 (30); gas has one state at the floor (Texas, 25) and is
refused, a ranking needing two. Counties of Texas (17 at the floor of 5): Hill 56.5 (9), Bell 51.05 (6), Concho
50.8 (5), Cameron 50.6 (5), Wharton 50.2 (9). 2025 alone, shortest first: Texas 51.2 (53), Florida 57.1 (18), California 108.2 (13).

## The floor (a decision made here, for the owner's ruling)

10 completed projects for a state, 5 for a county, the values the prompt suggested. The floor is stated in the
card's first sentence and in its paragraph, the count stands beside every median, and a state or county under it is
refused by name with its count.

What the other choice would give: the one-grid answer's own floor is 5. With 5 for a state, the solar question below
would rank five states (California 104.3 (10), Idaho 80.5 (7), Georgia 69.1 (8), Florida 55.2 (103), Texas 54.7 (88))
where 10 gives three, and Arizona alone, all fuels, would be answered (7 projects, 73.9 months) where 10 refuses it.
I kept 10: a median of 7 projects moves by months when one project is added. It is one constant, `STATE_FLOOR`.

## The eight proofs

### 1. Three wordings agree

`three_wordings.txt` and `three_wordings.json` (the numbers and the engine's log). Run by `runs/c910/its_prove.py`.

- "In which states did projects take longest from interconnection request to commercial operation?"
- "Which states had the longest median time from interconnection request to operation?"
- "By state, where did projects wait longest between their interconnection request and commercial operation?"

All three picked by `interconnection_time_states`, the numbers equal, `python_all_matched` true, the Python file
reprinting 54 of 54 numbers each time.

### 2. The question it was written for

None of the earlier sets (the sixty, the thirties b and c, the twenties) held a question written for it. The three
questions the prompt gave were asked as typed (`asked.txt`):

| Question as typed | Result |
|---|---|
| In which five states did solar projects take longest from interconnection request to operation? | Answered. Three states reach the floor: California 104.3 months (10 projects), Florida 55.2 (103), Texas 54.7 (88). The card says "five were asked and 3 reach the floor of 10 projects". Python 37 of 37 |
| How long did projects in Arizona take from interconnection request to commercial operation, against Nevada? | Refused by name: "under that: Arizona 7, Nevada 0". Nevada has no completed project in the regions read in 2021 to 2025 (8 in all years) |
| In which Texas counties did wind projects wait longest between interconnection request and operation? | Refused by name: of the 39 counties of Texas with a wind project (58 projects), 1 has at least 5 (Crockett, 5), and a ranking needs two; the refusal adds that with no fuel named 17 counties do |

So one of the three is answered with numbers and two are honest refusals that give the counts. Neither refusal is a
fault of the pick: the rows are too few at the floors chosen. With the state floor at 5 the second would still be
refused (Nevada 0).

The fourth thirty (`thirty_d_c910.json`, session 23027) holds five questions on this subject. Asked as typed:
fa01 (Arizona against Nevada, solar) refused by name (Arizona 2, Nevada 0); fa02 (five states, battery) answered,
California 84.55 (22), Texas 47.35 (30); fa06 (Texas counties, wind) refused as above; fd02 (states, solar, fastest)
answered shortest first, Texas 54.7, Florida 55.2, California 104.3; fb04 is not picked by any answer (see "A finding
outside my files").

### 3. Refusals

`refusals.txt`, 25 cases, each with what picked it and the sentence a visitor reads. All behave as meant.

- Another place: Virginia (no project in the regions read; "a state's projects in PJM, MISO, NYISO or ISO-NE are not
  read"), Arizona (7, under the floor), Travis County, Texas (3, under the floor), Dallas named as a city, a region
  (the Southeast).
- A held grid: New York, Massachusetts, Minnesota, each refused by the engine's own held refusal before any module;
  PJM refused by the engine.
- A year not held whole: 1990 ("the file holds years of operation from 1999 to 2025"), 2027 and "will" (forecast),
  two years, "since 2015" and "March 2024" (the engine's period refusal).
- A neighbouring measure: the wait of a request made today, the longest any single project took, withdrawn MW (goes to
  `queue_mw`, which refuses), a count of projects, cost per MW.
- Others: hydro, twenty states, counties with no state named.
- Left alone: "How long did projects take ... in Texas?" stays with `interconnection_time` (ERCOT, 322 projects,
  45.5 months); "in Texas against California" stays with `interconnection_time_grids`; "the United States" stays
  with the one-grid answer, which refuses it as before.

### 4. Hand check

`runs/c910/handcheck_interconnection_time_states.py` reads the table with the `csv` module, no pandas, no shared
code, and reads what was asked from the card's "answers" line. Run on ten cards (the EXAMPLE, the three typed
questions' one card, fa02, fd02, two state cards, three county cards, one year named) by `its_handcheck_all.py`:
**10 cards, every number ALL MATCH, 0 DIFFER** (456 lines of "by hand | card | MATCH" in `handcheck.txt`). It also
recomputes each project's months from its two dates: 0 projects differ beyond the table's rounding.

### 5. It steals no question

`pick_regress.py`, which the brief names, is not on this machine (only its 03:55 output `pick_regress_a.out`). I wrote
`runs/c910/its_pick_regress.py` to do the same: every "question" of every JSON under `warehouse/analysis/research`
and `site/data/research`, picked with the module in `engine.MODULES` and with it taken out. Output `pick_regress.txt`:

**445 questions, 54 modules, 4 picks moved, all 4 from no answer to this one, 0 taken from another answer.**
The four are fa01, fa02, fa06 and fd02 of the fourth thirty, each asking a state's or a county's figure.

Two further probe sets of near neighbours (51 and 30 questions, `probe_first_set*.txt`, `probe_second_set*.txt`):
every card `python_all_matched` true (22 and 15 cards), none false.

### 6. Tests

Not piped, exit code read each time. Final run:

| File | Passed | Failed |
|---|---|---|
| `tests/test_session23028_research_interconnection_time_states.py` | 17 | 0 |
| `tests/test_session15210_research.py` | 15 | 0 |
| `tests/test_session23000_research_read_day.py` | 7 | 0 |
| `tests/test_session23013_research_interconnection_time_grids.py` | 9 | 0 |
| `tests/test_session23025_research_capacity_states.py` | 7 | 0 |

55 passed, exit 0 (`tests_named.txt`). Every `tests/test_session*research*.py` in the worktree, one process:
376 passed, 2 skipped, exit 0 (`tests_all_research.txt`). An earlier run of that wider set had 1 failure, in
`test_session23018_research_fourth_twenty.py`, on another builder's module (`battery_dollars_tons`, its own EXAMPLE
not yet picked while that builder was mid-work); it passed on the next run with no change of mine in between.

My test file: the pick for the three wordings and for the refusals with no table; the numbers on a small made-up
table in a temp folder (a state of 12, two of 10, one of 4, two projects with no state, one in Mexico, a PJM state of
999 months and MISO rows of 888 months that must never show); the Python file reprinting the numbers;
`RESEARCH_GENERAL` set off inside the test; no real table, no network, no live database.

### 7. The method-line bullet (for `docs/methods/research_typed_questions.md`, not written there)

- **From interconnection request to operation, by state or county** (`q_interconnection_time_states`): the one-grid answer's table and figure (`interconnection_durations`, Berkeley Lab), grouped by the state or the county the file gives, over the five regions that answer reads together (CAISO, ERCOT, the Southwest Power Pool, the non-ISO West and Southeast; no row of PJM, MISO, NYISO or ISO-NE is read, so a state's figure is of its projects in those five). A ranking of two to ten states, longest or shortest first; one state, or two or three side by side, each with its rank; the counties of one state, or one county. A state is given a median only with at least 10 completed projects and a county with at least 5, the count beside every median; a place under the floor is refused by name with its count. A fuel and one year of operation as the one-grid answer reads them. A question that names only Texas or California, with no word of a state or county, stays with the grid answers.

### 8. The stored files of the EXAMPLE

`docs/state/c910/modules/interconnection_time_states/example/`: `erw_2026_research_interconnection_time_states.csv`
(641 project rows, with the provenance header), `interconnection_time_states.py` (reprinted 54 of 54 numbers),
`interconnection_time_states.do` and the card's JSON. **The do-file is written and not run: Stata is not on this
machine.** It carries a note that Stata's default percentile rule differs from the linear rule the card uses for a
quartile that falls between two projects; the median is the same.

## Decisions made without a person

1. **Four MATCH groups.** The one-grid answer has two and the grid-against-grid answer three; a module wins with
   strictly more. The third group is the word state or county as a person asks by place, or the name of a state that
   is no grid's synonym; the fourth is a word of the figure itself (request, operation, wait, take, time, months).
2. **Texas and California.** Named alone they stay with the grid answers. With "state", "states", "by state",
   "county" or "counties" they come here, and the card then says that Texas the state is not ERCOT the grid (and the
   same for California and CAISO). A question that names ERCOT, CAISO or SPP never comes here (in AVOID).
3. **Held states are left to the engine.** New York, New England's six, Minnesota, Michigan, Wisconsin and Iowa are
   not in PLACES, so the engine's held refusal answers before the module runs. No row of theirs is in the regions
   read in any case.
4. **`READS` is empty.** The table is public with one publisher; the regions read are limited in `compute`.
5. **No state is filled in.** ERCOT's rows with a blank state (16 in 2021 to 2025) are not assumed to be Texas. They
   are counted and reported on the card, by region. All 16 reached operation in 2025: the card for 2025 alone counts
   53 Texas projects and says 16 of the year's 116 projects (ERCOT 16) carry no state. Texas's 2025 figure is
   therefore of fewer projects than ERCOT's in the one-grid answer; a person may rule that an ERCOT row is Texas.
6. **County spellings.** Florida's "St. Lucie" (7 rows) and "St Lucie" (2) are one county, shown under the more
   frequent spelling, and the card says so. A county carrying a state's name ("Texas County, Oklahoma", "Washington
   County, Arkansas") is read as a county. Eight cities that are also county names (Dallas, Houston, Austin,
   Los Angeles, San Francisco, San Diego, Denver, Miami) are answered only with the word county; named as a city they
   are refused, never given the state's figure. `names_reached.txt`: 25 states and 396 counties tried by name, 3 not
   reached, all by design (Minnesota and Chippewa County, Minnesota, are held; "St Lucie" reads as "St. Lucie").
7. **Neutral words.** A question worded with best, worst, better, worse, easiest or hardest is refused by name: the
   answer ranks longest or shortest and does not say which is better. " mean " is refused (the answer is a median);
   "average" is answered with the median, labelled as a median.
8. **A median with a second decimal is printed with it** (Georgia 64.05, not 64.0 or 64.1), so that a half is never
   rounded one way for one place and the other way for another.
9. **What the card says it is not:** only projects that reached operation with both dates held are counted; nothing
   about projects still waiting or withdrawn; a recent year's completions began long ago; not the wait of a request
   made today; a difference between two places says how their finished projects differed, not why.

## What the probes found and what was mended

- "the United States" was picked through a suffix token: removed, it stays with the one-grid answer.
- "Which state is best for a fast interconnection" was given the longest-first ranking: now refused (decision 7), and
  "fast", "quick" and "fastest" read as shortest first.
- "Which states have the longest interconnection queues?" was given the time ranking: it may mean MW or projects, so
  it is no longer taken (the fourth group no longer holds "interconnect").
- "What is the state of the interconnection queue in ERCOT" matched " the state": the bare "the state" and
  "a state" tokens were narrowed and a grid's name keeps the question away.
- A refusal's hint "with no fuel named, 0 counties do" is now left out when fewer than two would rank.
- Payette County and Contra Costa County were read by the engine as the measures "pay" and "cost": both words are in
  COVERS so the county can be asked, and a question that asks a cost or what was paid is kept away by AVOID.

## Known limits

- A county named without the word "County" is not read as a county.
- "How long does it take to get through the interconnection queue in Oklahoma?" (present tense, no "today") is
  answered with completed projects; the card says it is not the wait of a request made today.
- The one-grid answer finds the latest year over the whole table and this one over the regions read. Both give 2025
  today; they would part only if a region not read held a later year than the five read.
- A ranking's first sentence holds more than three numbers, as the states' capacity answer does.
- Quartiles are the linear rule (pandas' default); the hand check uses the same rule by hand.

## A finding outside my files

fb04 of the fourth thirty, "What was the median wait from interconnection request to operation for battery projects
in California that began operating in 2024?", is refused as a measure ("it asks for wait") against the battery
capacity card, before and after this module. It names no state word, so by the rule above it belongs to the one-grid
answer (CAISO), which does not win it. Nothing of mine changes it; it is for the main session.

## Diffs needed in a shared file

None. The module's name was already in `engine.MODULES`. I edited no shared file and no file I did not create.
The method bullet of proof 7 is the one line for the main session to place.

## What I could not do

- Run the do-file (no Stata).
- Run `pick_regress.py` as named (not on the machine); my own script stands in, as said under proof 5.
- The full suite was not run: every `tests/test_session*research*.py` only, in one process, by the memory limit.
