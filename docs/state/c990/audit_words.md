# The launch audit: what can open on 4 January 2027

Energy Research Warehouse (ERW), chain 990, 22 December 2026, from the portable laptop. Second version, kept current
until the chain ends. Read on `origin/main` at `578d7259fe`, a production build on this machine with every page's release line
opened, as a visitor with no cookie. Nothing was landed and production was not touched.

**In one paragraph.** Many tools can open, as you asked. Of the nineteen addresses that make up your sixteen tools,
<<tr>> are ready now, <<tm>> are ready once named mends land, and <<tn>> should wait: Thesis Builder (no report to show),
the Datacenters tracker (its list is held) and Deals (every deal is held). No page fails to load, none is wider than a
phone, and every checked figure agrees with its table: 14,933 match, and 3 more on the home page had only been overtaken by a
newer price. That check cannot see a wrong table or a wrong name, and four faults of that kind were found by reading: rows
C990-1, C990-25, C990-32 and C990-33. The rest of what is wrong is how the pages open and speak: on a phone the newest years
are off screen, the first lines are table names and licenses, and few pages say their answer in a sentence.

## The table to read first: the tools

<<tools>>

## What needs your word

Each was looked for in your decided rulings and is not answered there.

1. **Do Batteries and Generators open on 4 January?** Your word of 4 December was "batteries are out" and the seller's files
   gated; your word of 21 December is "every tool that is ready". Both tools are ready but for the gate on their own files.
   Recommended: open both, with row C990-2 in the same landing. If not, the storage pages and the battery game need the same
   answer.
2. **May a visitor use the download button?** The code answers 403 "until the owner rules". Recommended: yes for public
   tables; the held ones are already refused by name. Until then row C990-26 hides the four dead links.
3. **Which reports does Thesis Builder show?** Without one or two finished reports that you approve it is a form nobody may
   use. It also needs a public kind of viewer; today a visitor gets 404 whatever the release line says.
4. **More findings for Research.** The 14 you approved ended on 17 December, so on 4 January "Today's finding" would be 18
   days old. Recommended: approve at least 14 more before the day.
5. **Ask's ceiling.** USD 3 a day and USD 30 a month, at about USD 0.043 a question, is about 70 questions a day for
   everybody, and the month's money lasts ten full days. Decide whether launch month gets more.

## What is wrong across the whole site

One landing each, the first four before anything else.

| Row | What | Pages it frees |
|---|---|---|
| C990-1 | The stacked mix chart is painted over in red when batteries charge | Grid, both pages |
| C990-25 | Three hubs of Texas are all called "ERCOT HB_HUBAVG", so a ranking of five grids lists ERCOT three times | Datacenters, grid by grid |
| C990-33 | The event pages' charts draw a table held for a license, beside figures that say "license needed" | the event pages: must land before any of them opens |
| C990-2 | A tool's own files stay shut when its page opens | Batteries, Generators, problem sets |
| C990-3 | On a phone a wide chart opens on its oldest years; it should open on its newest | 9 pages |
| C990-5 | "This page is in review", "version 1 pending release", "not in the site's live set" shown to visitors | 12 pages |
| C990-4 | 38 of 106 addresses tell search engines to stay away, whatever the release line says, and there is no sitemap | every page that opens |
| C990-38 | Session numbers and "the owner's ruling" printed for visitors | more than 60 pages, most by one line of code |
| C990-6 | Nine charts give a value only to a slow mouse, never to a finger | Queues, Board, Where power is cheap, Storage's build-out and owners, the awards |

Three things recur on nearly every page and are design, so they are here and not in a row: the phone menu wraps to three
lines above every page; "Decisions on this page (each with its default and its source on hover)" reads as an internal
log to every reader who noticed it, and a phone has no hover; ERW, ERCOT, CAISO and SPP are never spelled out.

## The other pages

<<pages>>

## The three sorts

<<sorts>>

## How it was read

- **Pages.** <<n>> addresses, each opened at 1280 and 390 px in a real Chrome (a finger at 390). Not judged on their own:
  the second draft report, the tour's first stop, `/data/methods` (the index of the notes), one price hub's page, a second
  address of the Lower 48's mix, and the real leases (internal).
- **Values.** The site's own `check-values.mjs` over 192 addresses. 18 pages failed it, none for a figure: `/policy` has no
  figure to check, and 17 addresses of PJM, NYISO, ISO-NE and MISO answer a visitor 404 (row C990-27).
- **Strangers.** <<reads>> pages were each read by a new reader (a Claude model, not a person) that saw only the pictures
  and the words, wrote what it understood from the first screen before opening the rest, and knew nothing of the project.
  Their words are in `docs/state/c990/reads/`. A page with none says so below.
- **Links.** 531 links from 105 pages were opened as a visitor. 12 fail: the battery's 3 files, the seller's 3, the
  Roundup's picture, the 4 refused downloads, and `/thesis`, linked from the menu of about 100 pages.
- **Held figures.** The site's own `check-holds.mjs` over 104 pages lists 23 figures, all of Texas's and California's bills or
  a load typed by the reader, none of a held grid. It does not read a chart's lines: row C990-33 was found by hand.
- **The battery game** was played to its end in all three modes at 390 by 664 and 390 by 844 px, by a script, with a finger's
  events and the site's own calls blocked.
- **Load times** are this machine's, not Vercel's: read them against each other. The slow ones are Supply (9.4 s) and
  Equities (8.0 s).
- **Not tested:** a real phone, Safari or Firefox, load from many visitors at once, and Ask or Thesis Builder with a model
  (the budget is USD 0 and the key is shut until 1 January).

The measurements: `docs/state/c990/measure.csv`. The scripts: `docs/state/c990/tools/`.

## Every page

"Finger" counts only the charts tapped (at most 3 or 4 a page).

<<each>>
