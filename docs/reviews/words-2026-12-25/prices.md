# 5. Prices (`/prices`): labels, buttons and messages

Part of [the new words for every page](../review-2026-12-25-words.md), chain 1007, 25 December 2026. Internal.

A visitor asks: What does wholesale power cost at this hour in each part of the country?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 5.1 | **Title** | Power prices | US wholesale power prices, hour by hour | |
| 5.2 | **Under the title** | The newest real-time and day-ahead power prices at every public hub and zone of six ISOs, refreshed every 15 minutes, from each ISO's market data. | Wholesale power cost 4.8 times as much in Northern California as in Texas on 25 December 2026; each grid sets its own price, every few minutes. | |
| 5.3 | **Try first** | Select a hub or zone for its last 30 days. | Press the name of the place nearest you to see its last month of prices, hour by hour. | |
| 5.4 | **In the menu** | Prices | Power prices | |
| 5.5 | above the title | Every hub and zone | Newest prices, every place | |
| 5.6 | above the title | ERCOT | Texas (ERCOT), evening against midday | |
| 5.7 | under the title | Tables and licenses | Sources and licenses | |
| 5.8 | under the title | where power is cheap | Compare every place over the last month or the last year | |
| 5.9 | under the title | Method | How these prices are gathered | |
| 5.10 | above each grid's table | ERCOT | Texas (ERCOT) | |
| 5.11 | every table | Hub or zone | Place | |
| 5.12 | every table, first column | HB_HUBAVG | Texas average | |
| 5.13 | California's table, first column | TH_SP15_GEN-APND | Southern California | |
| 5.14 | the central plains' table, first column | SPPNORTH_HUB | Central plains, north | |
| 5.15 | Texas's table, first column | Houston load zone | Houston, price buyers pay | |
| 5.16 | every table, beside one place | main | the price quoted for this grid | |
| 5.17 | every table | Real time, USD/MWh | Real-time price, USD per megawatt-hour | |
| 5.18 | every table | Interval start (UTC) | From this time (UTC) | |
| 5.19 | every table, after the time | 15-minute settlement point price | for 15 minutes | |
| 5.20 | every table | Day-ahead, this hour or the newest held, USD/MWh | Day-ahead price for this hour, USD per megawatt-hour | |
| 5.21 | every table | Hour start (UTC) | Hour starting (UTC) | |
| 5.22 | every table, beside the hour | (newest held) | (an earlier hour, the newest we have) | |
| 5.23 | Message, always, under the title: the grid with no table | prices are licensed for internal use and are not shown. | Prices for the Mid-Atlantic (PJM) are missing. Anyone can read them on PJM's own site; showing them here takes a license, and we do not have one yet. | |
| 5.24 | Message, when the Midwest (MISO): both price cells | license needed | paused while terms are reviewed | |
| 5.25 | Message, when the read of the newest prices failed | real-time prices | The real-time prices did not load. Reload the page in a minute; the day-ahead prices below are not affected. | |
| 5.26 | Message, when the read of one grid's day-ahead prices failed | day-ahead | The day-ahead prices for {grid} did not load. Reload the page in a minute. | |
| 5.27 | Message, when a grid with no price at all in the last day | rows in latest_prices or | We have no price for {grid} from the last day. The operator may be late, or our reading of it may have failed; each place's page still has its last month. | |
| 5.28 | Message, when a place with no real-time price | no data: not in latest_prices | no real-time price yet | |
| 5.29 | Message, when a place with no day-ahead price in the last day | row since | no day-ahead price since {time} UTC | |
| 5.30 | Message, when the hover of an earlier hour's day-ahead price | no data: this hour is not in | The day-ahead price for this hour has not reached us yet. The newest we have is for the hour starting {time} UTC. | |

**Kept as they are:** "license needed".

**Defined on this page, on pointing at the word:**

- wholesale price: what power costs before a utility delivers it, not what a home pays
- real-time price: the price set minutes before the power is used
- day-ahead price: the price set the day before for each hour's power
- USD per megawatt-hour: the wholesale price of power; ten of these is one cent a kilowatt-hour
- megawatt-hour (MWh): one megawatt for one hour, about what a US home uses in five weeks
- hub: a group of points whose average price stands for an area
- zone: an area whose buyers pay one average price for power
- grid operator: the body that runs a region's power system and its market
- UTC: the world's standard clock, five hours ahead of New York in winter
- ERCOT: Electric Reliability Council of Texas, the grid operator for most of Texas
- CAISO: California Independent System Operator, the grid operator for most of California
- SPP: Southwest Power Pool, the grid operator from North Dakota to the Texas Panhandle
- MISO: Midcontinent Independent System Operator, the grid operator from Minnesota to Louisiana
- PJM: PJM Interconnection, the grid operator from New Jersey to Illinois
- NYISO: New York Independent System Operator, the grid operator for New York State
- ISO-NE: ISO New England, the grid operator for the six New England states
- license needed: the publisher's permission is needed before this figure can be shown here
- not in ERW: we do not have this figure

**Where the figure comes from:**

- 4.8, 25 December 2026, from `site/data/board.json`. One division of two numbers the price board prints for the same day, in its table of the week: the day's average day-ahead price, USD 44.93 in Northern California (NP15) and USD 9.37 for the Texas average (HB_HUBAVG). The numbers review calls 9.37 the right figure for 25 December (C1003-11). This page reads a database, so the two come from the board's own file. The two places are fixed; {dear_place} is whichever is dearer on the day.

**To know:**

- Menu: 'Prices' sits beside 'Price board' and is read as the same thing, so 'Power prices' is offered. Samuel chose the old name; his word decides.
- The Texas hubs and zones: 'price sellers trade at' and 'price buyers pay' are true to how ERCOT settles them (generators and traders at hubs, customers at load zones), and are this file's own words. If they are too long for a row, 'Houston hub' and 'Houston zone' do, with the terms beside them.
- All times are in UTC. A visitor in Dallas reads 07:30 and is wrong by six hours; the place's own time, which the page can already work out (whenWords in site/lib/pricehub.ts), would help more than any word here.
- On a day when the cheaper of the two places has a price at or below zero, the ratio in the line means nothing: print instead 'cost USD {gap} more per megawatt-hour in {dear_place} than in {cheap_place}'.
- The table of MISO prints 'license needed' because its rows go through the same gate as New York's; the words for MISO are Samuel's own and are already on the price board.

**What its last readers took it for:**

- The venture partner, who would click: It is a price board for bulk electricity: what it trades for in the regional US markets right now, what it was priced at the day before, and how that moved over the past month.
- The graduate student, who would click: It lets you check what electricity is selling for in bulk at the moment, before it ever becomes a household bill, and see how much that differs from one part of the country to another.
- The grid engineer, who would click: It lists the latest real-time and day-ahead wholesale prices at the main trading points of the US power markets it is allowed to show, which comes down to Texas, California and the central plains, with a month of hourly history behind each one.
