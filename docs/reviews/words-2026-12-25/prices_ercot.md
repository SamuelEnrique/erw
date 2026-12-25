# 13. Prices: ERCOT (`/prices?tab=ercot`): labels, buttons and messages

Part of [the new words for every page](../review-2026-12-25-words.md), chain 1007, 25 December 2026. Internal.

A visitor asks: How much more does power cost in Texas in the evening than at midday?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 13.1 | **Title** | ERCOT peak premium | Texas power prices, evening against midday | |
| 13.2 | **Under the title** | real-time prices spread across the day, for each hub and each year since 2015, from ERCOT's settlement point prices. | Evening power in Texas cost USD 14.52 more per megawatt-hour than midday power in 2025, comparing the middle price of each. | |
| 13.3 | **Try first** | (nothing) | Under Place, pick Houston or West Texas: the boxes show how far its evening price ran above midday's. | |
| 13.4 | **In the menu** | ERCOT | Texas (ERCOT), evening against midday | |
| 13.5 | above the title | Every hub and zone | Newest prices, every place | |
| 13.6 | above the title | ERCOT | Texas (ERCOT), evening against midday | |
| 13.7 | above the title | Explorer | Power prices | |
| 13.8 | under the title | Tables and licenses | Sources and licenses | |
| 13.9 | under the title | Ask ERCOT about this view | Ask a question about these prices | |
| 13.10 | under the title | Method | How these figures are worked out | |
| 13.11 | top of the tool | Hub | Place | |
| 13.12 | the options of Place | HB_HUBAVG | Texas average | |
| 13.13 | the options of Year, and the heading | (partial) | so far | |
| 13.14 | the first box | Median, all intervals | Middle price, whole day | |
| 13.15 | the second box | 99.9th percentile | Price that one quarter-hour in a thousand passed | |
| 13.16 | the third box | Worst-interval multiple (P99.9 / median) | That price, as a multiple of the middle price | |
| 13.17 | the fourth box | Peak-block IQR | Range of evening prices, middle half | |
| 13.18 | the fifth box | All-interval IQR | Range of all prices, middle half | |
| 13.19 | the sixth box | Peak minus midday median | Evening price less midday price | |
| 13.20 | the seventh box | Midday minimum | Lowest midday price | |
| 13.21 | the eighth box | Intervals at or above 1,000 USD/MWh | Quarter-hours at USD 1,000 or more | |
| 13.22 | the ninth box | Intervals at or below 0 | Quarter-hours when power was free, or less than free | |
| 13.23 | the tenth box | Intervals in the period | Quarter-hours counted | |
| 13.24 | above the first chart | Distribution by time of day, USD/MWh | How far prices ranged, by time of day | |
| 13.25 | the first chart and the rows under it | Peak | Evening, 4 to 9 pm | |
| 13.26 | the first chart and the rows under it | Midday | Midday, noon to 4 pm | |
| 13.27 | the first chart and the rows under it | Overnight | Night and morning, 9 pm to noon | |
| 13.28 | the first chart and the rows under it | All intervals | Whole day | |
| 13.29 | the rows under the first chart | Q1 | Lowest, Lower quarter, Middle, Upper quarter, Highest | |
| 13.30 | above the second chart | by year | {place}, year by year | |
| 13.31 | above the third chart | by month: median price by block | {place}, month by month, by time of day | |
| 13.32 | the third chart's lines | Peak median | Evening | |
| 13.33 | Message, when the year chosen is not over | intervals: the year is not over, and the figures cover only the intervals so far. | The year is not over: these figures cover {n} of its {total} quarter-hours. | |
| 13.34 | Message, always, under the title | Last input interval: | Prices counted up to {time} on {date}, Texas time. | |
| 13.35 | Message, when one figure is missing for the place and year chosen | row for this hub and year | not in ERW | |
| 13.36 | Message, when no figure at all for the place and year chosen | no block summaries for this hub and year | We have no prices for {place} in {year}. Choose another year. | |
| 13.37 | Message, when a time of day lacks one of its five figures | statistics | A price is missing for this time of day, so its bar is not drawn. | |
| 13.38 | Message, always, under the first chart | Box: Q1 to Q3, accent mark the median, whiskers to the min and max. The price axis is drawn around the boxes; a whisker that reaches past it stops at its edge. | Half of all prices lie inside the box, and the line in it is the middle price. The thin lines run out to the lowest and the highest; one that would leave the chart stops at its edge. The rows give every figure. | |
| 13.39 | Message, always, under the second chart | Each point is one ERCOT operating year; the last year is partial. | One point a year; the last covers the year so far. | |
| 13.40 | Message, always, in the note under a chart | Blocks by the local (America/Chicago) hour an interval starts: overnight 21:00 to 12:00, midday 12:00 to 16:00, peak 16:00 to 21:00 | Hours by the clock in Texas, every day of the year, weekends and holidays included. | |
| 13.41 | Message, when the yearly prices did not load | the table returned no rows | The Texas prices did not load. Reload the page in a minute. | |
| 13.42 | Message, when the monthly prices did not load | ercot_peak_premium_monthly | The monthly prices did not load. Reload the page in a minute; the yearly figures above are not affected. | |

**Kept as they are:** Year.

**Defined on this page, on pointing at the word:**

- ERCOT: Electric Reliability Council of Texas, the grid operator for most of Texas
- wholesale price: what power costs before a utility delivers it, not what a home pays
- real-time price: the price set minutes before the power is used
- USD per megawatt-hour: the wholesale price of power; ten of these is one cent a kilowatt-hour
- hub: a group of points whose average price stands for an area
- median: the middle value, with half of the others above it and half below
- evening premium: how much more power costs in the evening than at midday
- middle half: the half of all prices nearest the middle, leaving a quarter on either side
- not in ERW: we do not have this figure

**Where the figure comes from:**

- 14.52, 2025, from `docs/reviews/explore-model-audit-2026-11-26/ercot_tab_first_state.html`. The tile 'Peak minus midday median' of the tab as it opens (the Texas average, 2025): 37.04 from 4 to 9 pm less 22.52 from noon to 4 pm. The tab reads a database, so the figure is copied from the tab's own page as an audit saved it on 26 November 2026. The year 2025 is complete, and the reader of 22 December saw the same 14.52. The numbers review does not name this page.

**To know:**

- This tab and /explore/ercot-peak-premium draw the same two tables for the same six places. One of them would do; the other page compares two years and is the better one.
- The chart 'year by year' draws the range of evening prices and the middle price, and not evening less midday, which the title promises. That figure is in the same table, for every year.
- 'Quarter-hours when power was free, or less than free' is a wholesale price at or below zero: no home was paid. If that is too loose, use 'Quarter-hours at zero or below'.
- 'Evening' starts at 4 pm. In a Texas summer that is afternoon; the hours stand beside the word everywhere.

**What its last readers took it for:**

- The venture partner, who would click: It tells me how much more electricity sells for in the evening than in the early afternoon on the Texas grid, by area and by year, which I take to be the gap a battery business lives on, though the page never says so.
- The graduate student, who would click: It shows how much more electricity sells for in Texas late in the day than in the early afternoon, before it reaches anyone's home bill, and lets you compare parts of the state and different years.
- The grid engineer, who would click: It measures how much dearer wholesale power on the ERCOT grid gets late in the day than in the early afternoon, area by area and year by year, and counts how often the price spiked or went negative.
