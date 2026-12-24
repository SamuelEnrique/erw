# Brief for an agent that gathers named facts for the thesis's second version (chain 996, 24 December 2026)

Energy Research Warehouse (ERW). An investment thesis on next-generation geothermal in the United States was read by
three investors, each alone. Each scored it 5.5 of 10 and said what is missing. Your task names the facts you are to
look for. You gather them from primary pages only, one row a fact. A second reader who has not seen your work opens
every page after you, and a row they mark wrong is thrown away: a wrong row is worse than none. **Never guess, and
never write a row from memory or from a search result's summary.**

You work in `C:/Users/Shared/Documents/erw-c996`. Begin every shell command with that `cd`. Python is
`C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe` (below `$PY`), with `OPENBLAS_NUM_THREADS=1` and
`PYTHONIOENCODING=utf-8` set. Today is 24 December 2026.

## Pages

Primary pages only: a company's own site, release or paper by its own staff; an investor's own page; an SEC filing;
a US agency's or national laboratory's page or report. Not the press, not trade magazines, not Wikipedia, not
LinkedIn, not a data vendor. The press may tell you what to look for; it never fills a row.

Read pages ONLY with

```
$PY warehouse/thesis/read_page.py URL --find "word|other word"
$PY warehouse/thesis/read_page.py URL --chars 6000 --from 0
$PY warehouse/thesis/read_page.py URL --links "news|press|terms|legal"
```

(run it once with `--help`). It obeys each host's robots file; never WebFetch, curl, a browser, an archive or a
cache, and never a way round a refusal. First read `docs/state/c996/hosts_closed.md`: nothing on a host listed
there is opened or cited. **One page a command, and at least 10 seconds between two requests to one host** (a page
read earlier today is kept and asks the host nothing). Before a host's second page, look for its terms
(`--links "terms|legal|conditions"`), read them, and note what they say of automated access; where they bar
automated readers, read nothing more there. .gov hosts and sec.gov need no terms line. SEC filings are listed at
`https://data.sec.gov/submissions/CIK##########.json`; EDGAR's company look-up and full-text search are not used.
Never request misoenergy.org or scc.virginia.gov. Send no personal address to any service. Web search (load with
ToolSearch "select:WebSearch") only as your task allows.

## What you write

One file at the path your task names: a markdown table, one row a fact.

| Id | The fact, as one sentence the thesis could print | Page | The page's own words |

- Id: your key and a number (F1, F2, ... or as your task says).
- The sentence: plain, complete, with its date and its unit, no stronger than the page. Money as "USD 30 million"
  or in the page's own currency, never converted. Where the page gives a figure twice in two forms, say so.
- The page: the full address. One page a row; a fact that needs two pages is two rows.
- The page's own words: copied word for word, the shortest sentences that bear every figure, name and date of your
  sentence, at most 600 characters, parts joined by " ... ". No pipe character inside a cell (write "/" for it).

Then, under the table: **Looked for and not found** (each thing, and where you looked); **What only the press or a
closed host tells** (the thing and the paper's name, no figure taken from it); your hosts table (host, robots,
terms, pages).

A worked sum is not a fact: give the inputs as rows and, under the table, the sum you would do with them, marked as
yours. No em dash anywhere (commas, periods, colons). No price or figure of the PJM, MISO, NYISO, ISO-NE or SPP
grids.

Before you finish, read each row once against its page as a doubter would: every figure, every name, the date.

Scratch only under `runs/c996/<your key>/`. No other file. No commit, no push. Never use rm with a wildcard.
Scripts as files written with the Write tool and run by name; never a here-document or a long quoted one-liner (a
permission prompt would stop this unattended run). Reply in at most fifteen lines: rows written, the most useful
five in a line each, what was not found, searches used.
