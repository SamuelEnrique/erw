# 14. One hub's prices (`/prices/ercot%3AHB_HUBAVG`): labels, buttons and messages

Part of [the new words for every page](../review-2026-12-25-words.md), chain 1007, 25 December 2026. Internal.

A visitor asks: What has power cost in Texas over the last month, hour by hour?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 14.1 | **Title** | ERCOT, Hub Average | Texas average power price, hour by hour | |
| 14.2 | **Under the title** | (nothing) | The day-ahead price of power in Texas averaged USD 9.37 per megawatt-hour on 25 December 2026, a third of what it was the day before. | |
| 14.3 | **Try first** | (nothing) | Pick a second place under Compare with: a table shows how far apart the two prices ran over the month. | |
| 14.4 | the browser's tab, and a search result | prices | {place} power price | |
| 14.5 | above the title | Prices | Power prices | |
| 14.6 | under the title | The operator's code: | {grid operator} calls it {code}. The last 30 days, times in UTC. | |
| 14.7 | above the chart | Latest real-time interval: | Real-time price at {time} UTC | |
| 14.8 | the chart's lines | Day-ahead, hourly settlement point price | Day-ahead price | |
| 14.9 | the chart's lines | Real time, 15-minute settlement point price | Real-time price | |
| 14.10 | under the chart | Real time is the accent line, day-ahead the stepped grey line | The colored line is the real-time price, the gray steps the day-ahead price | |
| 14.11 | the table | Market | Price | |
| 14.12 | the table | Table | Source | |
| 14.13 | the table | Intervals | Prices counted | |
| 14.14 | the hover of Prices counted | intervals from | {n} of the {total} prices published in the period. Days with none: {days} | |
| 14.15 | the table | Min | Lowest | |
| 14.16 | the hover of the lowest and the highest price | The lowest interval starts | The lowest price came at {local time}, {time} UTC | |
| 14.17 | the table, a row | on-peak | Real-time, peak hours | |
| 14.18 | the hover of peak hours | Hours ending 7 to 22 local (06:00 to 22:00), | 6 am to 10 pm, Monday to Friday, except six national holidays | |
| 14.19 | the hover of off-peak hours | Every other hour: the nights, | Every other hour: nights, weekends and six national holidays | |
| 14.20 | the table, last row | Real time less day-ahead | Real-time price less day-ahead price, same hours | |
| 14.21 | the table, last row | the hours both hold | the hours with both prices | |
| 14.22 | under the table | less | Compare with | |
| 14.23 | the first option of Compare with | Choose a hub to compare | Choose a second place | |
| 14.24 | the comparison table | A less B, USD/MWh | {place} less {second place}, USD per megawatt-hour | |
| 14.25 | the comparison table | Hours | Hours compared | |
| 14.26 | the comparison table | Median | Middle | |
| 14.27 | the comparison table | Hours below zero | Hours {place} was cheaper | |
| 14.28 | Message, always, under the newest price | The chart and table below are filled once a day, to the end of the last full day. | This price is read every 15 minutes. The chart and the table are filled once a day, so they end a little earlier. | |
| 14.29 | Message, when a grid whose real-time prices are not drawn | this page draws no | We have no real-time history for {grid}. The price above is the newest one published. | |
| 14.30 | Message, when the real-time prices did not load | real time | The real-time prices did not load. Reload the page in a minute. | |
| 14.31 | Message, when a place whose prices may not be shown (New York, New England) | are held, not shown | license needed | |
| 14.32 | Message, when a place in the Midwest (MISO) | are held, not shown | paused while terms are reviewed | |
| 14.33 | Message, when no price in the last 30 days | for this entity in the last 30 days | We have no {real-time} price for this place from the last 30 days. | |
| 14.34 | Message, always, under the table | Min, mean and max of every interval held from 30 days before the page was drawn, USD/MWh, computed on this page from the rows charted above. | USD per megawatt-hour, over the last 30 days. Tomorrow's day-ahead prices are published today, so that row can end a day later than the real-time one. | |
| 14.35 | Message, when two places with no full hour in common | no hour held whole by both | We do not have a full hour of prices for both places, so there is nothing to compare. Choose another place. | |

**Kept as they are:** From; Compare.

**Defined on this page, on pointing at the word:**

- hub: a group of points whose average price stands for an area
- zone: an area whose buyers pay one average price for power
- ERCOT: Electric Reliability Council of Texas, the grid operator for most of Texas
- day-ahead price: the price set the day before for each hour's power
- real-time price: the price set minutes before the power is used
- USD per megawatt-hour: the wholesale price of power; ten of these is one cent a kilowatt-hour
- peak hours: 6 a.m. to 10 p.m. on working days; in California, Saturdays too
- off-peak hours: nights, Sundays, holidays and, outside California, Saturdays
- median: the middle value, with half of the others above it and half below
- UTC: the world's standard clock, five hours ahead of New York in winter
- license needed: the publisher's permission is needed before this figure can be shown here
- not in ERW: we do not have this figure

**Where the figure comes from:**

- 9.37, 25 December 2026, from `site/data/board.json`. The Texas average (HB_HUBAVG) in the price board's table of the week, the figure the numbers review calls right for 25 December (C1003-11). 'A third' is 9.37 over 27.88, the day before's average, which stands in the same file (row ercot-hb-hubavg-da) and which the review names with the change of 18.51. This page reads a database, so both are copied from the board's own file.

**To know:**

- One page serves every place, so the title is a pattern: '{place} power price, hour by hour'. For the other places the names are those of /prices (Houston, West Texas, Southern California, Central plains, north).
- The Texas average is ERCOT's average of its four trading hubs. That is most of Texas, not all of it: El Paso and parts of the Panhandle and the east are on other grids.
- 'A third of what it was the day before' is true of 25 December. The page must work the change out itself each day ('a third more than', 'much the same as'); if it cannot, stop the sentence at the date.
- 'Tomorrow's day-ahead prices are published today' uses two words the brief bars for a figure. Here they describe how the market works, not a figure.

**What its last readers took it for:**

- The venture partner, who would click: Checking what wholesale electricity has been trading for in Texas, now and over the past month, and setting it against another market.
- The graduate student, who would click: It shows what electricity sold for in Texas in each hour of the past month, once as agreed the day before and once as it came out at the last minute, and lets you hold that against another part of the country.
- The grid engineer, who would click: It tracks what wholesale power cost at ERCOT's hub average over the last 30 days, day-ahead against real-time, and lets you set it against a hub or zone in another market.
