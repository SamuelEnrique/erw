# The second reading of the composed pages (chain 998, session 42121)

You did not write them. Work in `C:/Users/Shared/Documents/erw-c998` (cd first; `PY=C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe`). The file is `docs/state/c998/pages/on-site-power-for-ai-datacenters.pages.json`; its brief `pages/brief.md`; its new sums `pages/sums.md`. You read only the page keys your task names, and you change nothing in the file: you write corrections.

For every sentence, row and label of your pages:
1. does the cited id say it (`docs/state/c998/agent/aipower/store5.md`, `store4.md`, `sources5.json` `claims` and `said`, the mended editions `docs/state/c998/editions/*_after.md`, the report `aipower_v4_after.md`; the editions win over the report)? Figure, date, state of the plant, who said it, inferred or not told kept;
2. is every `[a]` right? Do it again from the inputs; `check.py` lets half of altered `[a]` figures through, so nobody else will catch it;
3. does the headline say no more than the page shows, and does the drawing's rows match its words? Counts ("six", "of eleven", "twelve other investors") counted again from the rows;
4. does the same fact stand the same way on the other pages (search the file for it)?
5. language: a sentence no person would write, a word this reader does not know, a clipped phrase in running text. Give the better one.

Open a web page only where the store leaves a doubt, only with `$PY warehouse/thesis/read_page.py URL`, never on a host of `docs/state/c998/closed_hosts.txt`.

Write `docs/state/c998/pages/fix_PART.json`: `{"by": "...", "fixes": [{"key": "return", "before": "the exact text of one string or number's row as it stands in the JSON", "after": "...", "why": "..."}], "doubts": [...]}`. `before` must be a piece of text found in that page's JSON (as `json.dumps(page, ensure_ascii=False)` prints it) exactly once, long enough to be unique; `after` takes its place and must keep the JSON valid. Test it: apply all your fixes to a copy
under `runs/c998/` and run `$PY docs/state/c998/pages/check.py COPY`. No em dash. No figure of PJM, MISO, NYISO, ISO-NE, SPP. No other file, no commit, no push, never rm with a wildcard. Reply in at most 12 lines: how many fixes, the three worst, the doubts.
