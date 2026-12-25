# 5. Prices (`/prices`): labels, buttons and messages

Part of [the new words for every page](../review-2026-12-25-words.md), chain 1007, 25 December 2026. Internal.

A visitor asks: What does wholesale power cost at this hour in Texas, California and the central plains?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 5.1 | **Title** | Power prices | Wholesale power prices in Texas, California and the central plains | |
| 5.2 | **Under the title** | The newest real-time and day-ahead power prices at every public hub and zone of six ISOs, refreshed every 15 minutes, from each ISO's market data. | On Christmas Day, 25 December 2026, the day-ahead price of wholesale power averaged USD 44.93 per megawatt-hour in Northern California and USD 9.37 in Texas. | |
| 5.3 | **Try first** | Select a hub or zone for its last 30 days. | Press Texas average, in the first table: a chart shows its last thirty days, hour by hour. | |
| 5.4 | **In the menu** | Prices | Power prices | |
| 5.5 | above the title | Every hub and zone | Newest prices, every place we show | |
| 5.6 | above the title | ERCOT | Texas prices, evening against early afternoon | |
| 5.7 | under the title | Tables and licenses | Sources and licenses | |
| 5.8 | under the title | where power is cheap | Compare every place over the last month or the last year | |
| 5.9 | under the title | Method | How these figures are worked out | |
| 5.10 | above each grid's table | ERCOT | Texas (ERCOT) | |
| 5.11 | every table | Hub or zone | Place | |
| 5.12 | every table, first column | HB_HUBAVG | Texas average | |
| 5.13 | California's table, first column | TH_SP15_GEN-APND | Southern California | |
| 5.14 | the central plains' table, first column | SPPNORTH_HUB | Central plains, north | |
| 5.15 | every table, beside one place | main | our pick to stand for this grid | |
| 5.16 | every table | Real time, USD/MWh | Real-time price, USD per megawatt-hour | |
| 5.17 | every table | Interval start (UTC) | Starting at, {Texas} time | |
| 5.18 | every table, after the time | 15-minute settlement point price | for 15 minutes | |
| 5.19 | every table | Day-ahead, this hour or the newest held, USD/MWh | Day-ahead price for this hour, USD per megawatt-hour | |
| 5.20 | every table | Hour start (UTC) | Hour starting, {Texas} time | |
| 5.21 | every table, beside the hour | (newest held) | (an earlier hour, the newest we have) | |
| 5.22 | Message: always, under the title: the grid with no table | prices are licensed for internal use and are not shown. | We show Texas, California and the central plains. Prices for PJM (New Jersey to Illinois), New York and New England need their publishers' permission to be shown here, and we are reviewing MISO's terms. Most of the Southeast and West have no such market. | |
| 5.23 | Message: always, under the title | refreshed every 15 minutes | Real-time prices are read every 15 minutes, day-ahead prices once a day, at {eleven} hubs. | |
| 5.24 | Message: New York and New England: both price cells | license needed | not shown without its publisher's permission | |
| 5.25 | Message: the Midwest (MISO): both price cells | license needed | not shown while we review MISO's terms | |
| 5.26 | Message: the read of the newest prices failed | real-time prices | The real-time prices did not load. Reload the page in a minute; the day-ahead prices below are not affected. | |
| 5.27 | Message: the read of one grid's day-ahead prices failed | day-ahead | The day-ahead prices for {grid} did not load. Reload the page in a minute. | |
| 5.28 | Message: a grid with no price at all in the last day | rows in latest_prices or | We have no price for {grid} from the last day. The operator may be late, or our reading of it may have failed; each place's page still has its last month. | |
| 5.29 | Message: a place with no real-time price | no data: not in latest_prices | no real-time price yet | |
| 5.30 | Message: a place with no day-ahead price in the last day | row since | no day-ahead price since {time}, {Texas} time | |
| 5.31 | Message: the hover of an earlier hour's day-ahead price | no data: this hour is not in | The day-ahead price for this hour has not reached us yet. The newest we have is for the hour starting {time}, {Texas} time. | |

**Kept as they are:** Houston hub.

**Defined on this page, on pointing at the word:**

- wholesale price: what power costs before a utility delivers it, not what most homes pay
- real-time price: the price set every few minutes as the power is used
- day-ahead price: the price an auction sets the day before for each hour's power
- Texas average (ERCOT): the plain average of prices at Texas's four main trading hubs
- USD per megawatt-hour: the unit wholesale power is priced in; USD 10 is one cent a kilowatt-hour
- megawatt-hour (MWh): one megawatt for one hour, about what a US home uses in five weeks
- hub: a set of points on the wires whose average price stands for an area
- zone: an area where everyone buying power for customers pays one average price
- grid operator: whoever runs a region's high-voltage grid; in seven regions, also its market
- UTC: the world's standard clock, in winter six hours ahead of Texas, eight of California
- ERCOT: Electric Reliability Council of Texas, the grid operator for most of Texas
- CAISO: California Independent System Operator, the grid operator for most of California
- SPP: Southwest Power Pool, the grid operator from North Dakota to the Texas Panhandle
- MISO: Midcontinent Independent System Operator, the grid operator from Minnesota to Louisiana
- PJM: PJM Interconnection, the grid operator from New Jersey to Illinois
- NYISO: New York Independent System Operator, the grid operator for New York State
- ISO-NE: ISO New England, the grid operator for the six New England states
- not shown without its publisher's permission: its publisher must agree in writing before we show it, and has not yet
- we have no figure: nobody has published one that we have found, or we have not collected it

**Where the figure comes from:**

- 44.93, 25 December 2026, from `site/data/board.json`. The price board's table of the week, the day's average day-ahead price in Northern California (NP15): the mean of the 24 hours of California's own day. This page reads a database, so the figure comes from the board's own file.
- 9.37, 25 December 2026, from `site/data/board.json`. The same table and the same day, the Texas average (HB_HUBAVG). The numbers review calls 9.37 the right figure for 25 December (C1003-11). 'Christmas Day' is the calendar's word and is printed only on a holiday; the two places stay the same from day to day.

**To know:**

- Menu: 'Prices' sits beside 'Price board' and is read as the same thing, so 'Power prices' is offered. Samuel chose the old name; his word decides.
- All times on the page are in UTC. The words above give the place's own time, which the code must work out (whenWords in site/lib/pricehub.ts does it already). Until then the heads must read: Starting at (UTC).
- C1003-96 is mended in the words: the count of hubs must come from the rows. C1003-95 and 97 to 99 stand with the comparison and the Texas tab.
- Two places are fixed in the line so that a reader meets the same pair each day. Texas can fall to zero or below; then the sentence still holds, since it gives dollars and no ratio.
- The readers asked why California cost so much more. No file of ours says why, so the line does not either.
- The table of MISO prints 'license needed' because its rows go through the same gate as New York's; the words for MISO are Samuel's own and are already on the price board.

**What its last readers took it for:**

- The venture partner, who would click: It is a price board for bulk electricity: what it trades for in the regional US markets right now, what it was priced at the day before, and how that moved over the past month.
- The graduate student, who would click: It lets you check what electricity is selling for in bulk at the moment, before it ever becomes a household bill, and see how much that differs from one part of the country to another.
- The grid engineer, who would click: It lists the latest real-time and day-ahead wholesale prices at the main trading points of the US power markets it is allowed to show, which comes down to Texas, California and the central plains, with a month of hourly history behind each one.
