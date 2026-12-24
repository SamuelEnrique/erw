# The context benchmark: 144 questions and their keys

Chain 980 parts F and K wrote it on 22 December 2026. Chain 997 asked it for the first time on 24 December.

**What came out** (`run/round2.json`, `run/outside2.json`, `run/fresh.json`; the rule is `run/RULE.md`, the reading of it `docs/reviews/review-2026-12-24-labs.md`):

| What Claude could use | These 144, right | Outsiders' new 40, right | An earlier outsider's 40, since seen |
|---|---|---|---|
| Nothing | 1 and 1 | not run | 0 |
| Web search, no code | 71 | not run | not run |
| Web search and its own code | 134 | 38 and 39 | 33 and 37 |
| The ERW connector only | 139 and 139 | 22 and 20 | 12 and 12 |

The connector was mended after the earlier 40, then frozen before the new 40 were written. The first column was asked before the mend.

**Never quote the first column alone, and do not read 139 against 134 as a lead:** four of the web's misses turn on how we count, not on data only we hold (`run/RULE.md`).

**Why the first column is ours.** These questions were written from the tables the connector serves, and their keys come from the same rows. The outsiders' questions were not, and are kept private.

**What it is for.** Ask's evaluation (`docs/reviews/ask-eval-2026-11-13.md`) has 134 questions, 80 of them with a keyed figure. These 144 are the harder half: a model working from memory should fail most of them. They measure how reliably a model gets back what the ERW holds, not whether the ERW is right.

**Before another run, work the keys again.** The live set moves every day: nearly all of the keys rest on rows that leave it on a known date (`stands_until`), 20 of them before 1 February and the first on 10 January. The other six rest on lists that are replaced every day, such as the grid queues. Two commands do it, in a few minutes:

```bash
python docs/benchmark/build.py --pull <folder>
python docs/benchmark/build.py <folder>
```

A question whose rows have gone stops the build and names itself. Give it new dates, and have a second reader work it.

## The three groups

| Ids | What is hard | Example |
|---|---|---|
| r01 to r50, 49 questions | **Recent.** Data dated 23 October to 22 December 2026, after a model's training | California's highest evening hour against its midday average, 1 to 13 December |
| j01 to j50, 47 questions | **Two tables.** No single table holds the answer | The share of ERCOT's electricity on 15 December that came out of batteries |
| v01 to v50, 48 questions | **Later revised.** The figure changed after it was first published | Electricity sold in Texas in 2025: 533.3 TWh now, 519.7 TWh before |

Each question is written for one of four askers: an investor, a developer, a trader, or a lab's energy team.

## What each key holds

- **The key and its tolerance.** The tolerance is 0.5%, and never tighter than 0.05 points for a percentage, so that a right answer given to one decimal passes. Six questions carry their own (`tol` in `questions.py`). For a revised figure it is a third of the gap to the old value if that is smaller, so the old value never passes.
- **`before_revision`** (v01 to v50). The answer a model gives if it learned the old figure. A model that gives it is out of date, not making things up: score the two apart.
- **The sources.** Table, publisher, license, the day the publisher's terms were read, the time of retrieval, and the vintage where the publisher gives one.
- **`how`**, in one line: the series, the window and the arithmetic. Do not show it to a model.

The 27 tables are all public, and all in the live set. The publishers are EIA, CAISO, ERCOT and SPP. The build stops if a table is held for a license.

## The standing note

`questions.yaml` opens with a `preamble`. **Give it to every model with every question.** It says that the figures wanted are the publisher's as they stood on the day the keys were worked, after revision, and what carbon intensity and curtailment mean here. Without it, half the set can fairly be called ambiguous.

## The third reader, a hostile one

Two fresh readers, a grid expert and a statistics expert (subagents, not people), were asked to tear the set apart. Each named twenty questions. They found no key wrong by its own method; the faults were in what the questions left unsaid. `third_reader.csv` has the twenty charged most heavily.

- **Five were dropped** (j43, j44, j47, v24, v27). Their ids stay empty.
- **Fifteen were mended**, in words, key or tolerance (r06, r12, r21, r25, r37, r38, r42, r46, r47, r48, j33, j35, v10, v12, v26). The worst was v26: it asked for the state with the dearest power, and California is what anyone would guess. It now asks for the second.
- **Twenty more had the same faults** in a milder form and were mended with them: wording in r05, r28, r32, r43, r44, r45, j16, j34, j39 and j40, and only the tolerance in r03, r04, r07, r08, r10, r26, j02, j03, j37 and v09.
- **A fresh blind reader worked the 23 questions whose words changed, and all 23 agreed.** It also found that March has 743 hours in Texas, not 744; j35's key was moved by 0.06 points for it.

## The second reader

- Three fresh readers (subagents, not people) worked 50 questions each from the tables, with their own code. They saw the question, the unit and the tables' names, never the key or the method.
- **147 of the 150 agreed at the first reading.** In the other three the key was wrong or loose. j15 left out power that EIA does not assign to a fuel. j30 missed a queue row that spells "wind" in lower case. j34 counted a reactor that EIA lists as out of service.
- The readers also named questions that could be read two ways, or used words more loosely than the table does. Five more keys moved when those were made exact (j06, j07, j31, j36, j37), and one question was replaced as too easy to guess (r21).
- 45 questions were then changed, in wording or in key, and a fourth reader worked all 45. **44 agreed.** The last was j30: its key had not yet been mended, and two readers now agreed against it. It was mended then.
- All 150 keys then agreed with the last reading (`second_reader.csv`, which keeps the keys as they were before the third reader). Four wordings (r26, r41, j38, j39) were made plainer after it, to say what the reader had taken them to mean. No key moved.

## After the first asking

`run/keys_changed.csv` lists the six keys that were wrong, each with its second reader. r49 was dropped; 23 questions got new words. A second reader worked 43 keys from the publishers' own files: 34 agreed, three did not, six could not be reached.

## Cautions

- **Fewer facts than questions.** Several questions turn on one correction: Maryland's prices of March 2026 (v14, v15, v25), Texas's electricity sales (v01, v05, v07 to v09, v11), and Texas's solar (v28, v43, v44, v46). Report the score by group, and do not read v's 48 as 48 separate skills.
- **The battery model** (r42 to r44) is the ERW's own. A model without the warehouse can only guess at it.

- **ERCOT's batteries** (j02, j04): since 15 December 2025 EIA reports them net of charging in each hour, so "discharged" may be a little low.
- **State generation** (j14 to j16, v28, v43 to v46) leaves out rooftop solar.
- **j33 is above 100%.** That is right: the plants ran above their summer rating.
- **j35** counts the turbines on October's list that were in service before March. Any retired between the two are missing.
- **The keys are the ERW's reading of a table.** Where a table and a publisher's website differ, the table wins here.

## Files

| File | What it is |
|---|---|
| `questions.yaml` | The questions in the shape Ask's evaluation reads, with keys |
| `keys.json` | Each key's full record |
| `questions.py`, `build.py` | The questions with their arithmetic, and the build. `--check` ends 1 if a key has moved |
| `revised.py` | Finds figures the archive holds with more than one value (data machine only) |
| `second_reader.csv` | Every answer of the first four readers beside the key of that day |
| `third_reader.csv` | The twenty questions charged as unfair, the charge, what was done, and the blind answer after it |
| `run/` | The rule, the harness, and the results of the first asking |
| `connector_ten.json` | Ten questions answered through [the ERW connector](../../connector/METHOD.md) |
