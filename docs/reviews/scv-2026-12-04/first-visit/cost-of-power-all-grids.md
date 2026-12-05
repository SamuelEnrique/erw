# First visit: /cost-of-power?view=allgrids (Datacenters, All grids)

Source read at commit `58021db8e` (origin/main, 5 December 2026, 01:34 PST). No build, no browser: this is a read of the source, with two older pictures as leads.

Files read: `site/app/cost-of-power/page.tsx` (lines 1 to 135, the head and the view switch), `AllGridsView.tsx`, `AllGridsForm.tsx`, `AllGridsNodes.tsx`, `AllGridsDownload.tsx`, `Tabs.tsx`, `RegionsSection.tsx`, `RegionsChoices.tsx`, `RegionsDownload.tsx`, `regionsdata.ts`, `LargeLoadSection.tsx`, `LargeLoadRules.tsx`, `GridsView.tsx` (all whole); `site/lib/siting.ts` (lines 1 to 500, 537 to 636, 762 to 811, 852 to 883, 913 to 938, 975 to 1057); `site/lib/reviewer.ts`, `site/proxy.ts` (64 to 138), `site/components/SiteLink.tsx`, `Reviewer.tsx`, `GateRestore.tsx`, `Num.tsx`, `tool/ToolPage.tsx`, `largeload/parts.tsx`, `site/app/api/reviewer/route.ts`, `site/app/globals.css` (81 to 90); by search `regions.ts`, `site/lib/largeloadrules.ts`, `grid-cells.tsx`, `site/lib/start.ts`. Page files counted, no value printed: `site/data/datacenter/index.json`, `site/data/siting/*.json`, `site/data/siting/regions/table.json`, `index.json`, `op-pjm.json`. Pictures: `lookb/cost_of_power_allgrids_1280_after.png` and `_390_after.png`, both of the branch `wip/c830-lookb`, which has not landed (they show the title "Datacenters", tabs and two price columns; the source has none of the three). Also `lookb/README.md`, `hostile-read.md` (section 5), `brand-read.md` (the All grids lines), `docs/state/landing_request_window1.md` (whole), `landing_request_window2.md` (by search), the old draft and its Challenge.

Paths below are under `site/app/cost-of-power/` when they are a bare file name; any other path is written from `site/`.

## What a reviewer sees, in order

The reviewer's view once scripts have run, at 1280 px, with no query but `view=allgrids`: Hubs and zones, the Datacenter profile, 100 MW, nothing sorted, no A or B.

Not shown to a reviewer and left out: the three cost tabs with the battery and generator tabs (`Tabs.tsx:18-19`); the large headline sentence and the A and B panel until A or B is chosen (`AllGridsView.tsx:476`, `:400`); the Strike field (`AllGridsForm.tsx:77`, two other profiles only); every Reset button (`AllGridsForm.tsx:57`, `:64`, `:74`, shown after a change); the node view's parts (listed after the numbered list); a row's rule panel, a place's panel and "Two rules, side by side" (`LargeLoadSection.tsx:134`, `RegionsSection.tsx:503`, `LargeLoadRules.tsx:121`, each opened by a press). The Decisions fold and the grey source line belong to the Your load view only (`page.tsx:410-412`).

Nothing in `AllGridsView.tsx`, `AllGridsForm.tsx`, `AllGridsNodes.tsx`, `RegionsSection.tsx`, `LargeLoadSection.tsx`, `LargeLoadRules.tsx` or `lib/siting.ts` asks whether the reader is a reviewer (searched for `reviewer`, `useReviewer`, `HELD_GRID`, `data-grid`, `useInternal`: no match in any of the seven). A reviewer sees what the internal view sees, less the tabs and less two links (items 7 and 73). The four held grids are drawn: see "Held grids" in section 5.

On a phone the left box is shut once scripts run (`AllGridsForm.tsx:27-28`), so items 13 to 28 are behind item 12, and the start page's step "Open All grids, then Sort and filter" (`lib/start.ts:23`) names a fold the phone reader cannot see.

The shared head (the other reader has the cuts):

1. Tab title "What a datacenter pays | ERW" (`page.tsx:68`, template `app/layout.tsx:15`)
2. Heading "What a datacenter pays" (`page.tsx:122`, drawn at `components/tool/ToolPage.tsx:50`)
3. "What a large load pays for power, grid by grid" (`page.tsx:126`)
4. [control] "i" tip button, label "About this page" (`page.tsx:126`, `components/tool/ToolPage.tsx:34`)
5. Tip: "What a buyer of power pays at a site, whether the power is there when it is needed, how clean it is and how soon it can be had, each computed for a load you describe; then two sites or two contracts side by side, and what moves the figure most." (`page.tsx:126`)
6. [control] "Method note", to `/data/methods/datacenter_cost` (`page.tsx:126`)
7. "Every number, step by step." For a reviewer this is plain text, not a link: its note is shut by `NEVER` (`lib/reviewer.ts:61`, `components/SiteLink.tsx:53`, `page.tsx:126`)
8. [control] "Your load", a boxed view link (`page.tsx:111`)
9. [control] "All grids", the chosen one (`page.tsx:111`)
10. [control] "Grid by grid" (`page.tsx:111`)

The left box:

11. "Your load", the box's title, the same words as view link 8 (`AllGridsView.tsx:565`, drawn at `components/tool/ToolPage.tsx:116`)
12. [control] Fold summary "Datacenter, 100 MW, load factor 0.90" (`AllGridsForm.tsx:32`)
13. "Profile" (`AllGridsForm.tsx:49`)
14. [control] Select: Datacenter, Flexible compute, Electrolyzer, Heavy industry (`AllGridsForm.tsx:50-52`; labels `lib/siting.ts:33`, `:37`, `:45`, `:53`)
15. "Default: Datacenter. This one: load factor 0.90, never curtails, not interruptible." (`AllGridsForm.tsx:54`, words `lib/siting.ts:59`)
16. "Size, MW" (`AllGridsForm.tsx:60`)
17. [control] Number field, 100 (`AllGridsForm.tsx:61`)
18. "Default 100 MW" (`AllGridsForm.tsx:62`)
19. [control] "i", label "About the default size" (`AllGridsForm.tsx:62`)
20. Tip: "The size "Your load" opens on." (`AllGridsForm.tsx:62`)
21. "Load factor" (`AllGridsForm.tsx:67`)
22. [control] Number field, 0.9, read-only for this profile but drawn as an open white field (`AllGridsForm.tsx:68`)
23. "Default 0.90, set by the profile" (`AllGridsForm.tsx:71`)
24. [control] "i", label "About the default load factor" (`AllGridsForm.tsx:72`)
25. Tip: "0.90, flat in every hour: an assumption the ERW's owner set on 22 October 2026, not a measured figure" (`lib/siting.ts:34`, `:28`)
26. [control] Shut fold "Sort and filter" (`AllGridsForm.tsx:90`)
27. [control] Shut fold "A and B, side by side" (`AllGridsForm.tsx:124`)
28. [control] Button "Show" (`AllGridsForm.tsx:136`)

Right of the box, above the table:

29. "19 priced rows, in 3 of the 7 grids (ERCOT 14, CAISO 3, SPP 2); the other 29 rows are hubs, zones and grids whose prices are not shown here, each saying why: 48 rows in all." (`AllGridsView.tsx:577`; the counts are the page's own, from `site/data/datacenter/index.json`)
30. "A datacenter load of 100 MW at a load factor of 0.90, never curtails." (`AllGridsView.tsx:578`)
31. [control] "Hubs and zones (48)", the chosen one (`AllGridsView.tsx:114`, label at `:110`)
32. [control] "ERCOT nodes (873)" (`AllGridsView.tsx:114`)
33. "Under the table:" (`RegionsSection.tsx:465`)
34. [control] Link "where the next gigawatts can go, every region side by side", then a full stop that falls alone on its own line on a phone (`RegionsSection.tsx:465`, title at `:29`; seen in `cost_of_power_allgrids_390_after.png`)
35. "Choose A and B under "A and B, side by side" in the box to set two rows beside each other; A sets this line." (`AllGridsView.tsx:476`)
36. "Sorted by grid, then name, A to Z. 48 of 48 rows shown. The order is the column's, not a ranking of sites." (`AllGridsView.tsx:585-586`, words `lib/siting.ts:1033`)
37. [control] Button "Download these 48 rows (CSV)" (`AllGridsDownload.tsx:17`)

The table (`AllGridsView.tsx:612-635`), wider than its frame, so the last columns are off the screen to the right:

38. Head "Grid and region" (`AllGridsView.tsx:617`)
39. [control] Head "Energy", a dotted tip (`AllGridsView.tsx:620`, words `lib/siting.ts:73-74`)
40. [control] Head "Transmission and 4CP" (`lib/siting.ts:75-76`)
41. [control] Head "Capacity" (`lib/siting.ts:77-78`)
42. [control] Head "Generator queue, median months" (`lib/siting.ts:81-82`)
43. [control] Head "Headroom" (`lib/siting.ts:83-84`)
44. [control] Head "Carbon" (`lib/siting.ts:85-86`)
45. [control] Head "Utility" (`lib/siting.ts:87-88`)
46. [control] Head "Energy + transmission + capacity" (`lib/siting.ts:91-92`)
47. Row heads, 48 of them, in the order CAISO 3, ERCOT 14, ISO-NE 9, MISO 8, NYISO 11, PJM 1, SPP 2: the grid in small grey, then the operator's own id and a kind in brackets, for example "CAISO TH_NP15_GEN-APND (hub)", "ERCOT LZ_NORTH, North load zone (load zone)", "PJM PJM, the grid (no hub or zone price held)" (`AllGridsView.tsx:358-359`; labels built at `lib/siting.ts:152`, `:164`, `:166`). A held grid's label is a tip button
48. Energy cell: "da" a figure, "rt" a figure, each figure a tip button with a twelve-month line in its tip (`AllGridsView.tsx:97-98`); in a held grid's row the words "license needed" or "paused" (`AllGridsView.tsx:93`, `lib/siting.ts:283`)
49. Transmission cell: in ERCOT a figure, then "firm" and a figure, "off" and a figure (`AllGridsView.tsx:159-161`); elsewhere words: "licensed source needed", "not held", "paused", "tariff filed" or a utility's printed charge as "$x.xx/kW-mo" (`AllGridsView.tsx:146`, `lib/siting.ts:466`, `:475`, `:488-489`)
50. Capacity cell: "no capacity market" (`AllGridsView.tsx:182`), "license needed" (`:175`, `:185`) or "not held" (`:183`)
51. Generator queue cell: a whole number of months or "not held" (`AllGridsView.tsx:197-199`); under it "large load: rule 2025-06" or "no rule held", "N MW approved" in ERCOT, "wait license needed", "filed steps" (`:202-205`); then a line that opens the row's utility's rule: "utility: its rule's timed steps", "state: its rule", "no timed step printed", "utility: no large-load rule found" (`LargeLoadSection.tsx:53`, `:67-68`)
52. Headroom cell, up to seven lines: "+x %" (`AllGridsView.tsx:222`); "zone +x % in YYYY" (`:227`); "reserve margin x%, summer YYYY" or "reserve margin not held" (`:234`, `:238`, `:240`); "N MW coming" and "installed capacity N% over the YYYY peak, at rating" (`:244`, `:247`); "N MW signed" or "signed not held" (`:255-256`); "YYYY peak forecast +N MW since the YYYY filing" or "forecast revision not held" (`:266-267`); "N MW in queue", "license needed" or "not held" (`:277-278`)
53. Carbon cell: a figure and "kg", under it a figure and "lb" (`AllGridsView.tsx:299-300`)
54. Utility cell: the utility's name, cut short with dots, with "and N more" (`AllGridsView.tsx:317`, `:340`); a figure with "delivery only" or "energy only" (`:318`, `:341`); "+x %" (`:319`, `:342`); "wires USD x Name" (`:347`); "no sales row" (`:341`); then "large-load rule", "N large-load rules", "state's large-load rule" or "no large-load rule found, N in TX" (`LargeLoadSection.tsx:50-54`, `:60-61`)
55. Last cell: a figure, "not held" or "license needed" (`AllGridsView.tsx:168-169`)
56. "One row a hub, zone or node; one column a question. Each column is computed from the warehouse's own tables, by the same arithmetic as "Your load"." (`AllGridsView.tsx:638`)
57. [control] "Method note", to `/data/methods/siting` (`AllGridsView.tsx:639`)

Under the table, a second tool (`RegionsSection.tsx`):

58. Heading "Where the next gigawatts can go" (`RegionsSection.tsx:473`, title at `:29`)
59. "37 places side by side, a row a place and a column a count: 13 regions, 7 market operators and 17 balancing authorities. Each count is its publisher's own; nothing is scored or ranked. Press a place's name for everything its file holds. A blank cell is a count held for a license; a word in a cell is why a count is not shown. The reason is on its hover." (`RegionsSection.tsx:495-498`, kinds at `regions.ts:57`)
60. [control] Four dotted tips inside it: "regions", "market operators", "balancing authorities", "its publisher's own" (`RegionsSection.tsx:495-496`)
61. [control] "Places listed", a select: "every place (37)", "the regions (13)", "the market operators (7)", "the balancing authorities (17)" (`RegionsChoices.tsx:41-45`)
62. [control] "A, side by side", a select of "none" and the 37 places by kind (`RegionsChoices.tsx:48-56`)
63. [control] "B, side by side", the same (`RegionsChoices.tsx:48-56`)
64. [control] Shut fold "Columns shown: 10 of 25" (`RegionsChoices.tsx:62`; inside: 25 tick boxes under the ten section names, "Show these N columns", "Every column", "The columns the table opens on", `:66-79`)
65. "37 of 37 places shown, in the file's order: the regions, the market operators, then the balancing authorities. The order is the file's, not a ranking of places." (`RegionsSection.tsx:505`, `regions.ts:314`)
66. [control] "CSV of these 37 places and 10 columns" (`RegionsDownload.tsx:12`)
67. [control] "Python" (`RegionsDownload.tsx:13`)
68. [control] "Stata" (`RegionsDownload.tsx:14`)
69. [control] The head row: "Place", a sort link (`RegionsSection.tsx:185`), then ten columns, each a section name (`:191`), a sort link (`:192-194`) and a unit that is a tip (`:195`). The ten, from `site/data/siting/regions/table.json`: Day-ahead price, mean; Share of the price that was congestion; Peak demand; Active requests; Large-load rules held; Carbon intensity, mean; Net imports as a share of demand; Wind curtailed; Operator's forecast error; Facilities held
70. Rows, 37 of them: the place's name, a link that opens its panel (`RegionsSection.tsx:207`), "region", "operator" or "authority" (`:209`), boxed "A" and "B" (`:210-213`), then ten cells: a figure, a word, or "license needed" in small grey italics (`:165-166`, `components/largeload/parts.tsx:28`)

Under that, a third tool (`LargeLoadSection.tsx`, `LargeLoadRules.tsx`):

71. Heading "Large-load rules by utility" (`LargeLoadSection.tsx:125`)
72. "124 rules of US utilities and state commissions for a large load: 52 in effect, 21 approved, 25 proposed, 2 ordered, 1 denied, and 23 held. 95 changes in the last 90 days below (utility_large_load_rule_changes); 27 state laws and bills on Policy (state_large_load_laws)." (`LargeLoadSection.tsx:127-132`; counts from `site/data/siting/large_load_rules.json`)
73. [control] Seven dotted tips in it ("rules", the five statuses, "held") and the link "95 changes in the last 90 days" (`LargeLoadSection.tsx:128-131`). "27 state laws and bills" is plain text for a reviewer: `/policy` is not a reviewer's page (`LargeLoadSection.tsx:132`, `lib/reviewer.ts:32-44`)
74. [control] "State", a select (`LargeLoadRules.tsx:123-127`)
75. [control] "Grid", a select: "every grid", then each grid with its count of rules, the four held grids among them (`LargeLoadRules.tsx:129-133`, names at `lib/largeloadrules.ts:112`)
76. [control] "Status", a select (`LargeLoadRules.tsx:135-139`)
77. [control] "Utility or rule", a search box, placeholder "for example Dominion" (`LargeLoadRules.tsx:141-142`)
78. [control] Button "Every rule" (`LargeLoadRules.tsx:144`)
79. "124 of 124 rules shown, sorted by utility and rule, A to Z; a row with nothing printed in that column last." (`LargeLoadRules.tsx:147-148`)
80. [control] "CSV of these", "Python", "Stata" (`LargeLoadRules.tsx:149-151`)
81. [control] Thirteen heads, each a sort button with a tip: "Utility and rule (up)", "State", "Grid", "Status", "Date", "Smallest load", "Contract length", "Minimum bill", "Collateral", "Exit fee", "Study time", "Time to energize", "Queue" (`LargeLoadRules.tsx:27-35`, `:160`; `lib/largeloadrules.ts:75-78`)
82. Rows, 12 drawn: the utility's name (a button that opens the rule), the rule's name, boxed "A" and "B", the state, the grid's name, the status, the date, and eight cells of the document's own words cut at a word (`LargeLoadRules.tsx:168-187`)
83. [control] "Next 12 (12 of 124 drawn; the CSV holds every rule shown)" (`LargeLoadRules.tsx:203`)
84. Heading "What changed in the last 90 days" (`LargeLoadRules.tsx:207`)
85. [control] Six buttons: "Every region (95)", "South", "East", "Midwest", "West", "Grid operators and FERC", each with its count (`LargeLoadRules.tsx:209-211`, `lib/largeloadrules.ts:114`)
86. "95 of 95 changes, and 4 held, newest first:" and the window's dates as a tip (`LargeLoadRules.tsx:215`)
87. [control] "CSV of these", "Python", "Stata" (`LargeLoadRules.tsx:216-218`)
88. Heads "Date", "Region", "Utility", "What happened", "Rule it changed" (`LargeLoadRules.tsx:223`)
89. Rows, 12 drawn and 4 held: the date, the region, the utility, a kind in bold and what happened with "source" and "document", the rule (`LargeLoadRules.tsx:257-281`, held rows `:227-235`)
90. [control] "Next 12 (12 of 95 drawn)" (`LargeLoadRules.tsx:241`)

Inside "Sort and filter", once opened (not counted below), `AllGridsForm.tsx:91-120`:

- "Sort by", a select: "grid, then name", "energy", "transmission and the four peaks", "capacity", "generators' median months in the queue", "demand growth", "carbon", "the utility's industrial revenue per MWh", "energy, transmission and capacity added" (`:91-95`, `lib/siting.ts:1033`)
- "Order", a select: "largest first", "smallest first"; under it "Default: by grid, then name (A to Z)" (`:97-101`)
- "Grids shown", seven tick boxes: ERCOT, CAISO, NYISO, ISO-NE, SPP, MISO, PJM; "Default: none ticked, every grid" (`:103-107`, order at `lib/siting.ts:99-100`)
- "Kind", a select: "load zones and hubs", "load zones only", "hubs only" (`:109-112`)
- "Energy band, USD per MWh", two fields, "from" and "to" (`:114-117`)
- A tick box "Only rows whose every cost part is held" (`:119`)
- Nothing moves until Show is pressed. Then the summary gains ", sorted and filtered" (`:32`), the box shows "Reset sort and filters" (`:120`), the sorted column is drawn first (`AllGridsView.tsx:561`) and line 36 reads, for example, "Sorted by energy, largest first; a row with no figure, or one held under a license, last. 48 of 48 rows shown. The order is the column's, not a ranking of sites." (`AllGridsView.tsx:585-586`)

What A and B add (not counted below):

- Two selects, "A" and "B", each "none" and all 48 rows by name, the held grids' rows among them (`AllGridsForm.tsx:126-131`, names built at `AllGridsView.tsx:566`); after Show the summary gains ", A and B set" and the box "Reset A and B" (`AllGridsForm.tsx:32`, `:133`)
- Line 35 becomes the page's one large sentence: "A datacenter load of 100 MW at ERCOT LZ_NORTH pays USD x per MWh for energy, transmission and capacity, USD y a year; generators there took a median of N months in the queue." (`AllGridsView.tsx:480-482`)
- A panel "A and B, side by side" (`AllGridsView.tsx:425`): heads "USD per MWh unless said", "A: ERCOT LZ_NORTH", "B: ...", "B less A" (`:428`); eight rows named as the columns are (`:431`); "A year of energy, transmission and capacity, USD, 100 MW" (`:434`); "Energy used a year, MWh" (`:435`); cells a figure, "not held" or "not alike" (`:405`, `:414`)
- Under it four sentences: "Each figure is the row's own in the table below, under the same load. Each is rounded to the cent after B less A is taken, so a difference can stand a cent from the two figures drawn. Months in the queue are the grid's generators', to the whole month (the column "Generator queue, median months"). The year's figure is energy, transmission and capacity per MWh times the energy the load uses in a year: its draw while running times the hours it runs." (`AllGridsView.tsx:439`)

What the ERCOT nodes view adds (not counted below), at `?view=allgrids&rows=nodes`:

- Line 29 becomes "Every ERCOT node of node_basis_daily that is neither a hub nor a load zone: 873 nodes, from 2025-10-01 to 2026-10-20." (`AllGridsView.tsx:574`); lines 35 to 37 and the hub table go
- "Every node below is in ERCOT, and shares these, drawn once: the four-peak charge, paid on HB_HUBAVG's hours, USD x per MWh for this load (firm x, off at the peaks x); no capacity market (why); generators took a median of N months to connect; demand grew +x percent on the year; carbon x kg CO2 per MWh." (`AllGridsView.tsx:373-378`)
- "Not held for any node: its load zone, its settlement hub and its wires utility (TSP). node_basis_daily sets every node against HB_HUBAVG and names no zone or utility; not held." (`AllGridsView.tsx:389`)
- [control] "Find a node by name", placeholder "for example RN or SOLAR"; "Class", "Zone" and "County" selects; "Download these 873 rows (CSV)" (`AllGridsNodes.tsx:96-121`)
- "Sorted by node, smallest first (alphabetical); a node with no figure last. 873 of 873 nodes shown. Click a heading to sort by it, again to turn it round. Days held: node_basis_daily lacks days in ... for every node." (`AllGridsNodes.tsx:124`, `lib/siting.ts:928`)
- [control] Ten heads, each sorts: "Node (up)", "Class", "Energy", "Basis to HB_HUBAVG", "Basis spread", "Intraday swing", "Energy + transmission + capacity", "Days held", "County", "Zone" (`AllGridsNodes.tsx:20`, `:131-134`)
- 873 rows in a list 18 rows tall: the node's code, a button that opens its panel (for example "7RNCHSLR_ALL"), its class in a word, five figures, "N of M" days, county, zone (`AllGridsNodes.tsx:142-151`)
- A node's panel, once its name is pressed: `AllGridsView.tsx:497-549`. Not walked line by line

## After ten seconds

- Understood: a table that sets price points on several grids beside each other for a 100 MW datacenter, with a form at the left.
- Not understood: what the rows are. The first three are "CAISO TH_NP15_GEN-APND (hub)" with "da", "rt", "licensed source needed" and "no capacity market"; "hub" and "load zone" are never explained on this view; "firm" and "off" stand beside figures with no word. The first sentence says 29 of the 48 rows have no price, before any row is seen.
- Not understood: where the answer is. Five lines of words about the page stand between the title and the first figure (items 29, 30, 33 to 36), and the one place for a finding (item 35) holds an instruction.
- What the page wants first: unclear. Above the table eight things can be pressed (three view links, two row links, the "Under the table" link, the download, and Show in the box), and the start page's own step, "Sort and filter", is a shut fold in the box (shut twice on a phone).
- The address holds three tools, 90 things and 48 controls before a press; the second and third are a long way below 48 tall rows, and a ten-second reader meets neither.

## Cuts

Sure cuts first, then the less sure, then what is Samuel's. A quoted string with a figure in it is given as it stands on screen at the defaults; the line named assembles it.

| id | file:line | current string | fault | replacement or "cut" |
|---|---|---|---|---|
| A1 | `AllGridsView.tsx:476` | "Choose A and B under &quot;A and B, side by side&quot; in the box to set two rows beside each other; A sets this line." | filler (an instruction stands where the page's one finding goes; the fold's own title says it) | cut: return null while no A is chosen |
| A2 | `AllGridsView.tsx:578` | "A datacenter load of 100 MW at a load factor of 0.90, never curtails." | repeat (the box's summary at `AllGridsForm.tsx:32` and its line at `:54` say it beside it) | cut for the Datacenter profile; keep the sentence for a profile with a strike, which the box's summary does not say |
| A3 | `AllGridsView.tsx:586` | "48 of 48 rows shown" and "The order is the column&apos;s, not a ranking of sites." | repeat (48 stands in line 29, in the row link, here and on the download button) | at the default order with no filter draw only "Sorted by grid, then name, A to Z."; keep both sentences once a column sorts or a filter is set |
| A4 | `AllGridsDownload.tsx:17` | "Download these 48 rows (CSV)" | repeat (the count again) | "Download these rows (CSV)" |
| A5 | `RegionsSection.tsx:465` | "Under the table: where the next gigawatts can go, every region side by side." | too long (and on a phone the full stop falls alone on a line) | "Under the table: where the next gigawatts can go", the title as the link, no full stop after it |
| A6 | `lib/siting.ts:75` | "Transmission and 4CP" | jargon | "Transmission" |
| A7 | `lib/siting.ts:466` | "licensed source needed" | jargon (a second wording, in the table's first rows, of the site's one phrase "license needed", `AllGridsView.tsx:175`) | "license needed" |
| A8 | `AllGridsForm.tsx:54` | "Default: Datacenter. This one: load factor 0.90, never curtails, not interruptible." | filler ("This one:") | "Default: Datacenter. Load factor 0.90, never curtails, not interruptible." |
| A9 | `AllGridsForm.tsx:68` and `:71` | the Load factor field, read-only, and "Default 0.90, set by the profile" | not a control (a white field that takes no typing) | where `fixedLf`: plain text "0.90, set by the profile" with its tip, and `<input type="hidden" name="lf">` so Show still sends it (`:42` reads `lf` from the form) |
| A10 | `AllGridsForm.tsx:105` | the tick boxes "NYISO", "ISO-NE", "MISO", "PJM" under "Grids shown" | leads nowhere (ticked and shown, they send `grid=pjm`, which the reviewer's door refuses: `lib/reviewer.ts:66-73`, `proxy.ts:120`; the reviewer lands on the in-review page) | add `data-grid={g}` to the label; `app/globals.css:85-86` already hides such a label for a reviewer |
| A11 | `AllGridsNodes.tsx:31` | "What a battery or a load that shifts its hours reads." | filler, and a battery named to a reviewer against Samuel's ruling of 4 December 2026 | "What a load that shifts its hours reads." |
| A12 | `RegionsSection.tsx:498` | "A blank cell is a count held for a license; a word in a cell is why a count is not shown. The reason is on its hover." | filler, and no longer true: since session 12206 the cell prints "license needed" (`components/largeload/parts.tsx:26-28`), so no cell is blank | "A word in a cell is why a count is not shown; hover for the reason." |
| A13 | `RegionsSection.tsx:505` | "The order is the file&apos;s, not a ranking of places." | repeat ("nothing is scored or ranked" stands at `:496`, six lines above) | cut when the order is the opening one (`c.sort === NAME_SORT`); keep "The order is the column's, not a ranking of places." once a column sorts |
| A14 | `regions.ts:314` | "in the file's order: the regions, the market operators, then the balancing authorities" | process word ("the file" is the builder's) | "regions first, then market operators, then balancing authorities" |
| A15 | `RegionsSection.tsx:496` | "Press a place&apos;s name for everything its file holds." | process word ("its file") | "Press a place's name for all its counts." |
| A16 | `LargeLoadSection.tsx:131` and `:132` | "({CHANGES_TABLE})" and "({LAWS_TABLE})", on screen "(utility_large_load_rule_changes)" and "(state_large_load_laws)" | jargon (two table names in the section's first sentence) | cut both brackets; the "rules" tip at `:128` already names the table |
| A17 | `LargeLoadSection.tsx:132` | "27 state laws and bills on Policy" | leads nowhere for a reviewer (plain text that names a page a reviewer cannot open: `lib/reviewer.ts:32-44`) | mark the clause from "; " to "on Policy" and hide it for a reviewer, as `app/globals.css:83-90` hides the held grids' choices; visitors and the internal view keep it |
| A18 | `AllGridsView.tsx:574` | "Every ERCOT node of node_basis_daily that is neither a hub nor a load zone: 873 nodes, from 2025-10-01 to 2026-10-20." | jargon (a table name in the view's first sentence) | "873 ERCOT nodes that are neither a hub nor a load zone, with prices from 2025-10-01 to 2026-10-20." |
| A19 | `AllGridsView.tsx:389` | "Not held for any node: its load zone, its settlement hub and its wires utility (TSP). node_basis_daily sets every node against {NODE_HUB} and names no zone or utility;" | jargon, and no longer true of the zone: the list under it has a County and a Zone column (`AllGridsNodes.tsx:20`, `:150-151`; 569 of 873 nodes placed in `site/data/siting/nodes.json`) | "No node's settlement hub or wires utility is held (why)." with "why" the tip that "not held" is now; cut "(docs/reviews/siting-gaps.md)" from that tip |
| A20 | `AllGridsNodes.tsx:124` | "Sorted by node, smallest first (alphabetical); a node with no figure last. 873 of 873 nodes shown. Click a heading to sort by it, again to turn it round. Days held: node_basis_daily lacks days in ..." | too long, jargon (a table name; "smallest first" of names) | at the default: "Sorted by node, A to Z. Click a heading to sort by it, again to turn it round."; keep the count once a filter is set; move the "Days held" sentence into the Days held head's tip (`:33`) |
| A21 | `lib/siting.ts:152` | the label, on screen "LZ_NORTH, North load zone (load zone)" and "HB_WEST (hub)" | repeat ("load zone" twice in each of ERCOT's 8 zone rows), jargon (the code first) | name first, code after, the kind in brackets only where the index holds no name: "North load zone, LZ_NORTH"; "HB_WEST (hub)" as it is. CAISO's 3 and SPP's 2 rows have no name in `site/data/datacenter/index.json`: a plain name for them is the data machine's to add, not the view's to invent |
| A22 | `AllGridsView.tsx:565` | "Your load" (the box's title) | repeat (the name of the first view, item 8, now titling the box of another view) | "The load" |
| A23 | `AllGridsView.tsx:638` | "Each column is computed from the warehouse&apos;s own tables, by the same arithmetic as &quot;Your load&quot;." | filler (a builder's note; the Method note beside it says it) | cut the sentence; keep "One row a hub, zone or node; one column a question." and the link |
| A24 | `AllGridsForm.tsx:119` | "Only rows whose every cost part is held" | jargon ("held" is the warehouse's word) | "Only rows with all three costs: energy, transmission and capacity" |
| A25 | `AllGridsView.tsx:439` | "Each figure is the row&apos;s own in the table below, under the same load. Each is rounded to the cent after B less A is taken, ... its draw while running times the hours it runs." | too long (four sentences under a ten-row table) | "Each figure is the row's own in the table below, for the same load. A year is the per MWh figure times the energy the load uses in a year." |
| A26 | `AllGridsNodes.tsx:20` | "Basis to HB_HUBAVG" and "Basis spread" | jargon (a trader's word and a node code in two heads) | "Price gap to the hub average" and "Range of the gap" |
| A27 | `AllGridsView.tsx:373` | "paid on {NODE_HUB}&apos;s hours", on screen "paid on HB_HUBAVG's hours" | jargon | "paid on the hub average's hours" |
| A28 | `lib/siting.ts:466` | "(the owner's ruling 4 of 6 November 2026)" | process word, in the hover of the Transmission cell of the table's first rows | cut the brackets and their words |
| A29 | `AllGridsView.tsx:221`, `lib/siting.ts:159`, `AllGridsView.tsx:530` | `, "Your load"'s file data/demand_growth.json`, "(docs/methods/miso_pause.md)", "(docs/methods/ercot_node_places.md)" | process word (file paths in hovers; the hostile read's D7 took out the others) | cut each |
| A30 | `regions.ts:57` | "balancing authorities" | jargon (in the section's first sentence and its first select; the meaning is one hover away) | "other grid areas", the tip kept |
| A31 | `AllGridsForm.tsx:32` | "Datacenter, 100 MW, load factor 0.90" (the fold's summary) | not a control to the eye on a phone (it reads as a sentence, and it is the only way to the form and to "Sort and filter" there) | "Change the load, sort or filter: Datacenter, 100 MW, load factor 0.90" |
| A32 | `AllGridsView.tsx:556`, with `:566`, `:577`, `:597` | the 29 rows of ISO-NE, MISO, NYISO and PJM, their 29 names in the A and B selects, and their rows in the CSV | For Samuel's ruling. No held price is drawn, but public figures of theirs are (section 5). The hostile read left the same question to him (`hostile-read.md:228-230`) | with his yes: for a reviewer keep only the rows whose grid is not in `HELD_GRID` (`lib/reviewer.ts:65`), at `:556`, so the table, the count line, the A and B lists, the sort and the CSV follow in one place. The page is drawn per request (`page.tsx:69`) and `reviewerOf` with `cookieFromHeader` already answer on the server (`app/api/reviewer/route.ts:10`) |
| A33 | `RegionsSection.tsx:202`, `RegionsChoices.tsx:53`, `LargeLoadRules.tsx:132` | the rows "MISO", "PJM", "NYISO", "ISO-NE" of the places table, their names in its A and B selects, and "PJM (n)" and the three others in the rules table's Grid select | For Samuel's ruling, the same question as A32 | with his yes: leave the four operators' rows out of `table.rows` for a reviewer before `shownTable` (`RegionsSection.tsx:487`), and the four out of `opts.grids` (`LargeLoadRules.tsx:132`) |
| A34 | `AllGridsView.tsx:577` | "19 priced rows, in 3 of the 7 grids (ERCOT 14, CAISO 3, SPP 2); the other 29 rows are hubs, zones and grids whose prices are not shown here, each saying why: 48 rows in all." | For Samuel's ruling: the sentence is his word of 4 December (the comment at `:575`). Too long, and three counts of rows in one sentence | with A32: "19 priced rows in 3 grids: ERCOT 14, CAISO 3, SPP 2." Without A32: "19 of the 48 rows carry a price: ERCOT 14, CAISO 3, SPP 2. The others say why." |
| A35 | `AllGridsNodes.tsx:25`, `:104`, `:143` | "storage" as a node's class: in the Class head's tip, in the Class select and in 238 of the 873 rows | For Samuel's ruling: storage named to a reviewer; the hostile read allowed storage as a fuel in a mix (`hostile-read.md:196`, `:228`) | his choice: leave it, or for a reviewer draw the class as "other" |

## Batteries, storage, games, held grids, seller

Batteries and storage:

- The tab "What a battery earns" is not drawn for a reviewer (`Tabs.tsx:18-19`, `:28`).
- Hover, Headroom cell, installed capacity: "(solar N, wind N, storage N, at their summer ratings)" (`AllGridsView.tsx:246`).
- Hover, Headroom cell, ERCOT's reserve margin: "Wind, solar and storage at ERCOT's ELCCs, not at nameplate." (`AllGridsView.tsx:234`).
- ERCOT nodes view: "storage" is a class. It is in the Class head's tip (`AllGridsNodes.tsx:25`), an option of the Class select (`:104`), the word in the Class cell of 238 of the 873 rows (`:143`, counted in `site/data/siting/nodes.json`), and in a node's panel heading, "(storage, ERCOT's resource types ...)" (`AllGridsView.tsx:497`). Cut A35.
- ERCOT nodes view, the Intraday swing head's tip: "What a battery or a load that shifts its hours reads." (`AllGridsNodes.tsx:31`). Cut A11.
- Places table, the hover of the "Active requests" column: "Berkeley Lab's queue holds generators and storage asking to connect to the grid, not loads" (`regions.ts:186`).
- A place's panel, one press on a place's name: the list "Active requests by fuel" names fuels as Berkeley Lab does, "Battery", "Solar+Battery" and "Wind+Battery" among them, each with megawatts and a count (`RegionsSection.tsx:353-354`; the names are in `site/data/siting/regions/op-ercot.json` and, by search for "batter" or "storage", in 38 of that folder's 39 files). Not in a cut: for Samuel with A35.
- The rules table: the words "battery" or "storage" stand 19 times in `site/data/siting/large_load_rules.json`, inside documents' own words. Which cells draw them was not traced.

Games: none found (searched the twelve source files of this view for `game`).

Seller: none found. The generator tab is not drawn for a reviewer (`Tabs.tsx:18-19`, `:27`); every other "seller" in these files is "seller to industry", a utility (`AllGridsView.tsx:312`, `lib/siting.ts:88`).

Held grids (PJM, NYISO, ISO-NE, MISO), in the source as it stands:

- No row of `docs/state/landing_request_window1.md` or `landing_request_window2.md` concerns their rows on this view, so no fix for them has landed. The last commit to `AllGridsView.tsx` or `lib/siting.ts` is `213214c07` (4 December, the hostile read's D3 and D5 to D15), which left the rows in; `c87c954b6` (30 November) made their price cells say "license needed".
- Their rows are drawn for a reviewer: 29 of the 48 (ISO-NE 9, MISO 8, NYISO 11, PJM 1; ERCOT 14, CAISO 3 and SPP 2 are the other 19). `lib/siting.ts:156-166` makes them from the index's `blank` list, `AllGridsView.tsx:556` takes them with no filter, `lib/siting.ts:1037` filters only by the boxes the reader ticked, and `AllGridsView.tsx:626-632` draws them. In the opening order they are rows 18 to 46.
- Their names stand in each row's head (`AllGridsView.tsx:358`), in the A and B selects, 29 options each (`AllGridsForm.tsx:129`, built at `AllGridsView.tsx:566`), and on four tick boxes under "Grids shown" (`AllGridsForm.tsx:105`, cut A10).
- No held price of theirs is drawn. Energy is the words "license needed" or "paused" (`lib/siting.ts:283`, drawn at `AllGridsView.tsx:93`); Capacity is "license needed" (`AllGridsView.tsx:185`) and the price is not in the page's file (`lib/siting.ts:540-544`); the last column is "license needed" or "not held" (`AllGridsView.tsx:168`). A column sorted by a held figure does not use it (`lib/siting.ts:999-1000`).
- Public figures of theirs are drawn, each with its grid's name in the row's head. None is written here; the lines that draw them and the files that hold them:
  - Generator queue, median months: `AllGridsView.tsx:197-198`; `site/data/siting/connect.json`, `grids` (a median for PJM, MISO and NYISO, none for ISO-NE).
  - Headroom: demand growth `AllGridsView.tsx:222` (`site/data/demand_growth.json`, `areas`); a zone's growth `:227`; megawatts coming `:244` and installed capacity over the peak `:247` (`site/data/siting/headroom.json`, `planned` and `peak_capacity`, all four grids); megawatts signed `:255`; the peak forecast's change `:266`; megawatts in queue `:277`.
  - Carbon: `AllGridsView.tsx:299-300` (`site/data/siting/carbon.json`, `areas`).
  - Utility: a utility's name, its revenue per MWh and its growth, `AllGridsView.tsx:317-319` and `:340-347` (`site/data/siting/utility.json`, `by` and `county`).
  - Transmission, in a NYISO or ISO-NE row whose utility's schedule is held: the printed charge "$x.xx/kW-mo" (`lib/siting.ts:475`, let through by `:488`).
  - PJM's row: "N large-load rules in PJM", twice (`LargeLoadSection.tsx:42`).
- The same figures go into the download (`AllGridsView.tsx:597`), into the A and B panel when a held row is A or B (`AllGridsView.tsx:407`), and into the large sentence: "generators there took a median of N months in the queue" (`AllGridsView.tsx:482`). An address with `a=pjm:grid` is not refused: the door reads only `grid`, `grids`, `area` and `iso` (`lib/reviewer.ts:66`).
- The figure component does not hold them back: a key that begins `allgrids` names no table (`components/Num.tsx:55-69`).
- The CSS that hides the held grids' choices for a reviewer (`app/globals.css:83-90`) matches nothing on this view: the rows carry `data-allgrids-row` (`AllGridsView.tsx:627`), the labels carry no `data-grid` (`AllGridsForm.tsx:105`), the selects are named `a` and `b` (`AllGridsForm.tsx:127`).
- The places table draws rows named "MISO", "PJM", "NYISO" and "ISO-NE" (`RegionsSection.tsx:202-207`), each with a figure in 6 of the 10 opening columns (counted in `site/data/siting/regions/table.json`); their price and congestion cells are held (13 or 14 held cells a row). Their names are in its A and B selects (`RegionsChoices.tsx:53`). A press on "PJM" opens its panel (`RegionsSection.tsx:207`, `:428-456`): `site/data/siting/regions/op-pjm.json` holds price, congestion and datacenters as "license needed" and 42 shown figures in its other sections, 28 of them the queue's.
- The rules table names the four in its Grid select, each with its count of rules (`LargeLoadRules.tsx:132`), and in the Grid cell of each of their utilities' rows (`LargeLoadRules.tsx:178`).
- The view link "Grid by grid" (`page.tsx:111`) opens `GridsView.tsx`, whose tables and charts name ISO-NE, MISO and NYISO (`GridsView.tsx:24-31`). Whether their rows reach it for a reviewer was not traced: see Not read.

## Count

- Before: 90 (42 strings and repeating parts, 48 controls), with the three tables' rows counted once each.
- After A1 to A31: 87 (40 strings, 47 controls). Gone whole: items 30 (A2) and 35 (A1), and the read-only field, which joins its line (A9). The others shorten words. For a reviewer the laws clause of item 72 goes too (A17), and four tick boxes inside the shut fold (A10).
- With Samuel's yes on A32 and A33: still 87 things, but 19 rows in place of 48 in the first table and 33 places in place of 37 in the second.

## Already found elsewhere, not repeated

- Brand read: B1 (the 10 px "i"), B8 (three 10 px tips in the large-load table's head), and its three All grids proposals (lines of instructions above the table; a dotted underline on every figure; "da 34.11 rt 33.16" and rows about 100 px tall). Look B on `wip/c830-lookb` answers the second and third and has not landed, so "da" and "rt" (`AllGridsView.tsx:97-98`) are not a row here; if it does not land, the old Challenge's words stand: "day-ahead" and "real time". A1 and A3 give the exact lines for the first proposal.
- Hostile read: D5, D9, D10 and D11 landed (`1fc5f2447`) and are in the source read here; D7 landed in part, and A28 and A29 are hover words it left. S12 landed (the start page's step). Its note that the four held grids' public figures are for Samuel (`hostile-read.md:228-230`) is A32.
- The old draft: its A12 (the file path in the size tip) and A17 ("load: rule") have landed; its A13, A14 and A15 were dropped by its Challenge for good reasons and stay dropped.
- The shared head, left to the Your load read: the title (`page.tsx:122`), the lead, "Every number, step by step" (plain text for a reviewer, item 7) and "Grid by grid" (`page.tsx:111`).

## Not read

- No test was opened: the old Challenge names the pins for A3, A6, A9 and others, and they were not checked again.
- `site/lib/siting.ts` outside the lines named at the top; `regions.ts` and `site/lib/largeloadrules.ts` beyond the constants searched for; `RegionsSection.tsx` was read whole but a place's panel was not walked item by item; nor was a node's panel (`AllGridsView.tsx:497-549`) or an opened rule's card.
- The view "Grid by grid": `GridsView.tsx` was read, its charts (`charts.tsx`) and its reader were not. `site/lib/supabase.ts:280` drops the rows of a table held by grid; whether `cost_of_power_monthly` is such a table today, and so whether ISO-NE, MISO and NYISO reach that view's bars, was not traced.
- `grid-cells.tsx` was searched only (its header says nothing draws it); `app/tokens.css`, `docs/voice.md` and `docs/brand.md` were not opened.
- The page files were counted by script, not read: which of the held grids' rows draw a figure in which column is stated from the files' keys and the drawing lines, not from a rendered page.
- The first screen is from the source. The two pictures are of a branch that has not landed, and the `_before` and `_full` pictures were not opened.

## Challenge

Second reader, 5 December 2026. The tree read is `58021db8e`. Each row's file and line was opened and its quote set against the source: all 35 lines are right, and each quote is exact where it gives the words whole (A20 and A25 are shortened with "..." and say so). What a reviewer gets was traced through `site/lib/reviewer.ts`, `site/proxy.ts:113-138`, `site/components/SiteLink.tsx`, `Reviewer.tsx`, `GateRestore.tsx` and `site/app/globals.css:81-90`, and the view's files were searched for `reviewer`, `useReviewer`, `HELD_GRID`, `queryMay`, `data-grid`, `data-segment`, `data-chip` and `name="ba"`. Pins were looked for in `tests/*.py` and `site/scripts/*.mjs` (`_retired` left out), by the quoted string and by the marks beside it (`data-...`, `check=`); the old challenge's pins were leads only and each was opened again. Page files were counted by script, no value printed. Nothing was built, served or drawn. Short file names are under `site/app/cost-of-power/` unless a folder is given.

The largest claim, traced end to end. It stands; I could not refute it. What a reviewer gets, in the source as it is:

- The 29 rows: yes. `lib/siting.ts:156-166` makes them from the index's `blank` list (ISO-NE 9, MISO 8, NYISO 11, PJM 1), `AllGridsView.tsx:556` takes them with no test of who reads, `lib/siting.ts:1037` filters only by the reader's ticks, `AllGridsView.tsx:626-632` draws each and `:358-359` names it. `page.tsx` asks nothing about a reviewer before `<AllGridsView q={q} />` (`page.tsx:130`), and the only reviewer test in the folder's files of this view is the tabs' (`Tabs.tsx:18-19`).
- The four tick boxes: yes, inside the shut fold "Sort and filter" (`AllGridsForm.tsx:105`; the label carries no `data-grid`). A ticked one sends `grid=` (`lib/siting.ts:222`), in a list too (`grid=ercot,pjm`), which `queryMay` refuses (`lib/reviewer.ts:66-73`, `proxy.ts:120`): the reviewer is shown the in-review page (`proxy.ts:131-137`). The start page's third step sends the reviewer into this very fold (`lib/start.ts:23`).
- The 29 names in each of the A and B lists: yes (`AllGridsForm.tsx:129`, built at `AllGridsView.tsx:566`). `a=` and `b=` are not keys the door reads (`lib/reviewer.ts:66`), so a held row set as A or B opens.
- The rows in the CSV: yes. There is no CSV route for this table: the file is made in the browser (`AllGridsDownload.tsx:7-14`) from the rows passed as props (`AllGridsView.tsx:597`). Props of a client part are in the page a reviewer receives, so CSS cannot take these rows or names out; only the server can.
- The CSS: none of the selectors of `app/globals.css:83-90` matches a part of this view (rows carry `data-allgrids-row`, `AllGridsView.tsx:627`; the selects are named `a` and `b`, `AllGridsForm.tsx:127`), and no other rule under `site/app` reads `data-reviewer`.
- Columns of a held grid's row that carry a figure (the column, never the figure): "Generator queue, median months" for PJM, MISO and NYISO (`AllGridsView.tsx:197-198`; ISO-NE says "not held"); "Headroom": demand growth (`:222`, all four), a zone's growth (`:227`, NYISO's rows and 8 of ISO-NE's 9), megawatts coming and installed capacity over the peak (`:244`, `:247`, all four), megawatts signed (`:255`), the peak forecast's revision (`:266`); "Carbon", in kg and lb (`:299-300`, all 29 rows); "Utility": a name, its revenue per MWh and its growth (`:317-319`, `:340-342`) for MISO, ISO-NE and 10 of NYISO's 11 rows (PJM's says "not held", `lib/siting.ts:868`); "Transmission and 4CP": a utility's printed charge per kW-month in 6 NYISO rows and the words "tariff filed" in 1 (`lib/siting.ts:475`, let through by `:488`, whose comment names the owner's yes of 30 November 2026, item 2: a grid whose prices alone are held keeps its tariffs, which are public filings). Words only, no figure: "Energy" (`lib/siting.ts:283`), "Capacity" (`AllGridsView.tsx:183`, `:185`), the last column (`:168`), and inside "Headroom" the reserve margin and the megawatts in queue (`:278`). In the CSV a held row has a figure under `connect_months`, `demand_growth_pct`, `carbon_kg_mwh` and `utility_usd_mwh` (`AllGridsView.tsx:596`); the A and B panel draws the same four (`:404-407`) and the large sentence the months (`:482`).
- The places table: yes. Rows "MISO", "PJM", "NYISO" and "ISO-NE" (`RegionsSection.tsx:202-207`), each with a figure in 6 of the 10 opening columns (peak demand, active requests, large-load rules held, carbon intensity, net imports as a share of demand, the operator's forecast error) and "license needed" in the other 4; their names in its A and B selects (`RegionsChoices.tsx:53`) and their rows in its CSV (`RegionsSection.tsx:506`).
- The rules table: yes. The four in the Grid select with their counts (`LargeLoadRules.tsx:132`) and in the Grid cell of their utilities' rows (`:178`). PJM's row of the hub table links "N large-load rules in PJM" twice (`LargeLoadSection.tsx:42`): a live link for a reviewer, since `llrow` is not a key the door reads, and the panel it opens links on with `rgrid=pjm` (`LargeLoadSection.tsx:103`), not refused either.

The cuts:

- A1: keep. `AllGridsView.tsx:476` is exact, and a reviewer sees it above the table on the first screen. The fold's own title, "A and B, side by side", says how. No test or script reads `data-allgrids-headline="0"` or the words.
- A2: change. The line is right (`AllGridsView.tsx:578`; the same sentence stands on the nodes rows). The fault is real for the Datacenter profile, but "a profile with a strike" would drop the sentence for heavy industry, which has no strike (`tests/test_session700.py:115`) and whose words, "off only when the grid interrupts it" (`lib/siting.ts:62`), the box's summary does not say. Draw the sentence only where `p.curtail !== "none"`. No test pins the words (`tests/test_session12211_dc.py:71` cuts this line out of the source and asserts only the count's keys).
- A3: keep. `AllGridsView.tsx:585-586` is exact. At the opening order "The order is the column's" is also untrue: no column sorts. Pinned: `tests/test_session710.py:92` asserts "The order is the column&apos;s, not a ranking of sites." in the source; the sentence stays in the source under its condition (`x.sort !== "name"`), so the test holds. Do not delete the string.
- A4: drop. `AllGridsDownload.tsx:17` is exact, but the nodes' button says the same words with its count (`AllGridsNodes.tsx:121`), and once A3 takes "48 of 48 rows shown" out the button is where a filtered count stands beside what it downloads. One wording for the buttons; the count costs no line. `tests/test_session793.py:45` pins only `data-hub-download="1"`.
- A5: keep. `RegionsSection.tsx:465` is exact; the section's own lead says "places side by side" (`:495`). Pinned: `site/scripts/test-regions-section.mjs:259` matches the whole line with its full stop (run by `tests/test_session11600_regions_section.py:46`); change it in the same sitting.
- A6: keep. `lib/siting.ts:75` is exact; the tip beside it says what ERCOT's figure is, and the last column's head already says "transmission". `tests/test_session712.py:27` and `tests/test_session713.py:35` pin "Transmission and 4CP" in `docs/methods/siting.md` and the gaps file, not in this line: both hold, and the note keeps its own row names, as it does for the two heads session 12211 changed ("Time to connect", "All-in").
- A7: keep. `lib/siting.ts:466` is exact; it shows in 2 of CAISO's 3 rows, the table's first rows. The schedule is held and not shown, which the site says as "license needed"; "licensed source needed" is PJM's word for a source the ERW does not hold (`tests/test_audit_supply_3.py`, its header). Pinned: `tests/test_session730.py:80` asserts "licensed source needed" in the body of `tariffWords`; change it to "license needed". The other "licensed source needed" on this view, the hover of PJM's row name (`lib/siting.ts:161`, the words of `site/data/datacenter/index.json`), is PJM's own and right: leave it and the file.
- A8: change. `AllGridsForm.tsx:54` is exact, but "This one:" does work when another profile is chosen: without it "Default: Datacenter. Load factor 0.55, runs only below the strike" reads as the datacenter's. Wording: for the default profile "Default: Datacenter. Load factor 0.90, never curtails, not interruptible."; for another, "Default: Datacenter. Electrolyzer: load factor ..." (the profile's label in place of "This one"). No test pins the words.
- A9: keep. `AllGridsForm.tsx:68` and `:70-72` are right; the field is read-only where `fixedLf` (`:24`). The hidden input is right for a form sent without script; with script `:42` falls back to `x.lf`. Pinned: `tests/test_session714.py:40` asserts `id="ag-lf"`: keep the tip with its id.
- A10: keep. Traced above; `GRID_ORDER`'s ids (`lib/siting.ts:99`) are the values `app/globals.css:85-86` names, so `data-grid={g}` on the label is the whole fix. The scripts that read `data-grid` (`site/scripts/check-datacenter.mjs:101-105`, `check-datacenter-scenarios.mjs:286`) read the Your load view, not this one. No test pins the label.
- A11: keep. `AllGridsNodes.tsx:31` is exact. It is a hover on the nodes rows (a press and a hover away), but it names a battery to a reviewer. `tests/test_session746.py:30` pins only the head.
- A12: keep. `RegionsSection.tsx:498` is exact and the sentence is no longer true: a held cell prints "license needed" (`components/largeload/parts.tsx:26-28`). Pinned: `site/scripts/test-regions-section.mjs:158` matches the exact span; change it. `:157` (the cell keeps `data-llr-blank`) holds. The comment at `RegionsSection.tsx:497` says "blank cells" too.
- A13: keep. `RegionsSection.tsx:505` is exact; "nothing is scored or ranked" stands at `:496`. Pinned: `site/scripts/test-regions-section.mjs:63` asserts the opening line holds "The order is the file's, not a ranking of places."; turn it to assert the sentence is not there as it opens. `:64` (the column's) holds, and `:199` only strips the words.
- A14: change. `regions.ts:314` holds two strings and the cut names one. Both: "regions first, then market operators, then balancing authorities" and, for the other direction, "in the opening order, turned round" (I did not open how the list is turned, so the second names no order). No test pins either.
- A15: keep. `RegionsSection.tsx:496` is exact. No test pins the words.
- A16: keep. `LargeLoadSection.tsx:131` and `:132` are exact; the changes' own heading and count stand below (`LargeLoadRules.tsx:207`, `:215`). No test or script holds either bracket.
- A17: change. The line is right and the clause is plain text for a reviewer (`/policy` is not in `lib/reviewer.ts:32-44`; `SiteLink` with `gate="plain"`). But no rule of `app/globals.css:83-90` can hide it: one new rule is needed. Wrap `; <SiteLink ...>N state laws and bills</SiteLink> on Policy` in `<span data-llr-laws-clause="1">`, leave the full stop outside it, and add `html[data-reviewer] [data-llr-laws-clause] { display: none; }` under `app/globals.css:90`. The same plain text, "State law: TX", stands in an opened rule's card (`LargeLoadRules.tsx:114`, `LargeLoadSection.tsx:82`): one press down, not in this cut. No test pins the words.
- A18: keep. `AllGridsView.tsx:574` is exact; the key `allgrids|rows|nodes` stays on the count (`tests/test_session700.py:130`).
- A19: keep. `AllGridsView.tsx:389` is exact, and the zone is held for 569 of the 873 nodes (counted again in `site/data/siting/nodes.json`). The tip's own first clause stays true (the zone held comes from another report). `tests/test_session709.py:93` pins only `<NodeShared x={x} />`.
- A20: change. `AllGridsNodes.tsx:124` is right. Take the first two parts: "Sorted by node, A to Z." at the opening order ("A to Z" and "Z to A" for the four name columns, in place of "smallest first (alphabetical)"), and the count only once a filter is set. Leave "Days held: ..." on screen: it is a gap in the data for every node, the tip it would move into says the days "are named above the list" (`:33`), and the same string heads the CSV (`:78`). Pinned: `tests/test_session757.py:15` asserts `HEADS[by].charAt(0).toLowerCase() + HEADS[by].slice(1)`; keep that expression for the other columns.
- A21: keep. `lib/siting.ts:152` is right. The name order still follows the code (`lib/siting.ts:171` compares `region`), which is fine for these names. The row head (`AllGridsView.tsx:359`), the A and B lists (`:566`) and the rule panel's heading (`LargeLoadSection.tsx:86-87`) follow the label. No test pins a label's words.
- A22: drop. `AllGridsView.tsx:565` is exact, but the box does hold the reader's load, the same box has the same title on the first view (`page.tsx:216`), and "The load" is no clearer. Pinned against the change: `tests/test_session714.py:21`.
- A23: keep. `AllGridsView.tsx:638` is exact; the Method note beside it says the same at length. `tests/test_session11600_regions_section.py:65` pins only the mark's place.
- A24: change. `AllGridsForm.tsx:119` is exact, but "all three costs" is untrue of ERCOT's rows, which have no capacity cost (no capacity market, `lib/siting.ts:78`) and pass the filter (`lib/siting.ts:1039`; the last column's tip, `:92`: "held or is zero by market design"). Wording, after the last column's head: "Only rows with a figure for energy + transmission + capacity"; and the status line's ", every cost part held" (`AllGridsView.tsx:586`) to ", only rows with energy + transmission + capacity". Inside the shut fold. No test pins the words.
- A25: change. `AllGridsView.tsx:439` is right; it shows only once A or B is set. The rounding sentence answers row 1 of the read of 16 November and is pinned: `tests/test_session7203_allgrids_read.py:66` and `site/scripts/test-allgrids-read.mjs:36`. The months sentence and the year's parts repeat the panel's own row heads (`:431`, `:434`). Wording: "Each figure is the row's own in the table below, for the same load. Each is rounded to the cent after B less A is taken, so a difference can stand a cent from the two figures drawn. A year is the per MWh figure times the energy the load uses in a year."
- A26: change. `AllGridsNodes.tsx:20` is exact. "Range of the gap" is not what the figure is (the 90th percentile less the 10th, `:30`), and "basis" is the market's word, in the tips, the method note and the CSV's columns (`:78`). Only the code is strange to this reader: "Basis to the hub average"; "Basis spread" stays. `tests/test_session757.py` names the old head in its header only; no assertion.
- A27: keep. `AllGridsView.tsx:373` is exact; with A26 the two say "the hub average". No test pins the words.
- A28: keep. `lib/siting.ts:466`, the same line as A7; a hover. Cutting the bracket does not touch the ruling. No test pins it.
- A29: keep. The three lines are right (`AllGridsView.tsx:221`, `lib/siting.ts:159`, `AllGridsView.tsx:530`), and the pause note is shut to a reviewer anyway (`lib/reviewer.ts:61`). `tests/test_session172.py:100` pins the pause note's path in the registry's note, not here. Four more paths of the same kind, found by search and not walked to where they draw: `AllGridsView.tsx:389` (A19 takes it), `LargeLoadSection.tsx:16`, `RegionsSection.tsx:41`, `components/largeload/parts.tsx:45`.
- A30: drop. `regions.ts:57` is exact, but "balancing authorities" is EIA's own name for these rows and its meaning is one hover away (`regions.ts:63`); "other grid areas" is not what they are (a region is a grid area too), and A14's wording uses the term.
- A31: keep. `AllGridsForm.tsx:32` is right; on a phone the fold is shut by `:28` and the summary is the only way in. No test or script reads the summary's words.
- A32: change, and still Samuel's. The claim stands (above). The fix at `AllGridsView.tsx:556` alone is not enough: three parts read a row by its id from the address, not from that list: the large sentence (`:475`), the A and B panel (`:399`) and the rule panel (`LargeLoadSection.tsx:120`), all through `rowOf` (`lib/siting.ts:1277`). With only `:556` filtered, an address with `a=`, `b=` or `llrow=` of a held row still draws its figures. With his yes: filter at `:556` and refuse a held row at those three, or at the door (`lib/reviewer.ts:66-73`: read the grid before the colon of `a`, `b` and `llrow`, and add `rgrid`). The count line then needs a branch too: with 19 rows `:577` would print "the other 0 rows" (A34). The tests that draw the view with no reviewer must still see 48: `site/scripts/test-allgrids-read.mjs:77`, `site/scripts/test-large-load-render.mjs:155`, `:163-164`. No test of `queryMay` was found in `tests/*.py` or `site/scripts/*.mjs`.
- A33: change, and still Samuel's. The three places are right. Add to his question: four region rows of the places table, "Mid-Atlantic", "Midwest", "New England" and "New York", carry the same grids' counts under EIA's region names (New England and New York are one operator each), and the fix leaves them; the hover of "market operators" names all seven (`regions.ts:62`). As with A32, a place is opened from the address against the index, not the table's rows (`regions.ts:100`: `sropen`, `sra`, `srb`), so the rows must also leave `index.places` for a reviewer or the door must refuse them. `site/scripts/test-regions-section.mjs` draws a fixture with `op-nyiso` (`:113`, `:157`) and must still see it with no reviewer.
- A34: drop as a cut; a question for Samuel. The sentence is his word of 4 December (`AllGridsView.tsx:575-576`) and `tests/test_session12211_dc.py:71-75` pins its order, the `pricedgrids` key and "of the {GRID_ORDER.length} grids"; both replacements break that test. It goes to him with A32, which forces a change to the line.
- A35: change, and still Samuel's. The three lines are right, and 238 of 873 rows was counted again. The second choice, drawing the class as "other", would say something untrue: "other" is a class of its own (60 nodes). If he rules storage out, leave the word out for a reviewer (no class drawn) or leave those rows out; do not rename them. Also his: a node row's label is "X (node, storage)" (`lib/siting.ts:174`), and an address with `ncls=storage` opens for a reviewer, since the door's `NEVER` reads the path only (`proxy.ts:89-95`). Pinned: `tests/test_session772.py:17-22`.

The read's "Batteries, storage, games, held grids, seller" section. Each line it names was opened; these claims are wrong or short:

- "Transmission, in a NYISO or ISO-NE row": on today's files NYISO only (6 rows a charge, 1 "tariff filed"); every ISO-NE row says "not held".
- "megawatts in queue `:277`" is listed among the figures drawn: for the four held grids that cell is words, "license needed" or "not held" (`AllGridsView.tsx:278`).
- A17: "as `app/globals.css:83-90` hides the held grids' choices" reads as if a rule existed; none matches (see A17).
- Missed: the four region rows and the operators' tip of the places table (A33); the address keys `a`, `b`, `llrow`, `rgrid`, `sropen`, `sra` and `srb`, none read by the door (A32, A33); the changes list under the rules table, where PJM itself is the filer of some rows (`site/data/siting/large_load_rules.json`, `changes`; none among the 12 newest it opens with).
- Confirmed as written: the tabs (`Tabs.tsx:18-19`), the two Headroom hovers that name storage in a mix (`AllGridsView.tsx:234`, `:246`), `regions.ts:186`, `RegionsSection.tsx:353-354`, 19 mentions of "battery" or "storage" in the rules file, no game, no seller's page, and the commits `213214c07` and `c87c954b6`. `hostile-read.md:196` and `:228-230` say what the read says they say; the second stands in the Grid tool's section of that file.

Not opened by me: `RegionsSection.tsx:225-454` (a place's panel) beyond `:352-354`; the 39 files of `site/data/siting/regions/` beyond `table.json` and `index.json` (the read's "38 of 39" and its counts for `op-pjm.json` were not recounted); `GridsView.tsx` and whether held rows reach the view "Grid by grid"; `GateRestore.tsx`'s test of hrefs against `NEVER`; `app/tokens.css` beyond a search for `data-reviewer` (none), `docs/voice.md`, `docs/brand.md`, and the pictures.

### After the challenge

- Kept: 20 (A1, A3, A5, A6, A7, A9, A10, A11, A12, A13, A15, A16, A18, A19, A21, A23, A27, A28, A29, A31). Changed: 11 (A2, A8, A14, A17, A20, A24, A25, A26, A32, A33, A35). Dropped: 4 (A4, A22, A30, A34). A32, A33 and A35 wait for Samuel as changed; A34 goes to him as a question.
- On screen after A1 to A31 as challenged: 87, as the first reader counts it (40 strings, 47 controls), against 90 before. The three drops (A4, A22, A30) were changes of words and move no count; A2 as changed still takes item 30 out at the defaults. For a reviewer the laws clause (A17) and the four tick boxes in the shut fold (A10) go as well.
- Tests to change in the same sitting: `tests/test_session730.py:80` (A7); `site/scripts/test-regions-section.mjs:259` (A5), `:158` (A12) and `:63` (A13), all run by `tests/test_session11600_regions_section.py:46`.
- Tests that hold only if the cut is made as said here: `tests/test_session710.py:92` (A3: the sentence stays in the source), `tests/test_session714.py:40` (A9: the tip keeps `id="ag-lf"`), `tests/test_session757.py:15` (A20: the expression stays), `tests/test_session7203_allgrids_read.py:66` and `site/scripts/test-allgrids-read.mjs:36` (A25: the rounding sentence stays).
- If Samuel rules: `site/scripts/test-allgrids-read.mjs:77` and `site/scripts/test-large-load-render.mjs:155`, `:163-164` (A32), `site/scripts/test-regions-section.mjs:113`, `:157` (A33), `tests/test_session12211_dc.py:71-75` (A34), `tests/test_session772.py:17-22` (A35).

### This page's three cuts that matter most

- site/app/cost-of-power/AllGridsForm.tsx:105: the tick boxes "NYISO", "ISO-NE", "MISO", "PJM" under "Grids shown" -> `data-grid={g}` on each label, which `site/app/globals.css:85-86` hides for a reviewer (the start page's third step sends the reviewer into this fold, and one tick with Show lands on the in-review page)
- site/app/cost-of-power/AllGridsView.tsx:476: "Choose A and B under "A and B, side by side" in the box to set two rows beside each other; A sets this line." -> cut: return null while no A is chosen (an instruction stands where the page's one finding goes, and the fold's title says it)
- site/lib/siting.ts:466: "licensed source needed" and "(the owner's ruling 4 of 6 November 2026)" -> "license needed", the bracket cut (a second wording of the site's one phrase, in the table's first rows, with a note of the build in its hover; `tests/test_session730.py:80` changes with it)

First among what waits for Samuel: A32, the 29 rows of the four held grids, with the three readers of a row from the address (`AllGridsView.tsx:399`, `:475`, `LargeLoadSection.tsx:120`) closed in the same change.
