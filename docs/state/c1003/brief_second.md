# Chain 1003: brief for a second helper (one page's doubted statements)

A first helper has doubted some statements of a page of the Energy Research Warehouse (ERW) site. You settle each one from nothing. You have not seen the first helper's work and must not look
for it: do not open `runs/c1003/first/`, `runs/c1003/tmp/` of another helper, or `docs/state/c1003/code/`. You are told the statement, where it stands and what is doubted; if a figure is proposed,
treat it as a claim to break, not a hint to match.

The hard rules, the tools and the places are those of `docs/state/c1003/brief_first.md`: read its sections "Hard rules" and "What you have" and keep them. You write only
`runs/c1003/second/<slug>.md` and scratch under `runs/c1003/tmp/<slug>_2/`.

For each statement:
1. Work out the right figure yourself from the tables (and, where it settles the matter, from the publisher through `pub.py`). Say how, in two lines.
2. Try to defend the page: rounding, a definition given on the page or in its method note, a table refreshed since, a decision already made (`docs/reviews/rulings*.md`,
   `docs/state/landing_request_window1.md`), a mend already on main.
3. Give one verdict: REAL (a visitor would read something untrue), SMALL (true but unclear, or off by a rounding), NOT A FAULT, or CANNOT TELL (say what would settle it).
4. For a REAL one: what is right, in figures; the cause at `file:line` or table and rows; the smallest mend; the test that fails before the mend and passes after it. Name every other page or
   file that takes the same input (grep for the table, the function and the words), each looked at, not guessed.

Your final message: at most 25 lines, one block a statement: number, verdict, the page's figure, the right figure, the cause, the mend, the test, other pages.

## Memory and disk (added 25 December, 22:30 UTC)

Drive C fell to 4.2 GB for some minutes when Windows' page file grew. Other windows and the nightly run share this machine. Read big tables with polars lazily (`scan_csv`, only the columns and rows needed), one at a time, never a
whole table of over 500 MB in memory; set `POLARS_MAX_THREADS=2`; keep your files under 100 MB in all. Before a heavy step, read the free space of C: under 5 GB, wait two minutes and read again, at most ten times; then stop and say so.

Never run `python -` with an empty body or an empty heredoc, and never a bare `python`: on this machine it does not end and holds a whole processor core. Always `C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe FILE.py`, from a file. Before you hand in, see that no process you started still runs.
