# 37. Demand growth: the whole country (`/demand?view=country`): labels, buttons and messages

Part of [the new words for every page](../review-2026-12-25-words.md), chain 1007, 25 December 2026. Internal.

A visitor asks: Is my part of the country using more electricity than it did?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 37.1 | **Title** | Demand growth | How electricity use has changed in your region | |
| 37.2 | **Under the title** | Demand in each of EIA's thirteen regions of the lower 48 and in every balancing authority that files with EIA: day by day, year by year since 2019, by month and hour of the day, and for a region with the weather taken out. | The Southwest, from Arizona to El Paso, used 17.1 percent more electricity in 2025 than in 2019, while New York used 2.7 percent less. | |
| 37.3 | **Try first** | (nothing) | Under First place, pick Southwest to see in which months and hours of the day its use grew most. | |
| 37.4 | above the charts | Place A | First place | |
| 37.5 | above the charts | Place B | Compare with | |
| 37.6 | the menu Compare with | None | No other place | |
| 37.7 | both menus of places | (region) | {name}, a region | |
| 37.8 | both menus of places | , generation only | {name}, power plants only | |
| 37.9 | above the charts | Days drawn | Days to show | |
| 37.10 | the menu Days to show | Every day held | All days since July 2018 | |
| 37.11 | above the charts | How a figure here is formed | How these figures are made | |
| 37.12 | above each place's name | Place | First place | |
| 37.13 | beside the name of a big grid | as metered | {grid} under Growth by grid | |
| 37.14 | the first section | Demand by day | Power used, day by day | |
| 37.15 | the first chart | Highest hour | The day's busiest hour | |
| 37.16 | the table under the first chart | Days with a whole day's demand | Days with every hour counted | |
| 37.17 | the table under the first chart | Most in a day, GWh | Most used in a day, GWh | |
| 37.18 | under that table | The newest days | The last seven days on record | |
| 37.19 | the third section | Where the growth is | Which months and hours grew most | |
| 37.20 | the fourth section | With the weather taken out | Without the weather | |
| 37.21 | the fifth section | A region beside its grid | Two counts of nearly the same place | |
| 37.22 | the sixth section | Forecast against actual | How good the day-before forecast was | |
| 37.23 | the table of forecasts | Mean miss, % of demand | Typical miss, percent of power used | |
| 37.24 | the table of forecasts | Bias, % | Too high (+) or too low (-) on average, percent | |
| 37.25 | the last section | Every region and balancing authority | Every region and local grid | |
| 37.26 | the table of regions | Balancing authorities | Local grids in it | |
| 37.27 | the last section | The balancing authorities | All {n} local grids | |
| 37.28 | Message, when the sentence under each place's name | average demand went from MW to MW | {place} used {percent} percent more electricity in {year} than in 2019. Its busiest hour grew {percent} percent, to {mw} MW. A hot or a cold year moves both. | |
| 37.29 | Message, when a place whose record does not reach back to the whole of 2019, such as Florida | no growth since | We have no whole year 2019 for {place}: its record is first whole in {year}. The table gives each year against the one before. | |
| 37.30 | Message, when a local grid with power plants and no customers | files no demand | {place} is a group of power plants with no customers of its own, so there is no use to show. Pick another place. | |
| 37.31 | Message, when a place across the border | It files no Form EIA-930 with EIA, so there is no demand to draw for it | {place} lies in {country} and does not report to the federal energy statistics office. Pick a place in the Lower 48. | |
| 37.32 | Message, when a place whose figures are not there yet | is written by the data machine from EIA's Form EIA-930 and is not on the site yet | We have no figures for {place} yet. Pick another place, or its region. | |
| 37.33 | Message, when a place without a whole year | holds no whole year of demand | We have no whole year for {place}. | |
| 37.34 | Message, when a local grid, the section Without the weather | The weather view is built for EIA's regions, not for a single balancing authority | We work this out for whole regions only. {place} lies in {region}: pick that region to see it. | |
| 37.35 | Message, when a region's weather figure is missing for a year | A figure is written only when at least 95 percent of its hours hold both demand and weather | We have no figure: too many hours of {year} lack weather or demand. It takes 95 percent of them. | |
| 37.36 | Message, when a day with hours missing | hours are used, so no demand of the whole day is given | {n} of the day's {of} hours were reported, so we give no total. | |
| 37.37 | Message, when what a region is | A region's demand here is the sum of its balancing authorities that file demand | EIA puts every local grid of the Lower 48 in one of thirteen regions. A region's figure is their sum, given for an hour only when all of them reported it. | |
| 37.38 | Message, when how the figures are made | Every figure is read from the place's file, which the data machine writes with the measures and the screen of hours of the as-metered view | Every figure comes from what each local grid reports to EIA, hour by hour. We leave out faulty hours, add up days and years, and fill in nothing. | |
| 37.39 | Message, when two counts of nearly the same place | The two differ in | The two counts differ in {n} of {m} years. EIA publishes both, in two files that it corrects at different times, and some regions hold a small local grid more. We show both. | |
| 37.40 | Message, when forecasts of wind and sun missing | Wind and solar forecasts not drawn: | We have wind and solar forecasts for Texas and California only. | |
| 37.41 | Message, when a missing figure | not held | we have no figure | |

**Kept as they are:** Show; What a region is; Year by year.

**Defined on this page, on pointing at the word:**

- region: one of the thirteen areas EIA splits the Lower 48 into
- local grid: the area one balancing authority runs, often a single utility's
- balancing authority: whoever keeps supply equal to demand in one area; the largest are grid operators
- Lower 48: the United States without Alaska and Hawaii
- demand: the power customers are using at one moment
- gigawatt-hour (GWh): one thousand megawatt-hours
- megawatt (MW): one million watts of power, the average use of about eight hundred US homes
- give or take: the most the method was off by, on years it had not seen
- EIA: U.S. Energy Information Administration, the federal government's energy statistics office
- we have no figure: nobody has published one that we have found, or we have not collected it

**Where the figure comes from:**

- 17.1 percent, 2025, from `site/data/regions/demand/sw.json`. The average hour went from 11,942.6 to 13,987.4 MW. EIA's region Southwest is six utilities and agencies here, those of Phoenix, Tucson, New Mexico and El Paso among them.
- 2.7 percent, 2025, from `site/data/regions/demand/ny.json`. The file has it as minus 2.73; 'less' says the minus.
- 2019, 2019, from `site/data/regions/demand/sw.json`. 

**To know:**

- Not in the menu by itself, so 'menu' is empty.
- The page opens on Tennessee and the Carolinas; opened on the Southwest and New York it would show the line's own two figures without a click.
- 'From Arizona to El Paso' is my gloss on EIA's region Southwest, taken from the utilities in it (Arizona Public Service, Salt River Project, Tucson, New Mexico, El Paso).
- Local grids hold bigger swings (Arizona Public Service 31.0 percent more, Los Angeles 7.9 percent less), but a change in what a utility reports can make them, so the line stays with regions.
- 'Has customers' for 'Files demand' is true of every local grid but the plants-only ones; an agency that sells wholesale only would be the exception.
