# 38. Demand growth: the whole country (`/demand?view=country`): labels, buttons and messages

Part of [the new words for every page](../review-2026-12-25-words.md), chain 1007, 25 December 2026. Internal.

A visitor asks: Is my part of the country using more electricity than it did?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 38.1 | **Title** | Demand growth | How electricity use has changed in your region | |
| 38.2 | **Under the title** | Demand in each of EIA's thirteen regions of the lower 48 and in every balancing authority that files with EIA: day by day, year by year since 2019, by month and hour of the day, and for a region with the weather taken out. | The Southwest, from Arizona to El Paso, used 17.1 percent more electricity in 2025 than in 2019, while New York used less. | |
| 38.3 | **Try first** | (nothing) | Under First place, pick Southwest to see in which months and hours of the day its use grew most. | |
| 38.4 | above the charts | Place A | First place | |
| 38.5 | above the charts | Place B | Compare with | |
| 38.6 | the menu Compare with | None | No other place | |
| 38.7 | both menus of places | (region) | {name}, a region | |
| 38.8 | both menus of places | , generation only | {name}, power plants only | |
| 38.9 | above the charts | Days drawn | Days to show | |
| 38.10 | the menu Days to show | Every day held | All days since July 2018 | |
| 38.11 | above the charts | How a figure here is formed | How these figures are worked out | |
| 38.12 | above each place's name | Place | First place | |
| 38.13 | beside the name of a big grid | as metered | {grid} under Growth by grid | |
| 38.14 | the first section | Demand by day | Power used, day by day | |
| 38.15 | the first chart | Highest hour | The day's busiest hour | |
| 38.16 | the table under the first chart | Days with a whole day's demand | Days with every hour counted | |
| 38.17 | the table under the first chart | Most in a day, GWh | Most used in a day, GWh | |
| 38.18 | under that table | The newest days | The last seven days on record | |
| 38.19 | the third section | Where the growth is | Which months and hours grew most | |
| 38.20 | the fourth section | With the weather taken out | Without the weather | |
| 38.21 | the fifth section | A region beside its grid | Two counts of nearly the same place | |
| 38.22 | the sixth section | Forecast against actual | How good the day-before forecast was | |
| 38.23 | the table of forecasts | Mean miss, % of demand | Typical miss, percent of power used | |
| 38.24 | the table of forecasts | Bias, % | Too high (+) or too low (-) on average, percent | |
| 38.25 | the last section | Every region and balancing authority | Every region and local grid | |
| 38.26 | the table of regions | Balancing authorities | Local grids in it | |
| 38.27 | the last section | The balancing authorities | All {n} local grids | |
| 38.28 | Message: the sentence under each place's name | average demand went from MW to MW | {place} used {percent} percent more electricity in {year} than in 2019. Its busiest hour grew {percent} percent, to {mw} MW. A hot or a cold year moves both. | |
| 38.29 | Message: California chosen, the region or its main grid | (nothing) | Batteries charging are counted as demand in California, and they are what makes its use seem to grow since 2019. | |
| 38.30 | Message: a place whose record does not reach back to the whole of 2019, such as Florida | no growth since | We have no whole year 2019 for {place}: its record is first whole in {year}. The table gives each year against the one before. | |
| 38.31 | Message: a local grid with power plants and no customers | files no demand | {place} is a group of power plants with no customers of its own, so there is no use to show. Pick another place. | |
| 38.32 | Message: a place across the border | It files no Form EIA-930 with EIA, so there is no demand to draw for it | {place} lies in {country} and does not report to the federal energy statistics office. Pick a place in the Lower 48. | |
| 38.33 | Message: a place whose figures are not there yet | is written by the data machine from EIA's Form EIA-930 and is not on the site yet | We have no figures for {place} yet. Pick another place, or its region. | |
| 38.34 | Message: a place without a whole year | holds no whole year of demand | We have no whole year for {place}. | |
| 38.35 | Message: a local grid, the section Without the weather | The weather view is built for EIA's regions, not for a single balancing authority | We work this out for whole regions only. {place} lies in {region}: pick that region to see it. | |
| 38.36 | Message: a region's weather figure is missing for a year | A figure is written only when at least 95 percent of its hours hold both demand and weather | We have no figure: too many hours of {year} lack weather or demand. It takes 95 percent of them. | |
| 38.37 | Message: a day with hours missing | hours are used, so no demand of the whole day is given | {n} of the day's {of} hours were reported, so we give no total. | |
| 38.38 | Message: what a region is | A region's demand here is the sum of its balancing authorities that file demand | EIA puts every local grid of the Lower 48 in one of thirteen regions. A region's figure is their sum, given for an hour only when all of them reported it. | |
| 38.39 | Message: how the figures are made | Every figure is read from the place's file, which the data machine writes with the measures and the screen of hours of the as-metered view | Every figure comes from what each local grid reports to EIA, hour by hour. We leave out faulty hours, add up days and years, and fill in nothing. | |
| 38.40 | Message: two counts of nearly the same place | The two differ in | The two counts differ in {n} of {m} years. EIA publishes both, in two files that it corrects at different times, and some regions hold a small local grid more. We show both. | |
| 38.41 | Message: forecasts of wind and sun missing | Wind and solar forecasts not drawn: | We have wind and solar forecasts for Texas and California only. | |
| 38.42 | Message: a missing figure | not held | we have no figure | |

**Kept as they are:** Show; What a region is; Year by year.

**Defined on this page, on pointing at the word:**

- region: one of the thirteen areas EIA splits the Lower 48 into
- local grid: the area one balancing authority runs, often a single utility's
- balancing authority: whoever keeps supply equal to demand in one area; the largest are grid operators
- Lower 48: the United States without Alaska and Hawaii
- demand: the power the grid has to supply, averaged over each hour
- gigawatt-hour (GWh): one thousand megawatt-hours
- megawatt (MW): one million watts; while it flows, enough for about eight hundred US homes
- give or take: the most the method was off by, on years it had not seen
- EIA: U.S. Energy Information Administration, the federal government's energy statistics office
- we have no figure: nobody has published one that we have found, or we have not collected it

**Where the figure comes from:**

- 17.1 percent, 2025, from `site/data/regions/demand/sw.json`. The average hour went from 11,942.6 to 13,987.4 MW. EIA's region Southwest is six utilities and agencies here, those of Phoenix, Tucson, New Mexico and El Paso among them.
- 2019, 2019, from `site/data/regions/demand/sw.json`. 

**To know:**

- Not in the menu by itself, so 'menu' is empty.
- The page opens on Tennessee and the Carolinas; opened on the Southwest and New York it would show the line's own two figures without a click.
- 'From Arizona to El Paso' is my gloss on EIA's region Southwest, taken from the utilities in it (Arizona Public Service, Salt River Project, Tucson, New Mexico, El Paso).
- Local grids hold bigger swings (Arizona Public Service 31.0 percent more, Los Angeles 7.9 percent less), but a change in what a utility reports can make them, so the line stays with regions.
- 'Has customers' for 'Files demand' is true of every local grid but the plants-only ones; an agency that sells wholesale only would be the exception.
- California's growth is batteries charging (numbers review, C1003-87).
- The sentence that Tennessee's operator missed the peak of the lockdown by 50.26 percent rests on one bad hour; 1.77 is right (C1003-92). No word here repeats it.
- The three coldest days listed leave out the coldest, 23 December 2022 in Tennessee (C1003-93): name the days left out.

**What its last readers took it for:**

- The venture partner, who would click: It lets you choose a part of the US and see whether it takes more or less power from the grid than before the pandemic, and at what times of year and day the change shows up.
- The graduate student, who would click: You choose a part of the country, or one power company's territory, and it shows whether that place draws more or less electricity than it did just before the pandemic, and at what times of year and day the difference falls.
- The grid engineer, who would click: It lets you pick a US grid region or a single balancing authority and see how its hourly load has moved since 2019, by year, by month and hour, with the weather taken out, and how far off the day-ahead forecast was.
