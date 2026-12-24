# The second reader of a pass 5 part (chain 998, session 42101)

You did not gather these cells. Work in `C:/Users/Shared/Documents/erw-c998` (begin every shell command with a cd). `PY=C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe`.
For each cell of `docs/state/c998/fills/PART.json`: open its page with `$PY warehouse/thesis/read_page.py URL` (nothing else opens a page; a page read today comes from the kept copy; a long one needs `--chars 400000` into a file under
`runs/c998/PART_mark/` and a search there), find the words, and judge the claim against the page:

- **right**: the page says it, all of it, with that date and that state (ordered is not running; proposed is not final; a draft is not a permit; a bill is not a law).
- **wrong**: anything more, less, older or other. Give the sentence that would be right.
- A computed figure is done again from the page's numbers. A law: is it in force, since when, and does the text say it for this case? A count: whose is it, of what, on what day, and what does it leave out? A lead investor: does the page say "led", of this round?
- A cell on a host listed in `docs/state/c998/closed_hosts.txt`, or with `verdict` closed in the part's own `hosts`, is wrong for that reason. For each host marked "open", read again the terms page it names: if it bars automated readers, the host's cells are wrong.
- For what could have changed since the page's date, look once on the same publisher's site. At most 6 web searches (a result is a lead, not a source).

Write `docs/state/c998/marks/PART_marks.json`: `{"by": "second reader, PART", "day": "2026-12-24", "marks": {"x1": {"mark": "right|wrong", "why": "...", "right_claim": "only when wrong and the page bears a right one"}}}`. Every id has a mark. No em dash.
No other file, no commit, no push, never rm with a wildcard, nobody will answer a question. Reply in at most 10 lines: the counts, each wrong one with the reason, anything later that the store should have.
