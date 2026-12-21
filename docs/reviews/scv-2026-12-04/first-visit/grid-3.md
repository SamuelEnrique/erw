# First visit: /grid, view 3 (Clean)

Views in order: Network, Mix, Clean, Gravity (`site/lib/gridtool.ts:32-34`). The source lists four tabs, not five: Ask, once the fifth view, is a panel beside every tab since session 299 (`site/lib/gridtool.ts:36`, `site/app/grid/page.tsx:147-157`). Files read: `site/app/grid/page.tsx`, `site/lib/gridtool.ts`, `site/components/grid/YourGrid.tsx` (Clean, GridCleanParts, Chip), `site/components/grid/Emissions.tsx`, `site/components/grid/MixView.tsx` (Controls, MixClean), `site/components/mix/views.tsx` (Chips, Block, Table, CleanView), `site/components/mix/Charts.tsx`, `site/components/CaisoBreakNote.tsx`, `site/components/Cite.tsx`, `site/components/Section.tsx`, `site/lib/tiers.ts`, `site/lib/clean.ts`, `site/lib/mixpage.ts`, `site/lib/mixdata.ts`, `site/lib/license.ts`, `site/lib/reviewer.ts`, `site/components/SiteLink.tsx` (the last six by search or in part); one picture, `brand-read/grid-mix-1280.png` (it shows the Mix tab; used for the grid chooser and the header's held tables). The network picture was not opened: it is another view.

Gating found:
- None of the three parts of this view tests for the internal view.
- A reviewer may not open PJM, MISO, NYISO or ISO-NE (`site/lib/reviewer.ts:48`, `:52`); the chooser in the picture draws ERCOT, CAISO, SPP and US48.
- For a reviewer a link to a page off the reviewer list is drawn as plain text, with no tip (`site/components/SiteLink.tsx:47`). `/data/standard` and `/data/faults` are off the list (`reviewer.ts:40-41`); the method notes under `/data/methods` are on it.
- The one hold inside the view is by license: `site/components/mix/views.tsx:227` (a held grid's cells of `clean_energy_summary` read "license needed"; the picture's header names ISO-NE, MISO and NYISO).
- `carbon_intensity_hourly` and `carbon_intensity_monthly` are public, so part B draws all seven grids, the four a reviewer may not open among them.
- The view is three older pages stacked: a grid page's "How clean" (A), the old `/emissions` page (B), the old `/mix/clean` page (C).

## What a reviewer sees, in order

Part A, `site/components/grid/YourGrid.tsx` (drawn only with a grid chosen: not on the Lower 48, where the page opens; `site/app/grid/page.tsx:132`). On CAISO one more note comes first: item 14's sentence, `YourGrid.tsx:467`.

1. Heading "How clean". `YourGrid.tsx:468`
2. Chip "derived", a grey boxed word. In source a link to `/data/standard` with the tip "Computed by the ERW from other tables; method in the methods pages"; for a reviewer plain text with no tip (`SiteLink.tsx:47`). `YourGrid.tsx:468` (Chip, `:39-46`; `site/lib/tiers.ts:5`, `:11`)
3. "The latest hour EIA has estimated (local time)". `YourGrid.tsx:234`
4. The large figure. `YourGrid.tsx:235`
5. "kg of CO2 per MWh generated here, an average over all the power made". `YourGrid.tsx:236`
6. A second figure and "kg CO2 per MWh used here (imports counted at EIA's estimate)". `YourGrid.tsx:237`
7. Line chart, 24 hours, one line "Of generation", unit "kg CO2/MWh". `YourGrid.tsx:240-241`
8. Source line: "Source: ERW table carbon_intensity_hourly (source report ...). EIA's hourly CO2 estimates over EIA's net generation and demand, the latest 24 hours." `YourGrid.tsx:244` (`site/components/Cite.tsx:22-54`; the table name is a link only when `/data` is open)
9. "Monthly since 2018: (figure) in (month), (figure) in (month) (kg CO2 per MWh generated; months with a missing day are left out)". `YourGrid.tsx:248-249`
10. Line chart "Of generation, monthly". `YourGrid.tsx:251`
11. Where months are left out: "Left out of this line, though the table still holds them: (months). Each rests on hours that did not happen or, in California from October 2019 to July 2020, on a file with no hydro in it:" and "known data faults" (a link to `/data/faults` in source; plain words for a reviewer). `YourGrid.tsx:254-256`
12. Source line for `carbon_intensity_monthly`. `YourGrid.tsx:259`
13. "Carbon intensity is the CO2 released per MWh of electricity: lower is cleaner." and [control] "Method". `YourGrid.tsx:262`

Part B, `site/components/grid/Emissions.tsx` (every grid and the Lower 48).

14. Boxed note: "California's carbon intensity of generation is EIA's CO2 over EIA's generation before (day) and over CAISO's own generation from that date, joined there and not blended:" and [control] "the method note". `Emissions.tsx:126` (`site/components/CaisoBreakNote.tsx:19`, `:25`)
15. "How much CO2 each ISO's power carries, from EIA's hourly CO2 estimates for EIA-930." and [control] "Method". `Emissions.tsx:128`
16. Heading "Carbon intensity, each ISO's latest hour, ranked". `Emissions.tsx:131`
17. Chip "derived" (as item 2: plain text for a reviewer). `Emissions.tsx:131` (`:39-45`)
18. Column head "ISO, lowest first". `Emissions.tsx:141`
19. Column head "Latest hour (start, UTC)". `Emissions.tsx:142`
20. Column head "Of generation, kg CO2/MWh". `Emissions.tsx:143`
21. Column head "Of demand, kg CO2/MWh". `Emissions.tsx:144`
22. Seven rows: rank, grid, hour, two figures; the grid in view in bold. `Emissions.tsx:148-157`
23. Footnote of about 110 words, "Of generation: the CO2 EIA estimates for the power made in the ISO ... so the latest hour is not the current one." `Emissions.tsx:161-163`
24. Source line with "Derived from eia930_all_emissions (EIA's CO2 estimates) over the Demand and Net generation columns of the same EIA workbooks". `Emissions.tsx:167`
25. Heading "The last 24 hours". `Emissions.tsx:170`
26. Chip "derived" (as item 2). `Emissions.tsx:170`
27. Line chart, seven lines, unit "kg CO2/MWh". `Emissions.tsx:173`
28. Column heads "ISO", "Latest hour, kg CO2/MWh", "Lowest of the 24 hours", "Highest of the 24 hours". `Emissions.tsx:180-183`
29. Seven rows; each figure has a dotted underline and a help cursor, and its hover tip names the table, entity and hour. It looks like a link and is not one. `Emissions.tsx:99`, `:187-194`
30. "The hour beside each figure is its hour start, UTC. Hover a figure for its table, entity and hour." `Emissions.tsx:197`
31. Source line with "Intensity of generation, hourly, the 24 hours to (hour) (hour start)". `Emissions.tsx:203`
32. Heading "Monthly since 2018". `Emissions.tsx:206`
33. Chip "derived" (as item 2). `Emissions.tsx:206`
34. Line chart, seven lines, monthly. `Emissions.tsx:58`
35. One line of figures per grid: "(grid): (figure) (month) to (figure) (month)". `Emissions.tsx:59-72`
36. "Intensity of generation, kg CO2/MWh: each month's CO2 over its net generation, for UTC months whose every day is complete; a month with a missing day is left out, so a line can have gaps. The first and the latest complete month per ISO are given in figures." `Emissions.tsx:74-76`
37. Where months are left out, a boxed note of about 90 words plus a list of months per grid: "Left out of this chart: (n) months the table still holds. ..." with "Known data faults" (plain words for a reviewer) and [control] "the rule". `Emissions.tsx:80-90`
38. Source line with "Derived from eia930_all_emissions over the Demand and Net generation columns of the same EIA workbooks, from 2018-07, when EIA's CO2 estimates start". `Emissions.tsx:212`

Part C, a white boxed panel, `site/components/grid/MixView.tsx:173-184` and `site/components/mix/views.tsx:218-277`.

39. Heading "How clean, and when". `MixView.tsx:177`
40. [control] "Method, sources and gaps". `MixView.tsx:178`
41. [control] "Select grids": seven chips, up to four on, PJM, MISO, NYISO and ISO-NE among them (plain `next/link`, so live for a reviewer); tips "Up to 4 grids at once: take one off first." and "The last grid stays." `MixView.tsx:46-47` (`views.tsx:33`)
42. [control] "Year": one chip per year. `MixView.tsx:64`
43. Heading "Carbon-free share of generation, by year". `views.tsx:231`
44. Bar chart, unit "% of generation". `views.tsx:232-233`
45. Table heads "Grid", "Carbon-free share, (year)", "For a flat load", "Hours at least 50% carbon-free", "At least 75%", "At least 90%", "Months held". `views.tsx:234`
46. Heading "(Grid): an annual clean purchase against the hours, (year)". `views.tsx:246`
47. Table heads "Purchase, share of annual load", then per shape "(the grid's own carbon-free mix, the grid's solar, the grid's wind): energy met in its own hour" and "Hours met in full". `views.tsx:247` (`site/lib/clean.ts:12`)
48. Heading "(Grid): the cleanest hours of the average day, (year)". `views.tsx:250`
49. Heat map, months by hours, unit "% carbon-free". `views.tsx:251-252`
50. Table heads "Month", "The four cleanest hours", "Share in the cleanest hour", "Share in the dirtiest hour", "The month's share". `views.tsx:253`
51. Heading "(Grid): moving a flat load into the cleanest hours". `views.tsx:257`
52. Table heads "Year", "Flat load, kg CO2/MWh", "(n)% moved: carbon", "Days", "Flat load, USD/MWh", "(n)% moved: cost", "Days priced". `views.tsx:258`
53. Heading "The seven grids, (year)". `views.tsx:267`
54. Table heads "Grid", "Months held", "Carbon-free share", "Hours at least half carbon-free", "100% purchase: energy met in its hour", "20% moved: carbon", "20% moved: cost". `views.tsx:268`
55. Placeholders in cells and blocks: "license needed" (dotted, reason on hover) `views.tsx:228`, `:235`, `:241`; "not held yet", "licensed source needed", "paused while terms are reviewed" `views.tsx:261`, `:273`.

Under every tab and not counted here: the fold "Decisions on this page (the owner's rulings of 18 October 2026, session 299)" (`site/app/grid/page.tsx:77-86`) and the Ask panel (`page.tsx:147-157`).

## After ten seconds

- With a grid chosen: one large CO2 figure for that grid and a 24 hour line. That much is clear. What "carbon intensity" means is said only at the bottom of the block (item 13).
- On the Lower 48, where the page opens, part A is not drawn: the first thing read is a boxed caveat about California (item 14), then a ranked table of seven "ISOs". Unclear who the page is for and what the point is.
- What the page wants done first: unclear. The only real controls, "Select grids" and "Year" (items 41, 42), sit two screens down inside part C; nothing above them can be changed.

## Cuts

| id | file:line | current string | fault | replacement |
|---|---|---|---|---|
| G3-1 | `site/components/grid/Emissions.tsx:126` | "California's carbon intensity of generation is EIA's CO2 over EIA's generation before ..." | repeat (CAISO draws it twice, `YourGrid.tsx:467`); on every other grid it is the first line and is about California | cut here; keep `YourGrid.tsx:467` for CAISO |
| G3-2 | `site/components/grid/Emissions.tsx:128` | "How much CO2 each ISO's power carries, from EIA's hourly CO2 estimates for EIA-930." | repeat of the page lead (`site/app/grid/page.tsx:70`) | cut the sentence; keep the link as "Method" at the end of the footnote, `:163` |
| G3-3 | `site/components/grid/Emissions.tsx:131` | "Carbon intensity, each ISO's latest hour, ranked" | jargon (ISO; the page says grid everywhere else) | "CO2 per MWh: the seven grids, latest hour, lowest first" |
| G3-4 | `site/components/grid/Emissions.tsx:141` | "ISO, lowest first" | jargon, repeat of the heading | "Grid" (also `:180` "ISO" to "Grid") |
| G3-5 | `site/components/grid/Emissions.tsx:143`, `:144` | "Of generation, kg CO2/MWh"; "Of demand, kg CO2/MWh" | jargon; part A says "generated here" and "used here" | "Power made here, kg CO2/MWh"; "Power used here, kg CO2/MWh" |
| G3-6 | `site/components/grid/Emissions.tsx:161-163` | "Of generation: the CO2 EIA estimates for the power made in the ISO (each fuel's generation in the hour times one emission factor ..." | too long (about 110 words) | "Made here: EIA's CO2 estimate for the grid's own plants, over its generation. Used here: imports added and exports taken out, over demand. Both are averages for the hour, not the CO2 of one added MWh. EIA publishes a day or more late, so the latest hour is not the current one." |
| G3-7 | `site/components/grid/Emissions.tsx:131`, `:170`, `:206`; `site/components/grid/YourGrid.tsx:468` | "derived" (the chip, four times) | not a control, leads nowhere: for a reviewer a grey boxed word with no link and no tip (`/data/standard` is off the reviewer list); repeat | cut the four `aside` props |
| G3-7b | `site/components/grid/YourGrid.tsx:255-256`; `site/components/grid/Emissions.tsx:89` | ": known data faults."; "Known data faults;" | leads nowhere: plain words for a reviewer (`/data/faults` is off the reviewer list) | cut the words and the colon before them, or open `/data/faults` to reviewers (a ruling) |
| G3-8 | `site/components/grid/Emissions.tsx:181`, `:190` | "Latest hour, kg CO2/MWh" (column) | repeat of the column at `:143`, one table above | cut the column, if the value check does not need its keys (panel `grid_clean24_`, `:175`) |
| G3-9 | `site/components/grid/Emissions.tsx:197` | "The hour beside each figure is its hour start, UTC. Hover a figure for its table, entity and hour." | jargon (entity), filler; no hover on a phone | "Hours are UTC, hour start." |
| G3-10 | `site/components/grid/Emissions.tsx:99` | the dotted underline and help cursor on each figure | not a control (reads as a link, goes nowhere) | drop `border-b border-dotted border-muted cursor-help`; keep the tip |
| G3-11 | `site/components/grid/Emissions.tsx:170`, `:206` | "The last 24 hours"; "Monthly since 2018" | repeat: the same two titles as part A's chart and line (`YourGrid.tsx:241`, `:248`) with nothing saying these are all seven grids | "The last 24 hours, the seven grids"; "Monthly since 2018, the seven grids" |
| G3-12 | `site/components/grid/Emissions.tsx:74-76` | "Intensity of generation, kg CO2/MWh: each month's CO2 over its net generation, for UTC months whose every day is complete; ..." | too long, jargon | "kg CO2 per MWh generated. A month with a missing day is left out, so a line can have gaps." |
| G3-13 | `site/components/grid/Emissions.tsx:80-90` | "Left out of this chart: (n) months the table still holds. ... Nothing is corrected or filled: the months are not drawn." | too long (about 90 words and a month list per grid); repeat of `YourGrid.tsx:254-256` | "Left out: (n) months that rest on faulty source hours. Known data faults." (keep the one link) |
| G3-14 | `site/components/grid/Emissions.tsx:167`, `:212` | "Derived from eia930_all_emissions (EIA's CO2 estimates) over the Demand and Net generation columns of the same EIA workbooks" | jargon, repeat (twice) | "EIA's CO2 estimates over EIA's demand and net generation" (at `:212` add ", from July 2018") |
| G3-15 | `site/components/grid/YourGrid.tsx:236` | "kg of CO2 per MWh generated here, an average over all the power made" | too long | "kg CO2 per MWh generated here" |
| G3-16 | `site/components/grid/YourGrid.tsx:262` | "Carbon intensity is the CO2 released per MWh of electricity: lower is cleaner." | the one plain definition, placed last | move above `:234`, unchanged |
| G3-17 | `site/components/grid/MixView.tsx:177` | "How clean, and when" | repeat of "How clean" (`YourGrid.tsx:468`) for a different measure | "Carbon-free share, by year and by hour" |
| G3-18 | `site/components/grid/MixView.tsx:46-47` | "Select grids" chips PJM, MISO, NYISO, ISO-NE | leads nowhere: the address names a grid `reviewer.ts:52-58` refuses, and three of them only add blocks that read "license needed" (`views.tsx:235`, `:241`). The same fault as first-visit G2-16, which names the other branch (`MixView.tsx:49-50`) | draw only the grids the tool's chooser draws |
| G3-19 | `site/components/mix/views.tsx:234` | "For a flat load" | jargon | "For a round-the-clock load" |
| G3-20 | `site/components/mix/views.tsx:246`, `:247` | "an annual clean purchase against the hours"; "Purchase, share of annual load"; "energy met in its own hour"; "Hours met in full" | jargon | "clean power bought by the year, matched hour by hour"; "Bought, share of the year's use"; "matched in the same hour"; "Hours fully matched" |
| G3-21 | `site/components/mix/views.tsx:257`, `:258` | "moving a flat load into the cleanest hours"; "Flat load, kg CO2/MWh"; "(n)% moved: carbon"; "Days"; "Days priced" | jargon | "shifting use into the cleanest hours"; "Steady use, kg CO2/MWh"; "(n)% shifted: CO2"; "Days counted"; "Days with a price" |
| G3-22 | `site/components/mix/views.tsx:268` | "100% purchase: energy met in its hour"; "20% moved: carbon"; "20% moved: cost" | jargon | "Bought 100%: matched in the same hour"; "20% shifted: CO2"; "20% shifted: cost" |

Two things for a ruling, read from source and not seen in a browser:

- The table "The seven grids" (`views.tsx:269-273`) does not make the `held(g)` test that the first table and the blocks of the same view make (`:235`, `:241`). The page files it reads carry a carbon-free share for ISO-NE, MISO and NYISO (`site/data/clean/isone.json`, `miso.json`, `nyiso.json`: the key is present and not null; no value was read out). `site/data/license_status.json` holds `clean_energy_summary` for ISO-NE, MISO and NYISO from 2026-10-21. So the grids that read "license needed" at the top of part C are drawn in figures at its foot, on every grid's Clean tab, whichever grids are chosen. Fix: the same test in `:269` (six `<LW />` cells for a held grid, as `:235`).
- Part B names PJM, MISO, NYISO and ISO-NE with figures in two tables and two charts (`Emissions.tsx:29-37`, `:148-157`, `:187-194`, `:60-71`). Their carbon tables are public, but a reviewer may not open those four grids. Either this is meant (public EIA data) or the rows of the four should not be drawn for a reviewer.

## Batteries, storage, games

- No battery, storage or game word, menu item or link is drawn by this view's three parts.
- One trace, not a word: NYISO's line in the two seven-grid charts takes the storage colour token, `var(--color-fuel-storage)` (`site/components/grid/Emissions.tsx:34`). No legend names it storage.
- The Ask panel beside the view and the header's table list are another agent's (hostile-read G3 covers the stored battery question).

## Count

- Before: 55 (items 1 to 55, one grid in view; 56 on CAISO; 42 on the Lower 48, which has no part A).
- After: 49 (G3-1, G3-2 and the four chips of G3-7 go; the other cuts shorten or reword, and remove one table column and two dead link phrases).
- Controls a reviewer can use, before and after: 8 (the links "Method" twice, "the method note", "the rule", "Method, sources and gaps", the table names in the source lines, and the "Select grids" and "Year" chips); the chips of four grids go with G3-18.

## Already found elsewhere, not repeated

Hostile-read G6 (the cite's denominator at `YourGrid.tsx:244` on CAISO), G15 (the lead's "now", `page.tsx:70`), G3 (the stored battery question in Ask) and A4 (SPP's missing days in `carbon_intensity_hourly`); brand-read's row for `/grid?view=clean` (its counts of type and colour faults).
