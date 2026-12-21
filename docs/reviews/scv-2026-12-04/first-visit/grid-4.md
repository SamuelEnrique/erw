# First visit: /grid, view 4 (Gravity)

Views in order: the source lists four tabs, Network, Mix, Clean, Gravity (`site/lib/gridtool.ts:32-34`), and Ask as a panel beside every tab (`site/app/grid/page.tsx:147`), which makes five; the fourth is Gravity (`view=gravity`). Files read: `site/app/grid/page.tsx`, `site/lib/gridtool.ts`, `site/components/grid/NetworkView.tsx`, `site/components/grid/NetworkFigures.tsx` (GravityFigures), `site/components/grid/ExchangeView.tsx`, `site/app/network/Network.tsx` (549-763), `site/app/network/NetworkGravity.tsx`, `site/components/tool/ToolPage.tsx`, `site/lib/network.ts:58`. Order and layout checked against `shots/grid_grid_ercot_view_network_1280_after.jpg`, which shows the same component on the Network tab in the internal view (so it still shows "California's evening" and "Batteries: off"); no screenshot of the Gravity tab was given, and `brand-read/grid-mix-1280.png` was not opened.

## What a reviewer sees, in order

As the page opens for a reviewer: the Lower 48 (the default grid), the live week, no panel open. Gating read: `Network.tsx:174` (`reviewer = useReviewer() && !internal`) hides three things, noted where they fall. Nothing else in this view asks who the reader is.

The network component in its gravity shape:

1. "The 70 balancing authorities that report to EIA-930 and the power they exchange." `NetworkView.tsx:70` (70 is `snap.nodes.length`)
2. [control] "i" button, aria "About this view"; its tip: "Watch a story, replay any day since 2019, or click a grid to see who supplies it and trace the power two steps back. The address holds what you are looking at: copy it to share the view." `NetworkView.tsx:70-71`
3. [control] three buttons, group "Show as": "Map", "Network", "Gravity" (Gravity pressed) `Network.tsx:552-555`
4. "Watch:" `Network.tsx:560`
5. [control] "Live now" (pressed) `Network.tsx:561`. ("California's evening" is hidden for a reviewer, `:562`.)
6. [control] "Texas during Uri" `Network.tsx:563`
7. [control] "The June 2025 heat" `Network.tsx:564`
8. "A day since 2019:" `Network.tsx:567`
9. [control] date box `Network.tsx:568`
10. [control] "Play the year" `Network.tsx:570`
11. [control] "Play" (then "Pause") `Network.tsx:575`
12. [control] slider, aria "Hour shown" `Network.tsx:576-577`
13. The hour: "2026-12-02 23:00 UTC, Dec 02, 18:00 Eastern" (form) `Network.tsx:578`. ("Batteries: on/off" is hidden for a reviewer, `:579`.)
14. [control] switch "Prices: off" `Network.tsx:582-583`
15. "Showing: The live week." `Network.tsx:588`
16. "The week opens on <hour> UTC, the newest hour that every one of the N reporting pairs holds." `Network.tsx:591`
17. "Later hours, to <hour> UTC, are on the slider; the newest holds X of the N." `Network.tsx:592` (when later hours exist)
18. "Not reporting for two days or more: A with B (last <hour> UTC); ..." `Network.tsx:594` (when a pair is silent)
19. The picture: "Lower 48" at the center, seven labelled circles, each a [control] (role button, aria its name); the picture's aria: "The seven ISO grids around the Lower 48: each circle's area is its net generation in the hour shown; a net importer sits nearer the center, a net exporter farther out; hover a circle for its name, click it for its panel" `NetworkGravity.tsx:48, 57, 67, 72`
20. "Hover a circle for its name, click it for its panel." `Network.tsx:727`
21. "Carbon intensity of generation: [color bar] lo to hi kg CO2/MWh; grey: not held." `Network.tsx:728-729`
22. "The color updates daily (latest hour <hour> UTC); the links and demand, hourly." `Network.tsx:730`
23. The key, one sentence run of about 90 words: "Circle: the grid's net generation in the hour shown (EIA-930), its area to scale with the Lower 48's at the center. Nearer the center: a net importer; farther out: a net exporter, by its net imports as a share of its generation (a quarter or more is the full pull); on the dashed ring: neither. The other 63 balancing authorities are drawn in the Network and Map shapes: their generation is not in the live set. A dashed outline: generation not held for the hour." `Network.tsx:731`
24. [control] "Show a balancing authority:" drop-down, "none" then 70 names `Network.tsx:737-740`
25. [control] fold "A grid's neighbours, last twelve months"; inside: "Click a grid, or choose one above." `Network.tsx:744, 760`

Under the component:

26. "The newest hour shown, <hour> UTC, began N hours before this week's latest hourly refresh (<time> UTC), and M hours before this page was drawn (<time> UTC)." `NetworkView.tsx:79-80`
27. [control] "i" button, aria "About why the network runs behind"; tip: "EIA-930 publishes a balancing authority's interchange for a local day on the second morning after it, so the network runs about two days behind the clock." `NetworkView.tsx:80`
28. Heading "What the gravity shape draws, the hour shown (<hour>)" `NetworkFigures.tsx:77`
29. Note: "Each circle's area follows the grid's net generation; its pull toward the center, its net import over its reporting ties as a percent of that generation (a negative number: a net export, pushed out). The Lower 48's generation sets the scale: N MW. Hover a figure for its table, filter, hour and the snapshot's refresh." `NetworkFigures.tsx:78`
30. Table, heads "Grid", "Net generation, MW", "Net import, MW", "Import, percent of generation"; seven rows; empty cells read "not held", "no tie reported", "none"; each figure has a hover tip `NetworkFigures.tsx:79-85`
31. "The live week: refreshed <time> UTC. Newest hour complete for every reporting pair: <hour> (N of the week's M pairs report; the newest hour of all, <hour>, holds K of them)." `NetworkView.tsx:90-91`
32. "Not reporting for two days or more, and not waited for: A with B, last <hour>; ..." `NetworkView.tsx:93` (when a pair is silent)
33. "The replay: 2019-.. to 2026-.., built <time> UTC; its newest day that holds nine tenths of the usual pairs is <day>." `NetworkView.tsx:94`
34. "Newest hour: <time> UTC (<time> Eastern), refreshed <time> UTC (the hourly refresh). Demand of the seven ISOs: newest hour <time>." `NetworkView.tsx:96-98`
35. "Source: ERW tables eia930_all_interchange, eia930_daily_interchange, eia930_daily_demand, eia930_all_demand, carbon_intensity_hourly, carbon_intensity_daily, ba_supply_monthly, eia930_event_hourly_interchange, eia930_all_storage, caiso_battery_storage. Public domain (EIA) and CAISO; hub prices as each ISO publishes them." and [control] link "Method" `NetworkView.tsx:101-103`

The exchange blocks (Lower 48 branch):

36. "The Lower 48 holds these seven grids and the other balancing authorities of the lower 48 states; what they trade with one another cancels inside it, so its own exchange is with Canada and Mexico alone. Here is what each of the seven grids sent out or took in over its ties in the hour starting <hour>. The largest net exporter among all 70 balancing authorities was <name>, with N MW." `ExchangeView.tsx:43-44`
37. Heading "The seven grids, that hour" `ExchangeView.tsx:46`
38. Note: "Net export, MW: the sum of a grid's reporting ties, signed from its side, each tie as the balancing authority first in the alphabet reported it (the other where it filed nothing), so the sum can differ from the grid's own reports to EIA. A negative number is a net import." `ExchangeView.tsx:46` with `lib/network.ts:58`
39. Table, heads "Grid", "Net export, MW", "Ties reporting"; each grid's name a [control] link to that grid's Gravity tab `ExchangeView.tsx:47-52`
40. [control] link "See every tie on the network" `ExchangeView.tsx:54`
41. "Source: ERW tables eia930_all_interchange, ba_supply_monthly. Public domain (EIA, Form EIA-930). The hour shown is the newest that every reporting pair of the week holds: <hour>." and [control] link "Method" `ExchangeView.tsx:31-32`

Not counted, shown in other states:

- With one grid chosen (ERCOT, CAISO, SPP...), items 36 to 41 are replaced by: the sentence "In the hour starting <hour>, ERCOT took in more power than it sent out over its N reporting ties: a net import of N MW." (`ExchangeView.tsx:81-83`); three headline numbers "Net import", "Ties reporting", "Largest flow", each with a note (`:87-89`); "Each neighbour, that hour" with its note and table "Neighbour", "Flow, MW", "Direction" (`:93-100`); chart "Net export, hour by hour over the week" with its note (`:105-106`); "Over the last twelve months" with its note, a sentence and table "Neighbour", "Net import, MWh", "Percent of demand" (`:110-127`); [control] link "See these ties on the network, and trace the power two steps back" (`:131`); the source line (`:31-32`). About 16 things in place of 6.
- When a circle is clicked, and on arrival when one grid is chosen (`lib/gridtool.ts:89` gives the grid's own authority as the panel to open), a panel opens (`Network.tsx:624-722`): name, code, "<ISO>'s grid page" link, "EIA region:" link, [control] "Close", local time, "Net imports this hour", "Who is supplying it, largest first", "Hub price this hour", "Carbon intensity of generation", "Over the last twelve months", [control] "Trace the power", then "Its own facts" (`Network.tsx:722`): "What it owns", "Coming and going", "What it generates", "Whom it trades with", "Its size", "What is said of large loads there", three folds and a "Method: authority facts" link. About 25 more things, beside the picture, on every one-grid Gravity page. "Its batteries" (`:657-662`) and "What a battery earns here" (`:681`) are hidden for a reviewer.
- When a story or a day is chosen (items 6, 7, 9, 10), the picture is replaced by: "The gravity shape is drawn for the live week only: net generation by hour is held for the live week, not for a story or a replayed day, and no circle is sized from a stand-in. Choose "Live now", or the Network or Map shape." `NetworkGravity.tsx:34`
- Shared with every tab, left to the other agent: the fold "Decisions on this page ..." (`page.tsx:78`) and the Ask panel (`page.tsx:147-156`).

## After ten seconds

- Understood: seven grids drawn as circles around "Lower 48". Why a circle sits where it does is not understood: the only plain statement is in the header lead; under the picture it is a 90-word key (item 23).
- Not understood: what the view is for. The first line on the view (item 1) describes the Network tab's 70 authorities, not this picture, and 13 controls stand above the picture before any figure.
- What the page wants first: unclear. The tip says "Watch a story", but on this tab every story button removes the picture (see G4-3). The one action that works here, click a circle, is said in small grey text under the picture (item 20).

## Cuts

| id | file:line | current string | fault | replacement or "cut" |
|---|---|---|---|---|
| G4-1 | `site/components/grid/NetworkView.tsx:70` | "The 70 balancing authorities that report to EIA-930 and the power they exchange." | repeat | On the Gravity tab (`shape === "gravity"`): "Click a circle to see who supplies that grid." Keep the tip. The sentence is the Network tab's lead (`page.tsx:68`) and does not describe this picture. |
| G4-2 | `site/app/network/Network.tsx:552-557` | "Map" "Network" "Gravity" | repeat | cut when `page.shape` is given (the Gravity tab): the view switch above already offers Network and Gravity, and pressing "Network" here redraws the picture while the tab above still reads Gravity (the address keeps `view=gravity`, `page.tsx:106`; read from source, not tried in a browser) |
| G4-3 | `site/app/network/Network.tsx:559-572` | "Watch:" "Live now" "Texas during Uri" "The June 2025 heat" "A day since 2019:" [date] "Play the year" | leads nowhere | cut the whole row when the shape is gravity: each story or day replaces the picture with "The gravity shape is drawn for the live week only" (`NetworkGravity.tsx:34`), and "Live now" alone is no choice |
| G4-4 | `site/app/network/Network.tsx:581-584` | "Prices: off" | leads nowhere | cut when the shape is gravity: the price ring is drawn in the Network shape only (`:735`); here the switch changes nothing in the picture and only adds one line to an open panel (`:651`) |
| G4-5 | `site/app/network/Network.tsx:589-596` | "The week opens on ... the newest hour that every one of the N reporting pairs holds. Later hours ... Not reporting for two days or more: ..." | repeat | cut: the same three facts stand under the picture at `NetworkView.tsx:90-93` |
| G4-6 | `site/app/network/Network.tsx:730` | "The color updates daily (latest hour ...); the links and demand, hourly." | filler | cut |
| G4-7 | `site/app/network/Network.tsx:731` | "Circle: the grid's net generation in the hour shown (EIA-930), its area to scale ... A dashed outline: generation not held for the hour." | too long | "Circle size: generation this hour. Nearer the center: importing. Farther out: exporting. On the dashed ring: neither. Dashed outline: not held." |
| G4-8 | `site/app/network/Network.tsx:743-761` | "A grid's neighbours, last twelve months" / "Click a grid, or choose one above." | leads nowhere | cut when the shape is gravity: closed it opens on an instruction, and with a grid chosen it repeats the table at `ExchangeView.tsx:122-127` |
| G4-9 | `site/components/grid/NetworkView.tsx:79-80` | "The newest hour shown, ..., began N hours before this week's latest hourly refresh (...), and M hours before this page was drawn (...)." | too long | "Latest hour shown: <hour> UTC, M hours ago." Keep the tip. (Both ages are the owner's ruling 3c: for Samuel's ruling.) |
| G4-10 | `site/components/grid/NetworkFigures.tsx:77` | "What the gravity shape draws, the hour shown (<hour>)" | jargon | "The seven grids, <hour>" |
| G4-11 | `site/components/grid/NetworkFigures.tsx:78` | "Each circle's area follows the grid's net generation; its pull toward the center, its net import over its reporting ties as a percent of that generation (a negative number: a net export, pushed out). ... Hover a figure for its table, filter, hour and the snapshot's refresh." | too long | "Generation sets a circle's size; imports as a percent of generation set its distance from the center. Negative: a net export. Lower 48 generation: N MW. Hover a number for its source." |
| G4-12 | `site/components/grid/NetworkView.tsx:90-94` | "The live week: refreshed ... Newest hour complete for every reporting pair: ... (N of the week's M pairs report; ...). Not reporting for two days or more, and not waited for: ... The replay: ... built ...; its newest day that holds nine tenths of the usual pairs is ..." | jargon | "Refreshed <time> UTC. N of M pairs report." The replay sentence: cut on this tab (no replay is drawn in the gravity shape) |
| G4-13 | `site/components/grid/NetworkView.tsx:96-99` | "Newest hour: ..., refreshed ... (the hourly refresh). Demand of the seven ISOs: newest hour ...." | repeat | cut: the hour is already said at `Network.tsx:578`, `NetworkView.tsx:79` and `:91`, the refresh at `:79` and `:90` |
| G4-14 | `site/components/grid/NetworkView.tsx:101-102` | "Source: ERW tables eia930_all_interchange, ... eia930_all_storage, caiso_battery_storage." | battery/storage/game | On the Gravity tab name only what it draws: `eia930_all_interchange`, the generation table, `carbon_intensity_hourly`, `ba_supply_monthly`. At the least drop `eia930_all_storage` and `caiso_battery_storage`, which a reviewer is never shown |
| G4-15 | `site/components/grid/ExchangeView.tsx:43` | "The Lower 48 holds these seven grids and the other balancing authorities of the lower 48 states; what they trade with one another cancels inside it, so its own exchange is with Canada and Mexico alone. Here is what each of the seven grids sent out or took in over its ties in the hour starting ..." | too long | "The Lower 48 trades only with Canada and Mexico. Below: what each of the seven grids sent out or took in during the hour starting <hour>." |
| G4-16 | `site/lib/network.ts:58` (drawn at `ExchangeView.tsx:46, 87, 93`) | "each tie as the balancing authority first in the alphabet reported it (the other where it filed nothing), so the sum can differ from the grid's own reports to EIA" | jargon | In the three notes: "as reported to EIA". Move the alphabet rule to the Method note. One grid's page says it three times |
| G4-17 | `site/components/grid/ExchangeView.tsx:31-32` (drawn at `:55, :132`) | "Source: ERW tables eia930_all_interchange, ba_supply_monthly. Public domain (EIA, Form EIA-930). The hour shown is the newest ..." | repeat | cut: a second "Source:" line on one tab; both tables are in the first (`NetworkView.tsx:101`), and the hour is said four times above |
| G4-18 | `site/components/grid/ExchangeView.tsx:131` | "See these ties on the network, and trace the power two steps back" | too long | "See these ties on the Network view" |

## Batteries, storage, games

- `site/components/grid/NetworkView.tsx:102`: the source line names `eia930_all_storage` and `caiso_battery_storage` on the Gravity tab, for every reader (G4-14).
- `site/app/network/Network.tsx:570, 575`: "Play the year" and "Play" are animation controls, not games (hostile-read allows them); on this tab "Play the year" also removes the picture (G4-3).
- Hidden for a reviewer, confirmed in source: "California's evening" (`Network.tsx:562`), "Batteries: on/off" (`:579`), "Its batteries" in the panel (`:657`, through `batteriesOn` at `:175`), "What a battery earns here" (`:681`).
- Reachable from this tab and already found: the story notes "Batteries reported for this period" (hostile-read G5), shown after "Texas during Uri" or "The June 2025 heat" is pressed. G4-3 removes the way to them from this tab.
- `site/app/network/Network.tsx:722` (the panel's "Its own facts", open on arrival when one grid is chosen): storage is named as a fuel, for example ERCOT's "What it owns: ... storage 19,610" and "Planned additions ... storage 22,835 ... retirements ... storage 210" (read in the screenshot). Hostile-read allows storage as a fuel in capacity lists, flagged only; it is listed here because it is in a reviewer's view of this tab.
- No storage series in the gravity picture, its key, the figures table or the exchange tables.

## Count

- Before: 41 (25 strings and 16 controls or control groups, the Lower 48 as it opens; items 17, 18 and 32 depend on the hour).
- After: 22. Cut whole: items 3 (G4-2), 4 to 10 (G4-3), 14 (G4-4), 16 to 18 (G4-5), 22 (G4-6), 25 (G4-8), 32 and 33 (G4-12), 34 (G4-13), 41 (G4-17): 19 things. Shortened and kept: items 1, 23, 26, 28, 29, 31, 35, 36, 38.

## Already found elsewhere, not repeated

Hostile-read G4 (battery tables in the license line under the title), G5 (battery words in story notes), G8 ("Live now", "Showing: The live week." for an hour 38 hours old), G10 ("70 balancing authorities": 62 report), G11 ("Decisions on this page"), G3 (the Ask example on batteries), G13 (links shown as plain text); brand-read B3 (the fold's summary in cardinal) and its `/grid?view=gravity` row.
