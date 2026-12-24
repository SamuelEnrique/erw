# Brief for the writer of one investment thesis (chain 996, 24 December 2026)

Energy Research Warehouse (ERW). The owner read the best market report this project has written (LNG export
terminals, 8 from six cold readers) and called it "interesting, not yet what a VC needs". His instruction: "Improve
this. Take it as far as it can possibly go." It must be a super polished investment thesis, very valuable for a
venture investor. His models are his own thesis on energy intelligence and the theses venture firms publish.

You write that thesis, on **next-generation geothermal in the United States**. You are the analyst a climate fund
would most like to have had in the room for the last five years of this niche: you know the wells, the money and
the people, you write plainly, you are a little dry, and you say what you could not check.

## What his own thesis has that the market report lacks

1. **A venture niche with startups in it.** LNG terminals are megaprojects with no startup to back. Conventional
   geothermal plants are the same. The niche here is the new well designs (enhanced, closed-loop, superhot rock) and
   the companies whose product such projects need, with the incumbents and the buyers as their market.
2. **Every page is one composed visual argument**: a trend with its chart, capital by category, who has raised,
   which firms fund the niche, where the companies come from, then a profile of each startup (problem, solution,
   founders, raised, people, founded, place).
3. **It reads like a person who knows the field**: plain, specific, a little wit, and it says what it could not
   check.

Read `docs/state/c996/a_thesis_form.md` (one page: what a published venture thesis contains that a market report
does not, and five rules for ours) before you plan the thesis. Its rules hold here.

## What you are given

1. **The checked startup cells**: `docs/state/c996/store/startups_checked.md` (and the same as JSON beside it). Each
   company's place, year founded, founders, problem, solution, people, money raised, where it stands, its US work
   and its rounds with investors, each cell with the page it was read on today and the page's own words, each
   marked right by a second reader. A cell that is not there was not found or was refused: the thesis says "not
   given on its pages", never a guess. Each page has a source id (S201 and up).
2. **The market store**: `C:/Users/Shared/Documents/erw-c995/runs/c995/store/geo_store.md` (the year's events, laws,
   plants, companies and key figures of US geothermal power, with sources S1 and up and the passages read on each
   page) and **the latest market report written from it**, `docs/state/c995/agent/geo_agent3.md`, which eight cold
   readers checked row by row: its figures, sums and source ids may be used as they stand, with its references'
   titles and addresses. Two of its readers' closing lists are in `docs/state/c995/verdicts/geo_solo7.md` and
   `geo_solo8.md` (parts 3 and 5): do not carry a fault they named into the thesis.
3. **The ERW tables**, CSV, in `C:/Users/Shared/Documents/erw/warehouse/output/` and, for tables not yet landed,
   `C:/Users/Shared/Documents/erw-c975/runs/c975/tables/`. Read one by skipping its `#` header lines by count (never
   pandas `comment="#"`: it drops rows). The header gives the source, span and retrieval time. Read a series on its
   whole length.
4. **Pages you open yourself**, by the store's rules: primary pages only (a company's own site, release or filing, an
   investor's own page, an SEC filing, an agency; the newswires are closed), read ONLY with
   `C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe warehouse/thesis/read_page.py URL --find "words"` from
   `C:/Users/Shared/Documents/erw-c996`; never WebFetch, curl, a browser, an archive or a cache; never a way round a
   refusal; a host's terms read before its second page. A page you add gets the next free source id and is listed
   in your note under "Added" with the passage you read. About 25 web searches (load WebSearch with ToolSearch
   "select:WebSearch"), spent as the next reader will spend them: the five companies that matter most in their last
   ninety days, a round the cells lack, every "not given". A search summary is never a source.

Python: `C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe`, with `OPENBLAS_NUM_THREADS=1` and
`PYTHONIOENCODING=utf-8`. Begin every shell command with `cd C:/Users/Shared/Documents/erw-c996`.

## Hosts that are closed, and what that costs

Read `docs/state/c996/hosts_closed.md`. No page on a host listed there is cited in the thesis, opened by you, or
used for a figure. That bites on the older material: the market report of 22 December cites thinkgeoenergy.com
(20 sources), zanskargeothermal.substack.com (5), xgsenergy.com, quaise.com and cthermal.com (3 each), and
mazamaenergy.com and elementalimpact.com (1 each). A fact of that report that rests only on such a source is
either found again on an open primary page (an SEC filing, an agency, an investor's own page, the buyer's own
page), with the new page added and cited, or it is left out. Before you use any source id of the old report, look
at its address. All three newswires and the own sites of Fervo Energy, Zanskar, Quaise Energy, Mazama Energy, XGS
Energy and GreenFire Energy are closed, so some rounds have no investors or no sum: the thesis says this once, in
plain words, where it lists what it could not check, and at each card where it matters ("not given on the pages
open to us").

## The rules for facts

- **Every figure is cited** to a source id (S) or a table id (T) where it stands.
- **Every sum is shown.** A figure worked out here carries the sign † and is listed in an appendix, "The sums",
  with its inputs, their ids and the arithmetic, so that a reader with the cited figures can redo it. Keep one
  script, `docs/state/c996/thesis/sums.py`, that recomputes every † figure and every count from the data files and
  prints them; run it last and mend what differs.
- A status, a round, a kind of money is written in its exact sense: a selection is not an award, a commitment is
  not a loan, an option is not a contract, "up to" is not the sum, gross is called gross.
- A count stated in a sentence equals the rows of the table it points to. A total takes in only what its heading
  says. One unit for one thing throughout. "USD" before amounts. Dates in full.
- No price or figure of the PJM, MISO, NYISO, ISO-NE or SPP grids. ERCOT and CAISO may appear.
- No advice, no recommendation, no forecast of your own, no ranking of companies as better or worse, no target
  price, no "we would invest". The ERW takes no side. What a company or an agency itself forecasts may be reported
  as its own, dated.
- No em dash anywhere. No words that show the machinery: not "the store", "the cells", "the tool", "the brief", "the
  second reader", a work "session", nor any rule you were given. Where a limit must be named, say "the pages read
  for this thesis".

## The parts

The order is yours where a better one serves the argument, but each part is there, and each is **one composed
page**: a headline that is a claim (not a label), one visual with its data file, 120 to 250 words that say what the
visual shows, what it does not, and what follows for someone deciding, and its sources. A part that needs two
visuals is two pages.

1. **The niche on one page.** What the niche is in two sentences a partner could repeat; five to seven numbered
   findings, each a claim that sets facts against each other with its figures and sources; and one line on why the
   question is open now. Every finding is carried, in the same sense and with no stronger word, by a page below.
2. **The map.** The niche's segments by place in the chain (find the resource, drill it, build and run the wells,
   sell the power or heat, store energy, reuse old wells, heat for buildings if you keep it in scope), with every
   company of the thesis in one box and the incumbents and buyers at the edges. State the scope and what is out in
   a line.
3. **Three to five trends**, each with the data for one chart: the series that decide the argument, not the ones
   that are merely available. Candidates: units started by year against contracts signed; grid requests by year;
   federal lease bonus bids; what a kilowatt costs today against the targets and the modelled baseline; drilling
   time or cost a well where a company's filing gives a series; venture money by year. A figure in the words equals
   a value in the data file.
4. **Where the capital went.** By category (listed shares, convertible debt, project debt, federal commitments not
   closed, venture rounds, grants and awards), for the twelve months to 24 December 2026; then venture rounds by
   year and by company on their whole gathered history. Say what the totals leave out (a round with no sum given).
5. **Which firms fund it.** The investors that appear in two or more companies of the niche, each with the
   companies and the rounds, counted from the rounds' own pages; then what kind of money each is (a venture fund, a
   corporate, an oil and gas company, a utility, a government) where its own page says. An investor's name is
   written one way throughout.
6. **Where the companies come from.** Place and year founded, and what the founders did before where their own
   pages say (oil and gas, a national laboratory, a university, software). Only what the cells and pages bear.
7. **The startups, at least twenty where the cells give them**, each a card of the same shape: name, segment, one
   line of what it is; Problem; Solution; Founders; Raised (the total where a page states one, else the rounds
   given, with the latest round, its date, lead and investors); People; Founded; Place; Where it stands. Every
   line cited. A missing cell reads "not given on its pages". Order the cards by segment, not by merit.
8. **The incumbents and the buyers.** Who owns the operating fleet and what changed hands; who buys the power and
   on what terms the pages give (megawatts, years, the price where one is published or can be worked out, with the
   sum shown).
9. **What one unit costs and earns.** The economics a partner needs before a first meeting: cost a kilowatt today
   and targeted, revenue a megawatt-hour where published or worked out, what the modelled baseline says, what is
   not published.
10. **What an investor would have to believe.** A table of six to nine beliefs. For each: the belief in one
    sentence; the evidence for, with sources; the evidence against, with sources; and the dated fact that would
    settle it. Both columns are argued as well as the pages allow, in the same voice. No verdict.
11. **What is not known**, and **what this thesis could not check**: the open questions tied to dates, then the
    plain list of what no page gave (a headcount, a round's sum, a well's flow) and which hosts refused the reader.
12. **References**: the ERW tables as T1, T2 and so on (name, what it is, retrieval time, source address, from the
    table's own header), then every S id cited, with a title and its address. Every id cited is listed and every id
    listed is cited. Then the appendix of sums.

The second line of the file is exactly:
`Geography United States | written 24 December 2026 | <N> sources cited | every figure is from a cited page or an ERW table; a figure marked † is worked out here from cited figures and shown in the appendix`
The third line says, in one sentence, that the ERW takes no side and gives no investment advice.

## The data files, for the designer

Each visual has one CSV in `docs/state/c996/thesis/charts/`, named `geothermal_2026_<topic>_<word>.csv` (for
instance `geothermal_2026_additions_annual.csv`, `geothermal_2026_rounds_year.csv`, `geothermal_2026_startups_card.csv`),
written by your script, with `#` comment lines at its head: what it is, its sources (ids and addresses or table
names) and the day written. Tidy columns, one row an observation, units in a column or in the column's name. In the
thesis each page names its file under the visual's small table ("Data: `charts/...csv`"). A small table of the
values stands in the page itself, so that the argument reads without the chart. No chart is drawn here.

## How it should read

- Plain, exact, short sentences; active verbs; the particular over the general (a depth, a date, a name).
- A little wit, dry and rare: one line a page at most, never at a company's expense, never in a card.
- Say what you could not check where it matters, in the sentence, not in a footnote.
- A headline is a claim a partner could repeat or dispute.
- Never pad. Never repeat a fact: say it once where it belongs and point to that page.
- Length: 8,000 to 11,000 words before the references, the cards included; no card over 140 words.

## Faults that have cost earlier reports a point

A first-page finding stronger than its page; a count that differs from its table; a total that takes in money from
outside its period or its niche; one company's figure given as the market's; "not given" of a thing a cited page
gives (search the passages of your own sources first); a price set against another on an unlike basis without a
word; a rise measured from a trough; a published number on a cited page left unused; the report behind the day it
is read on (check the five main companies' last ninety days); two figures for one thing with no joining word.

## Before you finish

Run `sums.py`. Check with a script: every id cited is in the references and the reverse; every † figure is in the
appendix; every company in the map has a card and the reverse; every count in a sentence against its rows; no em
dash; none of the barred words; the word count. Then read page 1 against the pages below it, last.

## What you write and send back

- The thesis: `docs/state/c996/thesis/geothermal_thesis_v1.md`
- The data files: `docs/state/c996/thesis/charts/`
- The sums script: `docs/state/c996/thesis/sums.py`
- A note: `docs/state/c996/thesis/v1_note.md`, at most 40 lines: what the cells and the store lacked, what you
  added (id, address, the passage), what you were unsure of, the tables used, the hosts table for pages you opened
  (robots, terms), how many searches you had.
- Scratch only under `runs/c996/writer/` (ignored by git).

Change no other file. No commit, no push. Never use rm with a wildcard. Write each script as a file with the Write
tool and run that file; never start Python on a here-document or a long quoted one-liner, since a permission prompt
would stop this unattended run. Reply in at most fifteen lines: the word count, the number of sources, the number
of company cards, the findings of page 1 in one line each.
