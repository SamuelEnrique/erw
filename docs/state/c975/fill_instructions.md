# How a niche's store is filled (chain 975, sessions 31000 on)

For the agent that fills. You work in `C:\Users\Shared\Documents\erw-c975` (a git worktree). Python is
`C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe`. You write ONE file, the fill named in your task, and nothing
else in the repository. You never commit, never push, never change another file. Today is 21 or 22 December 2026 (UTC):
read `date -u`.

## What you make

A JSON file in the form written at the top of `warehouse/thesis/fill.py` (read that text first). It is what an
investor's report on the niche will stand on, so a wrong cell is worse than an empty one. **Never guess.** What no
primary page says is left out of the cell and named in `not_found` with where you looked.

## Which pages count

Primary pages only: the company's own site, release or filing (a newswire that carries the company's own release, such
as businesswire.com, globenewswire.com or prnewswire.com, is that release; an investor's own release about its
investment counts; an SEC filing counts), a regulator, an agency, a court, a grid operator, a stock exchange. Not the
press, not trade magazines, not Wikipedia, not a data vendor, not PitchBook or Crunchbase, not a market-report seller.
The press may tell you what to look for; it never fills a cell.

Find pages with WebSearch (mode "standard"; load it with ToolSearch "select:WebSearch" when it is not there). If its
allowance is spent, go to the company's own site and newsroom directly. Read pages ONLY with:

```
C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe warehouse/thesis/read_page.py URL --find "word|other word"
C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe warehouse/thesis/read_page.py URL --chars 6000 --from 0
```

It obeys robots files, paused publishers and terms, and keeps the text the check reads. Never use WebFetch, curl, a
browser, an archive or a cache in its place, and never look for a way round a refusal: a page it refuses goes in
`permission` (address, why) and you look for another primary page that says the same. A search result's summary is
never a source: open the page. SEC filings: search for the filing's address on www.sec.gov/Archives, or read
`https://data.sec.gov/submissions/CIK##########.json` for a company's list of filings (one line a filing, with its address). `--links WORDS` shows a page's links. Several reads can go in one
command, in the background with `&` and `wait`, so long as they are of different hosts.

## The cells

- `said` is copied from the page, word for word, the shortest sentences that bear the claim (at most 900 characters;
  parts joined by " ... "). It must hold every figure and name in the value.
- **status, today.** A company bought, merged, renamed or listed this year has its present state. A joint venture is
  Private. A company owned by funds is Private. A Subsidiary has one parent.
- **owner.** A Subsidiary's parent; a joint venture's partners with their shares; a fund-owned company's funds; a
  venture-backed company's named backers with `"as": "investors"`.
- **round.** The latest one a primary page gives, of equity. Look for a later one before you settle: search the
  company's newsroom for 2026. A company with no such thing says which kind it is: `joint venture`, `owned by funds`,
  `closely held` (family or employee owned), or, by status, `listed`, `subsidiary`, `nonprofit`, `state-owned`,
  `government`.
- **role.** One line, plain, on what it does in THIS niche today, with the figure that matters when the page gives one
  (its plants and their size, its ports, its customers), and `as_of`. Not a slogan.
- **plants.** Who owns the plant, by name.
- **events.** One sentence with who, what and how much, its day, and its present state (`final`, `followed`, `still
  open`), each with its page. For a thing that runs on, find its latest dated page.

No em dash anywhere in your own words (use commas, periods, colons). Money as "USD 500 million". Plain English.
No figure of PJM, MISO, NYISO, ISO-NE or SPP: the ERW may not republish them. An event of theirs is told without one.

## Before you finish

Run `C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe warehouse/thesis/fill.py check <your file>` and mend every
line it prints until it says clean. Then read your own file once against its pages as a doubter would. A second reader
who has not seen your work opens every page after you; what they mark wrong is thrown away.

Reply in at most fifteen lines: how many cells are filled, what was not found, and which hosts need permission.

## Working beside other agents

Several agents work at once and share one scratchpad. Name every scratch file with your own key first
(`uranium_events_urls.txt`), never `r.sh` or `out`, and never remove a file or folder you did not make.

Never start Python on an empty here-document (`python - <<E` with nothing in it): it does not end, and holds a processor. Put a script
in a file of your own and run that with `$PY`.
