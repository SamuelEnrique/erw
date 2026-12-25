# 45. The project map: queues (`/map?tab=queues`): labels, buttons and messages

Part of [the new words for every page](../review-2026-12-25-words.md), chain 1007, 25 December 2026. Internal.

A visitor asks: What became of the requests to join one grid, year by year?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 45.1 | **Title** | The interconnection queues | Requests to join one grid, year by year | |
| 45.2 | **Under the title** | Each ISO's queue by the year a position entered it: how many entered, how many reached operation, how many were withdrawn or still wait, and how long the ones that reached operation took. Each ISO's own status words, as the method states them. Method. | Of the requests made in 2021 to connect a power plant or battery to California's grid, more than two in three had dropped out by December 2026, 101 were still waiting, and two had been built. | |
| 45.3 | **Try first** | (nothing) | Look at the first chart: the gap between its two lines is every request that has not led to a running plant. | |
| 45.4 | above the charts | Queue | Grid operator | |
| 45.5 | those buttons | CAISO, ERCOT, NYISO, MISO, SPP, ISO-NE | California (CAISO), Texas (ERCOT), Central plains (SPP), and so on | |
| 45.6 | under the buttons, for California | CAISO's public queue report lists only a few of the requests that entered in 2023 and none that entered later | California's public list shows few requests made after 2021 and none after 2023. | |
| 45.7 | under the buttons, for Texas | ERCOT's report lists active and completed positions only, so no withdrawn count and no withdrawal rate are held. | Texas's list leaves out requests that dropped out, so that column is empty. | |
| 45.8 | under the buttons, for Texas | Its "Operating" is the positions ERCOT approved to synchronize, by the day its report gives | Here 'running' means cleared to connect; some are not yet selling power. | |
| 45.9 | under the buttons, for the central plains | SPP's wait reads its Commercial Operation Date, which its queue fills for active and withdrawn positions too | The wait may end on the planned start date, not the real one. | |
| 45.10 | under the buttons, for the Midwest and New England | MISO's queue holds no in-service date, so no wait is held. | Its list gives no starting dates, so no wait can be worked out. | |
| 45.11 | the first chart | Entered and reached operation | Requests made, and those now running, by year of request | |
| 45.12 | the first chart | Entered; Operating | Requests; Running | |
| 45.13 | the first chart | positions | requests | |
| 45.14 | the first chart, on a point | {year}: {count} entered, {count} operating | {year}: {count} requests, {count} running | |
| 45.15 | under the first chart | {label}: positions by the year they entered the queue, and how many of them reached operation. | The same figures stand in the table below. | |
| 45.16 | the second chart | Withdrawn, share of entered | Dropped out, percent of that year's requests | |
| 45.17 | under the second chart | (nothing) | We have no record of why a request dropped out. | |
| 45.18 | under the second chart | withdrawal_rate by entry year, the positions withdrawn over the positions entered (a recent year's share is not final). | Recent years are not final: many of those requests are still waiting. | |
| 45.19 | the third chart | Median wait, entry to operation | Median years from request to running | |
| 45.20 | under the third chart | wait_years_median by entry year, over the year's positions that reached operation (the column "Waits counted" below says how many). | Only what already runs is counted, so recent years show only the fastest. | |
| 45.21 | the table | Every entry year | Every year as a table | |
| 45.22 | beside that heading | Every figure is a row of {QUEUE_TABLE} as the live set holds it | ERW counts these from the grid operator's own public list. | |
| 45.23 | the table | Entry year; Entered; Operating; Withdrawn; Still waiting | Year of request; Requests; Running; Dropped out; Still waiting | |
| 45.24 | the table | Status not stated; Withdrawn, share of entered; Median wait, years | Not known; Dropped out, percent; Median years from request to running | |
| 45.25 | the table | Waits counted; MW entered | Requests that median counts; MW asked for | |
| 45.26 | on the last of those | (nothing) | MW here: the most each plant could put out, not its average. | |
| 45.27 | under the table | A position with no queue date is in no year (the table's header counts them). A recent year's positions have had less time to reach operation or to be withdrawn: its shares are not final. | A request with no date on the list is in no year. | |
| 45.28 | the source line at the foot | Derived by the ERW from the six ISOs' queue tables | Counted by ERW from each grid operator's own list | |
| 45.29 | Message: the grid operator's list may not be shown | {label}'s queue is held: {LICENSE_NEEDED}. Its figures are not shown. | {Place}'s own list is not shown without its publisher's permission. Berkeley Lab's yearly count for {place} is free to see, on the page of the whole country. | |
| 45.30 | Message: the figures could not be read | The table could not be read, so no number is shown{read && !read.ok ? `: ${read.reason}` : ""}. | These figures did not load. Reload the page in a minute. | |
| 45.31 | Message: no year has a figure for the grid chosen | No year is held for {label}. | We have no figure for {place} yet. Pick another grid operator. | |
| 45.32 | Message: a cell the grid operator's list cannot fill | not held | not published | |

**Defined on this page, on pointing at the word:**

- interconnection queue: projects that asked to connect and still wait, neither running nor dropped out
- request: an application to connect a plant or battery; one plant may have several
- dropped out (withdrawn): taken off the list by its developer, or struck off by the grid operator
- running (operating): built and at work, by the grid operator's own list
- still waiting: on the list, neither running nor dropped out; some are on hold
- developer: a company that finds sites, builds on them, and often sells them on
- megawatt (MW): one million watts; while it flows, enough for about eight hundred US homes
- median: the middle value, with half of the others above it and half below
- grid operator: whoever runs a region's high-voltage grid; in seven regions, also its market
- CAISO: California Independent System Operator, the grid operator for most of California
- ERCOT: Electric Reliability Council of Texas, the grid operator for most of Texas
- SPP: Southwest Power Pool, the grid operator from North Dakota to the Texas Panhandle
- MISO: Midcontinent Independent System Operator, the grid operator from Minnesota to Louisiana
- NYISO: New York Independent System Operator, the grid operator for New York State
- ISO-NE: ISO New England, the grid operator for the six New England states
- not shown without its publisher's permission: its publisher must agree in writing before we show it, and has not yet

**Where the figure comes from:**

- 101, December 2026, from `site/data/map.json`. California's requests of 2021 still on its list of 21 December 2026, as the map draws them; two more are completed. In all 361 were made that year (docs/methods/interconnection_explorer.md, the cross-check: the same count as Berkeley Lab's); 256 had been withdrawn on 23 November (replication/interconnection/page_figures.csv), 71 percent.
- 2021, December 2026, from `site/data/map.json`. The year from which most of the requests still on California's list come, 103 of them. Readers of the sister page asked which years were meant, so the line prints it.

**To know:**

- Four places are about the same thing, and the titles now say how they differ. /queues: the whole country, from Berkeley Lab's yearly record, what became of the requests and how long the built ones took. /queues/places: the same record, for the utilities of the West and Southeast, where no large grid operator keeps the list. /map?tab=queues: one grid operator's own list, each year's requests and what became of them. /explore/interconnection: those same lists, counted in requests or MW, for the years you pick, and the operators side by side. The last two draw one table and could be one page.
- The page counts from a table built each week, so its own number may differ by one or two from the map's; the template fills from the table.
- The shares are printed as 0.71. The new words say percent, so the code must multiply them by a hundred.
- California's list shows almost nothing after 2021 because it leaves the later requests out, not because nobody asked. The note under the menu says so, and must stay.
- Three of the six choices lead to a list that cannot be shown. They could stand last in the menu.
- What is counted is requests, never projects: one plant may have several, and readers took seven in ten requests for seven in ten projects. No number on the page is called a number of projects.
- The line has two figures, the count and the year of the requests.

**What its last readers took it for:**

- The venture partner, who would click: It shows, for one US grid region at a time, how many planned power plants and batteries applied for a grid connection each year, and how many got built, gave up or are still stuck in line.
- The graduate student, who would click: It shows, for one American region at a time, how many planned power plants and batteries applied each year to be hooked up, and what became of them: built, given up, or still in line.
- The grid engineer, who would click: It shows what became of the plants and batteries that filed to connect to each US grid operator, sorted by filing year: how many got built, how many withdrew, how many are still in the queue, and how long the built ones took.
