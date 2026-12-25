# 35. Demand growth: weather taken out (`/demand?view=weather`): labels, buttons and messages

Part of [the new words for every page](../review-2026-12-25-words.md), chain 1007, 25 December 2026. Internal.

A visitor asks: Is electricity use really growing, or was it just a hot year?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 35.1 | **Title** | Demand growth | How much of the growth in electricity use is weather | |
| 35.2 | **Under the title** | For the seven grid operators and each year since 2021: how much demand rose against the average of 2019 to 2021, how much of that the year's weather explains, and how much it does not. | Texas used 26.5 percent more electricity in 2025 than in an average year from 2019 to 2021, and the weather explains less than a tenth of that. | |
| 35.3 | **Try first** | (nothing) | Under What to compare, press Summer's busiest hour to see a grid where heat explains all of the growth. | |
| 35.4 | the column on the left | Choose | Pick what to compare | |
| 35.5 | the list What to compare | Figure | What to compare | |
| 35.6 | the list What to compare | The year's energy | The whole year | |
| 35.7 | the list What to compare | The summer peak | Summer's busiest hour | |
| 35.8 | the list What to compare | The winter peak | Winter's busiest hour | |
| 35.9 | the list What to compare | The overnight minimum | The quietest hour of the night | |
| 35.10 | the column on the left | Year in the chart | Year | |
| 35.11 | the chart | : growth against the average of 2019 to 2021, percent | Growth in {year} against an average year from 2019 to 2021, percent | |
| 35.12 | the chart | Explained by the temperature | The weather explains | |
| 35.13 | the chart | Not explained, with its uncertainty | The weather does not explain, give or take | |
| 35.14 | the table | By grid and year | Every grid, every year | |
| 35.15 | the table | Metered, MW | Power used, MW | |
| 35.16 | the table | Growth | Growth, percent | |
| 35.17 | the table | Temperature | Of which weather | |
| 35.18 | the table | Not explained | Not weather | |
| 35.19 | the table | Finding | Clear of the give or take | |
| 35.20 | under the table | The check: years the fit had not seen | How far off it is on a year it had not seen | |
| 35.21 | under the table | The stations and their weights | The 35 airports whose weather it reads | |
| 35.22 | the table of airports | Stands for | City it stands for | |
| 35.23 | under the table | New England under two rules | New England, with one airport's gaps left out | |
| 35.24 | under the table | California across December 2025 | Did the federal count of California change in December 2025 | |
| 35.25 | Message, when the sentence over the chart | grew by more than the temperature explains in of the grids that hold the figure | In {year}, {n} of the seven big grids used more electricity than the weather explains: {grid} by {percent} percent, {grid} by {percent}, {grid} by {percent}. In the other {m} the difference is too small to tell. | |
| 35.26 | Message, when the same sentence, a grid that grew by less | and by less than it explains in | {grid} used {percent} percent less than its weather would explain. | |
| 35.27 | Message, when a busiest hour hotter or colder than the method knows | beyond the weather the fit saw, so the figure is not called a finding | In {grid} that hour was hotter than any from 2019 to 2021, so the method has nothing to compare it with, and we do not count it. | |
| 35.28 | Message, when what the rest could be | What the remainder is not. | What the weather does not explain is everything else at once: people, heat pumps, cars, factories and datacenters on one side, rooftop solar and thrift on the other. We cannot tell them apart, and we do not guess. | |
| 35.29 | Message, when the newest year, not yet whole | The newest year stops on | {year} runs to {date}, and is compared with the same days of 2019 to 2021. | |
| 35.30 | Message, when how to read the bars | How to read the bars | Grey: the growth the weather explains. Red: the rest. The black line is the give or take: a red bar that does not clear it tells nothing. | |
| 35.31 | Message, when how far off it is | What this check is | The method learns from 2019, 2020 and 2021. Here each is hidden in turn and guessed from the other two. The largest of the three misses is the give or take. 2020 had the lockdowns in it, which makes the test a hard one. | |
| 35.32 | Message, when how the airports were chosen | How the stations were chosen and weighted | Five airports for each grid: the main one of each of its five largest metropolitan areas, counted by their people in 2020. An hour counts only when all five reported. | |
| 35.33 | Message, when New England counted in two ways | What the two rules are | Bridgeport's airport lacks hours in 2025 and 2026. By our rule some of New England's figures then fall away. The second pair of columns counts an hour when four of the five airports reported. | |
| 35.34 | Message, when California's count checked | the error is smallest with demand as it is read | EIA dated California's hours one hour late until December 2025; we move them back. If we had it wrong, demand would fit the weather better an hour earlier or later. It does not, by more than {n} points. | |
| 35.35 | Message, when a missing figure | not held | we have no figure | |
| 35.36 | Message, when the list of airports is missing | not held in this copy | The list of airports is missing for the moment. The figures above do not change without it. | |

**Kept as they are:** Give or take.

**Defined on this page, on pointing at the word:**

- demand: the power customers are using at one moment
- busiest hour: the hour of the year when customers used the most power
- give or take: the most the method was off by, on years it had not seen
- what the weather explains: the change that hotter, colder or more humid hours brought in earlier years
- dew point: a measure of how humid the air is
- grid: here, the area one grid operator runs, such as Texas or California
- megawatt (MW): one million watts of power, the average use of about eight hundred US homes
- EIA: U.S. Energy Information Administration, the federal government's energy statistics office

**Where the figure comes from:**

- 26.5 percent, 2025, from `site/data/demand_weather.json`. The weather's part is 2.3716 percent, 0.09 of the growth: less than a tenth. The rest, 24.2, carries a give or take of 4.0.
- 2019, 2019, from `site/data/demand_weather.json`. 
- 2021, 2021, from `site/data/demand_weather.json`. 

**To know:**

- Not in the menu by itself, so 'menu' is empty: it is a view of Demand growth.
- The growth here (26.5 percent) and the growth in Growth by grid (27.2 percent) are both of Texas in 2025: one against three years, one against 2019. The line and the chart title say which; comparing both with the same year would be better still.
- 'Summer's busiest hour ... heat explains all of the growth' is true of the Mid-Atlantic in 2025 (weather 8.6 percent, growth 7.7), the year the page opens on. If the year it opens on changes, the sentence must be checked.
- The names of the grids in the chart are initials (ERCOT, PJM): use the place names.
