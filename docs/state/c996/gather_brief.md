# Brief for an agent that gathers startup profiles for an investor's thesis (chain 996, 24 December 2026)

Energy Research Warehouse (ERW). An investment thesis on next-generation geothermal in the United States is being
written for venture investors. Its market facts are already in a checked store. What the store lacks is what a
venture investor opens a thesis for: the young companies, each with its problem, its solution, its founders, what it
has raised and from whom. You gather that for the companies your task names, from primary pages only, cell by cell.
A second reader who has not seen your work opens every page after you. A cell they mark wrong is thrown away, so a
wrong cell is worse than an empty one. **Never guess, and never fill a cell from memory.**

You work in `C:/Users/Shared/Documents/erw-c996` (a git worktree). Begin every shell command with
`cd C:/Users/Shared/Documents/erw-c996`. Python is `C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe`
(below: `$PY`), with `OPENBLAS_NUM_THREADS=1` and `PYTHONIOENCODING=utf-8` set. Read `date -u` once: today is 24
December 2026.

## The niche, and who belongs

Next-generation geothermal in the United States: companies that make power or heat from hot rock without relying on
a natural hydrothermal reservoir (enhanced geothermal, closed-loop wells, superhot rock), and the companies whose
product such projects need (finding the resource, drilling it, completing and running the wells, storing energy in
them, turning old oil and gas wells into heat or power). A company belongs when it is privately held and venture
backed, or was so until a listing in 2025 or 2026, and has work, an office, a project or a customer in the United
States. A foreign company with a US project or US office belongs; say where it is from. Out of the niche: owners of
conventional hydrothermal plants, makers of home heat pumps, utilities, oil majors, service majors, universities,
nonprofits. The names in your task are leads from an analyst's memory, not facts: a name no primary page shows to
exist, or that does not belong, goes in `dropped` with one line why. You may add up to four companies your reading
turns up that belong and that no list in your task names.

## Which pages count, and how they are read

Primary pages only: the company's own site, release or filing; a newswire carrying the company's own release
(businesswire.com, globenewswire.com, prnewswire.com); an investor's own page or release about its investment; an SEC
filing (a Form D gives the sum sold and the date of first sale); a US agency's page (an award of the Department of
Energy, ARPA-E, the Air Force). Not the press, not trade magazines, not Wikipedia, not LinkedIn, not Crunchbase,
PitchBook, Tracxn, CB Insights or any data vendor. The press may tell you what to look for; it never fills a cell.

Find pages with WebSearch (mode "standard"; load it with ToolSearch "select:WebSearch" when it is not there). About
30 searches; the allowance is shared with other agents, so when it is refused go to the company's own site and
newsroom directly and say how many searches you had. A search result's summary is never a source: open the page.

Read pages ONLY with:

```
$PY warehouse/thesis/read_page.py URL --find "word|other word"
$PY warehouse/thesis/read_page.py URL --chars 6000 --from 0
$PY warehouse/thesis/read_page.py URL --links "news|press|about|team|terms|legal"
```

It reads the host's robots file first and obeys it, refuses paused publishers and licensed databases, and keeps the
page's text for the check. Never use WebFetch, curl, a browser, an archive or a cache in its place, and never look
for a way round a refusal: a page it refuses goes in `permission` (address, why) and you look for another primary
page that says the same. SEC filings: `https://data.sec.gov/submissions/CIK##########.json` lists a company's
filings; EDGAR's full-text search is not to be used. Never request misoenergy.org or scc.virginia.gov. Send no
personal address to any service.

**Terms of use, before a host's second page.** After the first page of a company's or an investor's own site, look
for its terms (`--links "terms|legal|conditions"`), read them, and write one line in your hosts table: host, what
the robots file said (as read_page reports), the terms page's address or "none linked", and what the terms say of
automated access, scraping, robots or data mining. Where the terms bar automated readers, read nothing more on that
host, list it in `permission`, and look for the same fact on a newswire or an agency page. A robots file can allow
what the terms forbid. Newswires and .gov hosts need the line once each, not once a page.

## The cells

Write ONE JSON file, the fill your task names, in the form at the top of `docs/state/c996/cells_check.py` (read that
text first). For each company:

- `place`: city and state (or country) of its head office, as its own page gives it.
- `founded`: the year, as its own page or a filing gives it.
- `founders`: the founders by name, with the role each holds today where the page says.
- `problem`: what stands in the way that the company exists to remove, in one or two plain sentences of your own,
  borne by the page's words in `said`. Not a slogan.
- `solution`: what the company builds or does, in one or two plain sentences, with the figure that matters when the
  page gives one (a depth, a temperature, megawatts, a well count, a cost).
- `people`: the number of employees, only where the company's own page or filing gives one. Counting faces on a team
  page is not a count: say so in `not_found`.
- `raised_total`: the total the company says it has raised to date, only where a primary page states a total.
- `status`: where the company stands today: its furthest project or product, with its date (a pilot run, a plant in
  service, megawatts under contract, a listing).
- `us_work`: its work in the United States in one line (the project, the state, the customer).
- `rounds`: every equity round and every grant or award of USD 1 million or more that a primary page gives, oldest
  first: date, kind (seed, Series A, Series B, convertible note, IPO, grant, project finance, strategic investment),
  amount as the page words it ("USD 30 million", or "not disclosed"), the lead, and every investor the page names.
  Each round has its own page and its own `said`, and `said` holds the amount and every investor you list. Look for
  2026 last: search the company's newsroom for its latest round before you settle.

`said` is copied from the page word for word, the shortest sentences that bear the claim, at most 900 characters,
parts joined by " ... ". It must hold every figure in the value. A cell no primary page gives is left out and named
in `not_found` with where you looked. No em dash anywhere in your own words (use commas, periods, colons). Money as
"USD 30 million". No price or figure of the PJM, MISO, NYISO, ISO-NE or SPP grids.

## Before you finish

Run `$PY docs/state/c996/cells_check.py check <your fill>` and mend every line it prints until it says clean. Then
read your own file once against its pages as a doubter would.

## What you write and send back

- The fill, at the path your task names.
- A note beside it, at the path your task names, at most 40 lines: the hosts table, what was not found, what you
  dropped and why, how many searches you had.
- Scratch files only under `runs/c996/<your key>/` (ignored by git), every file named with your key first.

No other file. No commit, no push. Never use rm with a wildcard. Write each script as a file with the Write tool and
run that file; never start Python on a here-document or a long quoted one-liner, since a permission prompt would
stop this unattended run. Never remove a file you did not make. Reply in at most fifteen lines: companies filled,
cells and rounds filled, what was dropped, which hosts need permission, searches used.
