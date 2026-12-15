# Chain 910, part C: how a builder writes a Research answer module (the shared brief)

Energy Research Warehouse (ERW), chain 910, 14 December 2026. Read this whole file before writing anything. It is the same for every builder; your own prompt names your modules.

## Where you work

- The research worktree: `C:\Users\lossa\Documents\erw-c910-research`, branch `wip/c910-research`. Edit files only there (and only the files your prompt names). Do not switch branches. Do not commit and do not push: the main session commits.
- Python: `C:\Users\lossa\Documents\erw\.venv\Scripts\python.exe` (the main copy's).
- Tables: read-only, from `C:\Users\lossa\Documents\erw\runs\c910\in` (a folder of hard links to the main copy's `warehouse\output`, restored today). Pass it as `--in-dir` or `in_dir=`. Never write there or under any `warehouse\output`. This machine is a code machine and holds no data lock.
- The general path calls a model. Model spend is USD 0. Set `RESEARCH_GENERAL=off` in the environment of every command that imports the engine, and inside every script and test you write, before `import engine` (`os.environ["RESEARCH_GENERAL"] = "off"`). Never call a model API. Never make a web request.
- No heredocs and no long inline one-liners: a script is a file under the worktree's `runs/c910/` (create the folder; it is git-ignored, the main session force-adds what matters), written with the Write tool and run by name. Glob a new file's name before you write it, so that nothing is overwritten.
- A gate command is never piped: `cmd > file 2>&1; echo "exit=$?"`, then read the file.
- No em dashes in any file. No name of a person. Real data only: every number comes from a table's rows; nothing is estimated, filled or borrowed. Other builders work in the same worktree on other files: touch only yours.

## What a module is

Read these first, in the worktree: `warehouse/analysis/research/research_common.py` (the contract, in its docstring), `engine.py` (`pick`, `answer`, `refusal`), `engine_places.py`, `docs/methods/research_typed_questions.md`, and two modules as models: `q_premium_years.py` (short, reads the question) and the existing module nearest yours (your prompt names it).

A module `q_<name>.py` declares `NAME`, `TITLE`, `ASKS`, `EXAMPLE`, `MATCH`, `AVOID`, `PLACES`, `COVERS`, `TABLES`, `READS` (for a table that also holds a held grid: the publishers whose rows it reads), `CSV_NAME`, `SOURCE_PATH`, and, as they apply, `TAKES_QUESTION`, `ANY_YEAR`, `ANY_MONTH`, `SPANS`, `NEEDS`, `CONDITIONS_READ`; and `compute(in_dir, question=None) -> (rows, meta)`, `numbers(rows) -> dict`, `card(rows, meta, n) -> dict`, `PY` (a Python file's text that reads the CSV and prints each number as `key=value`), `stata(nhead)` (a do-file to the owner's rules: no line continuation, every variable destrung with `force`).

- Your module's file name is already in `engine.MODULES` (a name with no file is skipped). Do not edit `engine.py`, `research_common.py` or `engine_places.py`: if you need a change there, write it as a ready diff in your report file and say why.
- `numbers(rows)` computes every number of the card from the rows alone. The Python file must reprint every number of `numbers` that is a figure (the engine compares them; `reproduced.python_all_matched` must be true).
- Each row carries `table` (the warehouse table it came from) and `read` (the newest `retrieved_at` of the rows behind it), so the card's read day is the rows' own.
- A held publisher's rows are never read: ISO-NE, MISO, NYISO (and PJM is not in the tables). In a mixed table filter to the grids you read before anything else, and declare them in `READS`.

## The rules an answer keeps

- **It answers what was asked, or refuses.** It reads the place, the period and the measure from the question (`TAKES_QUESTION`) and says on the card what it answered (`meta["asks"]`). A place, a year, a month or a measure it does not give is `NoData` with a sentence naming what is not held and the nearest that is. Never a neighbouring figure in place of the one asked.
- **A period is whole or it is not answered.** A year or a month is answered only when at least 99 percent of its hours (or every one of its days, weeks or months) is held; the card names what is lacking. "The last twelve months" means the twelve whole calendar months ending with the latest whole month held, and the card says which months.
- **No fill.** A missing hour, day or row is not interpolated. Two grids are compared over the same hours, those both hold.
- **Neutral.** The card states and compares. It never says which option is better, never "should", "best choice", "savings" or "avoided" as a fact. A difference is a difference.
- **Said plainly.** The sentence (`subtitle`) holds at most three numbers, in the reader's unit, and the period. The paragraph (`why`) says what was computed, from which table and variable, over which hours, and what is left out of the decision (for a cost: delivery, capacity and ancillary charges; for a battery: charging cost, losses; and so on). Carbon is "at the grid's average rate in each hour (EIA-930, consumed)", never "marginal" unless a marginal table is read.
- **The chart** is one of the finding card kinds the other modules use (`lines`, `bars_free`, `line_with_fleet`): copy the shape from your model module.

## What you prove before you hand back

For each module, in a report file `docs/state/c910/modules/<name>.md` in the worktree (create the folder), with the outputs beside it under `docs/state/c910/modules/<name>/`:

1. **Three wordings agree.** The module's own question asked three ways through `engine.answer(question, in_dir=..., out_dir=...)` with checks on: each is picked by your module, each card's numbers are equal, each has `python_all_matched` true. Save the three cards' `numbers` and the engine's log.
2. **The question of the thirty it was written for** (your prompt names it, from `warehouse/analysis/research/thirty_c910.json`) is answered as typed, or refused for a reason a careful reader expects. Say which.
3. **Refusals.** At least four questions it must not answer are refused or left to another module: another place, a held grid (New York, New England, MISO), a year not held whole, a neighbouring measure. Show each.
4. **A hand check by another route.** A script `runs/c910/handcheck_<name>.py` in the worktree that recomputes the headline numbers with the `csv` module only (no pandas, no code shared with the module), from the table's file, and prints them beside the card's. Every headline number must match to the card's rounding. Save its output.
5. **It steals no question.** Run `C:\Users\lossa\Documents\erw\.venv\Scripts\python.exe C:\Users\lossa\Documents\erw\runs\c910\pick_regress.py` (it prints, for every question of the sixty, the twenties and the stored answers, the module `engine.pick` chooses now against the one recorded before your module existed) and show that no earlier question moved to your module unless it truly asks your module's figure; a moved question is listed with your reason.
6. **A test file** `tests/test_session2301x_research_<name>.py` (your prompt gives the number): the pick for the three wordings and the refusals (no table needed), and, on a small made-up table written into a temporary folder by the test (rows clearly made up, the header comment lines as the real table's), the numbers computed and the Python file reprinting them. `RESEARCH_GENERAL` is set to off inside the test. No test reads the real tables, the network or the live database, and none sets the environment at import time other than that one variable. Run your test file and `tests/test_session15210_research.py` and `tests/test_session23000_research_read_day.py`; report passed and failed.
7. **The method line.** One bullet for `docs/methods/research_typed_questions.md`, in that file's style (the question, the table, the variable, the period rule, what is left out), written into your report file, not into the method note.
8. **The stored files.** The CSV, the Python file and the do-file of the answer to your module's EXAMPLE question, written by the engine into `docs/state/c910/modules/<name>/`. Stata is not on this machine: the do-file is written and not run, and you say so.

## What you hand back

At most 30 lines: per module the file, the question of the thirty and whether it is answered, the headline numbers with their period, the hand check's result, the tests' result, any question that moved, any diff you need in a shared file, and anything you could not do. Everything else is in your report file.
