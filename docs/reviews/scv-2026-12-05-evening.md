# For Samuel, 5 December evening: the pages to the mockups (a 30-minute read)

Chain 800, session 14000, one window on the desktop from 17:45 PST. Pictures are a reviewer's first screen at 1280 px, from local builds with the reviewer link on (before: main at 17:50 PST; after: the branch as gated). Your earlier page, [`scv-2026-12-04.md`](scv-2026-12-04.md), still holds the reviewer link's steps.

## In short

- Eight landings tonight (L27 to L34), each gated in full and snapshotted: no live page changed beyond L27's expected menu HTML. The site stays private; the reviewer link stays off.
- Every page you listed is now built to its mockup: `/start` (one answer, today's finding, five tools), the counts from STATUS.md, the six-link menu, Thesis, About, Grid Mix, Ask, Research, Data, All grids.
- No figure changed. Nothing a reader could reach was removed: it folds or sits behind a tab.
- 27 yes/no questions below, each with a default that holds if you say nothing. The ones worth your minute: Thesis 3 (new fold wording), All grids in the cold read (1), and the phone menu.

## Where it stands

- L27 landed (`bc53ce78a`, deployed 19:17 PST): `/start`, the counts, the six-item menu, Research, Grid Mix, findings 1 to 14, question 15, questions 13, 16, 18.
- L27's snapshot of the 29 live pages: 348 differences, all one change, expected: the menu in the HTML every browser first receives (12 lines a page) is now the reviewer's six links, where it was the filtered dropdowns; since session 12210 that HTML always carries the reviewer's menu, so no battery or game name is in it. A visitor's browser shows no menu link, before and after (checked on `/demos` and `/`).
- L28 landed (`1942a9a89`, deployed 20:22 PST): Thesis, About, Data, Ask, All grids; the menu in ink; one more question 18 title. Snapshot of the 29 live pages: no difference.
- L29 landed (`382aadb61`, deployed 21:00 PST): Research tabs and library, Grid Mix navigation. Snapshot of the 29 live pages: no difference.
- L30 landed (`46d8989c4`, deployed 21:42 PST): Thesis closing folds, the Data page's "What Datacenters reads" table. Snapshot of the 29 live pages: no difference.
- L31 landed (`ba90f3aa5`, deployed 22:24 PST): `/start` finding sentence first and the newest demand hour; `/ask` stored answer. Snapshot of the 29 live pages: no difference.
- L32 landed (`f5e70f320`, deployed 23:01 PST): three cold-read fixes on `/ask`, `/data`, `/about`. Snapshot of the 29 live pages: no difference.
- L33 landed (`63105bbd6`, deployed 23:36 PST): the Grid mix's older hour explained; `/start` names the load zone in words. Snapshot of the 29 live pages: no difference.
- L34 landed (`535e61776`, deployed 00:40 PST): `/start` names the CAISO and SPP hubs in words. Snapshot of the 29 live pages: no difference.
- The site stays private; the reviewer link stays off. No figure changed: every page computes what it did. Nothing is lost: what left the first screen folds.
- Reviewer walk on the build of L28 to L31 (live data): the menu reads Grid, Datacenters, Ask, Research, Thesis Builder, About on every page; `/start`, `/ask`, `/research`, `/about` and `/data` show no held-grid or storage word. Held-grid names remain where your 4 December ruling keeps them: EIA's rows on the Grid pages and All grids' "license needed" rows.

## Done on your word tonight

- Findings 1 to 14 approved. The seven for 18 to 24 December are not in the file and stay unapproved. `/research` and `/start` pick the day's finding by Pacific date: on 5 December, "U.S. LNG exports as a share of dry gas production".
- Question 15: "Transmission and interconnection software" is off a reviewer's Thesis showcase and shut at its own address to a reviewer; the internal view keeps it. A reviewer sees one report, nuclear restarts.
- Defaults applied: 13 (`/start` and `/ask` say 15 questions a day, the count the server enforces); 16 (a held grid's Network panel says "for ERCOT, CAISO and SPP" to a reviewer); 18 ("Datacenters" in the tab, the method notes' titles, the All grids CSV heads and two Research cards).

## Start (`/start`)

- Before / after: ![before](scv-2026-12-05-evening/start_before.jpg) ![after](scv-2026-12-05-evening/start_after.jpg)
- Changed: one answer first (grid, size, Show: the same three figures Datacenters gives for that load), then today's finding with its chart, then the five tools as a table, one live figure each.
- Counts lead with STATUS.md: 200,449,841 rows, 718 tables; 601 tables and 176,100,660 rows public. Then the site: 84 tables with public rows, 19,667,701 rows. Your "200M+ rows" matches.

Questions (the default holds if you say nothing):
1. "Public" on the warehouse line is STATUS.md's word (601 tables); the site's line says "84 tables with public rows". Keep both? Default: yes.
2. The Research row shows findings shown so far ("2 findings"), not one finding's figure as in the mockup: a finding's file has no single headline field. Keep? Default: yes.
3. The Thesis Builder row shows "24 sources" (the nuclear report), not the mockup's "3 to 5 minutes", a typed expectation. Keep? Default: yes.
4. The finding's chart plays once as it scrolls into view, as on Research. Keep? Default: yes.

- L31 (landed): today's finding's sentence now comes before its chart, as the mockup reads; the Lower 48's demand on the tools table reads the newest hour (EIA runs a day or more behind, and the old two-day window would have emptied).
- After (L31): ![after](scv-2026-12-05-evening/start_after2.jpg)

## Thesis Builder (`/thesis`)

- Before / after: ![before](scv-2026-12-05-evening/thesis_before.jpg) ![after](scv-2026-12-05-evening/thesis_after.jpg)
- Changed: leads with "3 to 5 minutes a report" and "7 tabs, each cited", then the table "What a report holds" (from the page's stage list), then the one finished report.

Questions:
1. Show "USD a run" beside the minutes, as the mockup does? Default: no; the cost stays on the report card.
2. "Where it comes from" keeps the page's words ("EIA data", "Web sources"), not the mockup's. Keep? Default: yes.
3. L30 (landed): the run-limit line folds as "Runs from this link: up to 2 a day"; two closing folds under the report, "How a run works, step by step" and "What a report does not do: pick a winner", worded from the method note (new words: read them). Keep that wording? Default: yes.
4. The "Try" list (from main, not tonight) suggests "Interconnection study automation software", close to the report you took off the showcase. Swap it for another example? Default: no.

- After (L30): ![after](scv-2026-12-05-evening/thesis_after2.jpg)

## About (`/about`)

- Before / after: ![before](scv-2026-12-05-evening/about_before.jpg) ![after](scv-2026-12-05-evening/about_after.jpg)
- Changed: the warehouse's counts lead; the site's four counts are their second line. About, Data and methods, Terms beside the title. The three grids' raw rows are one short table (full tables fold under it); "Where it comes from" and "Who is behind it" are one section; the glossary folds. 749 visible words to 556.

## Data and methods (`/data`)

- Before / after: ![before](scv-2026-12-05-evening/data_before.jpg) ![after](scv-2026-12-05-evening/data_after.jpg)
- Changed: the counts under the title; every long list (all tables, publishers, Python/Stata/R, the data standard) folds under one row. 3,320 visible words to 378; every row and source is inside its fold.

Questions:
1. Keep the "On this page" link row now that its sections fold? Default: yes.
2. L30 (landed): "What Datacenters reads, and where it comes from" under the counts: the three tables the Datacenters page names, each with its publisher and kind, no figures. The mockup also lists `ercot_zone_prices_history`, which the page does not name. Keep the three? Default: yes.

- After (L30): ![after](scv-2026-12-05-evening/data_after2.jpg)

## Ask (`/ask`)

- Before / after: ![before](scv-2026-12-05-evening/ask_before.jpg) ![after](scv-2026-12-05-evening/ask_after.jpg)
- Changed: the question in a sand panel at the left with four starter questions (four more in a fold); the answer at the right; the hover's words became the fold "What Ask can answer, and what it cannot".

Questions:
1. Fill the first starter question into the box at first sight, as the mockup does? Default: no; the box stays empty with its placeholder.
2. The limit line says "Up to 15 questions a day", not the mockup's "on this link" (the 15 is per address, for everyone). Keep? Default: yes.

- L31 (landed): the right half no longer stands empty: one answer the box gave on 19 October 2026, stored as given (ERCOT's load-weighted price at HB_HUBAVG, July 2025, 34.18 USD per MWh), with its table, filter and day. No model call; it goes once the reader's own answer comes.
- After (L31): ![after](scv-2026-12-05-evening/ask_after2.jpg)

Questions (L31):
1. Keep the stored answer at the right until the reader asks? Default: yes.

## Research (`/research`)

- Before / after: ![before](scv-2026-12-05-evening/research_before.jpg) ![after](scv-2026-12-05-evening/research_after.jpg)
- Changed: today's finding leads with its latest value large (14.0% in 2025, with 2015 and 2024 beside it), its sentence, then the chart narrower. A chart with no single series over time leads with its sentence alone.

- L29 (landed): tabs "Today" and "Library" on the title's row. Today: a "Find a finding" panel at the left (topic, grid, Show opens the Library filtered), today's finding at the right, then the days before it and a compact "From the library" table of the 8 cards (no figures). The Library tab holds the cards and filters as before; `?view=library`, a filter in the address or a card link opens it. Height at 1280: 9,921 px to 2,447 (Today).
- After (L29): ![today](scv-2026-12-05-evening/research_after2.jpg) ![library](scv-2026-12-05-evening/research_library_after2.jpg)

Questions:
1. Lead with the chart's latest value as the large figure? Default: yes.
2. Keep the small page index ("Today's finding, The days before it, Findings library") under the tabs, though it partly repeats them? Default: yes (tests pin it).
3. "From the library" without the mockup's 2019 and 2025 figure columns (Finding, What it found, Grids)? Default: yes, no figure moves.

## Grid Mix (`/grid?view=mix`)

- Before / after: ![before](scv-2026-12-05-evening/gridmix_before.jpg) ![after](scv-2026-12-05-evening/gridmix_after.jpg)
- Changed: demand large first, the same hour a week earlier and carbon intensity beside it; the five largest sources as bars; the opening paragraph folds under "About these figures". 945 words to 831.

- L29 (landed): four rows above the figure become two: the title with the four views at the right on one rule, then one band holding the grid tabs and the EIA region fold. The figures start about 130 px higher. Every address and control is as it was.
- After (L29): ![US48](scv-2026-12-05-evening/gridmix_after2.jpg) ![ERCOT](scv-2026-12-05-evening/gridmix_ercot_after2.jpg)
- Not done: the mockup's "The hour in figures" table; its five figures are already on screen, and a table would move or repeat them.
- The "Generation mix, as a table" block lists PJM, MISO, NYISO and ISO-NE rows to a reviewer. Left as it is: your ruling of 4 December keeps EIA's public figures for those grids.

Questions:
1. For the Lower 48, the week-earlier demand replaces "Net export: by grid" beside demand, as the mockup shows. Keep? Default: yes.
2. Keep the grid's own name as the title ("The Lower 48 states") rather than the mockup's "The grid"? Default: yes.
3. Keep the grid choice as a band across the page rather than the mockup's left panel (which would move the Ask column)? Default: yes.

## All grids (`/cost-of-power?view=allgrids`)

- Before / after: ![before](scv-2026-12-05-evening/allgrids_before.jpg) ![after](scv-2026-12-05-evening/allgrids_after.jpg)
- Changed: the counts are the headline (19 hubs and load zones priced, 3 of 7 grids, 48 rows); the count line folds; sort line and download under the table. Held grids' rows still read "license needed".
- Not closed: the table is wider than the column, so the right-hand columns scroll (as before). The mockup's five columns would mean folding columns: left for your word.

Questions:
1. Fold the table to the mockup's five columns (the rest one click away)? Default: no, not before Sunday.

## Datacenters (`/cost-of-power`), not on tonight's list

- Its mockup ends after "What it costs" with four folds (assumptions, each month, Texas delivery, method). The page draws five more sections open below that (how often power was scarce, how clean, how soon, which option is better, what matters most): about 7,600 px at 1280.

Questions:
1. Fold those five sections under "What it costs", each a Fold that states its answer, as the mockup's folds do? Default: no, not before Sunday (it is the page with the most tests pinned to its layout).

## A cold read (a reader who saw no argument), and what came of it

L32 fixes three of its findings: the stored Ask answer's file path moves into a hover; `/data`'s Datacenters table shows "Last read" and names its shared report once, where one long line repeated three times; `/about` says in one line how Ask, Research and Thesis Builder read the warehouse, beside the map of the two tools that name their tables. Pictures: ![ask](scv-2026-12-05-evening/ask_after3.jpg) ![data](scv-2026-12-05-evening/data_after3.jpg)

Its other findings, as questions:
1. All grids: 29 of 48 rows read "license needed" or "paused", and the wide tables clip at the right edge. Show the 19 priced rows first and fold the held grids into one line? Default: no, not before Sunday (your 4 December ruling keeps those rows; the page carries the most tests).
2. ERCOT's Grid page: demand and the mix showed two hours under two headings. Done in L33: when the mix's hour is older, one line under its heading says it is read from EIA's table of generation by fuel, whose newest hour comes later. ![ercot](scv-2026-12-05-evening/gridmix_ercot_after3.jpg) Keep? Default: yes.
3. Research's library titles ("TILL QUEUE DO US PART") hide the finding. Plain claims as titles? Default: no (the cards' own titles, as you approved them).
4. Jargon on first screens ("LZ_NORTH", "HB_HUBAVG", "Gravity"). Done in L33 on `/start` only: "the North load zone (LZ_NORTH) in ERCOT", from the Datacenters index's own name; the CAISO and SPP hubs have no name there and keep their codes. ![start](scv-2026-12-05-evening/start_after3.jpg) L34 names the hubs the same way: "the SP15 trading hub (TH_SP15_GEN-APND) in CAISO", "the North hub (SPPNORTH_HUB) in SPP". Name "Gravity" in words too, next session? Default: yes.
5. The counts appear on `/start`, `/about` and `/data` as four figures in one breath. Keep, as you asked for them? Default: yes.

## On a phone (390 px), first screens

- ![phone](scv-2026-12-05-evening/phone_390_sheet.jpg) Start, Grid, Datacenters, Ask, Research, Thesis, About (from the build of L31). Each opens with its title, its views and its answer or form; nothing runs off the side.

Questions:
1. The six-link menu wraps to three lines on a phone ("About" alone on the third). Tighten it to two? Default: no, not before Sunday (its spacing is pinned and shared with the internal view's menu).

## Found, left as it is

- SPP's Grid page shows "storage" once to a reviewer: the news outlet "Energy-Storage.news" in `datacenter_facilities`' source list, new in the live data. A publisher's name, as your question 20 (default keep).
- A reviewer's Grid Mix "Generation mix, as a table" fold lists the held grids' EIA rows, as before tonight (your question 11, default keep).
- The two siting cards' pictures on Research still print "What a datacenter pays" and an older run's figures; redrawing them is a data step not run tonight.
