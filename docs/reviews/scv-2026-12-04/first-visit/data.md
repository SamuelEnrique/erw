# First visit: /data (Data and methods)

Files read, at commit `58021db8e` (origin/main, 5 December 2026, 01:34 PST): `site/app/data/page.tsx`, `site/app/data/methods/[slug]/page.tsx`, `site/app/data/methods/page.tsx`, `site/app/data/standard/page.tsx`, `site/app/api/download/route.ts`, `site/proxy.ts`, `site/lib/reviewer.ts`, `about.ts`, `toolheld.ts`, `datasources.ts`, `packages.ts`, `license.ts`, `tiers.ts`, `markdown.ts`, `site/lib/data.ts` (the catalogue reader), `site/components/SiteLink.tsx`, `GateRestore.tsx`, `Section.tsx`, `Cite.tsx`, `CopyLine.tsx`, `NoData.tsx`, `Num.tsx`, `Codebook.tsx`, `Brand.tsx`, `tool/ToolPage.tsx` (Tip), `site/data/site.json`, `site/data/tool_methods.json`, `site/scripts/build-content.mjs` (lines 86 to 153), `site/scripts/write-tool-methods.mjs` (lines 36 to 44), `site/app/start/page.tsx`, `site/app/about/page.tsx` (by search), `docs/datastandard.md` (lines 39 to 126), `docs/methods/datacenter_cost.md` (lines 1 to 40, the rest by search), the first line of the fifteen linked notes, `warehouse/metadata/sources.csv`, `coverage.csv`, `warehouse/supabase/live_set.yaml` and `load.py` (lines 196 to 226, 1040 to 1089); the picture `window2-shots/data-1280.png` (older: it shows the lead "Every public table" and the retired mark); `hostile-read.md`, `brand-read.md`, `window2.md`, the two landing requests (rows M and row 25), the old draft `runs/c840/drafts-dec4/data.md`.

- Where a count comes from. The Sources list, the method list and the dictionary are built from files in the repository, so their counts below are the reviewer's. The Tables list is the live catalogue (Supabase, `site/lib/data.ts:48-52`), which was not read: its counts below are worked out from `coverage.csv`, `live_set.yaml`, `site/data/license_status.json` and `site/data/table_verdicts.json`, and are marked "by the files".
- Links for a reviewer: `/data` and everything under `/data/methods` are open (`site/lib/reviewer.ts:40-41`); `/data/standard` is not on the list, so each link to it is plain text (`site/components/SiteLink.tsx:53`).

## What a reviewer sees, in order

The reviewer's view once scripts have run. The page has no part drawn for the internal view only. Left out here: the header and footer (start.md covers them). Already left out by the server, for every reader: the battery tool's own tables `battery_stack*` (`site/app/data/page.tsx:51`, rule at `site/lib/toolheld.ts:9`) and their source (`site/lib/datasources.ts:50`); news outlets (`datasources.ts:47`); sources under `sources_hold` (`site/scripts/build-content.mjs:125-128`); tables under `catalogue_hold` and `review_hold` (`site/lib/data.ts:51`); the tool groups and notes a reviewer may not open (`datasources.ts:89-96`); the fold of every method note, gone (`page.tsx:55-56`).

Top:

1. Tab title "Data and methods | ERW" (`site/app/data/page.tsx:24`)
2. Heading "Data and methods" (`page.tsx:61`)
3. "Every table in the site's catalogue, the publisher it comes from, and how each tool computes what it shows." (`page.tsx:63`)
4. [control] "i", label "About what is listed" (`page.tsx:64`, `site/components/tool/ToolPage.tsx:34`)
5. Its tip, about 80 words: "The public tables in the site's live catalogue. Each table is one of three shapes (series, entities, events), in UTC, with the source report and retrieval time in its header lines, and on each row where the table has the columns source and retrieved_at. Internal tables, licensed for internal use only, are not listed. Nor is a public table the live set holds back (catalogue_hold and review_hold in warehouse/supabase/live_set.yaml): coverage.csv lists every table of the warehouse." (`page.tsx:65-70`)
6. [control] link "coverage.csv" in the tip, to GitHub (`page.tsx:70`)
7. [control] jump link "Sources" (`page.tsx:74`)
8. [control] jump link "Method notes" (`page.tsx:74`)
9. [control] jump link "Tables" (`page.tsx:74`)
10. [control] jump link "Access" (`page.tsx:74`)
11. [control] jump link "In your tools" (`page.tsx:74`)
12. [control] jump link "Data dictionary" (`page.tsx:74`)

Sources, by publisher (from `warehouse/metadata/sources.csv` through `datasources.ts:43-61`):

13. Heading "Sources, by publisher" (`page.tsx:77`)
14. Aside "207 publishers" (`page.tsx:77`; 207 by the registry at this commit)
15. Column heads "Publisher", "Reports", "License", "Tables", "Newest read" (`page.tsx:82-86`)
16. A row, 207 of them in alphabetical order: the publisher's name as the registry spells it; the first is "Administrador del Mercado Mayorista (AMM), Guatemala" (`page.tsx:92`)
17. Its report in the registry's words where it has one (160 rows) (`page.tsx:93`)
18. [control] or a fold "N reports" holding the lines (47 rows; 583 report lines in all) (`page.tsx:93`)
19. Its license words: "public" (113 rows), "internal" (65), "license needed" (15), "unsettled" (4), or a mix such as "internal, public" (10) (`page.tsx:94`, `datasources.ts:31-41`)
20. A count of tables and a day, only where one of its tables is in the list below: 35 rows by the files, blank on the other 172 (`page.tsx:95-96`; live, not read)

Method notes, by tool (from `site/data/tool_methods.json` through `datasources.ts:89-96`):

21. Heading "Method notes, by tool" (`page.tsx:104`)
22. "How each tool computes what it shows. The rules every table follows: ERW Data Standard v0." The last four words are a link in the source and plain text for a reviewer (`page.tsx:106`; the words from `docs/datastandard.md:1`)
23. [control] group head "Cost of power", to /cost-of-power (`page.tsx:111`, `site/data/tool_methods.json:67`)
24. [control] group head "The grid", to /grid (`tool_methods.json:90`)
25. [control] group head "Research" (`tool_methods.json:220`)
26. [control] group head "Ask" (`tool_methods.json:227`)
27. [control] group head "Thesis Builder" (`tool_methods.json:242`)
28. to 41. [control] fourteen note links, each the note's first line, to `/data/methods/<slug>` (`page.tsx:112`, title read at `page.tsx:26-29`):
    - under Cost of power: "Where can a large load go: the All grids tab of "What a datacenter pays"" (`docs/methods/siting.md:1`); "What a datacenter pays" (`docs/methods/datacenter_cost.md:1`)
    - under The grid: "Every balancing authority's own facts (`site/data/regions/authority/`)", backticks printed (`docs/methods/authority_facts.md:1`); "Emissions and carbon intensity: method" (`emissions.md:1`); "The rule for impossible values" (`impossible_hours.md:1`); "The grid network: method" (`grid_network.md:1`); "The energy mix by hour: the average day of each month, and the records" (`generation_mix_hourly.md:1`); "California reliability v1: method" (`california_reliability.md:1`); "Price board v2: method" (`price_board.md:1`); "Method: energy projects for the project map" (`energy_projects.md:1`); "Method: datacenter facilities (the datacenter power tracker)" (`datacenter_facilities.md:1`)
    - under Research: "Automated Analysis: the scanner (session 181)" (`automated_analysis_scanner.md:1`)
    - under Ask: "How Ask answers a question" (`ask_answers.md:1`)
    - under Thesis Builder: "Thesis Builder: what the report is" (`thesis.md:1`)

How the list is filtered for a reviewer. The file names 37 tools. `notesByTool()` drops a tool whose address or label the never list matches, and /about and /data themselves (`datasources.ts:91`); keeps only a tool a reviewer may open (`:92`, `toolOpen` at `:83-85`); drops a note by word (`:93`, `NOTE_WORDS` at `:64`, `NOTE_NOT_LISTED` at `:71`); keeps only a note `reviewerMay` opens (`:94`); drops a tool left with none (`:95`). It runs on the server, the same for every reader. Left: 5 tools, 14 notes. Dropped inside the five: `datacenter_pays_algorithm`, `storage`, `ask_ercot`. By address a reviewer still opens any of 567 notes: 628 on disk, every one built (`site/app/data/methods/[slug]/page.tsx:10-12`), 61 shut by `NEVER` (`reviewer.ts:61`).

Tables (the live catalogue; by the files 112 rows):

42. Heading "Tables" (`page.tsx:120`)
43. Aside "N tables: X with public rows, Y held for a license"; by the files "112 tables: 93 with public rows, 19 held for a license" (`page.tsx:120`, `open()` at `site/lib/about.ts:21-31`)
44. Twelve column heads: "Table", "Sector", "Freq", "First (UTC)", "Last (UTC)", "Refreshed (UTC)", "Rows", "Source report", "License", "Tier", "Download", "In your tools" (`page.tsx:128-139`)
45. A row: the table's name in mono, with "(derived)" beside it where it is (30 rows by the files) (`page.tsx:148-149`)
46. Its sector, an interval code such as "PT1H" or "snapshot", its first and last day (`page.tsx:151-154`)
47. The day of its last run, or "not recorded" (`page.tsx:156-158`)
48. Its row count (`page.tsx:160-162`)
49. Its source report code in mono, such as "eia:electricity/rto/region-data" (`page.tsx:165`)
50. License: "public", "license needed" or "unsettled" (`page.tsx:166-174`)
51. Tier: "source", "derived" or "model-extracted" (`page.tsx:175-177`, `site/lib/tiers.ts:3-7`)
52. [control] Download: a link "Download CSV" (44 rows by the files), or plain "Held: license needed" (32), "Held: unsettled" (4), "Not yet released" (32) (`page.tsx:181-189`). For a reviewer the link answers a page of plain text, HTTP 403: "the download is open to the internal view only, until the owner rules whether it is public" (`site/app/api/download/route.ts:205-208`)
53. [control] a fold "Python, Stata, R (series)" (or "(entities)", "(events)") with three code lines, or a fold "Not public (unsettled)" with the packages' refusal (`page.tsx:193-205`)
54. "Source: Supabase table catalogue (warehouse/metadata/coverage.csv). Freq is the interval between rows (ISO 8601 duration); snapshot means an entities table. First and Last are the first and last row; Refreshed is the day of the table's last run." (`page.tsx:213`, `site/components/Cite.tsx:22`, `:30`, `:54`)
55. "About the columns: tier, downloads, how to cite a table." (`page.tsx:214`)
56. [control] "i", label "About the tier column" (`page.tsx:215`)
57. Its tip, about 70 words, opening "Tier (session 28) is where a table's numbers come from"; its "data standard" is plain text for a reviewer (`page.tsx:216-220`)
58. [control] "i", label "About downloads" (`page.tsx:222`)
59. Its tip, about 95 words, opening "Download CSV gives the rows the site's live set holds" (`page.tsx:223-226`)
60. [control] link "Redivis" in that tip (`page.tsx:225`)
61. [control] link "tables.csv" in that tip, to GitHub (`page.tsx:225`)
62. [control] "i", label "About how to cite a table" (`page.tsx:229`)
63. Its tip, about 100 words (`page.tsx:230-236`)
64. [control] link "table list" (`page.tsx:233`)
65. [control] a second link "table list", to another file (`page.tsx:235`)

Access:

66. Heading "Access" (`page.tsx:241`)
67. "Redivis, the store of record" (`page.tsx:244`)
68. "The tables version 1's list marks in version 1, full history, versioned:" (`page.tsx:246`)
69. [control] link "energy_research_warehouse on Redivis" (`page.tsx:247-249`, `site/data/site.json:5-6`)
70. Grey paragraph, about 130 words: "The dataset holds every ERW table as an unreleased draft. A version is released by a human after review; until then the dataset is not open to the public. (Checked 2026-09-26.) Since then the account's storage has filled: ..." to "The project map carries every operating and planned generator." (`page.tsx:252-259`, `site.json:7`, `:9`)
71. "The erw Python package" (`page.tsx:262`)
72. A code box, one pip line (`page.tsx:263`, `site.json:13`)
73. Grey note "An install from GitHub reads the data through a backend: ERW_BACKEND=supabase (the live set behind this site) or ERW_BACKEND=redivis (every table), ..." (`page.tsx:264-265`, `site.json:16`)
74. [control] link "Package README" (`page.tsx:265`)
75. "From a clone, which reads the clone's own tables:" (`page.tsx:267`)
76. A code box, three lines (`page.tsx:268`, `site.json:18-20`)

Use the ERW in your tools:

77. Heading "Use the ERW in your tools" (`page.tsx:274`)
78. "A researcher who works in Python, Stata or R reads any public table of the Energy Research Warehouse (ERW) with the same six calls, gets the same rows in the same column types, and cites the same line. The specification:" (`page.tsx:276`, `site/lib/packages.ts:20`)
79. [control] link "the packages' method note", to /data/methods/packages, open to a reviewer (`page.tsx:276`)
80. "Python" (`page.tsx:281`, `packages.ts:32`)
81. "Stata" (`packages.ts:46`)
82. "R" (`packages.ts:60`)
83. Three install lines, one a language (`page.tsx:284`, `packages.ts:33`, `:47`, `:61`)
84. Eighteen call lines, six a language (`page.tsx:287`, `packages.ts:35-40`, `:49-54`, `:63-68`)
85. [control] a "Copy" button on each of the 21 lines; it reads "Copied" for two seconds (`site/components/CopyLine.tsx:18-19`)
86. [control] link "The Python package's README" (`page.tsx:290`)
87. [control] link "The Stata package's README" (`page.tsx:290`)
88. [control] link "The R package's README" (`page.tsx:290`)
89. "The citation each package writes: <publishers>. <reports>. Via the Energy Research Warehouse (ERW), table <table>, Redivis dataset datapages.erw, version <tag> (released <YYYY-MM-DD>). A table whose verdict is not public is never served by Redivis or the live set." (`page.tsx:296`, `packages.ts:24`, `:28`)
90. Grey paragraph, about 65 words: "The site's own download (Download CSV, above) opens with the table's provenance header, ..." to "The three packages skip the # lines as they read." (`page.tsx:299-302`)

Data dictionary (from `docs/datastandard.md`, cut out at `page.tsx:32-36`, drawn at `page.tsx:310`):

91. Heading "Data dictionary" (`page.tsx:306`)
92. "Every ERW table is one of three shapes. Their columns, from the data standard:" ("data standard" is plain text for a reviewer) (`page.tsx:308`)
93. "Shape (a): series", its sentence, a table of 15 columns under "Column", "Required", "Type", "Rules", and the sentence on the key. One row: "entity", "yes", "string", "What was observed. Written namespace:native_id, ..." (`docs/datastandard.md:39-61`, the row at `:45`)
94. "Shape (b): entities", its sentence, a table of 11 columns (`docs/datastandard.md:63-79`)
95. "Shape (c): events", its sentence, a table of 11 columns (`docs/datastandard.md:81-97`)
96. "Provenance tiers": "Session 28, from Ben Domingue's review (docs/feedback/ben-2026-09-28.md, item 6). ...", a table of the three tiers, and "Rules:" with five points (`docs/datastandard.md:101-122`)

One method note as a reviewer opens it from item 28 to 41, `/data/methods/datacenter_cost` (not counted below):

- Tab title "Method: datacenter_cost | ERW" (`site/app/data/methods/[slug]/page.tsx:15`)
- [control] "Data", back to /data#methods, then " / docs/methods/datacenter_cost.md" in mono (`[slug]/page.tsx:25`)
- "What a datacenter pays" (`docs/methods/datacenter_cost.md:1`)
- "Tables: texas_delivery_charges, texas_transmission_matrix, large_load_rules, large_load_rules_internal" (`datacenter_cost.md:3`)
- "The method of the page /cost-of-power ("What a datacenter pays", in review), the first tab of the cost of power tools. ..." (`datacenter_cost.md:5-7`)
- "The page's face carries no method. Everything about how a figure is made, and what it leaves out, is here." (`datacenter_cost.md:9`)
- "Every number, step by step (session 190): a page in review states each figure of the page in page order ..." The words "a page in review" stand where the source links a note the never list shuts (`datacenter_cost.md:11-14`, the words from `site/lib/markdown.ts:229`). The same happens at `datacenter_cost.md:68`, `:179`, `:218`, `:250`, `:669` and `:832`.
- "The page as it stands, 21 October 2026 (session 462): ..." (`datacenter_cost.md:16-21`)
- Then the rest of 849 lines, about 14,500 words; 55 lines carry a session or chain number (by search). Six links lead to notes not listed on /data (`datacenter_cost.md:358`, `:361`, `:393`, `:409`, `:413`, `:594`); they are links for a reviewer (`site/components/GateRestore.tsx:46-66`).
- At the foot, "Variables" with the columns of `large_load_rule_reads` (22) and `large_load_rules` (35) (`site/components/Codebook.tsx:18`, `site/data/codebook_methods.json`)

## After ten seconds

- Understood: this is the project's catalogue, and it is large. The first screen is a title, one sentence, six links of one weight, and an alphabetical list of publishers that opens in Guatemala and Cameroon.
- Not understood: which of this is open to them. The first list is 207 publishers when /start said a far smaller number under the same word, 172 of them feed no table on the page, and 65 are marked "internal". The words "public", "internal", "license needed", "unsettled", "Held", "Not yet released" and "Not public" all appear before one table can be had.
- What the page wants first: unclear. The one thing a reader can take away, a table, is the eleventh column of the third section, and for a reviewer its link answers a refusal. "In your tools" reads as the site's own tools.

## Cuts

Sure cuts first. `&apos;` in the source is written here as an apostrophe. Tests that pin a string are named in the row; the search covered `tests/` and `site/scripts/` for the strings of FD1, FD13, FD16, FD22, FD25 and FD26 only.

| id | file:line | current string | fault | replacement or "cut" |
|---|---|---|---|---|
| FD1 | `site/app/data/page.tsx:186` | "Download CSV" (a link to `/api/download?table=<name>`, 44 rows by the files) | leads nowhere: a reviewer is answered HTTP 403, "the download is open to the internal view only, until the owner rules whether it is public" (`site/app/api/download/route.ts:205-208`) | for a reviewer the plain words "In the live set", the link kept for the internal view: mark the link `data-internal-only`, add a span beside it `data-reviewer-only`, and two rules in `site/app/globals.css` after `:90`, `html[data-reviewer] [data-internal-only] { display: none; }` and `html:not([data-reviewer]) [data-reviewer-only] { display: none; }` (`tests/test_session410.py:127-128` reads the cell's order) |
| FD2 | `page.tsx:216` | "Tier (session 28) is where a table's numbers come from" | process word | "Tier is where a table's numbers come from" |
| FD3 | `page.tsx:34` (draws `docs/datastandard.md:101-122`) | "Provenance tiers" and under it "Session 28, from Ben Domingue's review (`docs/feedback/ben-2026-09-28.md`, item 6)."; "`TIER_RULES`"; "(migration 008)"; "in session 15's check" | process word (a session number, a reviewer's name, a file path), and a repeat of the tier tip at `page.tsx:216-220` | cut the section from the page: in `dictionary()` end the slice at `"## Provenance tiers"` in place of `"## Decisions"`; the document keeps its words |
| FD4 | `docs/datastandard.md:58`, `:59` (drawn by `page.tsx:310`) | "Session 29: the EIA-930 balancing authority code"; "Session 29: the operating year a history table was published by" | process word | drop "Session 29: " twice; or in `dictionary()` (`page.tsx:35`) add `.replace(/Session \d+: /g, "")` so the document keeps them |
| FD5 | `docs/datastandard.md:70`, `:76` (drawn by `page.tsx:310`) | "and since session 896 (Decision 54) `equipment`, since session 982 (Decision 57) `dam`, since session 2007 (Decision 58) `platform`, since session 3302 (Decision 76) `company_alias` and `company_link`, since session 7802 (Decision 79) `county`, since session 8000 (Decision 80) `balancing_authority`, since session 8006 (Decision 81) `resource`"; "(Decision 20)" | process word (seven session numbers in one cell) | "`equipment`, `dam`, `platform`, `company_alias`, `company_link`, `county`, `balancing_authority`, `resource`"; drop " (Decision 20)"; or strip both in `dictionary()` with `.replace(/(and )?since session \d+ \(Decision \d+\) /g, "").replace(/ \(Decision \d+\)/g, "")` |
| FD6 | `page.tsx:106` | "How each tool computes what it shows." | repeat (the lead at `page.tsx:63` ends on the same words) | cut |
| FD7 | `page.tsx:106`, `:220`, `:308` | "ERW Data Standard v0" (the link's words, from `docs/datastandard.md:1`); "data standard"; "data standard" | leads nowhere: plain text for a reviewer, `/data/standard` is not on the list (`site/lib/reviewer.ts:40-41`) | `:106` "The rules every table follows are in the Data dictionary below." with "Data dictionary" a link to `#dictionary`; `:220` "The rules are in the Data dictionary below."; `:308` "Every ERW table is one of three shapes: series, entities, events." Do not open `/data/standard` in its place: it draws the standard's whole decision log |
| FD8 | `site/data/tool_methods.json:67`, `:90`, written at `site/scripts/write-tool-methods.mjs:42` | "Cost of power"; "The grid" | two counts of one thing (two names): the header and /start call them "Datacenters" (`site/lib/pages.ts:71`, `site/lib/start.ts:21`) and "The Grid" (`site/lib/start.ts:16`) | "Datacenters"; "The Grid". In the writer, `label: p.menu ?? p.label`, as `site/lib/about.ts:61` does, and "The Grid" for `/grid` |
| FD9 | `docs/methods/authority_facts.md:1` (drawn by `page.tsx:112`) | "Every balancing authority's own facts (`site/data/regions/authority/`)" | process word (a repository path, printed with its backticks), jargon | "Every balancing authority's own facts" |
| FD10 | `docs/methods/automated_analysis_scanner.md:1` | "Automated Analysis: the scanner (session 181)" | process word | "Automated Analysis: the scanner" |
| FD11 | `page.tsx:77` | "207 publishers" (`{count(pubs.length)} publishers`) | two counts of one thing: /start and /about print "Publishers" from `counts()` (`site/app/start/page.tsx:29`, `site/app/about/page.tsx:61`, `site/lib/about.ts:84-87`; 11 by the files), /data counts registry names (207; CAISO is three of them, `warehouse/metadata/sources.csv:92`, `:94`, `:105`) | "207 names in the source registry" (`{count(pubs.length)} names in the source registry`) |
| FD12 | `page.tsx:120` with `:182` | "{Y} held for a license" beside rows that read "Held: license needed" | two counts of one thing: by the files the aside says 19 held and the Download column says "Held" on 36 rows; 17 tables held for some grids or rows count as "with public rows" (`about.ts:26-29`) and still read "Held: license needed" | aside: "{Y} held whole for a license"; on those 17 rows (a table `open()` keeps and `licenseNeeded` marks) "Held in part" |
| FD13 | `page.tsx:86`, `:133` | "Newest read"; "Refreshed (UTC)" | two counts of one thing (two names for the last run) | "Last run"; "Last run (UTC)" (`tests/test_session410.py:115` pins "Refreshed (UTC)") |
| FD14 | `page.tsx:130` | "Freq" | jargon | "Interval" |
| FD15 | `page.tsx:149` | "(derived)" | repeat (the Tier cell of the same row, `page.tsx:176`) | cut |
| FD16 | `page.tsx:182`, `:184` | "Held: license needed"; "Held: {rowStatus(r)}" | repeat (the License cell two cells to the left says the status, `page.tsx:168-170`, and the fold at `:195` says it a third time) | "Held" (`tests/test_session410.py:124-127` and `tests/test_session12410_data.py:48` pin "Held: license needed") |
| FD17 | `page.tsx:200` | "Python, Stata, R ({shapeOf(r.interval)})" | not a control (reads as a label), jargon ("series") | "Show the code" |
| FD18 | `page.tsx:213` | "Source: Supabase table catalogue (warehouse/metadata/coverage.csv). Freq is the interval between rows (ISO 8601 duration); snapshot means an entities table. First and Last are the first and last row; Refreshed is the day of the table's last run." | jargon, process word (a file path) | a plain line in place of `Cite`: "Interval is the time between rows. First and Last are the first and last row. Last run is the day the ERW last read the table." |
| FD19 | `page.tsx:214-229` | "About the columns: tier, downloads, how to cite a table." then three "i" marks in a row | not a control (three marks alike, nothing says which is which) | one mark after each word: "About the columns: tier [i], downloads [i], how to cite a table [i]." |
| FD20 | `page.tsx:223-226` | "Download CSV gives the rows the site's live set holds, with the table's provenance header lines at the top, up to 500,000 rows; ... a table the list marks held is not on Redivis yet (the account's storage is full). On Redivis, version 1 is pending release." | too long, jargon, process word ("the account's storage is full"), and with FD1 it promises a link a reviewer does not have | "A table marked In the live set is held on this site, up to 500,000 rows; for prices that is the last 35 days. Full history will be on Redivis when version 1 is released." |
| FD21 | `page.tsx:230-236` | "How to cite a table: the publisher, the report, then ... The packages below write another dataset's name, datapages.erw, the copy prepared under the Stanford organization ... Neither is released, so a citation names the dataset the table was read from." | too long, jargon | "Cite the publisher, the report, then: via the Energy Research Warehouse (ERW), table <table>. Version 1 is not released yet." |
| FD22 | `page.tsx:244`, `:246` | "Redivis, the store of record"; "The tables version 1's list marks in version 1, full history, versioned:" | jargon | "Full history, on Redivis"; "Every released table, full history, versioned (version 1 is not released yet):" |
| FD23 | `page.tsx:247-249`, `:225` | "energy_research_warehouse on Redivis"; "Redivis" (links to `site/data/site.json:6`) | leads nowhere: the paragraph under it says "the dataset is not open to the public" (`site.json:9`); M11 took the rows' links, these two stayed | plain text until version 1 is released |
| FD24 | `page.tsx:252-259`, `site/data/site.json:9` | "The dataset holds every ERW table as an unreleased draft. ... (Checked 2026-09-26.) Since then the account's storage has filled: ... The project map carries every operating and planned generator." | grey explanatory paragraph, too long, process word (a check 70 days old, the account's storage, a page a reviewer cannot open) | "Version 1 awaits release; until then the dataset is not open. This site holds a recent part of each table: the last 35 days of prices, demand, generation and emissions, and the smaller tables whole." |
| FD25 | `page.tsx:261-269` | "The erw Python package", its pip line, "An install from GitHub reads the data through a backend: ERW_BACKEND=supabase ...", "Package README", "From a clone, which reads the clone's own tables:", three clone lines | repeat (the same pip line stands in the Python panel below with a Copy button, `site/lib/packages.ts:33`), jargon | cut the block; Access keeps Redivis alone |
| FD26 | `page.tsx:74`, `:139`, `:274` | "In your tools"; "In your tools"; "Use the ERW in your tools" | jargon ("tool" is a page of this site at `page.tsx:63` and `:104`) | jump link "Python, Stata, R"; column head "Code"; heading "Read a table in Python, Stata or R" (`tests/test_session1007.py:46` pins the heading) |
| FD27 | `page.tsx:276` (the words at `site/lib/packages.ts:20`) | "A researcher who works in Python, Stata or R reads any public table of the Energy Research Warehouse (ERW) with the same six calls, gets the same rows in the same column types, and cites the same line. The specification: the packages' method note." | too long | "Python, Stata and R read any public table with the same six calls." then the link as "Method note". Shorten on the page, not in `packages.ts`, which a test holds to the specification |
| FD28 | `page.tsx:296` (the words at `packages.ts:28`) | "A table whose verdict is not public is never served by Redivis or the live set." | jargon | cut (drop `PACKAGES_HELD` from the line) |
| FD29 | `page.tsx:298-303` | "The site's own download (Download CSV, above) opens with the table's provenance header, each line beginning with # ... The three packages skip the # lines as they read." | grey explanatory paragraph | cut |
| FD30 | `page.tsx:65-70` | "The public tables in the site's live catalogue. Each table is one of three shapes ... (catalogue_hold and review_hold in warehouse/supabase/live_set.yaml): coverage.csv lists every table of the warehouse." | jargon, too long, process word (two switch names and a file path) | "The tables open to the public. Tables licensed for internal use are not listed." |
| FD31 | `page.tsx:93` (draws `warehouse/metadata/sources.csv`, column `report`) | "Day-Ahead Ex-Post LMP (daily csv) [PAUSED 2026-10-04: MISO's terms forbid automated access; pulls paused pending a review of MISO's terms by a person (docs/methods/miso_pause.md)]" (`sources.csv:601`; 7 such lines); "... (session 155: followed across copies ..." (`sources.csv:657`; 21 lines with a session number, 100 with a repository path, by search) | process word | draw the report without its builder's brackets: at `page.tsx:93` pass each line through `.replace(/\s*\[(?:PAUSED\|terms:)[^\]]*\]/g, "")` (the bar inside the brackets is the regular expression's "or"); the session numbers and paths need the registry's own words changed, line by line |
| FD32 | `warehouse/metadata/sources.csv:66` (drawn by `datasources.ts:46-55`) | "Anthropic", "Messages API response usage (tokens per call)", "internal" | process word (the project's own model bill listed as a data source) | leave it out of `publishers()`: skip a source whose id begins `anthropic:` |
| FD33 | `site/app/data/methods/[slug]/page.tsx:15`, `:25` | "Method: datacenter_cost" (tab); "Data / docs/methods/datacenter_cost.md" | process word (a slug and a file path as the page's name) | tab: the note's first line, read as `title()` reads it at `site/app/data/page.tsx:26-29`, the slug only when a note has none; crumb: the link alone, reading "Data and methods" |
| FD34 | `docs/methods/datacenter_cost.md:11-14` | "**Every number, step by step** (session 190): [`datacenter_pays_algorithm.md`](datacenter_pays_algorithm.md) states each figure of the page in page order ..." | leads nowhere (a reviewer reads "a page in review states each figure", `site/lib/markdown.ts:229`), process word | cut the paragraph |
| FD35 | `docs/methods/datacenter_cost.md:5` | `("What a datacenter pays", in review)` | process word | `("What a datacenter pays")` |
| FD36 | `docs/methods/price_board.md:1`, `california_reliability.md:1`, `energy_projects.md:1`, `datacenter_facilities.md:1` | "Price board v2: method"; "California reliability v1: method"; "Method: energy projects for the project map"; "Method: datacenter facilities (the datacenter power tracker)" | jargon (version numbers; three name pages a reviewer cannot open: the price board, the project map, the datacenter tracker) | "Price board: method"; "California reliability: method"; "Energy projects: method"; "Datacenter facilities: method" |
| FD37 | `site/lib/toolheld.ts:9`, applied at `page.tsx:51` | `TOOL_HELD_TABLE = /^battery_stack/` lets six battery and storage table names and `shoulder_hours_monthly` into the Tables list, each with a "Download CSV" link and a code fold (names and lines in the next section) | For Samuel's ruling: his word of 4 December puts batteries and storage out of a reviewer's view; `toolheld.ts:4` records that a publisher's battery data stays, and `window2.md:254` asks him the same (default: no) | if yes: `/^battery_stack\|batter\|storage\|shoulder/` (each bar the regular expression's "or"), the words of `NEVER` (`reviewer.ts:61`); the shared count on /about and /start follows through `open()` (`about.ts:24`) |
| FD38 | `site/lib/toolheld.ts:12-14`, applied at `datasources.ts:50` | `toolHeldSource` hides only `erw:battery_stack`; eleven battery report lines and the shoulder hours line stay in the Sources list | For Samuel's ruling, with FD37 | if yes: also skip a source every one of whose tables `TOOL_HELD_TABLE` matches, and a report line whose id matches the same words; five gas storage lines (underground storage, LNG) must stay, so match the id and the tables, not the report's words |
| FD39 | `page.tsx:143-162`; `datasources.ts:46-55` | eight tables named for ISO-NE, MISO and NYISO, each with its dates and row count and "Held: license needed"; four publisher rows (ISO New England, MISO, NYISO, PJM Interconnection) with their report lines | For Samuel's ruling: no price is shown, but are a held grid's table names, dates and row counts figures of a held grid? | if yes: leave out a table whose every grid is held (the test at `about.ts:26-29`) at `page.tsx:51`, and the four publishers at `datasources.ts:47` |
| FD40 | `site/app/api/download/route.ts:203-208` | "the download is open to the internal view only, until the owner rules whether it is public" | For Samuel's ruling (the comment at `:203-204` says it is his): may a reviewer's cookie open a download of a public table? | if yes, FD1 falls and the route also reads the reviewer's cookie (`reviewerOf`, `reviewer.ts:145`), still refusing the tables of FD37; if no, FD1 stands |

## Batteries, storage, games, held grids, seller

The old draft counted thirteen battery and storage table names, 24 source report lines and five method notes. Checked against this commit:

Tables (the filter that passes them: `site/lib/toolheld.ts:9`, applied at `site/app/data/page.tsx:51`; by the files, the live catalogue not read):

- Gone since the old draft: `battery_stack_monthly`, `battery_stack_stress_daily` (and `battery_stack_review_monthly`), by row 25. Never listed, though the old draft counted them: `battery_sourced_ranges`, `storage_owners_monthly`, `ercot_storage_dam_offers_monthly`, `ercot_storage_rt_monthly`, `ercot_storage_node_basis`, all under `review_hold` (`warehouse/supabase/live_set.yaml:886`, `:897`, `:898`, `:899`, `:909`), which `site/lib/data.ts:51` leaves out.
- Still through, six battery and storage names: `caiso_battery_storage` (`warehouse/metadata/coverage.csv:42`, loaded by `live_set.yaml:83`), `eia930_all_storage` (`coverage.csv:172`, `live_set.yaml:206`), `ercot_storage_rt_offers_monthly` (`coverage.csv:381`, `live_set.yaml:17`), `storage_buildout_monthly`, `storage_capacity`, `storage_daily_cycle` (`coverage.csv:685`, `:686`, `:687`, `live_set.yaml:74`). And one name of a closed tool: `shoulder_hours_monthly` (`coverage.csv:643`, `live_set.yaml:102`).
- Each of the seven is "public", so its row draws "Download CSV" (`page.tsx:186`) and the fold with `erw.fetch("<name>")` (`page.tsx:199-204`). The link answers a reviewer 403 (`route.ts:205-208`), so none of the seven is a working download for a reviewer; the old draft's "working downloads" was wrong for a reviewer.
- Four of the seven are the ERW's own derived tables of the closed Storage and shoulder pages, not a publisher's data (`sources.csv:430`, `:480`, `:481`, `:482`, `:483`), so the reason at `toolheld.ts:4` does not cover them.
- Source report codes in the same rows name them again: "caiso:todays_outlook_storage", "erw:storage_buildout", "erw:storage_capacity", "erw:storage_daily_cycle;erw:storage_daily_cycle_caiso", "erw:ercot_storage_rt_offers", "erw:shoulder_hours" (`page.tsx:165`).
- `storage_buildout_monthly`, `storage_daily_cycle` and `eia930_all_storage` hold rows for held grids (the `iso` cells at `coverage.csv:685`, `:687`, `:172`); the page prints no figure from them.

Source report lines (the filter that passes them: `toolheld.ts:12-14`, applied at `site/lib/datasources.ts:50`; from the registry, so these are the reviewer's):

- 16 report lines carry "battery" or "storage", not 24. Five are gas storage and not at issue. Eleven are batteries or energy storage: `warehouse/metadata/sources.csv:109` ("Today's Outlook: batteries trend (storage.csv history)"), `:153`, `:208`, `:430`, `:468`, `:481`, `:482`, `:483`, `:484`, `:485`, `:587`. One more names the shoulder hours (`:480`).
- One of the eleven is on screen without opening a fold: "Battery storage daily cycle, CAISO rows, from CAISO Today's Outlook (caiso_battery_storage; docs/methods/storage.md)" (`sources.csv:484`, its publisher has one report). The other ten and the shoulder line sit inside "N reports" folds (`page.tsx:93`).
- Seven more sources whose id or report carries those words (one of them gas storage) are already off the page under `sources_hold` (`site/scripts/build-content.mjs:125-128`).

Method notes:

- In the list on /data: none of the fourteen titles names a battery, storage, a game, the seller tool or a held grid. The old draft's five battery-titled notes went with the fold of every note (`page.tsx:55-56`). The filters: `datasources.ts:64`, `:71`, `:91-95`, and `reviewer.ts:61`.
- By address, ten open notes still carry "batteries" or "storage" in the title, five of them the old draft's (`ercot_disclosure_scoping`, `ercot_dam_esr_awards`, `ercot_sced_esr_hourly`, `ercot_rtm_node_prices`, `usgs_mcs_critical_minerals`); no listed note links one of them (by search of the fifteen notes' links).
- Inside the listed notes, by search and not each line opened: 79 lines in ten of the fifteen carry "battery" or "storage". Opened: "Battery spread" (`docs/methods/price_board.md:37`, `:279`), the battery card's labels (`siting.md:88`), CAISO's batteries (`california_reliability.md:52`, `:58`), "a seller's contract" (`datacenter_cost.md:211`, `:764`), `storage_daily_cycle` (`packages.md:206`), `shoulder_hours_monthly` (`impossible_hours.md:128`).

Held grids:

- Tables list: eight tables named for a held grid, each drawn with its first and last day and its row count and "Held: license needed", no link: `isone_dam_zone_prices`, `isone_interconnection_queue`, `isone_rtm_zone_prices`, `isone_rtm_zone_prices_hourly`, `miso_interconnection_queue`, `nyiso_dam_zone_prices`, `nyiso_interconnection_queue`, `nyiso_rtm_zone_prices` (`coverage.csv:514`, `:516`, `:517`, `:518`, `:546`, `:597`, `:598`, `:600`; the counts are in those lines and are not repeated here). The row count is drawn because `Num` holds no "catalogue" key (`site/components/Num.tsx:55-70`).
- Sources list: "ISO New England (ISO-NE)", "Midcontinent Independent System Operator (MISO)", "New York Independent System Operator (NYISO)" and "PJM Interconnection", each with its report lines (`sources.csv:567-577`, `:600-605`, `:652-661`, `:678`). Names of reports only, no price.
- Figures of a held grid inside listed, open notes (the lines hold them; none is written here): `docs/methods/datacenter_cost.md:387-388`; `docs/methods/grid_network.md:30-31`, `:135-138`, `:470`; `docs/methods/impossible_hours.md:3`, `:54`, `:84`, `:86`, `:88`, `:150-154`; `docs/methods/emissions.md:112`; `docs/methods/generation_mix_hourly.md:54-56`. They are EIA's figures for those grids (demand, generation, interchange), not the grids' own prices; `NEVER` shuts the notes named for a held grid and those found printing a held grid's own prices or figures (`site/lib/reviewer.ts:50-58`), and these five are not among them.

Games and the seller tool: none found on /data (searched `page.tsx`, the fourteen titles, `tool_methods.json` after the filter, the 112 table names and the 583 report lines for "game", "seller", "generator earns"). The seller's groups and notes are dropped at `datasources.ts:91` and `:93`.

## Count

A control repeated on every row or line counts once; a table's heads count once; the fourteen note links count each.

- Before: 96 (52 strings, 44 controls).
- After FD1 to FD36: 82 (46 strings, 36 controls). Gone whole: item 6 (FD30), 60 and 61 (FD20), 64 and 65 (FD21), 69 as a link (FD23), 71 to 76 (FD25), 90 (FD29), 96 (FD3). Item 52 stops being a control for a reviewer (FD1). The other cuts shorten or rename.
- FD37 to FD40, with Samuel's yes, take rows out of two lists (seven tables, twelve report lines, eight more tables, four publishers) and no item.

## Already found elsewhere, not repeated

- Hostile read M8 (every open note reads as a work log; open, for Samuel; a draft of the short summaries is at `docs/reviews/scv-2026-12-04/m8-public-summaries-draft.md`): the body of the notes is left to it, FD33 to FD36 apart.
- Landed and not asked again: M1, M2, M3, M4, M5, M6, M7, M9, M11 (the rows' links), M12, S1 (one count of tables), row 25 (`battery_stack*` off /data).
- Brand read, the three proposals for /data (207 publishers first, most with no table; one weight; the six-link index), B1, W5, W6.
- `window2.md:254`, question 3 (hide the battery and storage tables from /data?): FD37 and FD38 give it the file and line and the count.
- Hostile read S4 (CAISO spelled three ways, in the counts): FD11 names it for /data's aside only.

## Not read

- The live catalogue and the live site: no build, no browser, no network. Every count of the Tables list, the Tables and Newest read columns of the Sources list, and the split of the Download column are by the files and may differ by a few rows from what a reviewer is shown (window 2's build of 5 December read 93 tables with public rows, which agrees).
- The fourteen other listed notes beyond their first line and the searches named above; `datacenter_cost.md` beyond line 40 and the lines cited.
- The pictures `window2-shots/data-390.png` and `brand-read/data-1280.png`; nothing here is said about the page at 390 px.
- What the three packages answer a reviewer (`package/`, `packages/stata`, `packages/r`): whether `erw.fetch` of a public table works outside the internal view was not traced.
- `site/app/data/licenses/page.tsx` and `site/app/data/faults/page.tsx`: not on a reviewer's list and not linked from /data; not opened.
- `site/lib/release.ts` (only `statusOf` by search) and `site/components/Reviewer.tsx` (by search): the reviewer's state is taken as `SiteLink.tsx:42-53` describes it.
- No test was run; the pins named in the Cuts are from a search of six strings.

## Challenge

Second reader, 5 December 2026. Every row's file and line was opened at `58021db8e`. The Tables and Sources lists were worked out again with a script of my own from `warehouse/metadata/coverage.csv`, `warehouse/supabase/live_set.yaml`, `site/data/license_status.json`, `site/data/table_verdicts.json` and `warehouse/metadata/sources.csv`, and the method list by running the filter of `notesByTool` over `site/data/tool_methods.json` and reading each listed note's first line. `tests/` and `site/scripts/` were searched for every cut's strings in the source's own spelling (`&apos;`), which is how the six-string search missed the audit tests. No build, no browser, no network, no test run.

The claims I was asked to try hardest:

- The download (FD1, FD40): confirmed, and new. `/api/download` never reaches the proxy: the matcher leaves `api/` alone (`site/proxy.ts:147`), `exempt()` counts it open (`site/lib/release.ts:137-140`) and `reviewerGets` never opens an exempt path (`site/proxy.ts:94`). The route asks for one thing, the internal view's cookie `erw_internal` holding the digest of `INTERNAL_COSTS_TOKEN` (`site/app/api/download/route.ts:205-206`, `site/lib/release.ts:163`, `:173-180`); it reads no page's status and imports nothing of `site/lib/reviewer.ts` (`route.ts:17-23`). A reviewer holds `erw_reviewer` (`site/lib/reviewer.ts:19`), which opens the listed pages through the proxy (`site/proxy.ts:120`) and nothing here. Pressing any of the 44 links leaves `/data` for one line of plain text, HTTP 403, the words at `route.ts:207`, with no header and no way back but the browser's. No row of `docs/state/landing_request_window1.md` or `landing_request_window2.md` names it (searched for the route, the status and the words; window 2's M4 and M11 changed the same cell for other reasons), and no other file of this review does; `first-visit.md:50` still calls the links "working".
- What the lists were read from: the Tables list on the page is Supabase's `catalogue` table (`site/lib/data.ts:48-52`), which the loader writes from `coverage.csv` less `catalogue_hold`, marking `review_hold` (`warehouse/supabase/load.py:208-225`, `:1064-1086`). The first reader used the loader's inputs, not what the page reads; my script on the same files gives the same counts (112 rows; 93 and 19; 44, 32, 4 and 32 in the Download column; 17 held in part; 30 derived). The Sources list is the repository's (`sources.csv` through `site/scripts/build-content.mjs:124-130`): 207 publishers, 583 report lines, 160 with one report, confirmed.
- The seven table names (FD37): confirmed: `caiso_battery_storage`, `eia930_all_storage`, `ercot_storage_rt_offers_monthly`, `shoulder_hours_monthly`, `storage_buildout_monthly`, `storage_capacity`, `storage_daily_cycle`. The filter is `TOOL_HELD_TABLE = /^battery_stack/` (`site/lib/toolheld.ts:9`, applied at `site/app/data/page.tsx:51`): it is anchored to the start of the name and none of the seven begins "battery_stack". Nothing else stops them: each is `public`, none is under `catalogue_hold` or `review_hold`, each has a live-set rule (`live_set.yaml:17`, `:74`, `:83`, `:102`, `:206`), and `NEVER` is not asked about a table name on `/data` (it is on `/about`, `site/lib/about.ts:57`).
- The eleven report lines (FD38): confirmed, by id: `caiso:todays_outlook_storage`, `desnz:dukes_5_16_energy_storage`, `eia:eia860:energy_storage`, `erw:ercot_storage_rt_offers`, `erw:node_basis_hourly`, `erw:storage_buildout`, `erw:storage_capacity`, `erw:storage_daily_cycle`, `erw:storage_daily_cycle_caiso`, `erw:storage_owners`, `lbnl:hybrid_ppa_prices`, and the shoulder line `erw:shoulder_hours`. The filter is `toolHeldSource` (`toolheld.ts:12-14`, applied at `site/lib/datasources.ts:50`): it stops only an id that begins `erw:battery_stack`, and none of the twelve does. `sources.csv:484` is the one on screen without a fold (its publisher has one report), as the read says.
- No battery-titled note listed: confirmed. The filter (`datasources.ts:89-96`, `NOTE_WORDS` at `:64`, `NOTE_NOT_LISTED` at `:71`, `NEVER` at `site/lib/reviewer.ts:61`) leaves 5 tools and 14 notes of 37 tools; I read all 14 first lines, and none carries battery, storage, shoulder, game, seller, generator or a held grid's name. Dropped inside the five: `datacenter_pays_algorithm`, `storage`, `ask_ercot`. The 628 notes, 61 shut and ten open titles with "batteries" or "storage" are right too.

The cuts:

- FD1: change. Line and quote right, fault confirmed above. Two changes to the replacement. The words: "On this site", not "In the live set" ("live set" is the builder's word, and FD20's "held on this site" would read against "Held" in the same column). The means: no new CSS; a small client part as `site/app/demos/ToolLink.tsx:8-11` does it (the words unless `useInternal()`, then the link), so the page a reviewer is sent holds no link at all; the two CSS rules would show the link until scripts run, and `data-internal-only` is already in use with another meaning (`site/components/research/InternalOnly.tsx:11`). Keep the address `/api/download?table=` in `page.tsx` in the same cell: `tests/test_session410.py:127-129` and `tests/test_session12410_data.py:49` read its place.
- FD2: keep. `page.tsx:216`, quote right; inside a closed tip, but the cut loses nothing. No test pins it.
- FD3: keep. `page.tsx:34` and `docs/datastandard.md:101-122` right ("## Decisions" matches "## Decisions in v0" at `:126`). The tip at `page.tsx:216-220` and each Tier cell's hover keep the rule. No test pins the section on the page. FD7's wording for `:220` must change with it (below).
- FD4: keep, by the second way, on the page: `.replace(/Session \d+: (\w)/g, (_m, c) => c.toUpperCase())` in `dictionary()`, so each cell still opens with a capital and the standard keeps its record. No test pins the words.
- FD5: keep, by the second way; I ran the two expressions on `datastandard.md:70` and `:76` and they leave the plain list. No test pins the words (`tests/test_session2007.py:105` pins the Decisions line, not this one).
- FD6: keep. `page.tsx:106`, quote right, a repeat of `:63`. No test pins it.
- FD7: change. Lines right; the link is plain text for a reviewer (`site/components/SiteLink.tsx:53`). At `:106` cut the rest of the paragraph too: with FD6 gone it would be one sentence about tables under the method notes' heading, and the jump link at `:74` already leads to the dictionary. At `:220` cut the sentence "The rules are in the data standard." whole: after FD3 the tier rules are not in the dictionary, so "in the Data dictionary below" would be false. At `:308` as proposed. No test pins the three.
- FD8: change. "Datacenters" as proposed, through `label: p.menu ?? p.label` at `site/scripts/write-tool-methods.mjs:42`, then run the writer again (the JSON is written, never typed). "The grid" stays: it is the header's own name (`site/lib/pages.ts:89`, `site/components/Nav.tsx:22`); the capital is `/start`'s (`site/lib/start.ts:16`) and belongs to that page. No test pins a label.
- FD9: keep. `docs/methods/authority_facts.md:1`, quote right, backticks printed by `title()`. No test or code reads the title.
- FD10: keep. Quote right; no test or code reads the title.
- FD11: keep. `page.tsx:77` right; `/start` and `/about` count through `counts()` (`site/app/start/page.tsx:29`, `site/app/about/page.tsx:61`). CAISO's three spellings are as cited (`sources.csv:92`, `:94`, `:105`). No test pins the aside.
- FD12: keep. Counts confirmed (19, 36, 17). Pinned: `tests/test_session12405_window2.py:273` and `tests/test_session12410_walk.py:62` hold the aside's words; the row's words are pinned as under FD16.
- FD13: change. Lines and quotes right. "Last updated" and "Last updated (UTC)", the label start.md's S12 keeps for `/start`; "run" is the builder's word. Pinned: `tests/test_session410.py:115`.
- FD14: keep. `page.tsx:130`. No test pins the head.
- FD15: keep. By the files all 30 rows marked derived have the tier "derived", so it is a pure repeat. No test pins it.
- FD16: keep. Lines and quotes right. Pinned: `tests/test_session410.py:124-127`, `tests/test_session12410_data.py:40` and `:48-49`.
- FD17: keep. `page.tsx:200`, quote right. No test pins the summary (`tests/test_session1586.py:29` pins the region's label, which stays).
- FD18: change. `page.tsx:213` and `site/components/Cite.tsx:22`, `:30`, `:54` right. The replacement drops the source of the row counts and dates (rule 5) and the meaning of "snapshot", which the cells print. Wording: "Source: the ERW's catalogue of its own tables. Interval is the time between rows; snapshot is a table with one row a thing. First and Last are the first and last row; Last updated is the day the table was last refreshed." No test pins the line.
- FD19: keep. `page.tsx:214-229`; the three marks differ only in a label a sighted reader does not see. No test pins the words.
- FD20: change. Quote right; a closed tip. "Full history will be on Redivis when version 1 is released" is the claim the data audit mended: version 1's list marks more tables held than in (`tests/test_audit_data_2.py:1-11`, `:37`). Wording: "Download CSV, where a row offers it, gives the rows this site holds, up to 500,000 rows; for prices, the last 35 days. A row that reads On this site has no download open yet. Full history is on Redivis only for the tables version 1 lists, and version 1 is pending release." Pinned: `tests/test_audit_data_2.py:48` changes in the same sitting; `tests/test_session368.py:102` ("up to 500,000 rows") and `tests/test_session410.py:134` hold with this wording.
- FD21: drop. A closed tip, and its long sentence is the mend of audit finding 3: the page prints two dataset names (`page.tsx:248`, `:296`) and which one it cites is already for Samuel's ruling (`tests/test_audit_data_3.py:1-11`). The replacement removes the explanation and leaves both names. Pinned as it stands: `tests/test_audit_data_3.py:37`, `:46-48`.
- FD22: change. Lines and quotes right. "Full history, on Redivis" says what the audit found false for most tables. Wording: heading "Redivis"; sentence "The tables in version 1, with full history (version 1 is not released yet):". Pinned: `tests/test_audit_data_2.py:51` changes in the same sitting.
- FD23: keep. Lines right; the page's own words say the dataset is not open (`site/data/site.json:9`), and M11 took the rows' links for the same reason. No test pins these two links (`tests/test_session12410_data.py:79` only forbids one in a row).
- FD24: change. Lines right; grey text the owner's rule sends to a tip (`site/app/globals.css:72-73`). "A recent part of each table" is false: 32 listed tables are not on the site at all. Wording: "Version 1 awaits release; until then the dataset is not open. This site holds part of the warehouse: the last 35 days of power prices, demand, generation and emissions, and the smaller tables whole." Pinned: `tests/test_audit_data_2.py:52` changes in the same sitting.
- FD25: keep. `page.tsx:261-269`; the pip line is the same as `site/lib/packages.ts:33` (`site/data/site.json:13`). Pinned: `tests/test_session1586.py:24` counts three scrolling `pre` blocks in the page; with the block gone there is one. Drop the two-column grid at `:242` with it.
- FD26: change. The jump link and the column head as proposed (session words; no test). The heading is named word for word in the chain prompt of 22 October 2026 (`queue/done/070-evening-22-october-code-packages.md:49`): move it under "For Samuel's ruling", with the proposed heading as the answer if yes. Pinned if he says yes: `tests/test_session1007.py:46`.
- FD27: change. `page.tsx:276` right. The same prompt asked for "every line from the specification (no second wording)", and `site/lib/packages.ts:1-3` records it: a shortened sentence is a second wording. Cut the sentence whole and keep the link alone, reading "Method note"; the three panels show the six calls. `tests/test_session1007.py:37-40` holds the constant in `packages.ts`, which stays.
- FD28: keep. A cut, not a second wording; the rows already say which tables are held. Take `PACKAGES_HELD` out of the import at `page.tsx:21`. `tests/test_session1007.py:37` reads `packages.ts`, not the page.
- FD29: change. `page.tsx:298-303` right, but the same prompt asked for "the download route's CSV header documented beside it", and `tests/test_session1007.py:48` pins its words in the page. Keep the words and draw them in the internal view only (`site/components/research/InternalOnly.tsx`), with the link of FD1: a reviewer has no download to read a header of. The test holds.
- FD30: change. Quote right; a closed tip. "The tables open to the public" is false (19 listed tables are held whole; M3 mended the same words), and the replacement drops what audit finding 1 added, that a public table may be missing from the list. Wording: "The tables in the site's catalogue, open or held for a license. Tables licensed for internal use only are not listed, and neither is a public table the site does not yet carry: coverage.csv lists every table of the warehouse." (the link kept). Pinned: `tests/test_audit_data_1.py:51-54` changes in the same sitting.
- FD31: change. `sources.csv:601` is right; `:657` is not on the page (`nyiso:interconnection_queue_dated_copies` is under `sources_hold`). The counts are the file's, not the page's: drawn are 6 lines with a pause bracket (`:600-605`), 1 with a terms bracket (`:61`), 1 with a third bracket the proposed expression misses ("[the publisher's site states no terms ...", `:89`), 4 with a session number (`:61`, `:89`, `:413`, `:447`) and 68 with a repository path. Use `.replace(/\s*\[(?:PAUSED|terms:|the publisher)[^\]]*\]/g, "").replace(/\s*\(sessions? \d+[^)]*\)/g, "")`: tried on all 583 drawn lines, it changes those 10 and leaves no bracketed note or session number (and leaves "table 3.7[A]" at `:519` alone). The paths stay for the registry. No test pins a drawn report line except `tests/test_session12410_walk.py:83-84`, which holds.
- FD32: keep. `sources.csv:66` right and drawn (not news, not under `sources_hold`). The aside then reads 206. No test pins the row.
- FD33: keep. `site/app/data/methods/[slug]/page.tsx:15`, `:25` right. `title()` lives in `site/app/data/page.tsx:26-29` and is not exported: move it to a shared file. `tests/test_session9818.py:38` pins the `render` call and `tests/test_session9601_method_pages_phone.py:46` the `article`; both stay.
- FD34: change. `docs/methods/datacenter_cost.md:11-14` and `site/lib/markdown.ts:229` right. A whole cut removes the repository's one statement of which of the two notes governs. Cut "(session 190)" and "and offers the default case hour by hour as CSV with a Stata do-file" (a file no reviewer reaches), keep the rest; what a reviewer makes of the notes' bodies is M8's. No test pins the paragraph (`tests/test_session462.py:93` pins the next one).
- FD35: keep. `datacenter_cost.md:5`, quote right. `tests/test_session12410_notes_battery.py:91` pins "the first tab of the cost of power tools.", which stays.
- FD36: keep. The four first lines are as quoted; no test or code reads them (`tests/test_session58.py:1` names one in a docstring only).
- FD37: keep as a question for Samuel. It is his: `toolheld.ts:4` records the choice that a publisher's battery data stays, `window2.md:254-255` asks him (default no), and `tests/test_session12410_walk.py:53` and `:72-77` pin the rule and two of the seven names as kept. Two notes for the answer if yes: the first alternative of the proposed expression is redundant (`/batter|storage|shoulder/` is the same rule), and it would also hide the gas storage tables the day one leaves `catalogue_hold` (`coverage.csv:251-254`, `:266`). Those test lines change with it.
- FD38: keep as a question for Samuel, with FD37. One fault in the answer if yes: two of the eleven carry the word in neither id nor tables (`sources.csv:468`, `erw:node_basis_hourly`; `:587`, `lbnl:hybrid_ppa_prices`), so "match the id and the tables" leaves them listed; they must be named one by one. Pinned: `tests/test_session12410_walk.py:77` and `:84`.
- FD39: confirmed as Samuel's. The rule in force says these are shown: "What describes the table is shown: its name, its row count and its first and last day" (`site/app/data/licenses/page.tsx:48-50`), and the audit that wrote it left "whether to hold those too" for his ruling (`tests/test_audit_data_8.py:8-10`, pinned at `:29-32` and `:42`). The eight names and four publishers are as listed. No session changes it.
- FD40: keep as a question for Samuel. Quote exact; the comment at `route.ts:203-204` names it his (the rule of 12 October 2026). If yes, `cookieFromHeader` (`site/lib/reviewer.ts:135`) reads the cookie in a route. Pinned: `tests/test_session1502.py:73`.

The section "Batteries, storage, games, held grids, seller", each line opened:

- Right: the live-set and coverage lines of the seven; the five names under `review_hold` (`live_set.yaml:886`, `:897-899`, `:909`); the 16, 5, 11 and 1 report lines; the seven sources under `sources_hold`, one of them gas storage; the lines cited inside the listed notes; the eight held-grid table names; no game or seller word in the 112 names, the 583 report lines, the 207 publisher names or the drawn dictionary. The held-grid lines cited in five notes each hold a grid's name or a figure where the read says; their values were not copied.
- Wrong in a detail: "Four of the seven are the ERW's own derived tables" cites five lines. By tier four are derived (`coverage.csv:643`, `:685`, `:686`, `:687`); by report id five are the ERW's own (those and `ercot_storage_rt_offers_monthly`, tier "source", report `erw:ercot_storage_rt_offers`).
- Wrong in a detail, in "What a reviewer sees": `catalogue_hold` is kept out by the loader (`warehouse/supabase/load.py:208-216`), not by `site/lib/data.ts:51`, which drops only non-public rows and `review`.
- Missed: the Source report cells of `datacenter_facilities` and `datacenter_projects` (`coverage.csv:95`, `:97`, drawn at `page.tsx:165`) print the outlet name "Energy-Storage.news". An outlet's name, not a battery table; no cut.
- Missed: with FD1 applied as changed, no cell of the Download column is a link for a reviewer on any of the 112 rows ("Held", "On this site", "Not yet released"). That is true to the route until FD40 is ruled, and worth saying to Samuel with FD40.

### After the challenge

- Kept 25 (FD2, FD3, FD4, FD5, FD6, FD9, FD10, FD11, FD12, FD14, FD15, FD16, FD17, FD19, FD23, FD25, FD28, FD32, FD33, FD35, FD36, and FD37 to FD40 as questions for Samuel). Changed 14 (FD1, FD7, FD8, FD13, FD18, FD20, FD22, FD24, FD26, FD27, FD29, FD30, FD31, FD34). Dropped 1 (FD21). For Samuel besides FD37 to FD40: the heading of FD26.
- On screen after the kept and changed cuts: 83 of 96 (44 strings, 39 controls), against the first reader's 82. Gone whole: items 22 (FD6 with FD7), 60 and 61 (FD20), 71 to 76 (FD25), 78 (FD27), 90 for a reviewer (FD29), 96 (FD3); item 69 becomes part of 68 (FD23); item 52 stops being a control (FD1). Items 6 (FD30), 64 and 65 (FD21) stay.
- Tests that must change in the same sitting: `tests/test_audit_data_1.py:51-54` (FD30); `tests/test_audit_data_2.py:48` (FD20), `:51` (FD22), `:52` (FD24); `tests/test_session410.py:115` (FD13) and `:124-127` (FD16, FD12); `tests/test_session12410_data.py:40`, `:48-49` (FD16); `tests/test_session12405_window2.py:273` and `tests/test_session12410_walk.py:62` (FD12); `tests/test_session1586.py:24` (FD25). They hold only if the applying session keeps: the address `/api/download?table=` in its cell (`tests/test_session410.py:127-129`, `tests/test_session12410_data.py:49`), "up to 500,000 rows" (`tests/test_session368.py:102`), "version 1 is pending release" (`tests/test_session410.py:134`), the words of FD29 in the file (`tests/test_session1007.py:48`). With Samuel's yes only: `tests/test_session1007.py:46` (FD26's heading), `tests/test_session12410_walk.py:53`, `:72-77`, `:84` (FD37, FD38), `tests/test_session1502.py:73` (FD40), `tests/test_audit_data_8.py:29-32`, `:42` (FD39).

### This page's three cuts that matter most

- site/app/data/page.tsx:186: "Download CSV" (a link on 44 rows) -> the plain words "On this site" for a reviewer, the link drawn in the internal view only, as `site/app/demos/ToolLink.tsx:8-11` does (every link answers a reviewer one line of plain text, HTTP 403, from `site/app/api/download/route.ts:205-208`)
- site/app/data/page.tsx:77: "207 publishers" -> "207 names in the source registry" (`/start` and `/about` print a far smaller count under the word "Publishers"; this one counts every spelling in the registry, CAISO three times)
- site/app/data/page.tsx:252-259: "The dataset holds every ERW table as an unreleased draft. ... (Checked 2026-09-26.) Since then the account's storage has filled: ... The project map carries every operating and planned generator." -> "Version 1 awaits release; until then the dataset is not open. This site holds part of the warehouse: the last 35 days of power prices, demand, generation and emissions, and the smaller tables whole." (about 130 grey words, a check 70 days old and a page no reviewer can open, in place of two true sentences)
