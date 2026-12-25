# 38. Explorer: demand growth (`/explore/demand-growth`): labels, buttons and messages

Part of [the new words for every page](../review-2026-12-25-words.md), chain 1007, 25 December 2026. Internal.

A visitor asks: At what time of day is electricity use growing most?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 38.1 | **Title** | Demand growth | When US electricity use has grown most | |
| 38.2 | **Under the title** | Demand growth is how much more power a grid used than in 2019: the change in its average hour (or its highest hour) of metered demand, in percent, over the whole year, the year so far, one month or one hour of the day. | At two in the morning Texas used 31.8 percent more power in 2025 than in 2019, the fastest growth of any hour of the day. | |
| 38.3 | **Try first** | (nothing) | Under Time of the year or day, pick At 2 a.m. to see how much each grid's nights have grown. | |
| 38.4 | the browser's tab | Demand growth explorer | When US electricity use has grown most | |
| 38.5 | above the charts | Window | Time of the year or day | |
| 38.6 | the menu Time of the year or day | Whole year, average hour | The whole year | |
| 38.7 | the menu Time of the year or day | Whole year, highest hour | The year's busiest hour | |
| 38.8 | the menu Time of the year or day | The year so far, average hour | January to {month} {year} | |
| 38.9 | the menu Time of the year or day | January, average hour | January | |
| 38.10 | the menu Time of the year or day | 02:00 local, average over the year | At 2 a.m. | |
| 38.11 | the first of the three figures | Growth since 2019, average demand, ERCOT, 2025 | {grid}, {time}: growth from 2019 to {year} | |
| 38.12 | the third of the three figures | The year so far: growth since 2019 | {grid}, January to {month} {year}: growth on the same months of 2019 | |
| 38.13 | the first chart | The headline chart: growth since 2019 by grid, average demand | Growth from 2019 to {year}, grid by grid: {time} | |
| 38.14 | the first chart, under one bar | shown below | your pick | |
| 38.15 | the first table | Every grid: average demand | Every grid: {time} | |
| 38.16 | the first table | Growth since 2019, percent | Growth, percent | |
| 38.17 | the first table | Change, MW | Growth, MW | |
| 38.18 | the second chart | growth since 2019, year by year, by window | {grid}: growth since 2019, year by year | |
| 38.19 | the second chart | Average hour, whole year | The whole year | |
| 38.20 | the third chart | by year, MW | {grid}: power used, {time}, MW | |
| 38.21 | the second table | Hours used | Hours counted | |
| 38.22 | the second table | On the year before, percent | Change on the year before, percent | |
| 38.23 | California only | California: growth with and without the batteries' charging | How much of California's growth is batteries charging | |
| 38.24 | California only, the table | Less the charging, percent | Growth without the charging, percent | |
| 38.25 | Message, when how fresh the figures are | was last computed on | Figures to the end of {month year}, worked out on {date}. | |
| 38.26 | Message, when the figures are older than they should be | Stale since | Overdue: newer figures should have come after {date} and have not. | |
| 38.27 | Message, when what the figures include | Weather is not removed: a year's demand is what was metered that year. | The weather is in these figures: a hot or a cold year grows more. Demand growth has a view without it. | |
| 38.28 | Message, when the newest year, not yet whole | The newest year is partial: the table holds its year so far | {year} runs from January to {month}, and is compared with the same months of 2019. | |
| 38.29 | Message, when the Lower 48 and its busiest hour | The table gives no peak for the Lower 48: its demand is EIA's sum over every balancing authority, faulty hours included, so its highest hour could be a fault | We give no busiest hour for the Lower 48: the total has faulty hours in it, and one of them would win. Every single grid has one below. | |
| 38.30 | Message, when the address asks for a grid or a time that does not exist | The address asked for a the table does not hold; the page shows the default in its place. | We do not know that grid or time, so this shows Texas over the whole year. Pick another above. | |
| 38.31 | Message, under the first chart | One bar a grid, at its last whole year, largest first | Fastest growth first. A grid without a bar has no figure for this time. | |
| 38.32 | Message, when a missing figure | not held | we have no figure | |
| 38.33 | Message, when the figures did not load | the table returned no rows | The figures could not be loaded. Reload the page in a minute, or open Demand growth, which has the same ones. | |
| 38.34 | Message, when California's batteries, how it is worked out | demand counts what California's batteries draw when they charge; the last column takes the charging off. | The federal count of California's use includes the power batteries take in to give back later. The last column leaves it out. | |
| 38.35 | Message, when California's batteries, no figures | data could not be read, so no growth without the charging is shown | The grid operator's battery figures could not be loaded. Reload the page in a minute. | |
| 38.36 | Message, when at the foot, the way to the other page | The same table is drawn on Demand growth, with the map of where the growth sits by month and hour of the day | Demand growth shows every month and hour of one grid at once, and ranks the grids. | |
| 38.37 | Message, when at the foot, on forecasts | The table holds no forecast. | Nothing here is a forecast. What the grid operators themselves expect is under Cost of power, all grids. | |

**Kept as they are:** Grid.

**Defined on this page, on pointing at the word:**

- demand: the power customers are using at one moment
- busiest hour: the hour of the year when customers used the most power
- grid: here, the area one grid operator runs, such as Texas or California
- Lower 48: the United States without Alaska and Hawaii
- megawatt (MW): one million watts of power, the average use of about eight hundred US homes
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
