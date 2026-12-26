# 38. Demand growth: the whole country (`/demand?view=country`): labels, buttons and messages

Part of [the new words for every page](../review-2026-12-25-words.md), chain 1007, 25 December 2026. Internal.

A visitor asks: Is my part of the country using more electricity than it did?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 38.1 | **Title** | Demand growth | How electricity use has changed in your region since 2019 | |
| 38.2 | **Under the title** | Demand in each of EIA's thirteen regions of the lower 48 and in every balancing authority that files with EIA: day by day, year by year since 2019, by month and hour of the day, and for a region with the weather taken out. | The Southwest, from Arizona to El Paso, drew 17.1 percent more electricity from the grid in 2025 than in 2019, weather included; New York drew 2.7 percent less. | |
| 38.3 | **Try first** | (nothing) | Under Place, pick Southwest; the squares further down show in which months and hours its use grew most. | |
| 38.4 | above the charts | Place A | Place | |
| 38.5 | above the charts | Place B | Compare with | |
| 38.6 | the menu Compare with | None | No other place | |
| 38.7 | both menus of places | (region) | {name}, a region | |
| 38.8 | both menus of places | , generation only | {name}, power plants only | |
| 38.9 | above the charts | Days drawn | Days to show | |
| 38.10 | the menu Days to show | Every day held | All days since July 2018 | |
| 38.11 | above the charts | How a figure here is formed | How these figures are worked out | |
| 38.12 | beside the name of a big grid | as metered | {grid} under Growth by grid | |
| 38.13 | the first section | Demand by day | Electricity supplied, day by day | |
| 38.14 | the first chart | Highest hour | The day's busiest hour, MW | |
| 38.15 | the table under the first chart | Days with a whole day's demand | Days with every hour counted | |
| 38.16 | the table under the first chart | Most in a day, GWh | Most supplied in a day, GWh | |
| 38.17 | under that table | The newest days | The last seven days on record | |
| 38.18 | the third section | Where the growth is | Which months and hours rose or fell most | |
| 38.19 | the fourth section | With the weather taken out | Without the weather | |
| 38.20 | the fifth section | A region beside its grid | EIA's two figures for this region | |
| 38.21 | the sixth section | Forecast against actual | How good the operators' day-before forecasts were | |
| 38.22 | the table of forecasts | Mean miss, % of demand | Average miss of an hour, percent of demand | |
| 38.23 | the table of forecasts | Bias, % | Too high (+) or too low (-) on average, percent | |
| 38.24 | the last section | Every region and balancing authority | Every region and grid area | |
| 38.25 | the table of regions | Balancing authorities | Grid areas in it | |
| 38.26 | the last section | The balancing authorities | All {n} grid areas | |
| 38.27 | Message: a small line under the sentence, always there | (nothing) | EIA's figures say how much and where, not who: they cannot tell datacenters from other users. | |
| 38.28 | Message: the sentence under each place's name | average demand went from MW to MW | {place} drew {percent} percent more electricity from the grid in {year} than in 2019. Its busiest hour rose {percent} percent, to {mw} MW. A hot or a cold year moves both. Power from rooftop panels used on the spot is not counted. | |
| 38.29 | Message: under that, a region with a figure without the weather | (nothing) | Against the average of 2019 to 2021 {place} drew {percent} percent more, and the weather explains {none of it, or percent percent of it}. | |
| 38.30 | Message: California chosen, the region or its main grid | (nothing) | Batteries charging are counted as demand in California, and they are what makes its use seem to grow since 2019. | |
| 38.31 | Message: a place whose record does not reach back to the whole of 2019, such as Florida | no growth since | We have no whole year 2019 for {place}; its first complete year is {year}. The table gives each year against the one before. | |
| 38.32 | Message: a grid area with power plants and no customers | files no demand | EIA lists {place} as power plants only: it has no customers of its own, so there is no electricity use to show. Pick another place. | |
| 38.33 | Message: a place across the border | It files no Form EIA-930 with EIA, so there is no demand to draw for it | {place} lies in {country} and does not report to the federal energy statistics office. Pick a place in the Lower 48. | |
| 38.34 | Message: a place whose figures are not there yet | is written by the data machine from EIA's Form EIA-930 and is not on the site yet | We have no figures for {place} yet. Pick another place, or its region. | |
| 38.35 | Message: a place without a whole year | holds no whole year of demand | We have no whole year for {place}. | |
| 38.36 | Message: a grid area, the section Without the weather | The weather view is built for EIA's regions, not for a single balancing authority | We work this out for whole regions only. {place} lies in {region}: pick that region to see it. | |
| 38.37 | Message: a region's weather figure is missing for a year | A figure is written only when at least 95 percent of its hours hold both demand and weather | We have no figure: a year needs readings of both weather and demand for 95 percent of its hours, and {year} has fewer. | |
| 38.38 | Message: the section Without the weather, always there | (nothing) | For {year} only {regions} has enough weather readings for a whole-year figure. | |
| 38.39 | Message: a day with hours missing | hours are used, so no demand of the whole day is given | {n} of the day's {of} hours were reported, so we give no total. | |
| 38.40 | Message: what a region is | A region's demand here is the sum of its balancing authorities that file demand | EIA sorts the operators of the Lower 48 into thirteen regions, and not by state lines: its Northwest reaches to Nevada and Colorado. A region's figure is given for an hour only when every operator in it reported that hour. | |
| 38.41 | Message: how the figures are made | Every figure is read from the place's file, which the data machine writes with the measures and the screen of hours of the as-metered view | Electricity figures are what each operator reports to EIA, hour by hour; weather is from NOAA, the federal weather agency. We drop false readings and fill in nothing ourselves. A year is the average of its hours, given only when 95 percent are sound. | |
| 38.42 | Message: two counts of nearly the same place | The two differ in | EIA gives one figure for the region and one for its big grid, in two files that can disagree on an hour; the Mid-Atlantic region also has one more small grid area. They differ in {n} of {m} years. The charts above use the region's. | |
| 38.43 | Message: over the table of forecasts, always there | (nothing) | Each operator sends EIA, the day before, its own forecast of demand for every hour. A region's forecast is the operators' forecasts, added up. A miss is the forecast minus the demand that came. | |
| 38.44 | Message: forecasts of wind and sun missing | Wind and solar forecasts not drawn: | We have wind and solar forecasts for Texas and California only, from their grid operators. | |
| 38.45 | Message: a missing figure | not held | we have no figure | |

**Kept as they are:** Show; What a region is; Place; Year by year.

**Defined on this page, on pointing at the word:**

- region: one of the thirteen areas EIA splits the Lower 48 into
- balancing authority: whoever keeps supply equal to demand in one area; the largest are grid operators
- Lower 48: the United States without Alaska and Hawaii
- demand: the power the grid has to supply, averaged over each hour
- gigawatt-hour (GWh): one thousand megawatt-hours, a day's electricity for about thirty-four thousand US homes
- megawatt (MW): one million watts; while it flows, enough for about eight hundred US homes
- EIA: U.S. Energy Information Administration, the federal government's energy statistics office
- we have no figure: nobody has published one that we have found, or we have not collected it
- grid area: the area one balancing authority runs, from one city to many states
- megawatt-hour (MWh): one megawatt for one hour, about what a US home uses in five weeks
- margin of error: the method's largest miss on years kept from it in a test
- what the weather explains: the change to expect from a year's weather alone, judged by the earlier years
- busiest hour: the year's hour of highest demand; the trade calls it peak demand
- grid operator: whoever runs a region's high-voltage grid; in seven regions, also its market

**Where the figure comes from:**

- 17.1 percent, 2025, from `site/data/regions/demand/sw.json`. The average hour went from 11,942.6 to 13,987.4 MW. EIA's region Southwest is six utilities and agencies here, those of Phoenix, Tucson, New Mexico and El Paso among them.
- 2.7 percent, 2025, from `site/data/regions/demand/ny.json`. The file has it as minus 2.73; 'less' says the minus.
- 2019, 2019, from `site/data/regions/demand/sw.json`. 

**To know:**

- Not in the menu by itself, so 'menu' is empty.
- The page opens on Tennessee and the Carolinas; opened on the Southwest and New York it would show the line's own two figures without a click.
- 'From Arizona to El Paso' is my gloss on EIA's region Southwest, taken from the utilities in it (Arizona Public Service, Salt River Project, Tucson, New Mexico, El Paso).
- Grid areas hold bigger swings (Arizona Public Service 31.0 percent more, Los Angeles 7.9 percent less), but a change in what a utility reports can make them, so the line stays with regions.
- 'Has customers' for 'Files demand' is true of every grid area but the plants-only ones; an agency that sells wholesale only would be the exception.
- California's growth is batteries charging (numbers review, C1003-87).
- The sentence that Tennessee's operator missed the peak of the lockdown by 50.26 percent rests on one bad hour; 1.77 is right (C1003-92). No word here repeats it.
- The three coldest days listed leave out the coldest, 23 December 2022 in Tennessee (C1003-93): name the days left out.
- Which states make up a region: the code has no list (site/data/regions/index.json has operators' codes). All three asked for one beside the menu, or a small map; the outlines are in site/data/regions/ba_boundaries.json. Until then the menu's hover can name the region's operators.
- The Southwest's margin of error without the weather prints 0.0 (0.02): two test years happened to fit, while a single day misses by 3.8 percent on average. It reads as perfect. Leave it out, or print the day's miss.
- The table of all regions, ranked, should stand right under the sentence, the partner says: today it is the last thing on the page.
- 'First place' stands on three other pages (prices_compare, storage_places, cost_of_power_allgrids); beside a ranking it reads as the winner.

**What its last readers took it for:**

- The venture partner, who would click: It lets you choose a part of the US and see whether it takes more or less power from the grid than before the pandemic, and at what times of year and day the change shows up.
- The graduate student, who would click: You choose a part of the country, or one power company's territory, and it shows whether that place draws more or less electricity than it did just before the pandemic, and at what times of year and day the difference falls.
- The grid engineer, who would click: It lets you pick a US grid region or a single balancing authority and see how its hourly load has moved since 2019, by year, by month and hour, with the weather taken out, and how far off the day-ahead forecast was.
