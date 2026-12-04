# First visit: /start

Files read: `site/app/start/page.tsx`, `site/lib/start.ts`, `site/app/layout.tsx`, `site/components/Nav.tsx`, `site/components/SiteLink.tsx`, `site/components/Wordmark.tsx`, `site/components/Brand.tsx`, `site/components/GateRestore.tsx`, `site/components/tool/ToolPage.tsx` (Tip), `site/lib/pages.ts`, `site/lib/reviewer.ts`; the screenshots `window2-shots/start-1280.png`, `window2-shots/start-390.png`, `brand-read/start-1280.png` (all three show the retired E-in-a-square mark; the source now draws the three bars); `docs/brand.md`, `brand-read.md`, `hostile-read.md`, `docs/voice.md` by search.

## What a reviewer sees, in order

The reviewer's view, once scripts have run. Not shown to a reviewer and left out: the "internal view lock" line (`site/components/Nav.tsx:114-119`), the three grey news links (`Nav.tsx:103`, paused and hidden), the Infrastructure and Games menus and every greyed entry (`Nav.tsx:27-30`).

Browser tab and header (every page):

1. Tab title "Start | ERW" (`site/app/start/page.tsx:17`, template at `site/app/layout.tsx:15`)
2. [control] "Skip to content", shown on keyboard focus only (`site/app/layout.tsx:28`)
3. [control] The mark, three bars and "ERW"; label "ERW, home"; for a reviewer it opens /start (`site/app/layout.tsx:32`, `site/components/Wordmark.tsx:27`, `site/components/SiteLink.tsx:44`)
4. [control] "Economics" with a small down triangle, a menu (`site/lib/pages.ts:43`, drawn at `site/components/Nav.tsx:60-61`)
5. Inside it, a grey label "Infrastructure Economics" (`site/lib/pages.ts:66`, drawn at `site/components/Nav.tsx:87`)
6. [control] Inside it, "Datacenters", to /cost-of-power (`site/lib/pages.ts:71`)
7. [control] "Grid", a plain link to /grid (`site/lib/pages.ts:83`, drawn at `site/components/Nav.tsx:53-55`)
8. [control] "Analysis" with the triangle, a menu (`site/lib/pages.ts:138`)
9. [control] Inside it, "Research" (`site/lib/pages.ts:140`)
10. [control] Inside it, "Ask" (`site/lib/pages.ts:141`)
11. [control] Inside it, "Thesis Builder" (`site/lib/pages.ts:145`)
12. [control] "About" with the triangle, a menu (`site/lib/pages.ts:172`)
13. [control] Inside it, "Data and methods" (`site/lib/pages.ts:174`)
14. [control] Inside it, "About" (`site/lib/pages.ts:175`)
15. [control] Inside it, "Terms" (`site/lib/pages.ts:176`)

The page:

16. Heading "Energy Research Warehouse" (`site/app/start/page.tsx:34`)
17. "The Energy Research Warehouse is a new live, harmonized reservoir of energy data built at Stanford's GSE, Doerr, and Engineering schools." (`site/lib/start.ts:5`)
18. "Tables" (`site/app/start/page.tsx:26`)
19. [control] "i" tip button, label "About Tables" (`site/components/tool/ToolPage.tsx:34`)
20. Tip: "Public tables in the warehouse, each with its source and license (the catalogue on Data and methods)." (`site/app/start/page.tsx:26`)
21. The count, "114" in the screenshot (`site/app/start/page.tsx:26`, drawn at `:40`)
22. "Rows" (`site/app/start/page.tsx:27`)
23. [control] "i" tip button, label "About Rows" (`site/components/tool/ToolPage.tsx:34`)
24. Tip: "Rows across those tables, as the last load counted them." (`site/app/start/page.tsx:27`)
25. The count, "20,479,193" in the screenshot (`site/app/start/page.tsx:27`)
26. "Publishers" (`site/app/start/page.tsx:28`)
27. [control] "i" tip button, label "About Publishers" (`site/components/tool/ToolPage.tsx:34`)
28. Tip: "Grid operators, federal agencies, regulators and other publishers whose own reports the tables are read from (the source registry on Terms)." (`site/app/start/page.tsx:28`)
29. The count, "191" in the screenshot (`site/app/start/page.tsx:28`)
30. "Newest refresh" (`site/app/start/page.tsx:29`)
31. [control] "i" tip button, label "About Newest refresh" (`site/components/tool/ToolPage.tsx:34`)
32. Tip: "The latest time any table was refreshed; prices refresh every 15 minutes, most tables daily." (`site/app/start/page.tsx:29`)
33. The time, "2026-12-04 15:33 UTC" in the screenshot (`site/app/start/page.tsx:29`)
34. [control] "The Grid", a heading that is a link to /grid (`site/lib/start.ts:13`, drawn at `site/app/start/page.tsx:47`)
35. "The US grid hour by hour: what each grid burns, trades and emits." (`site/lib/start.ts:14`)
36. "Try this" (`site/app/start/page.tsx:49`)
37. "Under Grid, choose ERCOT." (`site/lib/start.ts:15`)
38. "Open the Network tab, pick a day since 2019 and press Play." (`site/lib/start.ts:15`)
39. "Click a grid on the network to see who supplies it." (`site/lib/start.ts:15`)
40. [control] "Datacenters", heading link to /cost-of-power (`site/lib/start.ts:18`)
41. "What a large load pays for power, grid by grid." (`site/lib/start.ts:19`)
42. "Try this" (`site/app/start/page.tsx:49`)
43. "Choose a grid, type a size in MW and press Show." (`site/lib/start.ts:20`)
44. "Under How it runs, try Flexible and press Show again." (`site/lib/start.ts:20`)
45. "Open All grids, then Sort and filter, and sort by a column." (`site/lib/start.ts:20`)
46. [control] "Ask", heading link to /ask (`site/lib/start.ts:23`)
47. "Ask the warehouse a question; every answer names its tables." (`site/lib/start.ts:24`)
48. "Try this" (`site/app/start/page.tsx:49`)
49. "Type a question about US power or gas." (`site/lib/start.ts:25`)
50. "Read the answer and the figures in it." (`site/lib/start.ts:25`)
51. "Open a table it cites." (`site/lib/start.ts:25`)
52. [control] "Research", heading link to /research (`site/lib/start.ts:28`)
53. "Findings drawn from the tables, each with its chart and its data." (`site/lib/start.ts:29`)
54. "Try this" (`site/app/start/page.tsx:49`)
55. "Open the newest finding." (`site/lib/start.ts:30`)
56. "Read its chart and its one-line finding." (`site/lib/start.ts:30`)
57. "Download its data (CSV), or the Python or Stata file that rebuilds it." (`site/lib/start.ts:30`)
58. [control] "Thesis Builder", heading link to /thesis (`site/lib/start.ts:33`)
59. "A market report on an energy niche, built from cited sources." (`site/lib/start.ts:34`)
60. "Try this" (`site/app/start/page.tsx:49`)
61. "Under Niche, name one product for one customer." (`site/lib/start.ts:35`)
62. "Press Run; a run takes some minutes." (`site/lib/start.ts:35`)
63. "Read the report, tab by tab, and its sources." (`site/lib/start.ts:35`)
64. [control] "About the ERW", heading link to /about (`site/lib/start.ts:38`)
65. "What the warehouse holds, where each figure comes from, and its terms." (`site/lib/start.ts:39`)
66. "Try this" (`site/app/start/page.tsx:49`)
67. "Read what the ERW is." (`site/lib/start.ts:40`)
68. "Open Data and methods." (`site/lib/start.ts:40`)
69. "Pick a table and read its source." (`site/lib/start.ts:40`)

Footer (every page):

70. "Every number on this site is read from the ERW tables and names the table it came from." (`site/app/layout.tsx:45`)
71. "Public tables only." (`site/app/layout.tsx:45`)
72. [control] "Data and methods" (`site/app/layout.tsx:46`)
73. [control] "Terms" (`site/app/layout.tsx:46`)
74. [control] "Privacy" (`site/app/layout.tsx:46`)

## After ten seconds

- Understood: this is a Stanford energy data project, and it is large (four counts say so).
- Not understood: what it does for the reader. The one sentence says what the ERW is made of ("harmonized reservoir", "GSE, Doerr"), not what a person can find out with it; the first figure from the warehouse is a click away.
- What the page wants first: unclear. Six boxes of equal weight, 18 numbered steps, and the only way into a tool is its heading, which is drawn as a heading (cardinal serif, no underline, no button). The header then names the same six places differently (Economics, Grid, Analysis, About).

## Cuts

Sure cuts first. A cut of a step needs the type at `site/lib/start.ts:7` loosened from `[string, string, string]` to `string[]`.

| id | file:line | current string | fault | replacement or "cut" |
|---|---|---|---|---|
| S1 | `site/lib/pages.ts:43` and `:66`, drawn by `site/components/Nav.tsx:50` | "Economics" menu holding only "Infrastructure Economics" and "Datacenters" | not a control (a menu of one), jargon | a plain header link "Datacenters". In `Nav.tsx:50`, test `g.pages.length + (g.sub?.pages.length ?? 0) === 1` and label the link with the one page's menu name when it comes from the sub-group |
| S2 | `site/app/start/page.tsx:47` | "The Grid" and the five other door titles | not a control (a heading with no underline is the only way in) | keep the words; add `className="underline"` to the `Link`, as the footer's links are drawn |
| S3 | `site/app/start/page.tsx:17` | "Start" (tab reads "Start \| ERW") | jargon (to a climate investor ERW is enhanced rock weathering) | `title: { absolute: "Energy Research Warehouse" }` |
| S4 | `site/lib/start.ts:19` | "What a large load pays for power, grid by grid." | jargon | "What a datacenter pays for power, grid by grid." |
| S5 | `site/lib/start.ts:25` | "Read the answer and the figures in it." | filler | cut |
| S6 | `site/lib/start.ts:30` | "Read its chart and its one-line finding." | filler | cut |
| S7 | `site/lib/start.ts:40` | "Read what the ERW is." | filler | cut |
| S8 | `site/lib/start.ts:30` | "Download its data (CSV), or the Python or Stata file that rebuilds it." | too long | "Download its data or its code." |
| S9 | `site/app/start/page.tsx:49` | "Try this" (six times) | repeat | cut; the numbered list under each line says it |
| S10 | `site/app/layout.tsx:45` | "Public tables only." | jargon (the reader has not met a table that is not public) | cut |
| S11 | `site/app/layout.tsx:45` | "Every number on this site is read from the ERW tables and names the table it came from." | too long | "Every number on this site names the table it came from." |
| S12 | `site/app/start/page.tsx:29` | "Newest refresh" | jargon | "Last updated" |
| S13 | `site/app/start/page.tsx:26` | "(the catalogue on Data and methods)" | leads nowhere (names a page, is not a link) | cut the brackets and their words |
| S14 | `site/app/start/page.tsx:28` | "(the source registry on Terms)" | leads nowhere (names a page, is not a link) | cut the brackets and their words |
| S15 | `site/app/start/page.tsx:27` | "Rows across those tables, as the last load counted them." | too long | "Rows in those tables." |
| S16 | `site/lib/pages.ts:138`, drawn by `site/components/Nav.tsx:27-30` | "Analysis" menu (Research, Ask, Thesis Builder) | jargon (the start page never uses the word; three of the six doors sit behind it) | for a reviewer, three plain header links "Ask", "Research", "Thesis Builder", so the header reads as the six doors read |
| S17 | `site/lib/pages.ts:172-176`, drawn by `site/components/Nav.tsx:27-30` | "About" menu holding "Data and methods", "About", "Terms" | repeat (About inside About; the two others stand in the footer of every page) | for a reviewer, one plain header link "About" |
| S18 | `site/lib/start.ts:5` | "The Energy Research Warehouse is a new live, harmonized reservoir of energy data built at Stanford's GSE, Doerr, and Engineering schools." | repeat (the name twice in two lines), jargon ("harmonized reservoir", "GSE") | For Samuel's ruling, the sentence is his word for word: "Live US energy data from the publishers' own reports, in one place, built at Stanford's schools of Education, Sustainability and Engineering." |
| S19 | `site/lib/start.ts:37-41` | the "About the ERW" door (title, line, three steps) | repeat (the About menu and the footer lead to the same pages; it is not a tool) | For Samuel's ruling, the six doors are his: cut the door, five tools remain |

## Batteries, storage, games

- In a reviewer's view once scripts have run: none found on /start, in the header menus or in the footer (`site/components/Nav.tsx:27-30` keeps only pages `reviewerMay` allows; `NEVER` at `site/lib/reviewer.ts:48`).
- `site/app/layout.tsx:17`: the site's description names "storage" in its list of sectors ("renewables, storage and transmission"). Not on screen; it is in every page's head, where a link preview reads it.
- `site/lib/start.ts:15`: "press Play" is the Network tab's button, not a game (the hostile read says the same).
- Before scripts run, the server draws the visitor's menu with its battery and game names: the hostile read's D4, not repeated here.

## Count

- Before: 74 (48 strings, 26 controls).
- After S1 to S17: 58 (S1 takes 2, S5 to S7 take 3, S9 takes 6, S10 takes 1, S16 takes 1, S17 takes 3; the others replace words).
- After S19 as well, with Samuel's yes: 53.

## Already found elsewhere, not repeated

Brand read B1 (the 10 px "i"), B2 (the 18 px lead), B9 (114 against 107) and its three `/start` proposals (six cards alike, four boxed counts first, every card the same weight); hostile read S1, S4, S5, S11, S12, S15, S16, D4, P8 and P10.

## Challenge

Second reader, 4 December 2026. Each row's file and line were opened; `tests/` was searched for each quoted string.

- S1: keep. Lines right (`site/lib/pages.ts:43`, `:66`, `site/components/Nav.tsx:50`); it extends the header's own rule that a group of one page is a plain link (`Nav.tsx:3-4`), and "Datacenters" then matches the door. Change `Nav.tsx` only: `tests/test_session203.py:58` and `:65` pin the group and sub-group names in `pages.ts`, which stay.
- S2: keep. `site/app/start/page.tsx:47` is right; the link has no class, so it is cardinal serif with no underline (`site/app/globals.css:19-22`), and the title is the only way in. No test pins it.
- S3: keep. `site/app/start/page.tsx:17` is right, and `site/app/layout.tsx:15` already keeps the full name for the home page: /start is a reviewer's home. No test pins `title: "Start"`.
- S4: keep. `site/lib/start.ts:19` is right; "datacenter" is one word and is the door's own title. No test pins the line (`tests/test_session12202_start.py:46` forbids other words, not this one).
- S5: keep. `site/lib/start.ts:25`, quote right; the door's line and step 3 already say it. Pinned: `tests/test_session12202_start.py:29-36` requires three steps in every door, and the type at `site/lib/start.ts:7` must loosen in the same sitting.
- S6: keep. `site/lib/start.ts:30`, quote right; filler. Pinned by the same test, `tests/test_session12202_start.py:29-36`.
- S7: keep. `site/lib/start.ts:40`, quote right; filler, and it stands because S19 is dropped below. Pinned by the same test, `tests/test_session12202_start.py:29-36`.
- S8: change. Right fault, but "its code" drops the claim that the file rebuilds the finding, the one thing an investor checks. Wording: "Download its data, or the code that rebuilds it." (`site/lib/start.ts:30`). No test pins the words.
- S9: keep. `site/app/start/page.tsx:49` is right; six repeats, and each step is an order to the reader, so the list says it. No test pins "Try this".
- S10: drop. "Public tables only." is the site's own boundary and it is true: the warehouse holds internal tables (`site/lib/pages.ts:53` and `:145` name two). Three grey words in a footer no ten-second reader reaches; cutting them leaves S11's claim wider than the site can keep.
- S11: keep. `site/app/layout.tsx:45`, quote right; the shorter sentence says the same. No test pins it. The footer is on the four live pages too: rule 8's before and after snapshot applies, and the difference shows on every page read.
- S12: keep. `site/app/start/page.tsx:29`, quote right; "Last updated" is the plain label, and the tip beside it still says what was refreshed. No test pins it.
- S13: drop. The words are inside a tip, closed until its "i" is pressed, so the ten-second reader never meets them; the reader who opens the tip is checking the count, and the brackets say where (Data and methods is in the header and the footer).
- S14: drop. Same as S13: a closed tip, and the brackets tell a checking reader which page lists the publishers.
- S15: change. Right fault ("the last load" is jargon), but the count is as of a moment and the tip should keep saying so (the brand read's B9 is a count that disagreed). Wording: "Rows in those tables, as last counted." (`site/app/start/page.tsx:27`). No test pins it.
- S16: change. "Analysis" is a plain word, not jargon; the real fault is three of the six doors one click down. The six menu names are the roadmap's ruling of 12 October 2026 (`site/components/Nav.tsx:7`), so move this row under "For Samuel's ruling". With his yes, do it in `REVIEWER_MENUS` only (`Nav.tsx:27-30`); `pages.ts` stays, so `tests/test_session203.py:58` holds.
- S17: drop. The three entries are the ruling's three, in its order (`site/lib/pages.ts:171`), and the About door's second step, "Open Data and methods." (`site/lib/start.ts:40`), needs the header entry; a reviewer checking a source should not have to find the footer.
- S18: drop from the cuts. The sentence is the owner's, word for word (`site/lib/start.ts:4-5`), and `tests/test_session12202_start.py:17` and `:25-27` pin it. It stays a question for Samuel, not a cut a session makes.
- S19: drop from the cuts. The six doors are Samuel's ruling of 4 December 2026 (`site/lib/start.ts:2`), and `tests/test_session12202_start.py:29-32` pins the six ids and addresses. A question for Samuel only.

### After the challenge

- Kept 10 (S1, S2, S3, S4, S5, S6, S7, S9, S11, S12), changed 3 (S8, S15, S16), dropped 6 (S10, S13, S14, S17, S18, S19).
- On screen after the kept and changed cuts: 63 of 74 (S1 takes 2, S5 to S7 take 3, S9 takes 6; S10's 1 and S17's 3 stay). With Samuel's yes on S16: 62.
- One test file must change in the same sitting as S5 to S7: `tests/test_session12202_start.py` (three steps in every door).

### This page's three cuts that matter most

- site/app/start/page.tsx:47: "The Grid" and the five other door titles, drawn with no underline -> the same words with `className="underline"` on the link (the only way into each tool does not look like a link)
- site/components/Nav.tsx:50: "Economics" menu holding "Infrastructure Economics" and "Datacenters" -> a plain header link "Datacenters" (a menu of one page, under two names the reader never chose)
- site/lib/start.ts:19: "What a large load pays for power, grid by grid." -> "What a datacenter pays for power, grid by grid." (says who pays, in the door's own word)
