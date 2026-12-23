# The context benchmark: 150 questions and their keys

Chain 980 part F, 22 December 2026. No model has been asked anything yet. This is the question set and its keys, for the paid runs of January.

**What it is for.** Ask's evaluation (`docs/reviews/ask-eval-2026-11-13.md`) has 134 questions, 80 of them with a keyed figure. These 150 are the harder half. A model working from memory should fail most of them. A model with the ERW behind it should not. The gap between the two is what the context layer is worth.

**Before the January run, work the keys again.** The live set moves every day: 144 of the 150 keys rest on rows that leave it on a known date (`stands_until`), 20 of them before 1 February and the first on 5 January. The other six rest on lists that are replaced every day, such as the grid queues. Two commands do it, in a few minutes:

```bash
python docs/benchmark/build.py --pull <folder>
python docs/benchmark/build.py <folder>
```

A question whose rows have gone stops the build and names itself. Give it new dates, and have a second reader work it.

## The three thirds

| Ids | What is hard | Example |
|---|---|---|
| r01 to r50 | **Recent.** Data dated 23 October to 22 December 2026, after a model's training | California's highest evening hour against its midday average, 1 to 13 December |
| j01 to j50 | **Two tables.** No single table holds the answer | The share of ERCOT's electricity on 15 December that came out of batteries |
| v01 to v50 | **Later revised.** The figure changed after it was first published | Electricity sold in Texas in 2025: 533.3 TWh now, 519.7 TWh before |

Each question is written for one of four askers: an investor, a developer, a trader, or a lab's energy team.

## What each key holds

- **The key and its tolerance.** The tolerance is 0.5%. For a revised figure it is a third of the gap to the old value if that is smaller, so the old value never passes.
- **`before_revision`** (v01 to v50). The answer a model gives if it learned the old figure. A model that gives it is out of date, not making things up: score the two apart.
- **The sources.** Table, publisher, license, the day the publisher's terms were read, the time of retrieval, and the vintage where the publisher gives one.
- **`how`**, in one line: the series, the window and the arithmetic. Do not show it to a model.

The 27 tables are all public, and all in the live set. The publishers are EIA, CAISO, ERCOT and SPP. The build stops if a table is held for a license.

## The second reader

- Three fresh readers (subagents, not people) worked 50 questions each from the tables, with their own code. They saw the question, the unit and the tables' names, never the key or the method.
- **147 of the 150 agreed at the first reading.** In the other three the key was wrong or loose. j15 left out power that EIA does not assign to a fuel. j30 missed a queue row that spells "wind" in lower case. j34 counted a reactor that EIA lists as out of service.
- The readers also named questions that could be read two ways, or used words more loosely than the table does. Five more keys moved when those were made exact (j06, j07, j31, j36, j37), and one question was replaced as too easy to guess (r21).
- 45 questions were then changed, in wording or in key, and a fourth reader worked all 45. **44 agreed.** The last was j30: its key had not yet been mended, and two readers now agreed against it. It was mended then.
- All 150 keys now agree with the last reading (`second_reader.csv`). Four wordings (r26, r41, j38, j39) were made plainer after it, to say what the reader had taken them to mean. No key moved.

## Cautions

- **ERCOT's batteries** (j02, j04): since 15 December 2025 EIA reports them net of charging in each hour, so "discharged" may be a little low.
- **State generation** (j14 to j16, v28, v43 to v46) leaves out rooftop solar.
- **j33 is above 100%.** That is right: the plants ran above their summer rating.
- **j35** sets March's wind output against October's list of turbines, because no March list is held.
- **The keys are the ERW's reading of a table.** Where a table and a publisher's website differ, the table wins here.

## Files

| File | What it is |
|---|---|
| `questions.yaml` | The questions in the shape Ask's evaluation reads, with keys |
| `keys.json` | Each key's full record |
| `questions.py`, `build.py` | The questions with their arithmetic, and the build. `--check` ends 1 if a key has moved |
| `revised.py` | Finds figures the archive holds with more than one value (data machine only) |
| `second_reader.csv` | Every answer of the readers beside the key |
| `connector_ten.json` | Ten questions answered through [the ERW connector](../../connector/METHOD.md) |
