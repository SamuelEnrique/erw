# 58. One research card (`/research/card/gas_sets_price`): labels, buttons and messages

Part of [the new words for every page](../review-2026-12-25-words.md), chain 1007, 25 December 2026. Internal.

A visitor asks: How often does wholesale power in Texas cost less than the gas to make it?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 58.1 | **Title** | (nothing) | One study, with its chart and its data | |
| 58.2 | **Under the title** | (nothing) | In 40.9 percent of the hours of 2025, wholesale power in Texas sold for less than the gas a power plant would burn to make it, by our estimate. | |
| 58.3 | **Try first** | (nothing) | Follow the Texas bars from year to year, then press Table to read the exact numbers behind them. | |
| 58.4 | over the study | Research | All findings and studies | |
| 58.5 | over the headline, on the other studies' pages (new: today there is nothing) | (nothing) | A study by ERW: one chart, its numbers and how they were worked out. | |
| 58.6 | over the chart | Shown as | Draw it as | |
| 58.7 | over the chart | Paired bars | Bars side by side | |
| 58.8 | over the chart | Small multiples | One small chart each | |
| 58.9 | under the study | Downloads: data (CSV), Python, Stata do-file | Download: the numbers (CSV), the Python code, the Stata code | |
| 58.10 | under the study, after its source | Computed {day}. | Worked out on {day}. | |
| 58.11 | Message, when the study leaves out the Mid-Atlantic | PJM: licensed source needed | Mid-Atlantic to Illinois (PJM): we need a license | |
| 58.12 | Message, when the study leaves out the Midwest | MISO: paused while terms are reviewed | Midwest to Louisiana (MISO): not shown while we review MISO's terms | |
| 58.13 | Message, when a study has no file of one kind | Stata do-file: not held | Stata code: none for this study | |
| 58.14 | Message, when a study has no files at all | Downloads: data (CSV), Python and Stata do-file: not held. | This study has no files to download. Its numbers are in the table under the chart. | |
| 58.15 | Message, when the year in the chart is not over | (nothing) | This year so far | |

**Kept as they are:** Lines; Method.

**Defined on this page, on pointing at the word:**

- heat rate: the fuel a plant burns to make one megawatt-hour
- Henry Hub: the Louisiana pipeline junction whose gas price the country quotes
- MMBtu: one million British thermal units, the unit gas is priced in
- real-time price: the price set minutes before the power is used
- wholesale price: what power costs before a utility delivers it, not what a home pays
- hub: a group of points whose average price stands for an area
- ERCOT: Electric Reliability Council of Texas, the grid operator for most of Texas
- CAISO: California Independent System Operator, the grid operator for most of California
- SPP: Southwest Power Pool, the grid operator from North Dakota to the Texas Panhandle
- EIA: U.S. Energy Information Administration, the federal government's energy statistics office
- we need a license: the publisher's permission is needed before we can show this figure
- CSV: a plain table file that any spreadsheet can open
- Python: a programming language; the file repeats our calculation
- Stata: a statistics program many economists use; the file repeats our calculation

**Where the figure comes from:**

- 40.9, 2025, from `site/data/findings/gas_sets_price.json`. An estimate: it takes a plant that burns 7 MMBtu of gas for each megawatt-hour, and gas at the month's average Henry Hub price. A thriftier plant (6.5) gives 35.3 percent, a thirstier one (8.0) 52.8.

**To know:**

- The headline, the sentence under it and the caption are Samuel's and stay. The new title is a small line over the headline and the first words of the browser tab, not a new headline.
- The line is this study's own. The page serves every study, so each needs one such sentence or the general one given under 'controls'.
- Under the chart the study's own data note still says 'placeholders', 'held' and the codes of the hubs (HB_HUBAVG). It is written by the code that makes the study, and is Samuel's to change.
- The fresh reader doubted the study's 'barely moved': 2021 stands at 52 percent and 2024 at 33. The new line gives one year and claims no trend.

**What its last readers took it for:**

- The venture partner, who would click: It shows how often, year by year, electricity in Texas was so cheap that a gas plant would have lost money running, and it hands me the figures and the code to check that.
- The graduate student, who would click: It lays out one piece of research, on how often electricity in Texas was cheaper than the fuel needed to generate it, and hands me the figures and the working so I can check it.
- The grid engineer, who would click: It counts how often, year by year, the spot price of power in Texas and a few other US grids fell below a gas plant's fuel cost, which my trade calls a negative spark spread, and hands over the figures and code so others can check it.
