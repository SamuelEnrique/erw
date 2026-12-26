# 13. Prices: ERCOT (`/prices?tab=ercot`): labels, buttons and messages

Part of [the new words for every page](../review-2026-12-25-words.md), chain 1007, 25 December 2026. Internal.

A visitor asks: How much more does wholesale power cost in Texas in the evening than in the early afternoon?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 13.1 | **Title** | ERCOT peak premium | Wholesale power prices in Texas, evening against early afternoon | |
| 13.2 | **Under the title** | real-time prices spread across the day, for each hub and each year since 2015, from ERCOT's settlement point prices. | In 2025 the median real-time price of wholesale power in Texas was USD 37.04 per megawatt-hour from four to nine in the evening, and USD 22.52 from noon to four. | |
| 13.3 | **Try first** | (nothing) | Under Place, pick West Texas hub, and read the figure named How much more the evening cost. | |
| 13.4 | **In the menu** | ERCOT | Texas (ERCOT), evening against midday | |
| 13.5 | above the title | Every hub and zone | Newest prices, every place we show | |
| 13.6 | above the title | ERCOT | Texas prices, evening against early afternoon | |
| 13.7 | above the title | Explorer | Power prices | |
| 13.8 | under the title | Tables and licenses | Sources and licenses | |
| 13.9 | under the title | Ask ERCOT about this view | Ask about these Texas prices | |
| 13.10 | under the title | Method | How these figures are worked out | |
| 13.11 | top of the tool | Hub | Place | |
| 13.12 | the options of Place | HB_HUBAVG | Texas average | |
| 13.13 | the options of Year, and the heading | (partial) | so far | |
| 13.14 | the first box | Median, all intervals | Median price, whole day | |
| 13.15 | the second box | 99.9th percentile | Only one quarter-hour in a thousand cost more than this | |
| 13.16 | the third box | Worst-interval multiple (P99.9 / median) | The one-in-a-thousand price, as a multiple of the median | |
| 13.17 | the fourth box | Peak-block IQR | Range that holds the middle half of evening prices | |
| 13.18 | the fifth box | All-interval IQR | Range that holds the middle half of all prices | |
| 13.19 | the sixth box | Peak minus midday median | How much more the evening cost | |
| 13.20 | the seventh box | Midday minimum | Lowest early afternoon price | |
| 13.21 | the eighth box | Intervals at or above 1,000 USD/MWh | Quarter-hours at USD 1,000 per MWh or more | |
| 13.22 | the ninth box | Intervals at or below 0 | Quarter-hours at a price of zero or below | |
| 13.23 | the tenth box | Intervals in the period | Quarter-hours counted | |
| 13.24 | above the first chart | Distribution by time of day, USD/MWh | How far prices ranged, by time of day | |
| 13.25 | the first chart and the rows under it | Peak | Evening, 4 to 9 pm | |
| 13.26 | the first chart and the rows under it | Midday | Early afternoon, noon to 4 pm | |
| 13.27 | the first chart and the rows under it | Overnight | Night and morning, 9 pm to noon | |
| 13.28 | the first chart and the rows under it | All intervals | Whole day | |
| 13.29 | the rows under the first chart | Q1 | Lowest; Lower quarter ends at; Median; Upper quarter starts at; Highest | |
| 13.30 | above the second chart | by year | {place}, year by year: how widely evening prices ranged, and the whole day's median | |
| 13.31 | above the third chart | by month: median price by block | {place}, median price month by month, by time of day | |
| 13.32 | the third chart's lines | Peak median | Evening | |
| 13.33 | Message: the year chosen is not over | intervals: the year is not over, and the figures cover only the intervals so far. | The year is not over: these figures cover {n} of its {total} quarter-hours. | |
| 13.34 | Message: always, under the title | Last input interval: | Prices counted up to {time} on {date}, US Central time. | |
| 13.35 | Message: the hover of Ask about these Texas prices | (nothing) | An AI model answers from our data and shows where each figure comes from. | |
| 13.36 | Message: one figure is missing for the place and year chosen | row for this hub and year | we have no figure | |
| 13.37 | Message: no figure at all for the place and year chosen | no block summaries for this hub and year | We have no prices for {place} in {year}. Choose another year. | |
| 13.38 | Message: a time of day lacks one of its five figures | statistics | A price is missing for this time of day, so its bar is not drawn. | |
| 13.39 | Message: always, under the first chart | Box: Q1 to Q3, accent mark the median, whiskers to the min and max. The price axis is drawn around the boxes; a whisker that reaches past it stops at its edge. | Half of the prices in each row lie inside its box, and the line in it is that row's median. The thin lines run out to the lowest and the highest; one that would leave the chart stops at its edge. | |
| 13.40 | Message: always, under the second chart | Each point is one ERCOT operating year; the last year is partial. | One point a year; the last covers the year so far. | |
| 13.41 | Message: always, in the note under a chart | Blocks by the local (America/Chicago) hour an interval starts: overnight 21:00 to 12:00, midday 12:00 to 16:00, peak 16:00 to 21:00 | Hours are US Central time, on every day of the year, weekends and holidays included. The Texas average is the plain average of four of ERCOT's hubs: North, South, Houston and West. | |
| 13.42 | Message: the yearly prices did not load | the table returned no rows | The Texas prices did not load. Reload the page in a minute. | |
| 13.43 | Message: the monthly prices did not load | ercot_peak_premium_monthly | The monthly prices did not load. Reload the page in a minute; the yearly figures above are not affected. | |

**Kept as they are:** Year.

**Defined on this page, on pointing at the word:**

- ERCOT: Electric Reliability Council of Texas, the grid operator for most of Texas
- wholesale price: what power costs before a utility delivers it, not what most homes pay
- real-time price: the price set every few minutes as the power is used
- Texas average (ERCOT): the plain average of prices at Texas's four main trading hubs
- USD per megawatt-hour: the unit wholesale power is priced in; USD 10 is one cent a kilowatt-hour
- hub: a set of points on the wires whose average price stands for an area
- median: the middle value, with half of the others above it and half below
- middle half: the half of all prices nearest the middle, leaving a quarter on either side
- we have no figure: nobody has published one that we have found, or we have not collected it
- Texas average over single points: the plain average of every single point in Texas's four hubs
- megawatt-hour (MWh): one megawatt for one hour, about what a US home uses in five weeks

**Where the figure comes from:**

- 37.04, 2025, from `docs/reviews/explore-model-audit-2026-11-26/ercot_tab_first_state.html`. The tab as it opens (the Texas average, 2025), the row Peak under its first chart, median, printed there as 37.04: every quarter-hour from 4 to 9 pm of the year, US Central time. The tab reads a database, so the figure is copied from the tab's own page as an audit saved it on 26 November 2026. 2025 is complete, and the reader of 22 December saw the same difference, 14.52. The numbers review does not call these two wrong.
- 22.52, 2025, from `docs/reviews/explore-model-audit-2026-11-26/ercot_tab_first_state.html`. The same page, the row Midday, noon to 4 pm. 37.04 minus 22.52 is 14.52, the page's own figure Peak minus midday median, which the first thing to try names.

**To know:**

- The figure that answers the title, How much more the evening cost, is the sixth of ten equal ones. It should lead: that is code.
- This tab and /explore/ercot-peak-premium draw the same two tables for the same six places. One of them would do; the other page compares two years and is the better one.
- The yearly chart does not draw the evening against the early afternoon, which the title promises. That figure is in the same table, for every year.
- C1003-97: for the West Texas hub the page's December stops three days early (28.475 and 14.05, where 28.74 and 14.40 are right). The year 2025 is not touched; the mend is code.
- 'Evening' starts at 4 pm. In a Texas summer that is afternoon; the hours stand in the line and beside the word everywhere.
- Once 2026 is over the line must be filled from its template with the newest full year.
- Two rules changed inside the years shown: the highest price allowed fell from USD 9,000 to 5,000 per megawatt-hour in 2022, and a new real-time market began on 5 December 2025 (C1003-136). One sentence with both dates belongs under the chart by year, once ERCOT's notices are read.

**What its last readers took it for:**

- The venture partner, who would click: It tells me how much more electricity sells for in the evening than in the early afternoon on the Texas grid, by area and by year, which I take to be the gap a battery business lives on, though the page never says so.
- The graduate student, who would click: It shows how much more electricity sells for in Texas late in the day than in the early afternoon, before it reaches anyone's home bill, and lets you compare parts of the state and different years.
- The grid engineer, who would click: It measures how much dearer wholesale power on the ERCOT grid gets late in the day than in the early afternoon, area by area and year by year, and counts how often the price spiked or went negative.
