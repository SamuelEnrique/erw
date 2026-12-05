# First visit: /cost-of-power (Datacenters, Your load)

Files read, at commit `58021db8e` (origin/main, 5 December 2026, 01:34 PST): `site/app/cost-of-power/page.tsx`, `LoadForm.tsx`, `LoadHeadline.tsx`, `LoadAnswers.tsx`, `LoadCharts.tsx`, `LoadScenarios.tsx`, `LoadSiteB.tsx`, `Tabs.tsx`, `model.ts`, `GridsView.tsx` (whole, each); `months.csv/route.ts` 1 to 30 and `tables.csv/route.ts` 30 to 40; `site/components/tool/ToolPage.tsx`, `PriceYearsNav.tsx`, `PriceYearsChoice.tsx`, `ParamChoice.tsx`, `DecisionsBlock.tsx`, `site/components/decisions/ScenarioBlock.tsx`, `site/components/SiteLink.tsx`, `site/components/Brand.tsx`, `site/components/svgchart.tsx` 66 to 95 and 120 to 180; `site/lib/reviewer.ts`, `site/lib/priceyears.ts`, `site/lib/datacenter/crosschecks.ts`, `site/lib/datacenter.ts` 30 to 80 and 273 to 284, `site/lib/datacenter/finance.ts` 20 to 89, 156 to 160 and 225 to 317, `site/lib/decisions.ts` 1 to 57, `site/lib/supabase.ts` 44 to 58, `site/lib/release.ts` (by search), `site/lib/start.ts` 14 to 23, `site/proxy.ts`, `site/app/globals.css` 55 to 90, `site/app/tokens.css` (the tip's rules, by search); `site/data/datacenter/index.json` and `texas_delivery.json` (names only), `site/data/license_status.json` 160 to 190; `docs/reviews/scv-2026-12-04/hostile-read.md` 185 to 216, `brand-read.md` 60 to 170, `docs/state/landing_request_window1.md`, `docs/voice.md` (by search), `lookb/README.md`, and the pictures `lookb/cost_of_power_1280_before.png`, `cost_of_power_390_before.png`, `cost_of_power_1280_after.png`, `cost_of_power_390_after.png`; the old draft `runs/c840/drafts-dec4/cost-of-power.md`.

- The two "after" pictures show look B (`wip/c830-lookb`, not on main: title "Datacenters", lists in place of the radios, one large figure). The source on main draws the "before" pictures' page, and that is the page listed here.
- Not in this view, so not read: `LoadContract.tsx`, `LoadWaits.tsx` and `grid-cells.tsx` (imported by nothing in `page.tsx`), `LargeLoadSection.tsx`, `LargeLoadRules.tsx`, `RulesInMotion.tsx`, `RegionsSection.tsx`, `RegionsChoices.tsx` (the All grids view's), `charts.tsx` (the Grid by grid view's).

## What a reviewer sees, in order

The reviewer's view once scripts have run, at the address with no query: ERCOT, LZ_NORTH, 100 MW, flat, real time. Paths without a folder are in `site/app/cost-of-power/`. Left out, because a reviewer is not shown them:

- The three tabs "What a datacenter pays", "What a generator earns", "What a battery earns" (`Tabs.tsx:18-19`). Their empty holder is still drawn, a small gap above the title (`site/components/tool/ToolPage.tsx:49`).
- The four held grids in the "Grid" list, each with its words and no figure (`LoadForm.tsx:40-44`), hidden by `site/app/globals.css:85-86`.
- The lines drawn only for an address out of bounds or naming a grid not priced (`page.tsx:219`, `:221`; a reviewer's address that names a held grid is refused, `site/lib/reviewer.ts:69-73`), the two failure lines (`page.tsx:235`, `:237`), and the "Price years" line in the scenarios (`page.tsx:364-370`, drawn only once another window is chosen).
- The header and the footer (start.md has them).

How it is listed: a card is one item (its label, figure and note), a repeating set is one item with its count, and a tip is one control with its words quoted, since the words are closed until the "i" is pressed. Parts marked (live) are drawn from a read of the live set, which I could not make: the code draws them for ERCOT when the read answers.

Title block

1. Tab title "What a datacenter pays | ERW" (`page.tsx:68`)
2. Heading "What a datacenter pays" (`page.tsx:122`)
3. "What a large load pays for power, grid by grid" (`page.tsx:126`)
4. [control] "i", label "About this page" (`site/components/tool/ToolPage.tsx:34`); its words: "What a buyer of power pays at a site, whether the power is there when it is needed, how clean it is and how soon it can be had, each computed for a load you describe; then two sites or two contracts side by side, and what moves the figure most." (`page.tsx:126`)
5. [control] "Method note", a link to `/data/methods/datacenter_cost` (`page.tsx:126`, address at `:71`)
6. "Every number, step by step", drawn as plain text and not a link: its note is shut to a reviewer (`page.tsx:126`, address at `:75`; `site/lib/reviewer.ts:61`; `site/components/SiteLink.tsx:53`). The "before" picture, taken before the note was shut, shows it underlined.
7. [control] "Your load", the view in force (`page.tsx:111`)
8. [control] "All grids" (`page.tsx:111`)
9. [control] "Grid by grid" (`page.tsx:111`)

The box at the left

10. "Your load" (`page.tsx:216`)
11. "Grid" (`LoadForm.tsx:34`)
12. [control] radio "ERCOT", chosen (`LoadForm.tsx:41-43`)
13. "14 regions" (`LoadForm.tsx:44`)
14. [control] radio "CAISO" (`LoadForm.tsx:41-43`)
15. "3 regions" (`LoadForm.tsx:44`)
16. [control] radio "SPP" (`LoadForm.tsx:41-43`)
17. "2 regions" (`LoadForm.tsx:44`)
18. "Region" (`LoadForm.tsx:52`)
19. [control] a list of 14, showing "LZ_NORTH (from Jan 2015)"; inside, the group "Load zones: where a load settles" with 8 entries (`LoadForm.tsx:56-57`) and the group "Trading hubs" with 6 (`LoadForm.tsx:59-60`); the words in brackets are from `model.ts:286`
20. "Size, MW" (`LoadForm.tsx:67`)
21. [control] a number field, 100 (`LoadForm.tsx:68`)
22. "How it runs" (`LoadForm.tsx:72`)
23. [control] radio "Flat: the same in every hour", chosen (`site/lib/datacenter.ts:32`, drawn at `LoadForm.tsx:76-77`)
24. [control] radio "Flexible: off in the most expensive hours of each year" (`site/lib/datacenter.ts:33`)
25. "hours a year" (`LoadForm.tsx:78`)
26. [control] a number field, 100 (`LoadForm.tsx:78`)
27. [control] radio "Flexible: off in a share of hours" (`site/lib/datacenter.ts:34`)
28. "percent of hours" (`LoadForm.tsx:79`)
29. [control] a number field, 5 (`LoadForm.tsx:79`)
30. [control] radio "Shifting: part of each day's energy moved to its cheapest hours" (`site/lib/datacenter.ts:35`)
31. "percent of a day's energy" (`LoadForm.tsx:80`)
32. [control] a number field, 20 (`LoadForm.tsx:80`)
33. "How it buys" (`LoadForm.tsx:88`)
34. [control] radio "Real time", chosen (`site/lib/datacenter.ts:38`, drawn at `LoadForm.tsx:91-92`)
35. [control] radio "Day-ahead" (`site/lib/datacenter.ts:38`)
36. "A contract for a share of the energy is two of the assumptions under Which option is better?." (`LoadForm.tsx:95`)
37. [control] inside it, the link "Which option is better?" (`LoadForm.tsx:95`)
38. [control] button "Show", the one filled button of the box (`LoadForm.tsx:99`)
39. [control] link "Reset your load" (`LoadForm.tsx:100`)
40. "Power per GPU and the facility overhead ratio are set under Scenarios A and B: scenario A gives the headline." (`LoadForm.tsx:102`)
41. [control] inside it, the link "Scenarios A and B" (`LoadForm.tsx:102`)
42. "Price years" (`site/components/tool/PriceYearsChoice.tsx:15`, drawn from `page.tsx:223`)
43. [control] a list, showing "The last twelve months (default): [figure] USD per MWh, a flat load" (`site/components/tool/PriceYearsChoice.tsx:18`; the name at `site/lib/priceyears.ts:77`, the unit at `page.tsx:223`); the other entries are each year, "The last three full years, averaged", "The last seven full years, averaged" and "Every month held" (`site/lib/priceyears.ts:79-83`) (live)
44. "Default: the last twelve months, the page's own figure. Each window is the page's figure under those years (price_years_by_window, built from the same tables)." (`site/components/tool/PriceYearsChoice.tsx:23-24`)
45. "Four summer peaks" (`page.tsx:226`, drawn at `site/components/tool/ParamChoice.tsx:20`) (live)
46. [control] a list: "Not counted (default)", "Counted: the newest summer held" (`page.tsx:227`) (live)
47. "Default: not counted, the page's market energy alone. Counted, the flexible way's cost falls by the share of its four-peak demand it avoided in summer [year] at the Commission's [year] rate (ercot_4cp_intervals; the transmission matrix)." (`page.tsx:228`) (live)

"What will it pay?"

48. "What will it pay?" (`page.tsx:241`)
49. The sentence in large type: "A flat 100 MW load at LZ_NORTH in ERCOT, buying real time, paid USD [figure] per MWh over the last twelve months (wholesale energy only, before delivery and fees), USD [figure] in all: USD [figure] per GPU-hour for power alone." (`page.tsx:244-245`; "A flat 100 MW load" at `site/lib/datacenter.ts:283`, the bracket at `page.tsx:86`, the place at `model.ts:150`)
50. Card "Last twelve months, wholesale energy only", "USD [figure] per MWh", "USD [figure] for [figure] MWh, [span]." (`LoadHeadline.tsx:42-44`)
51. Card "A bad month: the worst tenth of the last 36", "USD [figure] per MWh", "[month]. [n] of the 36 months held from [month] to [month] cost this or more." (`LoadHeadline.tsx:45-47`)
52. Card "Power per GPU-hour", "USD [figure]", "At 1.275 kW per GPU and an overhead ratio of 1.56: 100 MW powers [figure] GPUs." (`LoadHeadline.tsx:48-50`)
53. Chart title "Cost by year, USD per MWh, LZ_NORTH, real time" (`page.tsx:264`)
54. Key "Flat load", "Incomplete year" (`page.tsx:266`)
55. [control] the switch "Chart" and "Table" (`site/components/svgchart.tsx:77`)
56. The chart: one bar a year held, "USD/MWh" and "Flat load" written in it (`LoadCharts.tsx:15`, `:28`)
57. "Source of the figures above and of this chart: ERCOT's own real time prices at LZ_NORTH, ercot_zone_prices_history, held from [day] to [day]; computed by the ERW, the price files built [day]." (`page.tsx:265`)
58. "What will it cost" (`page.tsx:271`)
59. Table head "USD per MWh", "USD, 100 MW" (`page.tsx:272`)
60. Row "Market energy, a flat load, last twelve months", two figures, the span (`page.tsx:274`)
61. Row "The hub beside it, HB_NORTH, a flat load", two figures, "the load zone is [figure] per MWh above its hub" (`page.tsx:287-288`)
62. Row "A bad month", two figures, the month (`page.tsx:289`)
63. Row "Power per GPU-hour", a figure, "USD per GPU-hour, not per MWh" (`page.tsx:290`)
64. Row "Wholesale transmission, all of ERCOT: the Commission's rate to the wires utilities, not a line of a retail tariff" (`page.tsx:294`)
65. [control] in that row, for each year in the file (two): the year, a link to the filing; "USD [figure] per MWh, a flat load" with a dotted hover; "approved" (`page.tsx:491-493`)
66. Row "Capacity charges": "None: ERCOT is an energy-only market with no capacity charge. Its four summer peaks set the transmission charge (the row above, and the four peaks under the scenarios)." (`page.tsx:298-299`)
67. "At a node" (`page.tsx:308`) (live)
68. [control] "i", label "About at a node"; its words: "A load settles at its load zone (LZ_NORTH); a site behind a generator's meter is paid and charged at that generator's node. Over the same twelve months, ERCOT's resource nodes' day-ahead basis to the hub average averaged USD [figure] per MWh at the 10th percentile, [figure] at the median and [figure] at the 90th (node_basis_summary). Not added to any figure." (`page.tsx:308-310`) (live)
69. [control] fold, closed: "Each month, USD per MWh: 10th percentile, median, 90th" (`page.tsx:313`); inside, twelve lines of three figures (`page.tsx:315`) (live)
70. "Delivery charges in Texas, as the tariffs state them, USD per MWh" (`page.tsx:444`)
71. Table head "Component", "AEP Texas", "CenterPoint Energy Houston Electric", "Oncor", "Texas-New Mexico Power" (`page.tsx:445`; names in `site/data/datacenter/texas_delivery.json`)
72. Three rows "Transmission", "Distribution", "Other riders" (`site/lib/datacenter/delivery.ts:16`, drawn at `page.tsx:447`), four figures each; beside a figure that rests on a line billed per kVA or per meter, an italic "conditional" with a hover (`page.tsx:433`, `:437`)
73. Row "Total delivery, the lines with no condition", a figure or an italic "conditional" (`page.tsx:448-450`)
74. Row "Total with the conditional lines: a power factor of 1, one meter", dotted, with a hover (`page.tsx:451`)
75. "How these are counted" (`page.tsx:454`)
76. [control] "i", label "About how these charges are counted"; a paragraph of about 200 words, ending in a download "The tariff lines as filed, CSV" (`page.tsx:454-456`)
77. "What the figure leaves out" (`page.tsx:323`)
78. [control] "i"; about 100 words, ending "What else the model cannot see", plain text for a reviewer (`page.tsx:323-324`)
79. "The grid's own figures" (`page.tsx:327`)
80. [control] "i"; its words: "On their pages: demand growth, how hard the grid works, how clean, and when, interconnection queues, the datacenter tracker." For a reviewer the second and third are links to the Grid tool; the first, fourth and fifth are plain text (`page.tsx:327`; `/demand`, `/queues` and `/datacenters` are not in `site/lib/reviewer.ts:32-44`)
81. [control] download "Every month, CSV" (`page.tsx:330`)
82. [control] "i" beside it (`page.tsx:330`)
83. [control] download "The other tables, CSV" (`page.tsx:331`)
84. [control] "i" beside it (`page.tsx:331`)

"How often was power scarce?"

85. "How often was power scarce?" (`page.tsx:341`)
86. The sentence in large type: "Over the last twelve months, [span], the price at LZ_NORTH in ERCOT was at or above USD 1,000 per MWh in [n] hours: [months], between [hour] and [hour] US Central standard time. A flat 100 MW load paid USD [figure] in them. Scenario A runs flat, in every hour." (`LoadAnswers.tsx:80-81`, the last sentence at `:75`)
87. Card "Hours at or above USD 1,000, last twelve months", the count, "of the hours held at LZ_NORTH in ERCOT. The level is the same for every grid." (`LoadAnswers.tsx:85-86`)
88. Card "What a flat load paid in them", "USD [figure]", "for 100 MW; USD [figure] per MWh on average in those hours." (`LoadAnswers.tsx:87-88`)
89. Card "Scenario A and B: what its way avoided", "USD 0", "a flat load runs in every hour." (`LoadAnswers.tsx:89-92`)
90. Table head "The count, last twelve months", "What it is" (`LoadAnswers.tsx:96`)
91. Row "Hours at or above USD 1,000 per MWh", the count (`LoadAnswers.tsx:98`)
92. [control] "i", label "About what this count is" (`LoadAnswers.tsx:98`; its words at `:57`)
93. Row "ERCOT's own signal: hours its reserve adder was at least USD 100 per MWh, in the part of these months it was published", a count (`LoadAnswers.tsx:108-109`) (live)
94. [control] "i", the same label (`LoadAnswers.tsx:110`) (live)
95. Row "The same adder over the last year it was published, [day] to [day]", a count (`LoadAnswers.tsx:111-112`) (live)
96. [control] "i", the same label (`LoadAnswers.tsx:112`) (live)
97. "At ERCOT's hub, HB_HUBAVG, hour by hour: the price level and ERCOT's own signal side by side." (`LoadAnswers.tsx:145`) (live)
98. Table head "The count, the page's twelve months", "Hours", "Of the hours held", "What it is" (`LoadAnswers.tsx:147`) (live)
99. Row "Real-time price at or above USD 1,000 per MWh", a count, the hours held and their span (`LoadAnswers.tsx:149`) (live)
100. [control] "i" (`LoadAnswers.tsx:150`) (live)
101. Row "ERCOT's own signal in force", a count, the hours held and their span (`LoadAnswers.tsx:151`) (live)
102. [control] "i" (`LoadAnswers.tsx:152`) (live)
103. "How it is counted" (`LoadAnswers.tsx:154`) (live)
104. [control] "i"; its words: "From scarcity_hours_by_grid. An hour the table does not hold is not counted, as a zero or otherwise." (`LoadAnswers.tsx:154`) (live)
105. A table, one row a month that had such hours: "Month", "Hours", "A flat load paid, USD, 100 MW", "USD per MWh in them" (`LoadAnswers.tsx:124-125`)
106. "How it is counted" (`LoadAnswers.tsx:128`)
107. [control] "i" (`LoadAnswers.tsx:128`)

"How clean?"

108. "How clean?" (`page.tsx:346`)
109. The sentence in large type, three sentences: "At ERCOT's monthly average, the power this load used over the last twelve months carried [figure] kg of CO2 per MWh, [figure] tonnes a year for 100 MW. Over the [n] hours held hour by hour ([day] to [day]), its own hours carried [figure] kg per MWh against the grid's [figure] on average. By year, ERCOT's consumed electricity went from [figure] kg per MWh in [year] to [figure] in [year] (the years with at least ten months held)." (`LoadAnswers.tsx:173-176`)
110. Card "This load's carbon, last twelve months", "[figure] kg CO2 per MWh", "ERCOT's intensity of consumed electricity, month by month, weighted by this load's energy in each month; scenario A runs flat." (`LoadAnswers.tsx:180-181`)
111. Card "Tonnes of CO2 a year", the figure, "for 100 MW: the rate of the [n] of 12 months with an intensity, on the year's [figure] MWh." (`LoadAnswers.tsx:182-183`)
112. Card "Its own hours against the grid's average", "[figure] against [figure]", "kg per MWh over the [n] hours the hourly table holds ([day] to [day]): flat [figure], flexible [figure], shifting [figure]." (`LoadAnswers.tsx:184-185`)
113. A table, one row a year: "Year", "kg CO2 per MWh, the mean of its months", "Months held" (`LoadAnswers.tsx:187-188`)
114. "How it is counted" (`LoadAnswers.tsx:190`)
115. [control] "i" (`LoadAnswers.tsx:190`)

"How soon?"

116. "How soon?" (`page.tsx:351`)
117. The sentence in large type: "By ERCOT's own report of [day], [n] MW of large load was approved to energize and [n] MW was observed running at the non-simultaneous peak; the approved figure grew by [n] MW since the report of [day]. New submissions by [day]: [n] requests, [n] MW. ERCOT's report gives no wait; the public documents below state [n] waits, each with its document." (`LoadAnswers.tsx:305-310`)
118. "Public documents state [n] figures on large loads in ERCOT ([n] of megawatts, [n] of a wait), from [n] entities in [n] documents, the newest of [day]." (`LoadAnswers.tsx:217`) (live)
119. [control] "i", label "About the newest figures" (`LoadAnswers.tsx:217-220`) (live)
120. [control] fold, closed: "Every public figure on large loads for ERCOT and elsewhere in Texas: [n], each with its date and document" (`LoadAnswers.tsx:257`); inside, up to three tables headed "Date", "Who", "Figure", "Stage", "Document", each document a link out (`LoadAnswers.tsx:244-250`, `:258-260`), and a fourth "How it is counted" with its "i" (`LoadAnswers.tsx:261`) (live)
121. Card "Approved to energize, [day]", "[n] MW", "ERCOT's large load interconnection status update, as reported." (`LoadAnswers.tsx:316`)
122. Card "Observed running, non-simultaneous peak", "[n] MW", "simultaneous peak [n] MW." (`LoadAnswers.tsx:317`)
123. Card "Rules in motion for a large load", a count, "[n] proceedings and orders on large loads are in motion for ERCOT in the public dockets held, the newest [docket] ([date]); each is in the download, with its document." (`LoadAnswers.tsx:318`; the note at `model.ts:366`)
124. A table, one row a report: "Report", "Approved to energize, MW", "Observed running, MW", "Simultaneous peak, MW", "New submissions" (`LoadAnswers.tsx:320-322`)
125. "How it is counted" (`LoadAnswers.tsx:324`)
126. [control] "i" (`LoadAnswers.tsx:324`)

"Which option is better?"

127. "Which option is better?" (`page.tsx:357`)
128. "Scenarios A and B: two sites, or two contracts" (`page.tsx:359`)
129. "How to compare" (`page.tsx:361`)
130. [control] "i"; its words: "Scenario A is the load under "Your load", and it sets the headline. To compare two sites, give scenario B a site of its own here: another zone or hub, or another grid. To compare two contracts, give A and B a different contract share and price below. The table then sets B against A." (`page.tsx:361`)
131. "Scenario B's site" (`LoadSiteB.tsx:32`)
132. [control] a list, showing "The same site as A: LZ_NORTH in ERCOT" (`LoadSiteB.tsx:34`); the other entries are the regions of ERCOT, CAISO and SPP that hold the market chosen, such as "LZ_NORTH (load zone), ERCOT" (`LoadSiteB.tsx:37`; the list at `model.ts:282`)
133. [control] button "Set B's site", filled (`LoadSiteB.tsx:42`)
134. [control] fold, open: "Assumptions" (`LoadScenarios.tsx:185`, drawn at `site/components/tool/ToolPage.tsx:18`)
135. [control] "Scenario A", pressed (`site/components/decisions/ScenarioBlock.tsx:200`)
136. [control] "Scenario B" (`site/components/decisions/ScenarioBlock.tsx:200`)
137. [control] "Copy A to B" (`site/components/decisions/ScenarioBlock.tsx:229`)
138. [control] "Reset all of A" (`site/components/decisions/ScenarioBlock.tsx:230`)
139. Ten names, each with its unit (`site/components/decisions/ScenarioBlock.tsx:207`): "How the load runs, flat or flexible"; "Power per GPU, kW"; "Facility overhead ratio (PUE), facility power over IT power"; "Delivery and other charges, USD per MWh"; "Change of prices, percent a year"; "Upfront cost, USD per kW of the load's size"; "Years counted, years"; "Cost of capital: a generator's WACC, Lazard, percent a year"; "Contract share, percent of the energy"; "Contract price, USD per MWh" (`site/lib/datacenter/finance.ts:54-82`)
140. [control] ten fields, one a list and nine number fields (`site/components/decisions/ScenarioBlock.tsx:210`, `:214`)
141. [control] ten buttons "Reset", greyed at the default (`site/components/decisions/ScenarioBlock.tsx:216`)
142. Ten grey notes, each "Default [value]. [its source]." (`LoadScenarios.tsx:119`, `:121`, drawn at `site/components/decisions/ScenarioBlock.tsx:218`); the sources are at `site/lib/datacenter/finance.ts:55-84` and, for the power per GPU and the overhead ratio, `site/lib/datacenter.ts:45-46`; the longest is 67 words (`site/lib/datacenter/finance.ts:81`)
143. Table head "For 100 MW at LZ_NORTH in ERCOT, real time", "A", "B" (`LoadScenarios.tsx:183`, drawn at `site/components/decisions/ScenarioBlock.tsx:274-277`)
144. Eight rows, each a name, a grey line under it, and the same figure and note under A and under B: "Market energy, last twelve months" (`LoadScenarios.tsx:127`), "A year's energy" (`:134`), "Power per GPU-hour" (`:136`), "A bad month" (`:139`), "Hours off, and the breakeven value of a GPU-hour" (`:141`), "Present value of the cost, at the hurdle rate" (`:147`), "Fixed price with the same present value" (`:149`), "Levelized power per GPU-hour, over the years counted" (`:151`)
145. Row "What differs": "A and B hold the same assumptions." (`site/components/decisions/ScenarioBlock.tsx:299`; the words at `site/lib/datacenter/finance.ts:158`)
146. Row "B against A": "No difference." (`site/components/decisions/ScenarioBlock.tsx:304`; the words at `LoadScenarios.tsx:159`)
147. "Scenario A, 100 MW at LZ_NORTH in ERCOT, real time: at a hurdle rate of 9.6 percent, 20 years of power cost USD [figure] today, USD [figure] per GPU-hour." (`LoadScenarios.tsx:190`)
148. "ERCOT's four summer peaks" (`page.tsx:376`) (live)
149. [control] "i" (`page.tsx:376-378`) (live)
150. [control] fold, closed: "Each summer held, its four intervals and the flexible way's load in each" (`page.tsx:381`); inside, one line a summer (`page.tsx:384`) (live)
151. "Cheapest and dearest years" (`page.tsx:394`) (live)
152. [control] "i"; its words: "A flat load at LZ_NORTH in ERCOT paid USD [figure] per MWh in [year], its cheapest whole year held, and USD [figure] per MWh in [year], its dearest; the "Price years" choice prices the scenarios on any of them." (`page.tsx:394`) (live)

"What matters most"

153. "What matters most" (`page.tsx:400`)
154. "Each row moves one assumption of scenario A down and up by the step named, holds the other nine, and draws where the levelized power per GPU-hour lands from the scenario's own figure (the line); the longest bars are the assumptions that matter most." (`LoadScenarios.tsx:206-207`)
155. Chart title "How far each assumption moves levelized power per GPU-hour, scenario A" (`site/components/decisions/ScenarioBlock.tsx:123`)
156. Key "Lowered by the step", "Raised by the step" (`site/components/decisions/ScenarioBlock.tsx:125-126`)
157. [control] eight rows, each a button: the assumption's name, its step ("by 0.1 kW"), a figure, two bars (`site/components/decisions/ScenarioBlock.tsx:139-150`; eight while no contract is set, `site/lib/datacenter/finance.ts:301`)
158. The axis line: "[figure]", "per GPU-hour, [figure] at the line", "[figure]" (`site/components/decisions/ScenarioBlock.tsx:158`)
159. "Point at a row, or tab to it, for the two values." (`site/components/decisions/ScenarioBlock.tsx:161`)
160. [control] fold, closed: "The chart as a table" (`site/components/decisions/ScenarioBlock.tsx:164`)

The foot of the page

161. [control] fold, closed: "Decisions on this page (each with the session that made it, and the ruling where one exists)" (`page.tsx:410`); inside, 21 lines (`site/lib/decisions.ts:15-56`), each ending with its session in brackets (`site/components/tool/DecisionsBlock.tsx:18`)
162. "Source: ERW tables" and 20 or 21 table names in mono, the first "ercot_all_hub_prices_history" (`site/components/tool/ToolPage.tsx:175`; the list at `page.tsx:411`)
163. "The price files were built [day]." (`page.tsx:412`)
164. "Defaults: power per GPU, overhead ratio.", the two names dotted, each with a hover (`page.tsx:412`)
165. "The default case hour by hour:" (`page.tsx:412`)
166. [control] download "CSV" (`page.tsx:412`)
167. [control] download "Stata do-file" (`page.tsx:412`)
168. [control] download "Python mirror" (`page.tsx:412`)
169. [control] "Method note", the same link as item 5 (`page.tsx:412`)
170. "Compared with [n] published figures (EIA, Lazard, the Annual Technology Baseline): [n] agree within USD 1; [n] are retail prices, which include delivery; [n] are assumptions, set beside the page's own." (`page.tsx:412`; the words at `site/lib/datacenter/crosschecks.ts:73-75`)
171. "Each comparison, with its gap and the reason", plain text for a reviewer: the same shut note as item 6 (`page.tsx:412`)

After "Show"

- At the default a press of "Show" changes nothing on screen: the answer is drawn before anything is asked. The address takes the form's values (`LoadForm.tsx:28-30`) and the page is drawn again in place.
- Three controls of the box do not wait for "Show": a grid's radio opens that grid at once (`LoadForm.tsx:42`), and so do "Price years" (`site/components/tool/PriceYearsNav.tsx:15`) and "Four summer peaks" (`site/components/tool/ParamChoice.tsx:15`). The region, the size, how it runs and how it buys wait for it.
- With a flexible way and "Show" (the start page's second step, `site/lib/start.ts:23`): the sentence gains ", USD [figure] per MWh less than a flat load (USD [figure] if perfectly foreseen)" (`page.tsx:245`); the key becomes "Flat load", "This load", "If perfectly foreseen", "Incomplete year" (`page.tsx:266`); the cost table gains "Market energy, this load, last twelve months", "What the flexibility saves" and "This load, if perfectly foreseen" (`page.tsx:276-285`); the first card's note gains the foreseen figure (`page.tsx:259`); the scarce section's sentence says what scenario A was off in and avoided (`LoadAnswers.tsx:74`); a load that runs in under a tenth of the hours gets the note at `page.tsx:253`.
- With CAISO or SPP: the Region list has no groups and shows the operator's own ids (`LoadForm.tsx:63`); "Four summer peaks", "At a node" and the delivery table are not drawn; the cost table says "Delivery charges: not held yet" (`page.tsx:296`, `:92`) and "Capacity charges: no public figure" (`page.tsx:300`); "How soon?" opens with "[grid] publishes no regular report of large load waiting or energized that the warehouse holds, so no operator's figure is stated here, and no wait is estimated." (`LoadAnswers.tsx:287`).
- A value typed outside its bounds: one line under the form, such as "Size: 20000 is outside 0.1 to 10000 MW, so 10000 is used." (`page.tsx:149`, drawn at `:219`).
- Another window of price years: a "Reset" button under the list (`site/components/tool/PriceYearsChoice.tsx:26`) and the line "Price years" with an "i" in the scenarios (`page.tsx:367`).

## After ten seconds

- Understood: the page prices power for a datacenter, and one sentence lands with three figures (item 49). It says in the same breath that this is wholesale energy only. A box at the left changes the grid and the size.
- Not understood: "LZ_NORTH", which stands in the first sentence, the Region list and the chart's title and is explained only inside a closed list. The thing itself has three names in the first three lines: "Datacenters" in the menu, "What a datacenter pays" as the title, "What a large load pays" under it. "Grid by grid" beside "All grids". Why three cards repeat the sentence above them. "A bad month: the worst tenth of the last 36".
- What the page wants first: unclear. The answer is already drawn, so the first act is to read; the one filled button, "Show", sits under the 15 other controls of its box, below the first screen at 1280 px (`lookb/cost_of_power_1280_before.png`), and pressed at the default it changes nothing. The only instruction, "Choose a grid, type a size in MW and press Show.", is on the start page (`site/lib/start.ts:23`).
- Further down: 171 numbered things in nine blocks, 20 "i" marks, and five captions that read "How it is counted" or "How these are counted". "Scenario A" is named in the second section (items 86, 89) and introduced in the fifth (item 128). At the default the scenario table prints every figure twice, under A and under B, and then says there is no difference (items 144 to 146).
- Three links and two downloads lead nowhere for a reviewer: items 6, 171, the last link of 78, and 81 and 83 (cuts P1 to P4).

## Cuts

Sure cuts first. Four notes for the sessions that apply them:

- P1, P2, P3 and P5 cut words for a reviewer only, in a server component. One way that needs no script: put the sentence in a span with a mark, and hide it as `site/app/globals.css:81-90` hides the held grids, `html[data-reviewer] [the mark] { display: none; }`. `site/components/SiteLink.tsx:36` and `:53` keep a link's data attributes on the plain text it draws for a reviewer.
- P4 is a fault of the two routes, not of the words. Each answers 404 unless the internal cookie is there (`months.csv/route.ts:21`, `tables.csv/route.ts:36`), and the proxy never sees an address with an extension (`site/proxy.ts:140-147`), so a reviewer's cookie is not asked. Not confirmed in a browser. If the routes are opened to a reviewer, they must refuse a held grid in the query as the proxy does (`site/lib/reviewer.ts:69-73`): `tables.csv` reads the `grid` it is given.
- Strings found in tests or check scripts by search (files only, lines not opened, for the second reader): P1 `tests/test_session190.py`; P2 `tests/test_session196.py`, `tests/test_session257.py`; P4 (the paragraph's mark, `data-months-csv`) `tests/test_session145.py`, `tests/test_session235.py`; P12 `tests/test_session190.py`, `site/scripts/check-datacenter-face.mjs`; P13 `tests/test_session357.py`, `site/scripts/test-datacenter-finance.mjs`; P18 `tests/test_session138.py`, `tests/test_session195.py`, `tests/test_session296.py`, `site/scripts/check-datacenter-scenarios.mjs`; P20 `tests/test_session700.py`, `tests/test_session78.py`, `site/scripts/check-values.mjs`; P22 `tests/test_session265.py`; P23 `tests/test_session67.py`; P27 `tests/test_session280.py`; P28 `tests/test_session190.py`; P32 `site/scripts/check-datacenter.mjs`; P33 `tests/test_session12211_dc.py`; P35 `site/scripts/check-datacenter-scenarios.mjs`; P38 `site/scripts/check-datacenter-scenarios.mjs`; P9 `tests/test_session195.py`; P41 `tests/test_session138.py`, `tests/test_session195.py`; P42 `tests/test_session236.py`, `tests/test_session265.py`; P45 `tests/test_session265.py`.
- Replacements keep the house words: USD before a figure, datacenter as one word, no question that is not a heading of the page.

| id | file:line | current string | fault | replacement or "cut" |
|---|---|---|---|---|
| P1 | `page.tsx:126` | "Every number, step by step" | leads nowhere (plain text for a reviewer: its note is shut, `site/lib/reviewer.ts:61`) | cut for a reviewer, with its full stop |
| P2 | `page.tsx:412` | "Each comparison, with its gap and the reason" | leads nowhere (the same shut note) | cut for a reviewer, with its full stop |
| P3 | `page.tsx:324` | "What else the model cannot see" | leads nowhere (the same shut note, inside the tip) | cut for a reviewer, with its full stop |
| P4 | `page.tsx:330` and `:331` | "Every month, CSV" and "The other tables, CSV" | leads nowhere (both answer a reviewer "in review: this download opens with the page it belongs to", 404) | mend the two routes so a reviewer's cookie opens them, and keep the words; until then cut the paragraph for a reviewer. The same download is promised at `page.tsx:456` ("The tariff lines as filed, CSV"), `model.ts:366` ("each is in the download, with its document") and `LoadAnswers.tsx:324` ("listed in the download") |
| P5 | `page.tsx:327` | "demand growth", "interconnection queues", "the datacenter tracker" | leads nowhere (three of the tip's five names are plain text for a reviewer) | cut the three for a reviewer; the tip then reads "On the Grid tool: how hard the grid works, how clean, and when." |
| P6 | `LoadForm.tsx:44` | "{grids[id].regions.length} regions" ("14 regions", "3 regions", "2 regions") | filler | cut |
| P7 | `page.tsx:451` | "Session 236's total: a kVA counted as a kW and the site as one meter, neither of which the tariff states. Where no line rests on either, it is the total above." | process word | "A kVA counted as a kW and the site as one meter, neither of which the tariff states. Where no line rests on either, it is the total above." |
| P8 | `page.tsx:331` | "the grid's own figures as the page drew them until session 213 (the queue, the large load, how long a large load waits by stage, the rules in motion)" | process word | "the grid's own figures (the queue, the large load, how long a large load waits by stage, the rules in motion)" |
| P9 | `LoadHeadline.tsx:45` | "A bad month: the worst tenth of the last 36" | two counts of one thing (the note under the figure counts the months, `LoadHeadline.tsx:47`) | "A bad month" |
| P10 | `page.tsx:412` | "The price files were built {day(INDEX.built)}." | repeat (the chart's source line says it, `page.tsx:265`) | cut |
| P11 | `page.tsx:412` | "Method note" (the foot's) | repeat (the lead has the same link, `page.tsx:126`) | cut, with its full stop |
| P12 | `page.tsx:412` | "Stata do-file", "Python mirror" | jargon | "Stata", "Python" |
| P13 | `site/components/tool/PriceYearsChoice.tsx:23-24` | "Default: the last twelve months, the page's own figure. Each window is the page's figure under those years (price_years_by_window, built from the same tables)." | jargon, grey explanatory paragraph (the component also serves the seller's and the battery's boxes, which a reviewer does not reach) | "Default: the last twelve months." |
| P14 | `page.tsx:228` | "Default: not counted, the page's market energy alone. Counted, the flexible way's cost falls by the share of its four-peak demand it avoided in summer {M.cp.newest!.year} at the Commission's {M.cp.rate!.year} rate (ercot_4cp_intervals; the transmission matrix)." | jargon, grey explanatory paragraph | "Default: not counted. Counted, a flexible load's cost falls by the transmission charge it avoided at ERCOT's four summer peaks." |
| P15 | `LoadForm.tsx:56` | "Load zones: where a load settles" | jargon | "Load zones" |
| P16 | `LoadForm.tsx:57`, `:60` and `:63` | "{r.id} ({r.held})" ("LZ_NORTH (from Jan 2015)") | jargon (a code and a date; the zone's plain name is held and drawn only as a hover, `LoadForm.tsx:57`) | at `:57` the name first, "{r.name} ({r.id})", which reads "North load zone (LZ_NORTH)"; at `:60` and `:63` "{r.id}" |
| P17 | `LoadForm.tsx:95` | "A contract for a share of the energy is two of the assumptions under Which option is better?." | grey explanatory paragraph (and it ends "?.") | cut; P18's line carries it |
| P18 | `LoadForm.tsx:102` | "Power per GPU and the facility overhead ratio are set under Scenarios A and B: scenario A gives the headline." | too long | "Power per GPU, the overhead ratio and a contract are set under Scenarios A and B." (the link stays on "Scenarios A and B") |
| P19 | `page.tsx:126` | "What a large load pays for power, grid by grid" | repeat (of the title above it; "grid by grid" is also a view's name two lines below), jargon ("large load") | "The wholesale energy bill of a datacenter you describe, at a site you choose" |
| P20 | `page.tsx:111` | "Grid by grid" | repeat (beside "All grids"; it opens the page's older form, `GridsView.tsx:18-19`, which speaks of "ISO", "Load-weighted" and "Shape premium") | cut for a reviewer: two views, "Your load" and "All grids", as the start page's steps name them (`site/lib/start.ts:23`) |
| P21 | `page.tsx:274` and `LoadScenarios.tsx:127` | "Market energy, a flat load, last twelve months" and "Market energy, last twelve months" | jargon (the sentence and the first card call the same figure "wholesale energy", `page.tsx:86`, `LoadHeadline.tsx:42`) | "Wholesale energy, a flat load, last twelve months" and "Wholesale energy, last twelve months"; the same word at `page.tsx:276` |
| P22 | `page.tsx:294` | "Wholesale transmission, all of ERCOT: the Commission's rate to the wires utilities, not a line of a retail tariff" | too long, jargon (the figure's hover says the rest, `page.tsx:492`) | "Wholesale transmission, all of ERCOT" |
| P23 | `page.tsx:299` | "None: ERCOT is an energy-only market with no capacity charge. Its four summer peaks set the transmission charge (the row above, and the four peaks under the scenarios)." | too long | "None: ERCOT has no capacity charge." |
| P24 | `page.tsx:308-310` | "a site behind a generator's meter is paid and charged at that generator's node. Over the same twelve months, ERCOT's resource nodes' day-ahead basis to the hub average averaged USD {two(M.nodeBand.p10)} per MWh at the 10th percentile, {two(M.nodeBand.p50)} at the median and {two(M.nodeBand.p90)} at the 90th (node_basis_summary)." | jargon ("basis", a table name, "average averaged") | "a site behind a generator's meter is priced at that generator's node. Over the same twelve months a node's day-ahead price differed from the hub average by USD {p10} per MWh at the 10th percentile, {p50} at the median and {p90} at the 90th." |
| P25 | `page.tsx:312-317` | "Each month, USD per MWh: 10th percentile, median, 90th" (the fold and its twelve lines) | jargon (36 figures the tip beside it calls "Not added to any figure") | cut the fold; the tip keeps the year's three |
| P26 | `LoadAnswers.tsx:89` | "Scenario {w.differ ? "A" : "A and B"}: what its way avoided" | jargon (names scenarios three sections before the page introduces them; at the default the card reads USD 0) | while the two run alike, "What this load avoided in them"; when they differ, "Scenario A: what it avoided" |
| P27 | `LoadAnswers.tsx:145-154`, drawn at `:122` | "At {f.gridName}'s hub, {g.hub}, hour by hour: the price level and {f.gridName}'s own signal side by side.", its table of two rows and "How it is counted" | two counts of one thing (a second count of the same hours at a hub the reader did not choose, and a third count of the adder, at another level) | cut the block |
| P28 | `LoadAnswers.tsx:175-176` | "Over the {hours} hours held hour by hour (...), its own hours carried ... against the grid's ... on average." and "By year, {f.gridName}'s consumed electricity went from ... to ... (the years with at least ten months held)." | repeat (the third card and the table by year, six lines below, give both), too long | cut both sentences; the first sentence stays |
| P29 | `LoadAnswers.tsx:184` | "Its own hours against the grid's average" | jargon | "Carbon in the hours it runs, against the grid's average" |
| P30 | `LoadAnswers.tsx:217` | "Public documents state {statements} figures on large loads in {gridName} ({mws} of megawatts, {waits} of a wait), from {entities} entities in {documents} documents, the newest of {day}." | two counts of one thing (five counts in one line, and the fold under it gives a sixth, `LoadAnswers.tsx:257`) | "Public documents state {statements} figures on large loads in {gridName}, the newest of {day}." |
| P31 | `LoadAnswers.tsx:317` and `:305` | "Observed running, non-simultaneous peak" and "was observed running at the non-simultaneous peak" | jargon | "Observed running, each site at its own peak" and "was observed running, each site at its own peak" |
| P32 | `LoadAnswers.tsx:318` | "Rules in motion for a large load" | jargon | "Open proceedings on large loads" |
| P33 | `LoadScenarios.tsx:139` | "market energy, USD per MWh: the top tenth of the last 36 months by nearest rank" | jargon (the cell's own note counts the months, `LoadScenarios.tsx:140`) | "wholesale energy, USD per MWh" |
| P34 | `site/lib/datacenter/finance.ts:81` and `:84` | "No contract: the default is fully merchant. A contracted share of the energy is bought at the contract price in every year counted and pays nothing to the market. The contract is shaped like the load, the same share in every hour; a solar or wind contract settled at a hub delivers in its own hours, whose prices differ from the load's, and is not priced here" and "No contract: the default is fully merchant. The price is the reader's own term; no published price is held" | too long, jargon ("fully merchant"), grey explanatory paragraph | "No contract by default. A contracted share is bought at the contract price in every year counted; the rest pays the market" and "No contract by default. The price is the reader's own; no published price is held" |
| P35 | `LoadScenarios.tsx:187` (the words at `:159`, drawn at `site/components/decisions/ScenarioBlock.tsx:302-307`) | "B against A": "No difference." | repeat (the row above it says "A and B hold the same assumptions.") | hand the block no `against` while A and B are alike and at one site, so the row is not drawn |
| P36 | `page.tsx:380-387` | "Each summer held, its four intervals and the flexible way's load in each" (the fold) | jargon | cut the fold; the tip beside it keeps the newest summer's share |
| P37 | `page.tsx:394` | "Cheapest and dearest years" and its "i" | repeat (the chart by year at the top of the page shows every year) | cut |
| P38 | `LoadScenarios.tsx:206-207` | "Each row moves one assumption of scenario {s.view.toUpperCase()} down and up by the step named, holds the other nine, and draws where the levelized power per GPU-hour lands from the scenario's own figure (the line); the longest bars are the assumptions that matter most." | too long | "Each row moves one assumption of scenario {s.view.toUpperCase()} down and up by its step. The longest bars matter most." |
| P39 | `page.tsx:411` | "clean_energy_summary", "grid_stress_yearly", "eia930_demand_growth", "interconnection_queue_summary" | jargon (four table names no part of the page draws since the grid's own figures moved to the download; `page.tsx:200` takes none of their figures from the model) | cut the four names from the list |
| P40 | `model.ts:150` | "${x.region} in ${g?.name ?? x.grid}" ("LZ_NORTH in ERCOT", in the first sentence a reviewer reads) | jargon | less sure, the string is shared with the two downloads and the scenario table: for a zone with a name, "the ${region.name} (${x.region}) in ${g.name}", which reads "the North load zone (LZ_NORTH) in ERCOT" |
| P41 | `page.tsx:271` and `:272` | "What will it cost" | repeat (a heading under "What will it pay?") | For Samuel's ruling, the table's name stands in the note on his chain prompt of 12 October 2026 (`page.tsx:44-46`): "The cost, line by line" |
| P42 | `page.tsx:444`, `:448` and `:451` | "Delivery charges in Texas, as the tariffs state them, USD per MWh", "Total delivery, the lines with no condition", "Total with the conditional lines: a power factor of 1, one meter" | jargon, too long | For Samuel's ruling, the table follows his list of 14 October 2026 (`page.tsx:422-425`): "Delivery charges in Texas, USD per MWh", "Total, as the tariffs state it", "Total, at a power factor of 1 and one meter" |
| P43 | `LoadAnswers.tsx:96-117` | the table "The count, last twelve months" with "What it is": the level's row, the two rows of "{f.gridName}'s own signal", and three "i" marks all labelled "what this count is" | two counts of one thing, not a control (a column of bare "i" marks) | For Samuel's ruling, the second count is his ruling of 12 October 2026 (`LoadAnswers.tsx:11-13`): cut the table; the first card gives the count, and the level's words (`LoadAnswers.tsx:57`) go into a tip on that card |
| P44 | `site/components/tool/ToolPage.tsx:31-38`, used at `page.tsx:308`, `:323`, `:327`, `:361`, `:376`, `:454` and `LoadAnswers.tsx:128`, `:190`, `:324` | "At a node", "What the figure leaves out", "The grid's own figures", "How to compare", "ERCOT's four summer peaks", "How these are counted", "How it is counted" (three times) | not a control (the words are drawn as a grey caption; only the 16 px "i" after them acts) | For Samuel's ruling, the tip is his ruling of 15 October 2026 (`site/components/tool/ToolPage.tsx:26-28`): the words themselves are the button, underlined, and the "i" goes |
| P45 | `site/lib/datacenter/finance.ts:75` | "Cost of capital: a generator's WACC, Lazard" | jargon | For Samuel's ruling, the label follows his list of 14 October 2026 (`site/lib/datacenter/finance.ts:73-74`): "Cost of capital"; the note under the field already names Lazard and whose rate it is |

## Batteries, storage, games, held grids, seller

Searched for batter, storage, game, seller, shoulder, "generator earns" in `page.tsx`, `LoadForm.tsx`, `LoadHeadline.tsx`, `LoadAnswers.tsx`, `LoadCharts.tsx`, `LoadScenarios.tsx`, `LoadSiteB.tsx`, `model.ts`, `Tabs.tsx`, `ScenarioBlock.tsx`, `PriceYearsChoice.tsx`, `PriceYearsNav.tsx`, `ParamChoice.tsx`, `DecisionsBlock.tsx`, `ToolPage.tsx`, `site/lib/datacenter.ts`, `site/lib/datacenter/finance.ts`, `statements.ts`, `answers.ts`, `delivery.ts`, `crosschecks.ts`, `site/lib/priceyears.ts`, `site/lib/rules.ts` and lines 14 to 57 of `site/lib/decisions.ts`.

- Batteries, storage, games on screen in a reviewer's view: none found. Every hit is a comment in the source, or the two tabs below.
- `Tabs.tsx:27` "What a generator earns" and `Tabs.tsx:28` "What a battery earns": not drawn for a reviewer (`Tabs.tsx:18-19`).
- `site/lib/decisions.ts:34`, inside the Decisions fold, one press away: "Scenarios A and B are the block the three economics pages share". It names no battery or seller page, and it counts them.
- Seller: no name of the seller tool on screen. `site/lib/datacenter/finance.ts:75` ("Cost of capital: a generator's WACC, Lazard") and `site/lib/decisions.ts:36` ("labelled as a generator's") speak of a power plant's builder, not of the tool.
- Held grids on this view, names with words and no figure: `LoadForm.tsx:43-44` draws NYISO, ISO-NE, MISO and PJM with "license needed", "paused while terms are reviewed" and "licensed source needed" (the words are in `site/data/datacenter/index.json`, key `blank`); hidden for a reviewer by `site/app/globals.css:85-86`, still in the page's HTML.
- Held grids named only when the address names one, which a reviewer's address may not (`site/lib/reviewer.ts:69-73`): `page.tsx:179` (the line for a grid not priced), `page.tsx:477-478` (why no capacity figure, NYISO and ISO-NE, words only), `LoadAnswers.tsx:61` (their own scarcity signal, "not held"), `page.tsx:331` (New York's load in line).
- "Scenario B's site" lists ERCOT, CAISO and SPP only (`model.ts:282`): no held grid.
- The third view, one press away ("Grid by grid", `GridsView.tsx`): its list of names holds ISO-NE, MISO and NYISO (`GridsView.tsx:27-29`), and its rows come from `cost_of_power_monthly`, which is held for those three (`site/data/license_status.json:181-188`); a read that names no grid drops their rows for every reader (`site/lib/supabase.ts:50-57`). So no held figure should be drawn there. Not confirmed in a browser, and no reader has this view.
- No held grid's figure is written in this file.

## Count

A numbered item is one string or one control; a card, a table row and a repeating set count once.

- Before: 171 (104 strings, 67 controls). Counting each card's three lines, the ten assumptions' four parts each, the eight chart rows and the eight scenario rows one by one, about 250, without the tables' data rows, the lists' entries or the words inside 20 closed tips.
- After P1 to P40: 144 (90 strings, 54 controls). P1 takes 1, P2 1, P4 4 (if cut, not mended), P6 3, P10 1, P11 1, P17 2, P20 1, P25 1, P27 8, P35 1, P36 1, P37 2; the others replace words. With P4 mended in place of cut: 148.
- After P43 as well, with Samuel's yes: 137. P41, P42, P44 and P45 replace words; P44 turns nine captions into nine controls and takes nine "i" marks.

## Already found elsewhere, not repeated

- Hostile read D1, D2, D3, D4, D6, D8, D12, D13, D14, D15: landed (`docs/state/landing_request_window1.md`), and in the source read here.
- Hostile read D7, open in part: the Decisions fold's title and the session in brackets after each of its 21 lines (`page.tsx:410`, `site/components/tool/DecisionsBlock.tsx:18`) wait for a ruling.
- `docs/state/landing_request_window1.md` row D-A3: the rebuild of `cost_of_power_monthly` waits for the data lock; it touches the Grid by grid view only.
- Brand read B1 (the size of the "i"), B4 (grey paragraphs that explain: items 44, 47 and the ten notes of 142 are of that kind; P13, P14 and P34 shorten three of them), B6, B7, and its three proposals for this page (every bar cardinal, the key in the corner, three cards that repeat the sentence).
- Look B (`lookb/README.md`): the title "Datacenters", lists in place of the radios, folds that state their value, one large figure in place of the three cards. Not landed; nothing of it is asked for again here.
- From the old draft, dropped: C8 ("Show the cost": the start page's steps say "press Show"), C35 (done: the held grids are hidden for a reviewer), C23 (the line is not drawn at the default), C26 and C27 (now under P43 and P44).

## Not read

- The live set, the built page and a browser: none opened. The parts marked (live), the number of entries in the "Price years" list, the figures, and whether 20 or 21 tables are named at the foot are from the code alone.
- The rows of `large_load_public` behind items 118 to 120: the titles of the public documents and the names of who stated each figure are data I could not read. A title could carry any word.
- `site/lib/rules.ts` and `site/data/datacenter/rules.json` (the words of the newest docket in item 123), `site/lib/datacenter/answers.ts` beyond lines 210 to 264 and 400 to 421, `site/lib/datacenter/statements.ts` beyond lines 73 to 90, `site/lib/datacenter/delivery.ts` beyond line 16.
- `docs/methods/datacenter_cost.md`, the note behind "Method note": seen to exist, not read.
- The Grid by grid view's own strings (`GridsView.tsx`, `charts.tsx`): read once for held grids only, not listed and not cut. No first-visit file covers that view.
- The tests: searched for the strings a cut changes, files named above; no test line was opened.
- The tips' words are quoted where short; the long ones (items 76, 78, 92 to 96, 107, 115, 119, 126, 149) were read in the source and are not copied here.

## Challenge

Second reader, 5 December 2026. Every row's file and line was opened at `58021db8e`; each quoted string was searched in `tests/` and `site/scripts/`, and every test or script line named below was opened. No build, no browser, no read of the live set: what a reviewer gets is read from `site/lib/reviewer.ts`, `site/proxy.ts`, `site/components/SiteLink.tsx` and the two routes. Every file and line of the table is right and every quote exact; what is corrected below is the pins, P40's reach and some wordings. "No pin found" means the search for the quoted string found no test or script that holds it. Paths without a folder are in `site/app/cost-of-power/`.

- P1: keep. The note is shut (`site/lib/reviewer.ts:61`), so `site/components/SiteLink.tsx:53` draws plain text beside a live "Method note". The full stop is a bare text node: the link and its stop go into one marked span. Pinned: `tests/test_session190.py:239` and `tests/test_session194.py:541` hold the lead's exact JSX and change in the same sitting; `site/scripts/check-datacenter-face.mjs:81-82` reads the internal view and holds.
- P2: keep. No test changes: `tests/test_session196.py:117` is skipped for this note (`:110-115`) and `tests/test_session257.py:267` is the seller's page; `tests/test_session196.py:109` and `:114` (one `data-checked-against`, the span's opening) hold with a marked span inside it.
- P3: keep, last. The words are inside a closed tip, so no ten-second reader meets them; the same marked span as P1 costs little. `site/scripts/check-datacenter.mjs:99` (the link and one "cannot see", internal view) holds; `tests/test_session370.py:114` reads that script, not the page.
- P4: change. Settled in the source. A reviewer who presses "Every month, CSV" or "The other tables, CSV" is answered status 404 with one line of text, "in review: this download opens with the page it belongs to" (`months.csv/route.ts:21`, `tables.csv/route.ts:36`). Each route asks `internalView()`, the internal cookie alone (`battery/read.ts:11-15`), and the page's status, which is "review" (`site/lib/release.ts:61`); neither reads the reviewer's cookie, and the proxy's matcher leaves an address with an extension alone (`site/proxy.ts:146-148`; `site/scripts/test-curtain.mjs:68` and `:117` pin that). "The tariff lines as filed, CSV" (`page.tsx:456`) is the same route and the same 404. Not confirmed in a browser: what the browser shows for the failed download. Verdict: cut the paragraph for a reviewer now. The mend is not a cut: it widens what a reviewer's cookie opens, and that list is Samuel's (`site/lib/reviewer.ts:30-44`), so it goes under "For Samuel's ruling". With his yes, `cookieFromHeader`, `reviewerOf` and `queryMay` are there for a route (`site/lib/reviewer.ts:69`, `:135`, `:145`); `months.csv` carries prices, scarce hours and carbon only; `tables.csv` writes a row of installed capacity named "Storage" (`tables.csv/route.ts:132`, `site/lib/stress.ts:11`) and the dockets' titles, so it stays shut to a reviewer until those are read. One promise of the download is on screen and not in a tip: "each is in the download, with its document", in the third card's note under "How soon?" (`model.ts:366`, drawn at `LoadAnswers.tsx:318`). It is one string that `site/scripts/check-datacenter.mjs:230`, `:243` and `:259` pin: leave it whole until the ruling and list it as open. `site/scripts/check-datacenter-scenarios.mjs:353-354` (a visitor is answered 404) holds either way. `tests/test_session145.py:277` and `tests/test_session235.py:97` are the seller's page, not this one.
- P5: change. Right that three of the five are plain text for a reviewer (`/demand`, `/queues` and `/datacenters` are not in `site/lib/reviewer.ts:32-44`); it is inside a closed tip. Put each of the three in a marked span with its comma and leave "On their pages:" as it is, true of the two links that stay: a reviewer reads "On their pages: how hard the grid works, how clean, and when." No pin found.
- P6: keep. The Region list under it shows the same. No pin found.
- P7: keep. A hover's words. No pin found (`tests/test_session265.py:131` pins the label, which stays).
- P8: keep. Inside a closed tip, and moot for a reviewer while P4 cuts the paragraph. No pin found.
- P9: keep. The note at `LoadHeadline.tsx:47` counts the months. `tests/test_session195.py:137-141` only strips "the worst tenth" before a word check, and holds.
- P10: keep. `page.tsx:265` says it. No pin found.
- P11: drop. The foot stands some 160 items below the lead, and it is where a reader checking a source looks for the method: two words, and a live link for a reviewer.
- P12: change. "Stata do-file" is the start page's own word (`site/lib/start.ts:33`, pinned at `tests/test_session12211_start.py:29`), so only "mirror" goes: "Stata do-file", "Python". Pinned: `tests/test_session190.py:242-243` and `site/scripts/check-datacenter-face.mjs:85-86` change in the same sitting.
- P13: change. `price_years_by_window` is named in no other line of the page (the foot's list at `page.tsx:411` lacks it), so the name stays (rule 5): "Default: the last twelve months (price_years_by_window)." The two conditional tails at `:24` stay. No pin found: the first reader's two files match other words (a docstring and a comment).
- P14: change. For the same reason, with `ercot_4cp_intervals`: "Default: not counted. Counted, a flexible load's cost falls by the transmission charge it avoided at ERCOT's four summer peaks (ercot_4cp_intervals)." The two years stay in the tip at `page.tsx:377`. No pin found.
- P15: change. "Load zones" alone loses why a buyer picks a zone and not a hub: "Load zones: what a load pays". No pin found (`tests/test_session138.py:72` is a comment).
- P16: keep. The names are held (`site/data/datacenter/index.json`: LZ_NORTH is "North load zone"; the six hubs and every CAISO and SPP region have none). Drop the `title` at `LoadForm.tsx:57` with it. One name has brackets of its own ("CPS Energy load zone (San Antonio) (LZ_CPS)"). No pin found; `site/scripts/check-datacenter.mjs:289-290` reads the options' values.
- P17: keep. It does end "?.". No pin found.
- P18: change. The replacement drops "scenario A gives the headline", which says where the headline's GPU figure comes from and is pinned at `tests/test_session138.py:239`, `tests/test_session195.py:153-155` and `site/scripts/check-datacenter-scenarios.mjs:302`. Keep the clause: "Power per GPU, the overhead ratio and a contract are set under Scenarios A and B: scenario A gives the headline." One line where P17 and P18 had two, and no test changes. `tests/test_session296.py:141-142` is the battery's box.
- P19: keep. The wording is a session's, not Samuel's (`page.tsx:124-125` quote him on the amount of text). No pin found. The start page's line (`site/lib/start.ts:19`) changes on its own (start.md, S4).
- P20: keep. A rule on `nav[data-views] [data-view="grids"]` hides it for a reviewer and leaves the JSX that `tests/test_session700.py:121` pins; `site/scripts/check-values.mjs:103` and `site/scripts/check-datacenter.mjs:209-212` read the view in the internal view. The typed address stays open: see "Grid by grid" below.
- P21: keep. The same word stands at `LoadScenarios.tsx:151`, `site/lib/datacenter/finance.ts:64` and in the tip at `page.tsx:323`: change them in the same sitting, or the page keeps two names for one figure. No pin found.
- P22: change. The label is pinned at `tests/test_session265.py:138`, inside the test of the owner's list of 14 October 2026 (the table states only what the tariffs state), and "not a line of a retail tariff" is what keeps this row apart from the tariffs' lines. Keep that part: "Wholesale transmission, all of ERCOT: not a retail tariff line". The test line changes in the same sitting.
- P23: change. "No capacity charge" after "None" says one thing twice; the fact is the market: "None: ERCOT has no capacity market." No pin on this file: `tests/test_session67.py:333` pins other words in `site/lib/batterystack.ts`.
- P24: change. Inside a closed tip. The replacement drops the one naming of `node_basis_summary` outside the fold's keys, and that each figure is a mean of twelve months (`model.ts:240`). From "a site behind": "a site behind a generator's meter is priced at that generator's node. Over the same twelve months the day-ahead price at ERCOT's resource nodes differed from the hub average by USD {p10} per MWh at the 10th percentile, {p50} at the median and {p90} at the 90th, each the mean of the twelve months (node_basis_summary)." No pin found.
- P25: drop. A closed fold costs one line, and its 36 figures are the only ones here with check keys (`page.tsx:315`): the tip's three are their means and carry none.
- P26: change. "What this load avoided" is wrong when A and B are both set flexible and "Your load" is flat: the card reads scenario A's way (`LoadAnswers.tsx:46-50`). While they run alike: "What flexibility avoided in them"; when they differ, as now. Missed beside it: at the default the sentence above ends "Scenario A runs flat, in every hour." (`:75`, drawn at `:81`) straight after "A flat 100 MW load paid"; draw no such line while A and B both run flat. No pin found.
- P27: change. Not a session's cut. The hub's two counts are what the chain of 14 October 2026 had the page read (`tests/test_session265.py:13`, `tests/test_session280.py:3-7`), beside P43's ruling on the same hours: move it under "For Samuel's ruling" with P43. With his yes, `tests/test_session280.py:72-77` changes, `scarcity_hours_by_grid` leaves the foot's list (`page.tsx:411`), and the counts stay in the download (`tables.csv/route.ts:75-82`).
- P28: keep. The third card and the table give both. After it the count of hours stands only at `LoadAnswers.tsx:185`, with no check key (the key is in the sentence cut, `:175`). No pin found: `tests/test_session190.py:242` matches "hour by hour" in the foot's words.
- P29: keep. No pin found.
- P30: keep. The count of waits stays in the sentence above (`LoadAnswers.tsx:310`) and every row in the fold. No pin found.
- P31: keep. "Each site at its own peak" is what ERCOT's term means, and the note and the table keep "simultaneous peak" (`LoadAnswers.tsx:317`, `:320`) for a reader who checks the report. No pin found.
- P32: change. The count is not of open proceedings alone: its own note says "proceedings and orders" (`model.ts:366`). Wording: "Proceedings and orders on large loads". Pinned: `site/scripts/check-datacenter.mjs:239`, `:247` and `:259` read the old label in the page's text and change in the same sitting.
- P33: keep. The cell's note counts the months (`LoadScenarios.tsx:140`). No pin on this line: `tests/test_session12211_dc.py:142` pins the Decisions line in `site/lib/decisions.ts`, which stays.
- P34: change. Printed after "Default 0." (`LoadScenarios.tsx:119`), "No contract by default" says default twice, and the cut drops the one limit an investor needs: a solar or wind contract is not priced. `finance.ts:81`: "No contract. A contracted share of the energy is bought at the contract price in every hour of every year counted, the rest at the market's price. A solar or wind contract, which delivers in its own hours, is not priced here". `:84`: "No contract. The price is the reader's own; no published price is held". Pinned: `site/scripts/test-datacenter-finance.mjs:52` (the words "fully merchant" in both) changes in the same sitting.
- P35: keep. `site/components/decisions/ScenarioBlock.tsx:302` draws the row only when handed `against`. Pinned: `site/scripts/check-datacenter-scenarios.mjs:181` and `:258` (`s.against === "No difference."`) change in the same sitting.
- P36: change. As P25: the fold's megawatts are the only keyed figures of the four peaks (`page.tsx:384`). Keep the fold and give it plain words: "Each summer's four peak intervals, and the flexible load in each". No pin found.
- P37: keep. The chart by year and the "Price years" list both show every year. No pin found.
- P38: keep. Pinned: `site/scripts/check-datacenter-scenarios.mjs:192` (the sentence's first clause) changes in the same sitting. "matter most" passes the word list of `tests/test_session195.py:142`.
- P39: keep. `page.tsx:200` takes none of their figures. Two more names are of the same kind: `clean_energy_hourly` and the demand source's name (`model.ts:305-325` feed only `tables.csv/route.ts:135-159`). Not settled: whether `scripts/page_tables.py`, which walks the page and its imports for the map in `site/data/license_status.json`, still lists the four for `/cost-of-power`; run it after the cut. No pin found on the list.
- P40: change. "Shared with the two downloads" is wrong for this line. `place` (`model.ts:150`) feeds the page alone: `page.tsx:237`, `:244`, `:247`, `:268`, `:363`, `:367`, `:394`, and through `facts.place` (`model.ts:246`) the scenario table's head, its row "What differs" and the sentence under it (`LoadScenarios.tsx:183`, `:186`, `:190`). The downloads write their own words (`months.csv/route.ts:36`, `tables.csv/route.ts:47`). Two more literals of the same words are separate: `model.ts:347` (the scarce section's sentence, card and tip, `LoadAnswers.tsx:80`, `:86`, `:128`, and a note at `tables.csv/route.ts:61`) and `model.ts:262` (scenario B's site, and `tables.csv/route.ts:108`). Reword all three, or the first sentence and the second section name the place two ways. Wording as proposed, for a zone with a name. Pinned, all changing in the same sitting: `site/scripts/check-datacenter-face.mjs:77`; `site/scripts/check-datacenter-scenarios.mjs:190`, `:224`, `:276`, `:441`, `:451`, `:460`. The chart's title (`page.tsx:264`) keeps the code.
- P41: drop from the cuts. The table's name is in the owner's chain prompt of 12 October 2026 (`page.tsx:44-46`): a question for Samuel, as the first reader has it. Pinned if he rules: `tests/test_session138.py:263`.
- P42: drop from the cuts, the same. The owner's list of 14 October 2026 (`page.tsx:422-425`). Pinned: `tests/test_session236.py:283`, `tests/test_session265.py:129-131`, `site/scripts/check-datacenter-scenarios.mjs:423`.
- P43: drop from the cuts, the same. The owner's ruling of 12 October 2026 (`LoadAnswers.tsx:11-13`). Pinned: `tests/test_session236.py:104`, `:112-113`, `:138-139`, `:150`; `site/scripts/check-datacenter-scenarios.mjs:406`.
- P44: drop from the cuts, the same. The owner's rulings of 15 October 2026 (`site/components/tool/ToolPage.tsx:9`, `:26-28`). The list of uses misses `LoadAnswers.tsx:154` and `:261`, and `page.tsx:367` and `:394`. `tests/test_session296.py:207` pins the component; its other pins were not searched.
- P45: drop from the cuts, the same. The owner's list of 14 October 2026 (`site/lib/datacenter/finance.ts:73-74`). Pinned: `tests/test_session265.py:147`.

On the section "Batteries, storage, games, held grids, seller": every line it names was opened, and each claim is right. Added to it:

- "Grid by grid", reach. A reviewer reaches it two ways: the tab on this page (`page.tsx:111`; its address is `/cost-of-power?view=grids`, `site/lib/datacenter.ts:74`; `/cost-of-power` is on the list, `site/lib/reviewer.ts:35`, the query names no grid, `:69-73`, so `site/components/SiteLink.tsx:51` draws a link), and the typed address (`site/proxy.ts:120`). P20 hides the tab only. Shutting the typed address is a rule in the proxy, and Samuel's to ask for.
- "Grid by grid", held grids. By the code, no row and no figure of a held grid is drawn there, for a reviewer or anyone. Its three reads name no grid (`GridsView.tsx:60`); the three tables are held by grid for ISO-NE, MISO and NYISO (`site/data/license_status.json:163-189`, `:1241-1270`); a read of such a table with no grid named loses those grids' rows before the page has them (`site/lib/supabase.ts:50-57`, `:277-280`; `site/lib/license.ts:152-161`). So the ranking (columns "ISO", "Hub", "Load-weighted, USD/MWh", "Simple mean", "Shape premium", "Hours held", `GridsView.tsx:148`), the hours of the day (`:185`), the cost against carbon (`:203`) and the calculator's table (`:224`) hold ERCOT, CAISO and SPP alone, and the held grids' names at `:27-29` are never drawn. PJM is not in the view's names (`:24-31`) and is no publisher of the three tables. Not settled: no row of the live set was read, and `site/components/Num.tsx` was not opened.
- "How soon?", the closed fold's third table, "Elsewhere in Texas, outside ERCOT's grid or across several grids" (`LoadAnswers.tsx:260`, columns at `:244`). It lists every row of `large_load_public` whose state names Texas and whose grid is not ERCOT (`site/lib/datacenter/statements.ts:83-90`; all rows are read at `page.tsx:196`); a row's grid may be MISO, PJM, "more than one" or none (`site/lib/largeloadpublic.ts:41`), and nothing here leaves a held grid's row out for a reviewer. The column is "Figure" (megawatts, or a wait). The table is public (`site/data/license_status.json:3917-3918`) and each figure is a public document's, not an operator's price. Not settled: whether such a row is held; the rows were not read.
- The download "The other tables, CSV" would hand a reviewer a row named "Storage" (P4 above). Today it answers 404, so nothing of it is seen.
- "Method note" (items 5 and 169) opens `/data/methods/datacenter_cost` for a reviewer: `/data/methods` is listed (`site/lib/reviewer.ts:41`) and `NEVER` does not name this note. `docs/methods/datacenter_cost.md` names NYISO, ISO-NE and MISO with dates and counts of rows (`:37`, `:59-64`, `:68`, `:104-126`), "seller" at `:211` and `:764`, and "storage" at `:412`. Searched, not read whole: whether a held grid's price stands in it is not settled.
- The foot's three downloads (items 166 to 168) do open for a reviewer: static files under `site/public/datacenter/`, which the proxy leaves alone (`site/proxy.ts:50`, `:146-148`). A search of the folder's four files for batter, storage, seller and the four held grids' names found none.
- The page's data, not its screen: `LoadForm` is a client component handed `INDEX.blank` (`page.tsx:217`), which carries the region names of MISO, NYISO and ISO-NE from `site/data/datacenter/index.json`. Names, no figure, never drawn.

Lines of the first reader found wrong:

- P40, "the string is shared with the two downloads": it is not (P40 above).
- The pins named for P2, P4, P13, P23, P28 and P33 are false matches: another page's file, or other words in the same file (each bullet above says which). The pin named for P18 at `tests/test_session296.py` is the battery's box.
- "After ten seconds", "two downloads lead nowhere": three, with the one inside the delivery tip (`page.tsx:456`).

### After the challenge

- Kept 22 (P1, P2, P3, P6, P7, P8, P9, P10, P16, P17, P19, P20, P21, P28, P29, P30, P31, P33, P35, P37, P38, P39). Changed 16 (P4, P5, P12, P13, P14, P15, P18, P22, P23, P24, P26, P27, P32, P34, P36, P40). Dropped 7 (P11, P25; P41 to P45 stay questions for Samuel, and P27 and P4's mend join them).
- On screen after the kept and changed cuts: 155 of 171. P1 takes 1, P2 1, P4 4, P6 3, P10 1, P17 2, P20 1, P35 1, P37 2. P11's 1, P25's 1 and P36's 1 stay, and P27's 8 wait for Samuel. With his yes on P27 and P43: 140.
- Tests and scripts that change in the same sitting: `tests/test_session190.py:239` and `tests/test_session194.py:541` (P1); `tests/test_session190.py:242-243` and `site/scripts/check-datacenter-face.mjs:85-86` (P12); `tests/test_session265.py:138` (P22); `site/scripts/check-datacenter.mjs:239`, `:247`, `:259` (P32); `site/scripts/test-datacenter-finance.mjs:52` (P34); `site/scripts/check-datacenter-scenarios.mjs:181`, `:258` (P35) and `:192` (P38); `site/scripts/check-datacenter-face.mjs:77` and `site/scripts/check-datacenter-scenarios.mjs:190`, `:224`, `:276`, `:441`, `:451`, `:460` (P40). P18 as changed needs none.

### This page's three cuts that matter most

- site/app/cost-of-power/page.tsx:329-332: "Every month, CSV" and "The other tables, CSV" -> the paragraph hidden for a reviewer, by a mark and a rule beside `site/app/globals.css:81-90` (both answer a reviewer 404: the routes ask for the internal cookie alone; opening them is Samuel's to rule)
- site/app/cost-of-power/model.ts:150, with :262 and :347: "LZ_NORTH in ERCOT" -> "the North load zone (LZ_NORTH) in ERCOT" (a settlement code in the first sentence a reviewer reads; three literals, or the page names the place two ways)
- site/app/cost-of-power/page.tsx:111: "Grid by grid" -> hidden for a reviewer, `html[data-reviewer] nav[data-views] [data-view="grids"] { display: none; }` (a third view beside "All grids" that opens the page's older form, with other words and the older model's own figures)
