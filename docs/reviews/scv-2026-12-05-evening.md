# For Samuel, 5 December evening: the pages to the mockups (a 30-minute read)

Chain 800, session 14000, one window on the desktop from 17:45 PST. Pictures are a reviewer's first screen at 1280 px, from local builds with the reviewer link on (before: main at 17:50 PST; after: the branch as landed). Your earlier page, [`scv-2026-12-04.md`](scv-2026-12-04.md), still holds the reviewer link's steps.

## Where it stands

- L27 (gating since 18:16 PST): `/start` to its mockup, the counts on `/start`, `/about`, `/data`, the six-item menu, Research and Grid Mix to their mockups, findings 1 to 14 approved, the Transmission report off the reviewer's Thesis showcase, questions 13, 16 and 18 at their defaults.
- L28 (in work): Thesis, About, Data, Ask and All grids to their mockups.
- The site stays private; the reviewer link stays off. No figure changed: every page computes what it did.

## Done on your word tonight

- Findings 1 to 14 approved (`approved: true` in `site/data/findings/daily/findings.json`). The seven for 18 to 24 December are not in that file and stay unapproved. `/research` and `/start` show the finding of the day by Pacific date: on 5 December, "U.S. LNG exports as a share of dry gas production".
- Question 15: "Transmission and interconnection software" is off a reviewer's Thesis showcase; the internal view keeps it. A reviewer sees one report, "Nuclear restarts and new reactors".
- Questions 13, 16, 18 at their defaults: `/start` says Ask answers 15 questions a day (the count the server enforces); the Network panel of a held grid says "for ERCOT, CAISO and SPP" to a reviewer; "Datacenters" is the page's one name.

## Start (`/start`)

- Before / after: ![before](scv-2026-12-05-evening/start_before.jpg) ![after](scv-2026-12-05-evening/start_after.jpg)
- Changed: one answer first (grid, size, Show: the large figure and two beside it, the same figures the Datacenters page gives for that load), then today's finding with its chart, then the five tools as a table with one live figure each.
- The counts lead with the warehouse as STATUS.md has it: 200,449,841 rows, 718 tables; 601 tables and 176,100,660 rows public. Then: "The site's tools read 84 tables with public rows, 19,667,701 rows." Your "200M+ rows" matches.
- Nothing lost: the six doors' three steps and the counts' explanations are in two folds at the foot.

Questions (the default holds if you say nothing):
1. "Public" on the warehouse line is STATUS.md's word (601 tables), while the site's line says "84 tables with public rows". Keep both words as they are? Default: yes.
2. The Research row shows how many findings have been shown so far ("2 findings" today), not one finding's figure as in the mockup ("49.7 USD billion"): a finding's file has no single headline field, so I didn't pick one. Keep? Default: yes.
3. The Thesis Builder row shows "24 sources" (cited in the report on nuclear restarts, written in 2.7 minutes) where the mockup says "3 to 5 minutes", which is a typed expectation, not a figure the warehouse holds. Keep? Default: yes.
4. The finding's chart plays once when it scrolls into view, as on Research. Keep it moving? Default: yes.

## About (`/about`)

- Before / after: ![before](scv-2026-12-05-evening/about_before.jpg) ![after](scv-2026-12-05-evening/about_after.jpg)
- Changed (L27): the warehouse's counts lead, in the shared part; the site's four counts (tables, rows, publishers, source reports) are its second line, the same expressions. The rest of About follows in L28.

## Data and methods (`/data`)

- Before / after: ![before](scv-2026-12-05-evening/data_before.jpg) ![after](scv-2026-12-05-evening/data_after.jpg)
- Changed (L27): the warehouse's counts, smaller, under the title. The rest follows in L28.

## Research (`/research`)

- Before / after: ![before](scv-2026-12-05-evening/research_before.jpg) ![after](scv-2026-12-05-evening/research_after.jpg)
- Changed: today's finding leads with its figure large, its sentence, and the chart narrower beneath (the "before" had no approved finding, so it opened on the library).

## Grid Mix (`/grid?view=mix`)

- Before / after: ![before](scv-2026-12-05-evening/gridmix_before.jpg) ![after](scv-2026-12-05-evening/gridmix_after.jpg)
- Changed: the hour's figures first (demand large, the week-earlier hour and carbon intensity beside it), then the mix as bars, largest first.

## Thesis, Ask, All grids

- In work for L28; pictures added when they land.

## Found, left as it is

- SPP's Grid page shows the word "storage" once to a reviewer: the news outlet "Energy-Storage.news" in the source list of `datacenter_facilities`, new in the live data since 5 December. A publisher's name, as your question 20 (default keep).
