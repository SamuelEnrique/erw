# 14. One hub's prices (`/prices/ercot%3AHB_HUBAVG`): labels, buttons and messages

Part of [the new words for every page](../review-2026-12-25-words.md), chain 1007, 25 December 2026. Internal.

A visitor asks: What has wholesale power cost in Texas over the last thirty days, hour by hour?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 14.1 | **Title** | ERCOT, Hub Average | Wholesale power in Texas, hour by hour | |
| 14.2 | **Under the title** | (nothing) | The day-ahead price of wholesale power in Texas averaged USD 23.40 per megawatt-hour over the thirty days to 24 December 2026, a little over two cents a kilowatt-hour. | |
| 14.3 | **Try first** | (nothing) | Under Compare with, pick Southern California: a table shows in how many hours of the last thirty days Texas was cheaper. | |
| 14.4 | the browser's tab, and a search result | prices | {place} wholesale power price | |
| 14.5 | above the title | Prices | Power prices | |
| 14.6 | under the table (today: under the title) | The operator's code: | ERCOT's own code for this price: {HB_HUBAVG} | |
| 14.7 | above the chart | Latest real-time interval: | Real-time price at {time}, {Texas} time | |
| 14.8 | the chart's lines | Day-ahead, hourly settlement point price | Day-ahead price | |
| 14.9 | the chart's lines | Real time, 15-minute settlement point price | Real-time price | |
| 14.10 | under the chart | Real time is the accent line, day-ahead the stepped grey line | The colored line is the real-time price; the gray steps are the day-ahead price | |
| 14.11 | the table | Market | Price | |
| 14.12 | the table | Table | Source | |
| 14.13 | the table | Intervals | Prices counted | |
| 14.14 | the hover of Prices counted | intervals from | {n} of the {total} prices published in the period. Days with none: {days} | |
| 14.15 | the table | Min | Lowest | |
| 14.16 | the hover of the lowest and the highest price | The lowest interval starts | The lowest price came at {time} on {date}, {Texas} time | |
| 14.17 | the table, a row | on-peak | Real-time, peak hours | |
| 14.18 | the hover of peak hours | Hours ending 7 to 22 local (06:00 to 22:00), | 6 am to 10 pm {Texas} time, Monday to Friday, except six national holidays | |
| 14.19 | the hover of off-peak hours | Every other hour: the nights, | All other hours: nights, weekends and six national holidays | |
| 14.20 | the table, last row | Real time less day-ahead | Real-time price minus day-ahead price, same hours | |
| 14.21 | the table, last row | the hours both hold | the hours with both prices | |
| 14.22 | under the table | less | Compare with | |
| 14.23 | the first option of Compare with | Choose a hub to compare | Pick another place | |
| 14.24 | the comparison table | A less B, USD/MWh | {Texas} minus {Southern California}, USD per megawatt-hour | |
| 14.25 | the comparison table | Hours | Hours compared | |
| 14.26 | the comparison table | Hours below zero | Hours when {Texas} was cheaper | |
| 14.27 | Message: always, under the title | (nothing) | This is the plain average of four of ERCOT's hubs: North, South, Houston and West. The last 30 days, in Central time. | |
| 14.28 | Message: always, under the newest price | The chart and table below are filled once a day, to the end of the last full day. | This price is read every 15 minutes. The chart and the table are filled once a day, so they can end up to a day earlier. | |
| 14.29 | Message: a grid whose real-time prices are not drawn | this page draws no | We have no real-time history for {grid}. The price above is the newest one published. | |
| 14.30 | Message: the real-time prices did not load | real time | The real-time prices did not load. Reload the page in a minute. | |
| 14.31 | Message: a place whose prices may not be shown (New York, New England) | are held, not shown | not shown without its publisher's permission | |
| 14.32 | Message: a place in the Midwest (MISO) | are held, not shown | not shown while we review MISO's terms | |
| 14.33 | Message: no price in the last 30 days | for this entity in the last 30 days | We have no {real-time} price for this place from the last 30 days. | |
| 14.34 | Message: always, under the table | Min, mean and max of every interval held from 30 days before the page was drawn, USD/MWh, computed on this page from the rows charted above. | USD per megawatt-hour, over the last 30 days. The day-ahead price is set a day early, so its row can end a day or two later than the real-time one. | |
| 14.35 | Message: two places with no full hour in common | no hour held whole by both | We do not have a full hour of prices for both places, so there is nothing to compare. Choose another place. | |

**Kept as they are:** From; Compare; Median.

**Defined on this page, on pointing at the word:**

- hub: a set of points on the wires whose average price stands for an area
- zone: an area where everyone buying power for customers pays one average price
- ERCOT: Electric Reliability Council of Texas, the grid operator for most of Texas
- day-ahead price: the price an auction sets the day before for each hour's power
- real-time price: the price set every few minutes as the power is used
- Texas average (ERCOT): the plain average of prices at Texas's four main trading hubs
- USD per megawatt-hour: the unit wholesale power is priced in; USD 10 is one cent a kilowatt-hour
- peak hours: 6 a.m. to 10 p.m. on working days; California's market adds Saturdays
- off-peak hours: nights, Sundays, holidays and, outside California, Saturdays
- median: the middle value, with half of the others above it and half below
- UTC: the world's standard clock, in winter six hours ahead of Texas, eight of California
- not shown without its publisher's permission: its publisher must agree in writing before we show it, and has not yet
- we have no figure: nobody has published one that we have found, or we have not collected it
- MISO: Midcontinent Independent System Operator, the grid operator from Minnesota to Louisiana
- megawatt-hour (MWh): one megawatt for one hour, about what a US home uses in five weeks

**Where the figure comes from:**

- 23.40, 24 December 2026, from `site/data/board.json`. The Texas average (HB_HUBAVG), day-ahead: the price board's own average of thirty daily averages, the last of them 24 December. This page reads a database and works the same average out in its table, row Day-ahead, column Average; the page prints its own. 'A little over two cents' is 23.40 over ten: USD 10 per megawatt-hour is one cent a kilowatt-hour. The board's row stops at 24 December (C1003-11); its figure for that day is not in question.

**To know:**

- One page serves every place, so the title is a pattern: 'Wholesale power in {place}, hour by hour'. For the others: at the Houston hub; in Southern California; on the central plains, north.
- All times on the page are in UTC. The words above give the place's own time, which the code must work out; until then they must say UTC. A daily average must run over the place's own day.
- The Texas average is ERCOT's average of four of its trading hubs. That is most of Texas, not all of it: El Paso and parts of the Panhandle and the east are on other grids.
- The cents a kilowatt-hour are the bridge to a home's bill, and the page must work them out with the price. If it cannot, stop the sentence at the date.
- 25 December was Christmas Day, when the average fell to USD 9.37. The line takes thirty days so that no holiday stands for the usual price.
- C1003-97: for the West Texas hub the newest three days of December may be missing from what the page reads. That is code.

**What its last readers took it for:**

- The venture partner, who would click: To look up what electricity sells for in bulk in Texas, right now and over the past month, and set it against another part of the country.
- The graduate student, who would click: It shows what electricity cost in bulk in Texas through each hour of the past month, the price agreed the day before against the price on the day itself, and lets me set Texas beside another part of the country.
- The grid engineer, who would click: It shows what a megawatt-hour cost on the ERCOT market over the past month, the price fixed the day before against the price on the day, and lets you set it beside another region's.
