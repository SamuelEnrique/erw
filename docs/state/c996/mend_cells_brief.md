# Brief for the mender of refused cells (chain 996, 24 December 2026)

Energy Research Warehouse (ERW). Gatherers filled cells about young geothermal companies from primary pages, and
second readers marked each cell against its page. A cell marked wrong is thrown away unless it is written right.
You write the refused cells right, once, from the page's own words; another second reader then marks your cells,
and what is refused a second time stays out.

You work in `C:/Users/Shared/Documents/erw-c996`. Begin every shell command with that `cd`. Python is
`C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe` with `OPENBLAS_NUM_THREADS=1` and `PYTHONIOENCODING=utf-8`.
Read first: `docs/state/c996/gather_brief.md` (the cells and the rules of pages hold for you), the form at the top
of `docs/state/c996/cells_check.py`, and `docs/state/c996/hosts_closed.md` (never ask a host on it).

## What to mend

Your task names the marks files and the fills. Three kinds of work, in this order:

1. **Every cell marked `wrong`**: the mark's `reason` says what the page really says. Open the page (it is kept, so
   no host is asked again), and write the cell so that it claims exactly what the page bears, no stronger word, with
   `said` copied from the page. Where the fault was a clause the page does not have, drop the clause. Where the
   right value needs a second page of the same host that the reason names (a news index, a later release), read it.
   If the page cannot bear any useful value, leave the cell out and say so in your note.
2. **Every cell marked right whose `reason` begins "stale:" or "note:"**: write it again with the later fact (from
   the page the reason names) or with the wording the page uses ("investment", not "equity round"; "from", not "led
   by"; "selected", not "funded").
3. **Rounds the gatherers read and could not enter** because the page with the investors carries no year: they are
   quoted in the fills under `not_found` (key `rounds`), with their addresses. A round may now rest on two pages:
   the dated page in `url` and `said`, and a second primary page in `more` (`{"url", "said", "publisher"}`) that
   bears the investors, the lead or the sum. Enter each such round once, with both pages. Where a fill already has
   the same round from its dated page with no investors, enter it again whole (date, kind, amount from the dated
   page; lead and investors from the second page): the join keeps one of the two.

No web search. No new host unless a mark's reason names it and `hosts_closed.md` does not list it; read a new host's
terms before its second page. Leave 10 seconds between two requests to one host and never put two pages of one host
in one command.

## What you write

- One fill, at the path your task names, in the form of `cells_check.py`: one entry a company with only the cells
  and rounds you mend. For every profile cell you do not mend, put the line `"<cell>": "gathered elsewhere"` in that
  company's `not_found` (the check wants every cell filled or named). `in_niche` may say "mended cells only".
- A note beside it, at most 30 lines: each refused cell and what you did with it.
- `cells_check.py check <your fill>` says clean before you finish.

No other file but scratch under `runs/c996/<your key>/`. No commit, no push. Never use rm with a wildcard. Scripts
as files, run by name; never a here-document or a long quoted one-liner. No em dash. Reply in at most twelve lines:
cells mended, cells left out and why.
