# First visit: /grid, view 2 (Mix)

Views in order (`site/lib/gridtool.ts:32-34`): Network, Mix, Clean, Gravity. The source holds four tabs, not five: Ask is a side panel beside every tab (`site/app/grid/page.tsx:147`), so it is the fifth thing, not a fifth tab. Mix is also the view `/grid` opens on (`gridtool.ts:39`), on the Lower 48. Files read: `site/app/grid/page.tsx`, `site/app/grid/RegionTool.tsx`, `site/lib/gridtool.ts`, `site/lib/mixpage.ts`, `site/lib/mix2.ts`, `site/lib/regions.ts`, `site/lib/reviewer.ts`, `site/lib/release.ts` (gating lines), `site/components/grid/NowView.tsx`, `MixView.tsx`, `Conditions.tsx`, `YourGrid.tsx`, `site/components/mix/Now.tsx`, `site/components/mix/views.tsx` (Chips), and the picture `brand-read/grid-mix-1280.png`. Not read line by line: the eight other mix sub-views in `components/mix/views.tsx`, `ShareBar`, `Reliability.tsx`, the written grid pages under `docs/grids/`.

Gating: none of the Mix view's own components asks whether the reader is a reviewer (no `useReviewer` in `components/grid` or `components/mix`). A reviewer's grid picker shows ERCOT, CAISO, SPP and the Lower 48 (the picture); PJM, MISO, NYISO and ISO-NE are held (`site/lib/reviewer.ts:52`). So a reviewer sees everything below.

## What a reviewer sees, in order

On `/grid` as it opens (the Lower 48, Mix), under the view switch. File names are under `site/components/grid/` unless a path is given.

1. Sentence block, four sentences: "In the hour starting <hour>, the latest EIA has published, the Lower 48 states used N MW, more than the N MW of the same hour a week earlier. Natural gas was its largest source: N MW of the N MW generated in the hour starting <hour>. Each MWh it generated carried N kg of CO2 in the hour starting <hour>, the latest EIA has estimated: its CO2 estimates come days after the hour, so this hour is older than the hour of demand named first." `NowView.tsx:88-103`
2. Figure label "Demand", N MW. `NowView.tsx:106`
3. Note "Hour starting <hour>. A week earlier: N MW." `NowView.tsx:107`
4. Figure label "Net export", value "by grid" in grey. `NowView.tsx:109`
5. Note "Trade between its grids cancels inside the Lower 48; its own exchange is with Canada and Mexico." `NowView.tsx:112`
6. [control] link "The exchange of each grid" (opens Gravity). `NowView.tsx:112`
7. Figure label "Carbon intensity", N kg CO2/MWh. `NowView.tsx:114`
8. Note "Of generation, hour starting <hour>: an average over all the power made, not what an added MWh would emit. Of the power used here, imports counted at EIA's estimate: N." `NowView.tsx:115`
9. Heading "The mix in that hour". `NowView.tsx:118`
10. "Hour starting <hour>: N MW of net generation." `NowView.tsx:122`
11. [control] link "The mix over days, months and years". `NowView.tsx:122`
12. Share bar, fuel names with percents ("Natural gas 42%", "Storage 1.8%" in the line under it); tip text "<grid> generation by fuel, the latest hour". `NowView.tsx:124-125`
13. Table, heads "Fuel, as EIA names it" and "MW", one row a fuel ("natural gas", "battery", "pumped storage" among them). `NowView.tsx:127-128`
14. Heading "US Lower 48: yesterday". `Conditions.tsx:247`
15. Paragraph "Peak demand and when it came, how far EIA's day-ahead demand forecast missed, the generation mix, and the last seven days of demand, from EIA's Hourly Electric Grid Monitor (Form EIA-930). Days are UTC days, as EIA publishes them; the peak hour is also given in the ISO's local time." (EIA and ISO carry a term tip.) `Conditions.tsx:248-252`
16. Fuel colour key, eight names, "Storage" among them. `Conditions.tsx:253-259` (the list at `Conditions.tsx:36-43`)
17. "Peak demand, <day> (UTC day)", N MW. `Conditions.tsx:154-156`
18. "hour starting HH:MM UTC". `Conditions.tsx:159`
19. "Day-ahead forecast for that hour", then "N MW; error +N MW (x% of demand)". `Conditions.tsx:161-166`
20. "Forecast error over the day (mean absolute, % of demand)", then "x% over n hours". `Conditions.tsx:171-173`
21. Line chart, series "Demand", "Day-ahead forecast" (and "Temperature, <station>" for a grid). `Conditions.tsx:133-138, 177`
22. Source note "Hourly demand and EIA's day-ahead demand forecast, the 7 UTC days to <day>. Error is demand minus forecast" (longer for a grid: the temperature clause). `Conditions.tsx:178`
23. "Generation mix, <day>: N MWh net", and a second share bar. `Conditions.tsx:222-229`
24. Source note "Sum of the day's 24 hourly values by fuel, in MWh; storage charging (negative net generation) is not drawn but is in the table below". `Conditions.tsx:230`
25. Source line: four table names, then "Public domain (EIA, Form EIA-930). The exchange is read from the network's hourly snapshot of the interchange table; demand is that snapshot's where its hour is newer than the daily table's, and the same hour a week earlier is the daily table's. Hours are hour starts." `NowView.tsx:136-137`
26. Boxed block, heading "Energy mix" (page-title size). `MixView.tsx:149`
27. [control] link "Method, sources and gaps". `MixView.tsx:150`
28. [control] nine small boxed links: "Now and by state", "The average day", "Year after year", "Records", "How clean, and when", "How hard the system works", "Availability by source", "Wind and solar forecasts", "Since 2001". `site/lib/mixpage.ts:10-11`, drawn at `MixView.tsx:152-157`
29. [control] "Select grids", seven chips: ERCOT, CAISO, PJM, MISO, SPP, NYISO, ISO-NE (tip "Show <grid> alone."). `MixView.tsx:49-50`, names from `site/lib/mix2.ts:29-37`
30. [control] select "Grid operator (hourly)", eight choices. `MixView.tsx:113`, choices from `site/lib/regions.ts:4-13`
31. [control] select "State (monthly)". `MixView.tsx:114`
32. [control] button "Show". `MixView.tsx:115`
33. Heading "US Lower 48: the latest day EIA has published, so far". `MixView.tsx:125`
34. "<day> (UTC), n complete hours, 00:00 to HH:MM UTC: N MWh net generation", a third share bar, and a line of fuel percents. `site/components/mix/Now.tsx:76-91`
35. Heading "US Lower 48: hourly mix, last 7 days". `MixView.tsx:129`
36. Fuel key and a stacked chart. `MixView.tsx:130-131`
37. Heading "United States: monthly mix since 2001", a chart and a table ("Fuel group", "<month>, MWh"). `MixView.tsx:137`, `site/components/mix/Now.tsx:163-177`
38. Heading "Generation mix, as a table". `Conditions.tsx:271`
39. Table: "Region", "Day", one column a fuel ("Storage" among them), eight rows: the Lower 48 and seven grids, PJM, MISO, NYISO and ISO-NE included. `Conditions.tsx:276-299`
40. Note "Share of the day's net generation (MWh) by fuel. Storage can be negative when it charged more than it discharged. Blank: the region reports no such fuel." `Conditions.tsx:303-306`
41. Source line, one table name. `Conditions.tsx:307`
42. [control] fold "Decisions on this page (the owner's rulings of 18 October 2026, session 299)". `site/app/grid/page.tsx:78`

With ERCOT, CAISO or SPP chosen, the view adds, between items 13 and 14 (`YourGrid.tsx:416-453`) and after item 37 (`YourGrid.tsx:459-460`):

43. In the sentence: "Over its n reporting ties it took in more than it sent out: a net import of N MW in the hour starting <hour>, n hours before the latest hourly refresh of EIA-930's interchange (<time> UTC), which EIA publishes about two days late. The sum reads <side words>." `NowView.tsx:99-100`; and after the demand figure "(the hourly snapshot of EIA-930, as the Network tab reads it)". `NowView.tsx:91`
44. [control] link "Each neighbour". `NowView.tsx:111`
45. Paragraph "Who runs this grid, where its power comes from, what it costs, how clean it is, what is being built and what makes it different. Numbers come from the warehouse's tables, each with its source; the text is written for this page and cites its sources. Times are <zone> unless marked UTC. How it trades power with its neighbors: the exchange and the grid network." with [control] links "the exchange", "the grid network". `YourGrid.tsx:424-428`
46. Eight section headings, each with a small boxed word beside it ("source", "derived", "written, cited", "model extracted": a [control], a link to `/data/standard`, `YourGrid.tsx:39-46`): "Right now: demand", "Who runs this grid", "Batteries", "What it costs", "Reliability" (CAISO only), "What is being built", "In the news", "About <grid>". `YourGrid.tsx:430-450`
47. "Where the power comes from": a 24-hour chart, a fourth share bar, a table ("Fuel (as EIA names it)", "MWh, 30 days", "Hours held"). `YourGrid.tsx:460`, body `YourGrid.tsx:138-163`
48. On the Lower 48, once a link of item 28 other than its first or last is chosen: "This view is by grid, and the Lower 48 is not one of its grids: it opens on ERCOT. Choose grids below, or a grid above." `site/app/grid/page.tsx:124`

## After ten seconds

- They understand: this is the US grid's latest hour (demand, carbon, the fuel mix), from EIA, with real figures. The first sentence block does that job well for its first two sentences.
- They do not understand: why the same mix is drawn three or four times at four different times (the latest hour, yesterday, "the latest day so far", the last 24 hours), or which of three grid choosers is the real one (the tool's grid picker, "Select grids", "Grid operator (hourly)").
- What the page wants them to do first: unclear. Nothing in the view asks for one action. The first control in it is a link to another tab (item 6) and the second is a link to the tab they are on (item 11).

## Cuts

| id | file:line | current string | fault | replacement |
|---|---|---|---|---|
| G2-1 | `site/components/grid/NowView.tsx:122` | link "The mix over days, months and years" | leads nowhere (its address is the Mix view, the page the reader is on) | cut the link, keep the sentence before it |
| G2-2 | `site/components/grid/NowView.tsx:102` | ": its CO2 estimates come days after the hour, so this hour is older than the hour of demand named first" | too long | cut the clause; end at "the latest EIA has estimated." |
| G2-3 | `site/components/grid/NowView.tsx:100` | "n hours before the latest hourly refresh of EIA-930's interchange (<time> UTC), which EIA publishes about two days late. The sum reads <side words>." | too long, jargon | ", about two days behind, as EIA publishes it." |
| G2-4 | `site/components/grid/NowView.tsx:91` | "(the hourly snapshot of EIA-930, as the Network tab reads it)" | jargon | cut |
| G2-5 | `site/components/grid/NowView.tsx:113` | "(session 266: nothing stands in for it)" | jargon (a session number on the page face) | cut |
| G2-6 | `site/components/grid/NowView.tsx:115` | "Of generation, hour starting <hour>: an average over all the power made, not what an added MWh would emit. Of the power used here, imports counted at EIA's estimate: N." | too long | "Average of all power generated, hour starting <hour>." |
| G2-7 | `site/components/grid/NowView.tsx:127` | "Fuel, as EIA names it" | filler | "Fuel" |
| G2-8 | `site/components/grid/YourGrid.tsx:147` | "Fuel (as EIA names it)" | repeat of G2-7 | "Fuel" |
| G2-9 | `site/components/grid/NowView.tsx:137` | "The exchange is read from the network's hourly snapshot of the interchange table; demand is that snapshot's where its hour is newer than the daily table's, and the same hour a week earlier is the daily table's." | jargon, too long | cut; keep "Public domain (EIA, Form EIA-930). Hours are hour starts." |
| G2-10 | `site/components/grid/Conditions.tsx:248-252` | "Peak demand and when it came, how far EIA's day-ahead demand forecast missed, the generation mix, and the last seven days of demand, from EIA's Hourly Electric Grid Monitor (Form EIA-930). Days are UTC days, as EIA publishes them; the peak hour is also given in the ISO's local time." | too long, repeat (it lists the labels under it) | "Yesterday's peak and how far EIA's forecast missed it. Days are UTC days." |
| G2-11 | `site/components/grid/Conditions.tsx:171` | "Forecast error over the day (mean absolute, % of demand)" | jargon | "Average forecast miss over the day" |
| G2-12 | `site/components/grid/Conditions.tsx:181` | "Degree days at <station> (base 65 F, from the UTC day's 24 hourly mean temperatures; CDD cooling, HDD heating):" and seven values | jargon | cut the line |
| G2-13 | `site/components/grid/Conditions.tsx:230` | "Sum of the day's 24 hourly values by fuel, in MWh; storage charging (negative net generation) is not drawn but is in the table below" | too long; battery/storage/game | "The day's generation by fuel, MWh." |
| G2-14 | `site/components/grid/MixView.tsx:149` | "Energy mix" (a second page title, the size of the first, inside the Mix tab) | repeat | "The mix over time", at section-heading size |
| G2-15 | `site/lib/mixpage.ts:10` | "How clean, and when" (one of the nine boxed links; it opens the Clean tab, `MixView.tsx:154`) | repeat of the Clean tab | cut from this row |
| G2-16 | `site/components/grid/MixView.tsx:49-50` | "Select grids" with PJM, MISO, NYISO, ISO-NE chips | leads nowhere for a reviewer: the chips are plain `next/link` links (`site/components/mix/views.tsx:10, 33`), not `SiteLink`, so they stay live and point at an address naming a held grid, which `site/lib/reviewer.ts:52-58` refuses; repeat of the tool's grid picker | draw only the grids the picker draws; label "Compare grids" |
| G2-17 | `site/components/grid/MixView.tsx:113` | select "Grid operator (hourly)" | repeat: a third grid chooser on one page; it lists the four held grids, and its `ba` word is not one `reviewer.ts:53` checks, so check by hand what a reviewer gets for PJM | cut the select when a grid is chosen above; else draw only the open grids |
| G2-18 | `site/components/grid/MixView.tsx:115` | button "Show" beside two selects that submit themselves | not a control a reader needs (the no-script fallback, drawn always) | hide when script runs, or "Update" |
| G2-19 | `site/components/grid/MixView.tsx:125` | "<grid>: the latest day EIA has published, so far" | too long | "<grid>: latest day published" |
| G2-20 | `site/components/grid/Conditions.tsx:271` | "Generation mix, as a table" and its table | repeat (the fourth drawing of a day's mix in the view), and it prints rows for the four held grids | "Yesterday's mix, every grid", folded shut; or cut for a reviewer |
| G2-21 | `site/components/grid/Conditions.tsx:304` | "Storage can be negative when it charged more than it discharged." | battery/storage/game | cut |
| G2-22 | `site/components/grid/YourGrid.tsx:160` | "Storage can be negative: batteries take power in when they charge." | battery/storage/game | cut |
| G2-23 | `site/components/grid/YourGrid.tsx:425-426` | "Numbers come from the warehouse's tables, each with its source; the text is written for this page and cites its sources." | filler | cut the sentence |
| G2-24 | `site/components/grid/YourGrid.tsx:39-46` | boxed words "source", "derived", "written, cited", "model extracted" beside each heading | jargon; not a control (a grey box that is a link to `/data/standard`) | cut for a reviewer |
| G2-25 | `site/components/grid/YourGrid.tsx:430` and `:84` | section "Right now: demand", "Demand in the latest hour the daily table holds" | repeat of the Demand figure at the top, with an older hour and so a different number | cut the section from this view |
| G2-26 | `site/components/grid/YourGrid.tsx:98-99` | "this block draws the daily table, whose newest hour can be a day or more older than the hourly snapshot's above" | jargon | cut (goes with G2-25) |
| G2-27 | `site/app/grid/page.tsx:124` | "This view is by grid, and the Lower 48 is not one of its grids: it opens on ERCOT. Choose grids below, or a grid above." | too long | "Showing ERCOT: this chart has no Lower 48. Pick a grid." |

## Batteries, storage, games

- Fuel table rows "battery" and "pumped storage" in the latest hour's mix: `site/components/grid/NowView.tsx:128` (names from `fuelName`, `site/lib/grid.ts`).
- "Storage" as a share-bar part and in the line under it ("Storage 1.8%" in the picture): `site/components/grid/NowView.tsx:124`, and again in the three other share bars (`Conditions.tsx:224`, `site/components/mix/Now.tsx:83`, `YourGrid.tsx:143`).
- "Storage" in the fuel colour key: `site/components/grid/Conditions.tsx:42` (the group "battery, pumped_storage, other_storage, unknown_storage"), drawn at `Conditions.tsx:253-259`; and in the hourly chart's key, `site/components/grid/MixView.tsx:130`.
- A "Storage" column in "Generation mix, as a table": `site/components/grid/Conditions.tsx:278-279`.
- "storage charging (negative net generation) is not drawn": `Conditions.tsx:230` (G2-13).
- "Storage can be negative when it charged more than it discharged.": `Conditions.tsx:304` (G2-21).
- "Storage can be negative: batteries take power in when they charge.": `YourGrid.tsx:160` (G2-22).
- The "Batteries" section on a chosen grid (`YourGrid.tsx:434`) is hostile-read G1, not repeated here.
- No game and no menu item of this view names one.
- Samuel's ruling needed: whether "Storage" as a fuel in EIA's own mix counts as a battery mention. If it does, the fuel group has to be folded into "Other" for a reviewer in `Conditions.tsx:42` and `site/lib/grid.ts`.

## Count

- Before, on `/grid` as it opens (items 1 to 42, each link of item 28 and each chip of item 29 counted): 56 strings and controls.
- After the cuts that touch the Lower 48 (G2-1, G2-15, G2-17, G2-18, the four held chips of G2-16, and G2-20's table, note and source line folded shut): 45, with eight of the strings that stay shortened (G2-2, G2-6, G2-7, G2-9, G2-10, G2-11, G2-13, G2-19). Item 42 goes too if hostile-read G11 is applied: 44.
- With a grid chosen (items 43 to 47 added, the eight headings and their boxed words counted): about 80 before; about 66 after G2-4, G2-23 to G2-26 and hostile-read G1.

## Already found elsewhere, not repeated

Brand-read, Mix view items 1 to 3 (the grey table-and-license paragraph, the rows of boxed buttons, three figures each with a grey paragraph) and B3 (the fold's summary in cardinal); hostile-read G1 (the "Batteries" section), G3, G4, G7 (the stale Lower 48 hour), G9 (the Thanksgiving week), G11 ("Decisions on this page"), G12 ("The mix in that hour" spans four hours) and G13 (links to closed pages drawn as text).

## Challenge

Second reader, 4 December 2026, five minutes. Opened: `NowView.tsx:84-140`, `MixView.tsx:30-164`, `site/app/grid/page.tsx:60-154`, `site/lib/reviewer.ts`, `site/proxy.ts:50-89`, `site/app/globals.css:81-90`, `site/lib/regions.ts:4-13`, `site/components/mix/views.tsx:27-37`. Confirmed by a search only, not opened: the `Conditions.tsx` and `YourGrid.tsx` lines. Not opened at all: `site/lib/mixpage.ts:10`, `YourGrid.tsx:39-46, 98-99, 425-426`, `docs/brand.md`, `docs/voice.md`. "Pinned" means a search of `tests/` (and `site/scripts/`) found the exact words; the button "Show" was not searched.

The held grids, traced:

- "Select grids" chips. Shut twice for a reviewer. `site/app/globals.css:87-88` hides `[data-chip$=":pjm"]`, `:miso`, `:nyiso` and `:isone` under `html[data-reviewer]`, so the four chips are not on a reviewer's screen once `components/GateRestore.tsx` has marked the page; and their address carries `grids=<slug>` (`site/lib/mixpage.ts:83`), a word `reviewer.ts:53` checks, so `site/proxy.ts:85` answers the in-review page. G2-16's fault ("stay live for a reviewer") is not what a reviewer sees.
- "Grid operator (hourly)" select. Open. Its name is `ba` (`MixView.tsx:113`) and its values are `pjm`, `miso`, `nyis`, `isne` (`site/lib/regions.ts:8-12`). `GRID_KEYS` at `site/lib/reviewer.ts:53` is `grid, grids, area, iso`: `ba` is not read, so `/grid?view=mix&ba=pjm` passes `queryMay` and the server draws PJM's "latest day EIA has published, so far" and "hourly mix, last 7 days" (`MixView.tsx:91, 117-133`). The one thing in the way is `globals.css:89-90`, which sets the four options to `display: none`: a style, set by script, on `option` elements (a browser that does not hide an option by style, and a typed address, both get through; not tried in a browser here). `HELD_GRID` at `reviewer.ts:52` already holds `pjm|miso|nyis|isne`, so adding `"ba"` to `GRID_KEYS` shuts it.
- The table of G2-20 prints the four held grids' rows to every reader; no rule of `globals.css:83-90` covers a table row.

- G2-1: keep. Line and quote right; `gridHref(grid.slug, "mix")` is the page the reader is on. Not pinned.
- G2-2: change. Right line, but the hours do differ and the reader needs that in five words. `NowView.tsx:102`: ", the latest EIA has estimated, an older hour than the demand's." Pinned: `tests/test_audit_grid_5.py:47`.
- G2-3: change. The age of the hour is ruling 3c of 18 October 2026 (`site/app/grid/page.tsx:83`) and `lagNum` is a checked figure: keep it, cut the refresh time and the side words. `NowView.tsx:100`: ", {lagNum} hours before the latest refresh; EIA publishes about two days late." Not pinned in `tests/`.
- G2-4: keep. Line and quote right (`NowView.tsx:91`). Not pinned.
- G2-5: keep. Line and quote right; shown only on a grid with no tie reported, never on the Lower 48. Not pinned.
- G2-6: change. The replacement drops the second checked figure (`cd`, power used here). `NowView.tsx:115`: "Average of all power generated, hour starting <hour>. Of the power used here: N." Pinned: `tests/test_audit_grid_4.py:70`.
- G2-7: keep. `NowView.tsx:127` right. Not pinned.
- G2-8: keep. `YourGrid.tsx:147` right. Not pinned.
- G2-9: keep. `NowView.tsx:137` right; the detail belongs in the method note. Not pinned (`site/scripts/write-grid-replication.mjs:7` is a comment).
- G2-10: keep. `Conditions.tsx:248-252` right; keep the `Term` tip on EIA in the new sentence. Not pinned.
- G2-11: change. The new label loses its unit. `Conditions.tsx:171`: "Average forecast miss over the day (% of demand)". Not pinned.
- G2-12: keep. `Conditions.tsx:181` right; drawn for a grid with a station, not on the Lower 48. Not pinned.
- G2-13: keep. `Conditions.tsx:230` right; if G2-20 folds the table, nothing points at it any more. Not pinned.
- G2-14: keep. `MixView.tsx:149` right, `text-3xl`. Not pinned in `tests/`.
- G2-15: keep, line not opened. `MixView.tsx:154` does send it to the Clean tab. `tests/test_session237.py:101` pins the route, not the words; `site/scripts/check-mix.mjs:34` lists the nine views and changes with it.
- G2-16: drop. The four held chips are already hidden from a reviewer and their address is refused (above); "Select grids" is the owner's instruction of 8 October 2026 (session 168). Pinned: `tests/test_session168_mix.py:27`, `site/scripts/check-mix.mjs:115`, `site/scripts/test-mix.mjs:54`.
- G2-17: change. Keep the select (on the Lower 48 it chooses the grid drawn); the fault is the door behind it. `site/lib/reviewer.ts:53`: add `"ba"` to `GRID_KEYS`. `name="ba"` is pinned: `tests/test_session133.py:390`, `site/scripts/check-mix.mjs:45`; a reviewer test for `?ba=pjm` goes in the same sitting.
- G2-18: keep. `MixView.tsx:115` right; hide it when script runs, do not rename it. Pin not searched.
- G2-19: drop. "so far" is session 5501's fault fix (the day is not complete) and the words are pinned in four places for six words saved: `tests/test_session5501.py:143-147`, `tests/test_session133.py:390`, `site/scripts/check-mix.mjs:34, 45`.
- G2-20: keep. `Conditions.tsx:271` right; fold it shut, and the held grids' rows are the stronger reason. Pinned: `tests/test_session237.py:150`.
- G2-21: drop. While the "Storage" column stands a negative share needs its reason; it goes with the column, on Samuel's ruling (this file, "Batteries, storage, games").
- G2-22: change. Same need, but the word "batteries" can go now. `YourGrid.tsx:160`: "Storage can be negative when it takes in more than it gives back." Not pinned.
- G2-23: keep, quote not confirmed: a one-line search of `YourGrid.tsx` did not find it, so it runs over two lines; open `:424-428` before the edit.
- G2-24: drop. The boxed words are the page's mark of where a figure comes from (rule 5, every number traces to its source), not opened against `docs/brand.md` in the time; the owner's to cut.
- G2-25: keep. `YourGrid.tsx:430` and `:84` right; two demand figures at two hours is a real fault. Pinned, and session 237 placed it: `tests/test_session137.py:98`, `tests/test_session237.py:195`, `tests/test_session9601_tour_headings.py:61`.
- G2-26: keep, with G2-25; quote not confirmed by a one-line search, open `YourGrid.tsx:98-99` before the edit.
- G2-27: keep. `site/app/grid/page.tsx:124` right. Not pinned in `tests/`.

### After the challenge

- Kept 17, changed 6, dropped 4 (of 27).
- Things on screen on `/grid` as it opens: 56 by the first count. Cut: G2-1, G2-15, G2-18 and G2-20's table, note and source line, 6 in all: 50 for a reader with every chip drawn. A reviewer never had the four held chips (hidden by `globals.css:87-88`): 52 before, 46 after. The select of G2-17 stays; item 42 goes too if hostile-read G11 is applied (45).

### This page's three cuts that matter most

- site/lib/reviewer.ts:53: "const GRID_KEYS = ["grid", "grids", "area", "iso"];" -> "const GRID_KEYS = ["grid", "grids", "area", "iso", "ba"];" (the select's ?ba=pjm opens PJM's mix to a reviewer)
- site/components/grid/NowView.tsx:122: "The mix over days, months and years" -> cut (a link to the tab the reader is already on)
- site/components/grid/Conditions.tsx:248-252: "Peak demand and when it came, how far EIA's day-ahead demand forecast missed, the generation mix, and the last seven days of demand, from EIA's Hourly Electric Grid Monitor (Form EIA-930). Days are UTC days, as EIA publishes them; the peak hour is also given in the ISO's local time." -> "Yesterday's peak and how far EIA's forecast missed it. Days are UTC days." (it lists the labels drawn under it)
