# First visit: /grid, view 1 (Network)

The source holds four views, not five, in this order: Network, Mix, Clean, Gravity (`site/lib/gridtool.ts:33`). The fifth thing is Ask, a panel beside every tab, not a tab (`site/app/grid/page.tsx:147`; `view=ask` opens Mix, `gridtool.ts:36`). Files read: `site/app/grid/page.tsx`, `site/lib/gridtool.ts`, `site/lib/gridtables.ts`, `site/lib/reviewer.ts` (lines 34 to 58), `site/components/tool/Choose.tsx`, `site/components/tool/ToolPage.tsx` (lines 31 to 108), `site/components/tool/TableLicenses.tsx`, `site/components/grid/NetworkView.tsx`, `site/components/grid/RegionViews.tsx` (56 to 77), `site/components/grid/AskView.tsx`, `AskExamples.tsx` and `AuthorityFacts.tsx` (by search), `site/app/network/Network.tsx` (546 to 750), `site/components/SiteLink.tsx` (42 to 47), `site/components/Related.tsx`; the screenshot `shots/grid_grid_ercot_view_network_1280_after.jpg` (taken in the internal view). Not read: `site/app/grid/RegionTool.tsx` (the page drawn when the address names an EIA region), `components/grid/NetworkFigures.tsx` line by line.

- Read as `/grid?grid=ercot&view=network` at 1280 px, the address of the screenshot. With no `view` in the address the tool opens on Mix, not on this view (`gridtool.ts:37`).
- Reviewer gating found: the site menu holds only the pages a reviewer may open (`site/components/Nav.tsx:25` to `29`, `48`), so no Games menu; `Network.tsx:174` (`useReviewer() && !internal`) hides "California's evening" (562), the "Batteries" switch (579) and "What a battery earns here" (681). `SiteLink.tsx:47` turns a link a reviewer may not open into plain text; `reviewer.ts:52` holds PJM, MISO, NYISO and ISO-NE.

## What a reviewer sees, in order

Shared by every view (27 things):

1. "The grid" (crumb, not a link). `page.tsx:112`, drawn by `ToolPage.tsx:49`.
2. "ERCOT: Electric Reliability Council of Texas" (title). `page.tsx:112`.
3. "The balancing authorities that report to EIA-930 and the power they exchange, with this grid in view." (lead). `page.tsx:68`.
4. "Tables read, with their licenses: ba_supply_monthly public; caiso_battery_storage public; ..." (11 table names). `TableLicenses.tsx:14`, list at `gridtables.ts:7`.
5. "Grid" (caption). `Choose.tsx:24`, `page.tsx:113`.
6. [control] ERCOT, CAISO, SPP, US48 (4 links; hover tip is the full name). `gridtool.ts:17`, `18`, `23`, `24`; drawn at `Choose.tsx:26`.
7. Not shown to a reviewer: PJM, MISO, NYISO, ISO-NE (`gridtool.ts:19` to `22`). `SiteLink.tsx:47` draws them as plain text and `site/app/globals.css:81` to `90` hides them (`html[data-reviewer] nav[data-segments] [data-segment="pjm"]` and the three others). Not counted.
8. "EIA region" (caption). `RegionViews.tsx:74`.
9. [control] California, Carolinas, Central, Florida, Mid-Atlantic, Midwest, New England, Northwest, New York, Southeast, Southwest, Tennessee, Texas (13 links). `RegionViews.tsx:74`. Hover tip on each: "Texas (TEX), a region of EIA's hourly grid monitor: 1 balancing authority (ERCO). Of the seven grids, among them: ERCOT. Beside ERCOT: ..." `RegionViews.tsx:60`.
10. [control] Network, Mix, Clean, Gravity (4 tabs, the view switch). `gridtool.ts:33`, `page.tsx:116`, `Choose.tsx:13`.

The Network view (62 things):

11. "The 70 balancing authorities that report to EIA-930 and the power they exchange." `NetworkView.tsx:70`.
12. [control] "i" (aria "About this view"). Tip: "Watch a story, replay any day since 2019, or click a grid to see who supplies it and trace the power two steps back. The address holds what you are looking at: copy it to share the view." `NetworkView.tsx:70` to `71`.
13. [control] Map, Network, Gravity (3 buttons, group "Show as"). `Network.tsx:552` to `555`.
14. "Watch:" `Network.tsx:560`.
15. [control] "Live now". `Network.tsx:561`.
16. [control] "Texas during Uri". `Network.tsx:563`.
17. [control] "The June 2025 heat". `Network.tsx:564`.
18. "A day since 2019:" `Network.tsx:567`.
19. [control] date box. `Network.tsx:568`.
20. [control] "Play the year". `Network.tsx:570`.
21. [control] "Play". `Network.tsx:575`.
22. [control] slider (aria "Hour shown"). `Network.tsx:576`.
23. "2026-12-02 04:00 UTC, Dec 1, 23:00 Eastern". `Network.tsx:578`.
24. [control] "Prices: off". `Network.tsx:583`.
25. "Showing: The live week." `Network.tsx:588`.
26. "The week opens on 2026-12-02 04:00 UTC, the newest hour that every one of the 159 reporting pairs holds." `Network.tsx:591`.
27. [control] the turning 3D network (drag, scroll, click a ball), with the library's own line over it: "Left-click: rotate, Mouse-wheel/middle-click: zoom, Right-click: pan" (seen in the screenshot; the graph is made at `Network.tsx:282`). Counted as 1 control and 1 string.
28. Panel, open on the grid in view: "Electric Reliability Council of Texas, Inc." `Network.tsx:627`.
29. "ERCO" and [control] "ERCOT's grid page". `Network.tsx:628`.
30. "EIA region:" [control] "Texas". `Network.tsx:630`.
31. [control] "Close" (aria "Close the panel"). `Network.tsx:632`.
32. "Tue, Dec 1, 22:00 local time". `Network.tsx:634`.
33. "Net exports this hour": "112 MW, 0.23 percent of its 49,368 MW demand". `Network.tsx:637` to `638`.
34. "Who is supplying it, largest first": "Southwest Power Pool SWPP 15 MW out", "Centro Nacional de Control de Energia CEN 97 MW out". `Network.tsx:641` to `644`.
35. "Hub price this hour": "21.60 USD/MWh (real time, HB_HUBAVG)". `Network.tsx:649` to `650`.
36. "Carbon intensity of generation": "252.49 kg CO2/MWh (the latest hour held)". `Network.tsx:654` to `655`.
37. "Over the last twelve months": "Net imports 0.08 percent of demand (the sum of its reported ties). Largest supplier: ..." `Network.tsx:664` to `674`.
38. "2025-10 to 2026-09; 311 days held, 54 left out, 2 thin months." `Network.tsx:675`.
39. [control] "Trace the power". `Network.tsx:684`.
40. "Its own facts" (heading). `AuthorityFacts.tsx:152`.
41. Six rows under it: "What it owns" (`AuthorityFacts.tsx:74`), "Coming and going, 2026 to 2042" (`:89`), "What it generates", "Whom it trades with, 2025" (`:104`), "Its size", "What is said of large loads there" (`:130`). 6 strings.
42. [control] three folds in it: "The 10 largest plants", "67 public rows, newest first", "Its region, Texas, summed over 1 authority". 3 controls.
43. "From EIA-860M, Form EIA-930 and the warehouse's public large-load rows; hover a heading for its table and vintage. Method:" [control] "authority facts". `AuthorityFacts.tsx:160`.
44. "Drag to rotate, scroll to zoom, click a grid; it turns slowly until touched." `Network.tsx:727`.
45. "Carbon intensity of generation: 180 to 423 kg CO2/MWh; grey: not held. The color updates daily (latest hour ...); the links and demand, hourly." `Network.tsx:728` to `730`.
46. "Sphere: demand (the seven ISOs) or interchange volume (the others)". `Network.tsx:733`.
47. "Show a balancing authority:" and [control] a list of 70 names. `Network.tsx:737` to `738`.
48. [control] fold "Electric Reliability Council of Texas, Inc.'s neighbours, last twelve months". `Network.tsx:744`.
49. "The newest hour shown, 2026-12-02 04:00 UTC, began 54 hours before this week's latest hourly refresh (...), and 55 hours before this page was drawn (...)." `NetworkView.tsx:79` to `80`.
50. [control] "i" (aria "About why the network runs behind"). Tip: "EIA-930 publishes a balancing authority's interchange for a local day on the second morning after it, so the network runs about two days behind the clock." `NetworkView.tsx:80`.
51. "ERCOT, the hour shown (2026-12-02 04:00 UTC)" (heading), one sentence, a table (Neighbour, Flow MW, Direction), one grey note. 4 strings. `NetworkView.tsx:88`, drawn by `components/grid/NetworkFigures.tsx:52` (heading), `:53` (note), `:60` (table).
52. "The live week: refreshed ... Newest hour complete for every reporting pair: ... (159 of the week's 159 pairs report; ...). The replay: 2019-01-01 to 2026-12-01, built ..." `NetworkView.tsx:90` to `94`.
53. "Newest hour: ... (Dec 1, 23:00 Eastern), refreshed ... (the hourly refresh). Demand of the seven ISOs: newest hour ..." `NetworkView.tsx:97` to `98`.
54. "Source: ERW tables eia930_all_interchange, ... eia930_all_storage, caiso_battery_storage. Public domain (EIA) and CAISO; hub prices as each ISO publishes them." [control] "Method". `NetworkView.tsx:101` to `103`.
55. [control] fold "Decisions on this page (the owner's rulings of 18 October 2026, session 299)". `page.tsx:78`.

The Ask panel and the foot, shared by every view (18 things):

56. "Ask" (heading). `page.tsx:148`.
57. "On screen: ERCOT, the Network tab. The answer comes only from the warehouse's tables, each number with its table." `page.tsx:149`.
58. "Tables read, with their licenses: the public tables of the site's live set, through the panel's tools; the 49 tables held for a license are refused by name or, for a table held by grid, read without the held grids' rows." `page.tsx:152`.
59. "Ask ERCOT a question. The answer comes from the ERW's tables for Texas and appears below the box, with a chart or a table where the question calls for one." `AskView.tsx:24`.
60. "Ask ERCOT" (label), [control] the box ("For example: what was ERCOT's highest demand this week?"), [control] "Ask". `AskView.tsx:55`, `58`, `59`.
61. [control] "Method note" (link under the box; its line was not located).
62. "Source: ERW tables the live set, through four read-only tools." [control] "Ask about the whole warehouse". `AskView.tsx:45`.
63. "Stored answers" (heading). `AskExamples.tsx:20`.
64. "Five stored answers for ERCOT, asked of the warehouse and graded right. Each is the text a recorded evaluation of this box stored, with the table and filter behind each figure and the day it was asked; nothing here is sent or asked again, so the figures are as of that day." `AskExamples.tsx:22`.
65. [control] five folds, one a question (for ERCOT: on-peak price 2024, load-weighted price July 2025, wind's capture rate, scarcity intervals, carbon intensity). `AskExamples.tsx:24` to `25`.
66. "Related: Demand growth, Curtailment". `page.tsx:159`, `Related.tsx:11` to `15`. Both names are plain text for a reviewer: neither page is on the reviewer's list (`reviewer.ts:32` to `44`).

## After ten seconds

- They understand: this is ERCOT, and a turning cloud of balls shows grids trading power. The title is clear; the lead is not ("balancing authorities", "EIA-930").
- They do not learn what the colors, the ball sizes or the lines mean until the grey lines under the picture, and the one figure that matters (ERCOT sent out 112 MW on net) sits in a side panel under its legal name.
- What the page wants them to do first: unclear. 33 controls stand above the picture (two rows of grid and region boxes, four tabs, three shape buttons, three stories, a date box, two play buttons, a slider, a switch). The one instruction, "click a grid", is inside an "i" tip (`NetworkView.tsx:71`) and in a grey line under the picture (`Network.tsx:727`).

## Cuts

| id | file:line | current string | fault | replacement or "cut" |
|---|---|---|---|---|
| G1-1 | `site/app/grid/page.tsx:68` | "The balancing authorities that report to EIA-930 and the power they exchange, with this grid in view." | jargon | "Who sends power to whom across the US grid, hour by hour." |
| G1-2 | `site/components/grid/NetworkView.tsx:70` | "The 70 balancing authorities that report to EIA-930 and the power they exchange." | repeat (of the lead, 200 px above) | "Click a grid to see who supplies it." Keep the "i" tip after it. |
| G1-3 | `site/components/grid/NetworkFigures.tsx:53` | "The figures the network draws for ERCOT in the hour it opens on, from the same snapshot. A tie's flow is signed from ERCOT's side: positive, power left the grid. Hover a figure for its table, filter, hour and the snapshot's refresh." | too long, jargon | "Out: power left ERCOT. In: power came in." |
| G1-4 | `site/lib/gridtool.ts:24` | "US48" | jargon | "Lower 48" |
| G1-5 | `site/app/grid/page.tsx:115` (`site/components/grid/RegionViews.tsx:74`) | "EIA region" and its 13 boxes | too long (a second chooser of 13 under the first, before the tabs) | fold under one control: "More regions (13)", closed |
| G1-6 | `site/components/grid/RegionViews.tsx:60` | "Texas (TEX), a region of EIA's hourly grid monitor: 1 balancing authority (ERCO). Of the seven grids, among them: ERCOT. Beside ERCOT: ..." | too long (a hover tip) | "Texas: 1 balancing authority (ERCO)." |
| G1-7 | `site/lib/gridtool.ts:33` | "Gravity" (tab) | jargon | "Imports" |
| G1-8 | `site/app/network/Network.tsx:553` | "Network", "Gravity" (shape buttons) | repeat (the two tab names, one row above; "Gravity" here draws what the Gravity tab draws) | on this tab keep two buttons: "Map" and "3D"; cut "Gravity" |
| G1-9 | `site/app/network/Network.tsx:578` | "2026-12-02 04:00 UTC, Dec 1, 23:00 Eastern" | too long (one hour, two clocks) | "Dec 1, 11 pm Eastern" (UTC in the title tip) |
| G1-10 | `site/app/network/Network.tsx:588` | "Showing: The live week." | repeat (of the pressed "Live now" button) | cut while the live week shows; keep for a story, a day and a failure |
| G1-11 | `site/app/network/Network.tsx:591` | "The week opens on 2026-12-02 04:00 UTC, the newest hour that every one of the 159 reporting pairs holds." | jargon, repeat (the hour is beside the slider) | cut; move to the method note |
| G1-12 | `site/app/network/Network.tsx:628` | "ERCOT's grid page" | leads nowhere (it opens `/grid?grid=ercot`: this same tool for the same grid, on its Mix tab, `gridtool.ts:39`; no "grid page" apart from this one) | cut when the panel's grid is the grid in view |
| G1-13 | `site/app/network/Network.tsx:641` | "Who is supplying it, largest first" | jargon (wrong when the rows under it read "15 MW out", "97 MW out") | "Its ties, largest first" |
| G1-14 | `site/app/network/Network.tsx:675` | "2025-10 to 2026-09; 311 days held, 54 left out, 2 thin months." | jargon | "October 2025 to September 2026, 311 days." |
| G1-15 | `site/components/grid/AuthorityFacts.tsx:152` | "Its own facts" and the six rows, three folds and footer under it | too long (eleven things in a 340 px panel, under the answer) | fold under one closed control: "More about this grid" |
| G1-16 | `site/components/grid/AuthorityFacts.tsx:160` | "hover a heading for its table and vintage" | filler | cut the clause |
| G1-17 | `site/app/network/Network.tsx:282` (`new ForceGraph3D(el, { controlType: "orbit" })`, whose navigation note is on by default) | "Left-click: rotate, Mouse-wheel/middle-click: zoom, Right-click: pan" | repeat (of `Network.tsx:727`) | cut: `.showNavInfo(false)` on the graph (confirm the option's name in the installed 3d-force-graph) |
| G1-18 | `site/app/network/Network.tsx:733` | "Sphere: demand (the seven ISOs) or interchange volume (the others)" | jargon | "Ball size: demand for the seven big grids, power traded for the rest." |
| G1-19 | `site/app/network/Network.tsx:737` | "Show a balancing authority:" | jargon | "Find a grid:" |
| G1-20 | `site/components/grid/NetworkView.tsx:79` | "The newest hour shown, ..., began 54 hours before this week's latest hourly refresh (...), and 55 hours before this page was drawn (...)." | too long | "The hour shown is 54 hours old." (keep the checked figure and the tip) |
| G1-21 | `site/components/grid/NetworkView.tsx:90` | "The live week: refreshed ... (159 of the week's 159 pairs report; the newest hour of all ... holds 159 of them). The replay: 2019-01-01 to 2026-12-01, built ..." | repeat (third statement of how fresh), jargon | cut; move to the method note |
| G1-22 | `site/components/grid/NetworkView.tsx:97` | "Newest hour: ... refreshed ... (the hourly refresh). Demand of the seven ISOs: newest hour ..." | repeat (fourth) | cut |
| G1-23 | `site/app/grid/page.tsx:149` | "On screen: ERCOT, the Network tab. The answer comes only from the warehouse's tables, each number with its table." | repeat (of `AskView.tsx:24`, three lines below) | cut |
| G1-24 | `site/app/grid/page.tsx:152` | "Tables read, with their licenses: the public tables of the site's live set, through the panel's tools; the 49 tables held for a license are refused by name or, ..." | jargon, too long | cut; move to the Ask method note |
| G1-25 | `site/components/grid/AskView.tsx:24` | "Ask ERCOT a question. The answer comes from the ERW's tables for Texas and appears below the box, with a chart or a table where the question calls for one." | too long | "Ask about ERCOT. Every number names its table." |
| G1-26 | `site/components/grid/AskView.tsx:45` | "Source: ERW tables the live set, through four read-only tools." | jargon (and not a sentence) | cut the words; keep the link "Ask about the whole warehouse" |
| G1-27 | `site/components/grid/AskExamples.tsx:22` | "Each is the text a recorded evaluation of this box stored, with the table and filter behind each figure and the day it was asked; nothing here is sent or asked again, so the figures are as of that day." | too long, jargon | "Figures are as of the day each was asked." |
| G1-28 | `site/components/grid/AskExamples.tsx:20` | "Stored answers" | jargon | "Example answers" |
| G1-29 | `site/app/grid/page.tsx:159` | "Related: Demand growth, Curtailment" | leads nowhere (neither page is among the eleven of `REVIEWER_PAGES`, `site/lib/reviewer.ts:32` to `44`, so `SiteLink.tsx:47` draws both names as plain text) | cut for a reviewer |

- Applying the cuts: G1-20, G1-21 and G1-22 need care. G1-20 keeps `<Num check=...>` (`NetworkView.tsx:79`); G1-21 and G1-22 carry `data-` attributes (`data-newest-complete`, `data-newest-hour`) that a test may read: hide the words, keep the element, or check the tests first.
- For Samuel's ruling: G1-5 (fold the 13 regions), G1-7 (rename the Gravity tab), G1-8 (two shape buttons).

## Batteries, storage, games

- `site/lib/gridtables.ts:7` to `8`: "caiso_battery_storage" and "eia930_all_storage" in the license line under the title (already G4 in the hostile read).
- `site/components/grid/NetworkView.tsx:102`: the same two table names, "eia930_all_storage, caiso_battery_storage", in the source line at the foot of this view. Not named in G4, which is the line under the title. Drop the two for a reviewer: the view draws no battery ring for them (`Network.tsx:175`).
- `site/components/grid/AuthorityFacts.tsx:74` and `:89` ("What it owns", "Coming and going"): "storage 19,610", "storage 22,835", "storage 210" as fuels in the panel. The hostile read allows storage as a fuel in a capacity list; flagged only.
- `site/app/network/Network.tsx:570` and `:575`: "Play the year", "Play". Animation controls, allowed by the hostile read; flagged only.
- Hidden for a reviewer, confirmed in the source: "California's evening" (`Network.tsx:562`), "Batteries: off" (`:579`), "Its batteries" (`:657`, behind `batteriesOn`), "What a battery earns here" (`:681`), the two "Ring: batteries" legend lines (`:732`, `:734`).
- The site menu: "Games" shows in the screenshot, which is the internal view. A reviewer's menu is filtered by `reviewerMay` (`site/components/Nav.tsx:28` to `29`, `48`) and `reviewer.ts:48` shuts every address with "game", "batter" or "storage" in it, so none should remain; not seen in a browser here.
- Not checked here: the story notes of G5 (`Network.tsx` 407, 443).
- One gap in the hiding of held grids: the list at `Network.tsx:738` has no `name`, so the rule `select[name="ba"] option[value="pjm"]` (`site/app/globals.css:89`) does not reach it; PJM, MISO, NYISO and ISO-NE stay in this list and as balls for a reviewer. The hostile read left that to Samuel (EIA-930 figures are public); noted, not a cut.
- The five stored ERCOT answers name no battery (the CAISO one is G3).

## Count

- Before: 107 (shared head 27, Network view 62, Ask panel and foot 18; 51 strings and 56 controls).
- After: 73. Removed 34: 13 region boxes and their caption folded to 1 control (G1-5, net 13), 1 shape button (G1-8), 2 status lines (G1-10, G1-11), 1 self-link (G1-12), 11 facts things folded to 1 (G1-15, net 11), 1 library line (G1-17), 2 freshness lines (G1-21, G1-22), 2 Ask lines (G1-23, G1-24), 1 Related line (G1-29). The other rows reword and remove nothing.

## Already found elsewhere, not repeated

Hostile read G4 (battery table names in the license line), G5 (battery story notes), G8 ("Live now", "Showing: The live week." as stale), G10 ("The 70 balancing authorities" as a wrong count), G11 (the Decisions fold), G13 (links that become plain text, in the About text); brand read B1 (the 10 px "i"), B3 (cardinal fold summaries), B4 (grey explaining paragraphs).
