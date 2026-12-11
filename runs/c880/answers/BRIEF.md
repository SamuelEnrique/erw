# Brief for an answering subagent (chain 880, part B)

You answer a short list of plain questions from the Energy Research Warehouse's own tables. Today is Friday 11 December 2026. You have about 35 minutes. Work down your list in order; if time runs short, return what is done and say what is not.

## Where things are

- The tables: `C:\Users\Shared\Documents\erw\warehouse\output\*.csv` (about 740 files). READ ONLY. Never write, move or delete anything under `C:\Users\Shared\Documents\erw`. Do not run git there. Do not run any connector, loader, validator or fetch.
- What the warehouse holds: `C:\Users\Shared\Documents\erw-w3\docs\coverage.md` and `C:\Users\Shared\Documents\erw\warehouse\metadata\coverage.csv` (one row a table: name, shape, span, source). The data standard: `C:\Users\Shared\Documents\erw-w3\docs\datastandard.md`. Start with coverage to find candidate tables by name (grep it), then read a table's `#` header lines and first rows before using it.
- Your own folder, the only place you write: the folder named in your task under `C:\Users\Shared\Documents\erw-w3\runs\c880\answers\`. Put every script there as a file (use the Write tool; no heredocs, no long inline `-c` scripts) and your `answers.md` there.
- Python: `C:\Users\Shared\Documents\erw\.venv\Scripts\python.exe` by its full path (pandas and numpy are there). Set `OPENBLAS_NUM_THREADS=1` in the environment of every python command (memory on this machine is short and several other sessions are running). Look at a file's size before reading it whole; for a large hourly file read only the columns you need (`usecols`) or filter by line with grep or awk first.
- Do not commit, push, or touch git at all. Call no model API. Do not spawn further agents.

## Table shapes and traps

- `series` tables begin `entity, variable, ts_utc, value`; there may be `unit` and other columns. Timestamps are UTC. For anything said by hour of day or by local day, convert to the place's local time and say which (Texas is Central, California Pacific; EIA's daily tables are EIA's own day).
- Files start with `#` comment lines. Do NOT use pandas `comment='#'` (it cuts data rows that contain a `#`): count the leading `#` lines and pass `skiprows`.
- EIA-930 hourly demand has impossible values in places (a billion MW). State any cleaning rule you apply and how many rows it removed.
- Some tables are drawn from news by a model (data centre facilities, deals). Do not use them: they cannot be hand-checked.
- A table's newest row is not today. Always state the newest date you used.

## What an honest answer is

1. Real rows only. Never estimate, fill or guess a figure. If the tables cannot answer the question honestly, the question is DROPPED: say so in one line with the reason (no table, table ends too early, measure not comparable). A dropped question is a good result.
2. The measure must be sayable in one breath: whole years, whole months, the same weeks of each year, "the highest hour". Never a window chosen because that is where a table happens to begin or end. If 2026 is not complete, compare the same span of each year and say the span, or use the last complete year, whichever a stranger would find natural. If only an awkward window is possible, drop the question.
3. Every figure checked by a second, independent route: for example a pandas script first, then grep or awk on the raw rows; or the hourly table first, then the daily or monthly table of the same source; or a hand sum of the listed rows. Write both figures and whether they agree. A figure that fails its second route is not reported.
4. No superlative ("record", "first", "most ever") unless you checked it against every row the table has, and say how far back the table goes.
5. The comparison: the one thing that makes the number mean something to a stranger (a tank of gasoline, a state's whole demand, the same day a year ago, a city). Prefer a comparison computed from the warehouse too. If it needs an outside fact (a population, a distance), use web search for one primary source and give its address and the date read; if you cannot source it, say "comparison not sourced".
6. Say what would make the finding misleading (weather, a changed definition, a partial year, a series that changed how it counts).

## What to hand back

Write `answers.md` in your folder, one block a question, in this form (no preamble; your reply is as rule 8 below says):

```
Q<number>. <the question, short>
status: answered | dropped (<reason in one line>)
finding: <one plain sentence a stranger understands, 25 words or fewer, no acronym, with its number>
numbers: <each figure with its unit, its period, the newest date used>
tables: <table names, entity and variable used>
route 1: <how, the figure>
route 2: <how, the figure, agree or not>
comparison: <what it is set against, its figure, its source (table, or address and date read)>
chart idea: <one line: what is on the axes and what moves as time passes>
careful: <what could mislead>
surprise, your own honest view, 1 to 5: <1 = everyone knows this, 5 = I did not expect it>
license: <each table and its licence>
```

## Added for chain 880

7. **The licence.** For every table you use, find its row in `C:\Users\Shared\Documents\erw\warehouse\metadata\sources.csv` (column `tables` lists table names; column `license`) and in `license_verdicts.csv` beside it, and write the licence in a `license:` line. A table whose licence is `internal`, or whose verdict says it may not be republished, cannot carry a public post: say so; the answer still counts.
8. **Your reply.** After `answers.md` is written, reply with one line a question only: `Q<n>: answered` or `Q<n>: dropped (<reason>)`, and the finding sentence for each answered one. Nothing else; the editor reads `answers.md`.
