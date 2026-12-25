# 47. Storage: the fleet (`/storage`): labels, buttons and messages

Part of [the new words for every page](../review-2026-12-25-words.md), chain 1007, 25 December 2026. Internal.

A visitor asks: How many large batteries are on the US grid, where are they, and when do they run?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 47.1 | **Title** | Battery storage | Large batteries on the US power grid | |
| 47.2 | **Under the title** | The US battery fleet from EIA's monthly generator inventory, and how the batteries charge and discharge each hour from EIA-930. Method. What a battery earns doing it is on What a battery earns. How much has been built, and of what duration, is on the build-out; who reports each plant is on the owners. | On a full charge, the large batteries on the US grid could deliver 58,038 MW for almost three hours in November 2026, over a hundred times the power of ten years before. | |
| 47.3 | **Try first** | (nothing) | Watch Texas, which has the most battery power, in the first chart: below zero the batteries are filling up, above zero they are emptying. | |
| 47.4 | the three tabs | The fleet | The batteries | |
| 47.5 | the three tabs | The build-out | Growth by year | |
| 47.6 | the large number | Batteries operating in the US | Battery power operating in the US | |
| 47.7 | under the large number, after the count | units in EIA's monthly generator inventory (EIA-860M) of November 2026, nameplate power. | the full power of {count} batteries on EIA's list of {month}, added up | |
| 47.8 | under the large number, second sentence | (nothing) | Only sites of one megawatt and more; batteries in homes are not counted. | |
| 47.9 | the first chart | The last 24 hours, by grid, MW | Batteries filling and emptying, by grid operator: the 24 hours to {hour} UTC, {date} | |
| 47.10 | both hourly charts, and the rows of the tables | ERCOT | Texas (ERCOT) | |
| 47.11 | both hourly charts, and the rows of the tables | CAISO (CAISO's data) | California (CAISO) | |
| 47.12 | both hourly charts, and the rows of the tables | ISO-NE | New England (ISO-NE) | |
| 47.13 | both hourly charts, and the rows of the tables | MISO | Midwest to Louisiana (MISO) | |
| 47.14 | both hourly charts, and the rows of the tables | SPP | Central plains (SPP) | |
| 47.15 | the first block of figures | The fleet | Batteries by stage | |
| 47.16 | the first block of figures | Under construction | Being built, or built and not yet in commercial operation | |
| 47.17 | the first block of figures | Planned | Planned, not started | |
| 47.18 | the first block of figures | Retired | Recently shut down | |
| 47.19 | the first block of figures, on that box | Retired holds only the units retired in the inventory's year and the year before, not every battery ever retired. | Only those shut down in the list's own year or the year before. | |
| 47.20 | the two tables of places | By ISO | By grid operator | |
| 47.21 | the two tables of places | ISO (the unit's balancing authority) | Grid operator | |
| 47.22 | the two tables of places | Outside the seven ISOs | The rest of the country | |
| 47.23 | the two tables of places | State (the 15 with the most operating MW) | The fifteen states with the most | |
| 47.24 | the bars by year | Planned additions by year | When developers say the next batteries will open | |
| 47.25 | the table of one day | The daily cycle | What the batteries did in one day, by grid operator | |
| 47.26 | the table of one day | Balancing authority, newest local day shown | Grid operator, and its newest whole day | |
| 47.27 | the table of one day | Discharged MWh | Discharged, MWh | |
| 47.28 | the table of one day, on that column head | The day's battery output above zero, added hour by hour: each grid's battery net generation as reported to EIA-930 (CAISO: its own Today's Outlook). | The batteries' output above zero, added hour by hour, as each grid reports it. | |
| 47.29 | the table of one day | Out over in | Discharged per MWh charged that day | |
| 47.30 | the table of one day, on that column head | Out over in is the day's energy discharged over energy charged as reported, not a measured efficiency: charge carried across midnight moves it. | Not efficiency: a battery rarely ends a day as full as it began. | |
| 47.31 | the table of one day | Peak discharge hour | Hour of most discharging, local time | |
| 47.32 | the table of one day | Peak charge hour | Hour of most charging, local time | |
| 47.33 | the table of one day | US Lower 48 | Every area that reports its batteries hourly to EIA | |
| 47.34 | the table of one day, on that row | The Lower 48 row is EIA-930's national total, which leaves out CAISO, NYISO and PJM: their batteries report no series to EIA-930 | California, New York and the Mid-Atlantic report no battery hours to EIA. | |
| 47.35 | the table of one day | CAISO's data | California's own figures | |
| 47.36 | after three headings | derived | worked out by ERW | |
| 47.37 | on that tag | Computed by the ERW from other tables; method in the methods pages | ERW added this up from the publisher's own figures; Method says how. | |
| 47.38 | the last chart | US Lower 48 (EIA-930, without CAISO, NYISO and PJM) | Every area that reports its batteries hourly to EIA | |
| 47.39 | Message: the hourly figures could not be read, or none came back | no data for the last 24 hours: no rows | The hourly figures did not arrive, so there is no chart. Reload the page in a minute; the figures below do not depend on them. | |
| 47.40 | Message: the count of batteries could not be read | no data for the fleet: {reason} | The list of batteries did not load. Reload the page in a minute, or open Batteries by place in the menu, which keeps its own copy. | |
| 47.41 | Message: the same, in the table of grid operators, the table of states and the bars by year | no data for the fleet by ISO; the fleet by state; planned additions | This part needs the list of batteries, which did not load. Reload the page in a minute. | |
| 47.42 | Message: no grid has a whole day of battery use in the days read | no data for the daily cycle: storage_daily_cycle returned no rows | No grid has reported a complete day of battery use in the last six weeks. The hourly chart below draws whatever has come in. | |
| 47.43 | Message: no hourly figure in the last month | no data for the hourly series: eia930_all_storage returned no rows in the last 30 days | The federal statistics office has published no hourly battery figures for the last month. The figures above still stand. | |
| 47.44 | Message: energy of batteries not yet built | MWh: EIA-860M gives none | MWh not published: EIA gives it only once a battery is built. | |
| 47.45 | Message: a grid operator reports what its batteries give back and not what they take in (New England, the central plains) | - | charging not reported to EIA | |
| 47.46 | Message: a grid has no figure of this kind for the day | none | none reported | |
| 47.47 | Message: too few days for the small line | fewer than 2 days | Too few days to draw a line yet | |

**Kept as they are:** The owners; What a battery earns; Operating; Hour by hour, the last 30 days.

**Defined on this page, on pointing at the word:**

- large battery: a battery at a site of one megawatt or more, not one at home
- megawatt (MW): one million watts; while it flows, enough for about eight hundred US homes
- megawatt-hour (MWh): one megawatt for one hour, about what a US home uses in five weeks
- capacity: the most power a plant or battery can deliver at any one moment
- charging: taking in energy to store it, from the grid or a plant beside it
- discharging: giving stored energy back to the grid
- battery unit: one entry on EIA's list, from a single container to a whole site
- under construction: being built, or built and not yet in commercial operation
- planned, not started: reported to the federal government by its developer, with no building begun
- EIA: U.S. Energy Information Administration, the federal government's energy statistics office
- grid operator: whoever runs a region's high-voltage grid; in seven regions, also its market
- balancing authority: whoever keeps supply equal to demand in one area; the largest are grid operators
- ERCOT: Electric Reliability Council of Texas, the grid operator for most of Texas
- CAISO: California Independent System Operator, the grid operator for most of California
- MISO: Midcontinent Independent System Operator, the grid operator from Minnesota to Louisiana
- SPP: Southwest Power Pool, the grid operator from North Dakota to the Texas Panhandle
- ISO-NE: ISO New England, the grid operator for the six New England states
- PJM: PJM Interconnection, the grid operator from New Jersey to Illinois
- NYISO: New York Independent System Operator, the grid operator for New York State
- hybrid plant: a solar or wind farm with a battery at the same site
- UTC: the world's standard clock, in winter six hours ahead of Texas, eight of California
- the rest of the country: everywhere no large grid operator runs the system, such as Florida or Arizona

**Where the figure comes from:**

- 58,038, November 2026, from `site/data/storage/places.json`. The page's own headline number, which it adds up from the database; this file is /storage/places' copy of the same EIA inventory, and the numbers review of 25 December found the two equal. The hours: 158,179 MWh over the 57,170 MW of the batteries that report their energy, 2.77 on average (the Growth by year tab prints the same). Ten years before: 461 MW at the end of 2016, on the Growth by year tab's own table (docs/findings/generation_pipeline/battery-fleet-mw-us-fleet-battery-operating-mw.csv, from the September inventory), so 126 times; no file has the figure of a year before. The page can take the row of 120 months before from storage_buildout_monthly.

**To know:**

- Menu: 'Storage' stands beside 'Datacenter tracker', where a stranger may read data storage or gas storage. Kept because 'Batteries' already names What a battery earns; 'Grid batteries' would settle it.
- The first chart can end earlier for California than for the others (row C1003-9: 8 hours of 24 on 24 December). Its note should name California's last hour when it differs.
- The figure is read from /storage/places' file because this page reads the database. When the two are of different months the page's own must win.
- After 'no data for the fleet:' the page prints the database's own error text to a visitor (NoData, a shared piece). The new messages leave it out.
- Two of the first three readers asked how much has been added in a year. No committed file has that figure; the Growth by year tab prints it from the database ('Added over the last twelve months'), and this tab could repeat it.

**What its last readers took it for:**

- The venture partner, who would click: It sizes up the US grid-storage market: how much battery has been built, where, who owns it, what is in the pipeline, and which hours the batteries actually run.
- The graduate student, who would click: It shows how much battery storage has been hooked up to the American electricity system, where it is, who owns it and what is coming next, and how those batteries soak up power and give it back over a day.
- The grid engineer, who would click: It keeps count of US battery storage at sites of one megawatt and up (in service, being built, planned, where, and who owns it) and shows hour by hour how those fleets charged and discharged, for the operators that publish it.
