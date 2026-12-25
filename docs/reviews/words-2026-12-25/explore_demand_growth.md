# 39. Explorer: demand growth (`/explore/demand-growth`): labels, buttons and messages

Part of [the new words for every page](../review-2026-12-25-words.md), chain 1007, 25 December 2026. Internal.

A visitor asks: At what time of day is electricity use growing most?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 39.1 | **Title** | Demand growth | When US electricity use has grown most | |
| 39.2 | **Under the title** | Demand growth is how much more power a grid used than in 2019: the change in its average hour (or its highest hour) of metered demand, in percent, over the whole year, the year so far, one month or one hour of the day. | At two in the morning the main Texas grid supplied 31.8 percent more power in 2025 than in 2019, the fastest growth of any hour of the day. | |
| 39.3 | **Try first** | (nothing) | Under Time of the year or day, pick At 2 a.m. to see how much each grid's nights have grown. | |
| 39.4 | the browser's tab | Demand growth explorer | When US electricity use has grown most | |
| 39.5 | above the charts | Window | Time of the year or day | |
| 39.6 | the menu Time of the year or day | Whole year, average hour | The whole year | |
| 39.7 | the menu Time of the year or day | Whole year, highest hour | The year's busiest hour | |
| 39.8 | the menu Time of the year or day | The year so far, average hour | January to {month} {year} | |
| 39.9 | the menu Time of the year or day | January, average hour | January | |
| 39.10 | the menu Time of the year or day | 02:00 local, average over the year | At 2 a.m. | |
| 39.11 | the first of the three figures | Growth since 2019, average demand, ERCOT, 2025 | {grid}, {time}: growth from 2019 to {year} | |
| 39.12 | the third of the three figures | The year so far: growth since 2019 | {grid}, January to {month} {year}: growth on the same months of 2019 | |
| 39.13 | the first chart | The headline chart: growth since 2019 by grid, average demand | Growth from 2019 to {year}, grid by grid: {time} | |
| 39.14 | the first chart, under one bar | shown below | your pick | |
| 39.15 | the first table | Every grid: average demand | Every grid: {time} | |
| 39.16 | the first table | Growth since 2019, percent | Growth, percent | |
| 39.17 | the first table | Change, MW | Growth, MW | |
| 39.18 | the second chart | growth since 2019, year by year, by window | {grid}: growth since 2019, year by year | |
| 39.19 | the second chart | Average hour, whole year | The whole year | |
| 39.20 | the third chart | by year, MW | {grid}: power used, {time}, MW | |
| 39.21 | the second table | Hours used | Hours counted | |
| 39.22 | the second table | On the year before, percent | Change on the year before, percent | |
| 39.23 | California only | California: growth with and without the batteries' charging | How much of California's growth is batteries charging | |
| 39.24 | California only, the table | Less the charging, percent | Growth without the charging, percent | |
| 39.25 | Message: how fresh the figures are | was last computed on | Figures to the end of {month year}, worked out on {date}. | |
| 39.26 | Message: the figures are older than they should be | Stale since | Overdue: newer figures should have come after {date} and have not. | |
| 39.27 | Message: what the figures include | Weather is not removed: a year's demand is what was metered that year. | The weather is in these figures: a hot or a cold year grows more. Demand growth has a view without it. | |
| 39.28 | Message: California's demand, on hover | (nothing) | Batteries charging are counted as demand. | |
| 39.29 | Message: the newest year, not yet whole | The newest year is partial: the table holds its year so far | {year} runs from January to {month}, and is compared with the same months of 2019. | |
| 39.30 | Message: the Lower 48 and its busiest hour | The table gives no peak for the Lower 48: its demand is EIA's sum over every balancing authority, faulty hours included, so its highest hour could be a fault | We give no busiest hour for the Lower 48: the total has faulty hours in it, and one of them would win. Every single grid has one below. | |
| 39.31 | Message: the address asks for a grid or a time that does not exist | The address asked for a the table does not hold; the page shows the default in its place. | We do not know that grid or time, so this shows Texas over the whole year. Pick another above. | |
| 39.32 | Message: under the first chart | One bar a grid, at its last whole year, largest first | Fastest growth first. A grid without a bar has no figure for this time. | |
| 39.33 | Message: a missing figure | not held | we have no figure | |
| 39.34 | Message: the figures did not load | the table returned no rows | The figures did not load. Reload the page in a minute, or open Demand growth, which has the same ones. | |
| 39.35 | Message: California's batteries, how it is worked out | demand counts what California's batteries draw when they charge; the last column takes the charging off. | The federal count of California's use includes the power batteries take in to give back later. The last column leaves it out. | |
| 39.36 | Message: California's batteries, no figures | data could not be read, so no growth without the charging is shown | The grid operator's battery figures did not load. Reload the page in a minute. | |
| 39.37 | Message: at the foot, the way to the other page | The same table is drawn on Demand growth, with the map of where the growth sits by month and hour of the day | Demand growth shows every month and hour of one grid at once, and ranks the grids. | |
| 39.38 | Message: at the foot, on forecasts | The table holds no forecast. | Nothing here is a forecast. What the grid operators themselves expect is under Cost of power, all grids. | |

**Kept as they are:** Grid.

**Defined on this page, on pointing at the word:**

- demand: the power the grid has to supply, averaged over each hour
- busiest hour: the hour of the year when customers used the most power
- grid: here, the area one grid operator runs, such as Texas or California
- Lower 48: the United States without Alaska and Hawaii
- megawatt (MW): one million watts; while it flows, enough for about eight hundred US homes
- charging: taking in energy to store it, from the grid or a plant beside it
- EIA: U.S. Energy Information Administration, the federal government's energy statistics office
- we have no figure: nobody has published one that we have found, or we have not collected it

**Where the figure comes from:**

- 31.8 percent, 2025, from `site/data/demand_growth.json`. The highest of the 24 hours of the day in the file; the lowest is 25.15 percent, at ten in the morning. The page reads a database; this file of the page Demand growth holds the same rows.
- 2019, 2019, from `site/data/demand_growth.json`. 

**To know:**

- Not in the menu, so 'menu' is empty. The address has the word 'explore'; the page does not.
- The page opens on the whole year; opened on the night hour it would show the line's own figure at once.
- Why the nights grew most is not in the source, so the page must not say datacenters.
- It repeats much of Demand growth. If only one of the two opens on 4 January, let it be that one, with the hours of the day under it.
- California's growth here is batteries charging (numbers review, C1003-87). Their charging is known by the hour from June 2018, not from June 2025 (C1003-90). The Lower 48's 2020 and 2021 are off by about 0.7 of a point (C1003-89).

**What its last readers took it for:**

- The venture partner, who would click: It lets me pick a regional power grid and a time (a whole year, a month, one hour of the day, the peak) and see how much more electricity is used then than before the pandemic, and which regions are pulling ahead.
- The graduate student, who would click: To compare how much electricity each big US power region uses now with what it used in 2019, for the whole year or for one month or hour you choose.
- The grid engineer, who would click: It compares how far the load on each US grid operator's area has risen since 2019, for one slice of time you choose: the full year, the peak hour, a month or a single clock hour.
