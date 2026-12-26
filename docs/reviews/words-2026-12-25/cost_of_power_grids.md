# 26. What a datacenter pays: grid by grid (`/cost-of-power?view=grids`): labels, buttons and messages

Part of [the new words for every page](../review-2026-12-25-words.md), chain 1007, 25 December 2026. Internal.

A visitor asks: On which grid, and at which hour, is wholesale electricity cheap?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 26.1 | **Title** | Datacenters | Where and when wholesale electricity is cheap, on three grids | |
| 26.2 | **Under the title** | What a large load pays for power, grid by grid | In Texas in November 2026, the real-time wholesale price averaged USD 52.97 a megawatt-hour at five in the afternoon and 19.31 at nine in the morning: when a datacenter runs can matter more than where. | |
| 26.3 | **Try first** | (nothing) | In the Texas chart of hours, press or point at any square of November 2026 to read the price at that hour. | |
| 26.4 | the first chart's title | Load-weighted real-time price by ISO, | Average wholesale price on each grid, {month} | |
| 26.5 | the first chart, the words a screen reader speaks | Load-weighted real-time price at each ISO's main hub in | Average real-time price on each grid in {month}, USD per megawatt-hour | |
| 26.6 | the first chart and every table, the names of the grids | ERCOT | Texas (ERCOT); California (CAISO); Central plains (SPP) | |
| 26.7 | the hover on a paler bar | a partial month | some hours of this month are missing | |
| 26.8 | the first table, column 1 | ISO | Grid | |
| 26.9 | the first table, column 2 | Hub | Where the price is taken | |
| 26.10 | the first table, the cells of column 2 | (nothing) | Texas average; Southern California; Central plains, north | |
| 26.11 | the first table, column 3 | Load-weighted, USD/MWh | What all customers paid, USD per MWh | |
| 26.12 | the hover on column 3 | Each hour's price times the balancing authority's demand that hour, over the month's demand | The average price, with busy hours counting for more | |
| 26.13 | the first table, column 4 | Simple mean | What a steady user paid | |
| 26.14 | the hover on column 4 | The plain mean of every hour with a price, demand or not: what a flat load pays | The average price, with every hour counting the same | |
| 26.15 | the first table, column 5 | Shape premium | Difference | |
| 26.16 | the hover on column 5 | Load-weighted less the simple mean of the same hours: what the grid's own load shape paid above a flat load | How much more customers paid because they use most when prices are high | |
| 26.17 | the first table, column 6 | Hours held | Hours with a price, of all in the month | |
| 26.18 | the second chart's title | ERCOT since 2018: monthly load-weighted price | The average price in Texas, each month since 2018 | |
| 26.19 | the second chart, line 1 | Real-time, load-weighted | Real-time, what all customers paid | |
| 26.20 | the second chart, line 2 | Real-time, simple mean | Real-time, what a steady user paid | |
| 26.21 | the second chart, line 3 | Day-ahead, load-weighted | Day-ahead, what all customers paid | |
| 26.22 | the third part's title | When is power cheap: real-time price by hour of day | The average price at each hour of the day, month by month | |
| 26.23 | over each chart of hours, the grid and the place | (nothing) | Texas average; Southern California; Central plains, north | |
| 26.24 | each chart of hours, the words a screen reader speaks | mean real-time price by local hour of day and month | {place}: average real-time price by hour of the day and by month | |
| 26.25 | each chart of hours, the two ends of the color scale | cheap | cheap; expensive | |
| 26.26 | the fourth part's title | Cost against carbon, | Price and CO2 on each grid, {month} | |
| 26.27 | the CO2 table, column 2 | Load-weighted, USD/MWh | What all customers paid, USD per MWh | |
| 26.28 | the CO2 table, column 3 | kg CO2 per MWh generated | CO2 for each MWh made, kilograms | |
| 26.29 | the hover on column 3 of the CO2 table | CO2 generated over net generation, EIA's estimates, over the same hours as the price | Estimated by EIA, the federal energy statistics office, for the same hours | |
| 26.30 | the calculator's title | The compute calculator: what a large load pays for energy | What a datacenter's electricity would cost on each grid | |
| 26.31 | the calculator, over the boxes | Your own inputs | Put in your own numbers | |
| 26.32 | the calculator, a number | Facility, MW | Size of the datacenter, megawatts | |
| 26.33 | the calculator, a number | Load factor | Share of full power it uses, from 0.05 to 1 | |
| 26.34 | the calculator, a menu of three | Period | How long it runs | |
| 26.35 | the choices of How long it runs | a month (30 days) | A month (30 days); a year (365 days); any number of days | |
| 26.36 | the calculator, a number, when any number of days is chosen | N days | Number of days | |
| 26.37 | the calculator's table, column 2 | Flat load, USD | Running in every hour, USD | |
| 26.38 | the calculator's table, column 4 | Cheapest 80% of hours, USD | Off in the most expensive fifth of the day, USD | |
| 26.39 | the calculator's table, columns 3 and 5 | USD/MWh | USD per MWh | |
| 26.40 | the calculator's table, column 6 | Month | Month of the prices | |
| 26.41 | Message: under the first chart, which grids are missing and why | (nothing) | Three grids are shown. New York, New England and Mid-Atlantic to Illinois (PJM): not shown without their publishers' permission. Midwest to Louisiana (MISO): not shown while we review MISO's terms. Most of the Southeast and the West have no such market. | |
| 26.42 | Message: under the first chart, every hour of the month has a price | is complete for every ISO. | {month}. No hour is missing on any of these grids. | |
| 26.43 | Message: under the first chart, a few hours of the month are missing | grey bars are partial months | {month}. A paler bar lacks some hours of the month. | |
| 26.44 | Message: the hover on that sentence | No month is complete at every ISO's hub (each ISO's real-time files miss a few days or hours), so this is the latest month in which every hub holds at least | This is the newest month with at least {share} percent of its hours on every grid shown. The table gives the count for each. | |
| 26.45 | Message: under the Texas chart since 2018 | USD/MWh load-weighted, a shape premium of | In {month} customers in Texas paid USD {price} per megawatt-hour on average, USD {gap} more than a steady user. The most expensive month since July 2018, not adjusted for inflation, was {month}, at USD {price}. | |
| 26.46 | Message: under each chart of hours | cheapest hour | In {month} electricity was cheapest from {hour}, at USD {low} per megawatt-hour on average, and most expensive from {hour}, at USD {high}, {Texas} time. | |
| 26.47 | Message: the hover on a square of a chart of hours | local: not held | {month}, {hour} to {hour}, {Texas} time: USD {price} per megawatt-hour on average | |
| 26.48 | Message: beside the CO2 chart, a note on California. Today it opens the page, far from the chart | California's carbon intensity of generation is EIA's CO2 over CAISO's own generation from | California's CO2 for each megawatt-hour is worked out in two ways: from {day} with the grid operator's own count of electricity made, before that with EIA's. A step at that date is the change of count. | |
| 26.49 | Message: over the calculator's table, before a visitor changes a number | A facility of | It starts with {size} megawatts, {share} percent used, for {days} days, at the prices of {month}: {a} megawatt-hours in every hour, {b} if it stops in the most expensive fifth of the day. Delivery is left out. | |
| 26.50 | Message: the hover on running in every hour | in every hour, in | It uses the same amount day and night and pays the average real-time price of {month}. | |
| 26.51 | Message: the hover on stopping in the most expensive fifth of the day | It draws the same only in the cheapest 80 percent of | The hours of the day are ranked by their average price in {month}. It runs in the cheaper four fifths and stops in the rest. | |
| 26.52 | Message: under the calculator's table, once a visitor has changed a number | For these inputs: | With your numbers it uses {a} megawatt-hours running in every hour, {b} if it stops in the most expensive fifth of the day. | |
| 26.53 | Message: a figure is missing in a table | not held | we have no figure | |
| 26.54 | Message: the hover on the source of the first table | Hub prices from the ISO price tables; hourly demand from EIA-930 (the per-BA workbooks). | Prices from each grid operator. Hourly demand from EIA, the federal energy statistics office. | |
| 26.55 | Message: the hover on the source of the Texas chart | ERCOT HB_HUBAVG from ercot_all_hub_prices_history and iso_rtm_hub_prices; ERCO demand from EIA-930. | The average price of the Texas hubs, from ERCOT, the state's grid operator. Hourly demand from EIA, the federal energy statistics office. | |
| 26.56 | Message: the hover on the source of the charts of hours | The mean real-time price of each local hour of day, per month, the last 12 months each hub holds. | Each square is the average real-time price of one hour of the day over one month, in the place's own time, for the last twelve months we have. | |

**Defined on this page, on pointing at the word:**

- wholesale price: what power costs before a utility delivers it, not what most homes pay
- real-time price: the price set every few minutes as the power is used
- day-ahead price: the price an auction sets the day before for each hour's power
- steady user: one that uses the same amount of electricity in every hour, day and night
- grid: here, the area one grid operator runs, such as most of Texas
- grid operator: whoever runs the high-voltage lines of an area; seven also run its market
- ERCOT: Electric Reliability Council of Texas, the grid operator for most of Texas
- CAISO: California Independent System Operator, the grid operator for most of California
- SPP: Southwest Power Pool, the grid operator from North Dakota to the Texas Panhandle
- megawatt (MW): one million watts; while it flows, enough for about eight hundred US homes
- megawatt-hour (MWh): one megawatt for one hour, about what a US home uses in five weeks
- USD per megawatt-hour: the unit wholesale power is priced in; USD 10 is one cent a kilowatt-hour
- carbon intensity: the CO2 released for each megawatt-hour made
- we have no figure: nobody has published one that we have found, or we have not collected it
- not shown without its publisher's permission: its publisher must agree in writing before we show it, and has not yet
- MISO: Midcontinent Independent System Operator, the grid operator from Minnesota to Louisiana
- PJM: PJM Interconnection, the grid operator from New Jersey to Illinois
- EIA: U.S. Energy Information Administration, the federal government's energy statistics office

**Where the figure comes from:**

- 52.97, November 2026, from `site/data/datacenter/ercot_2026.json`. The file has the real-time price of every hour of the year at the Texas average, in Texas's winter clock. Hours 7,296 to 8,015 are November, and all 720 have a price. This is the mean of the thirty prices from 5 to 6 p.m., the highest of the 24 hours of the day. On each of the thirty days five in the afternoon cost more than nine in the morning.
- 19.31, November 2026, from `site/data/datacenter/ercot_2026.json`. The mean of the thirty prices from 9 to 10 a.m., the lowest of the 24. The last clause compares hours with grids: the month's average was USD 32.18 in Texas, 36.42 in Southern California and 26.43 in the north of the central plains, so the most expensive grid shown cost 1.4 times the cheapest, against 2.7 times between two hours of one day in Texas. The page works out the same averages from its own table and prints both hours under each chart, today for a month that is not over (numbers check, C1003-62).

**To know:**

- The name in the list, 'What a datacenter pays: grid by grid', no longer fits so well: the page's finding is about hours. The settled name is left; the title says it.
- The line needs a whole month. The page's charts of hours and its CO2 chart run to the month that is not over (numbers check, C1003-62): until code takes the newest whole month, the words '{month}' must add 'so far'.
- One order would serve the visitor better: the charts of hours first, then the grids, the calculator, Texas since 2018, and CO2 last. That is code, not words.
- The table's 'Off in the most expensive fifth of the day' is what the code does (lib/cost.ts, cheapPrice: the hours of the day ranked by the month's average). It does not pick the most expensive hours of each day.
- The tabs above the title are written in battery.json, the three views under it in cost_of_power.json, the badge 'derived' and the database message in shared.json.

**What its last readers took it for:**

- The venture partner, who would click: It shows how much the price of bulk power swings by hour and by region in Texas, California and the middle of the country, so someone planning a big load like a datacenter can see what picking its hours or its location would save.
- The graduate student, who would click: It shows at what hours, and in which of three parts of the United States, electricity sold in bulk costs little or a lot, and it lets you work out what a datacenter would pay for it in each.
- The grid engineer, who would click: It shows what bulk power cost in Texas, Southern California and the northern plains, by month and by hour of the day, and turns that into an energy bill for a datacenter of a given size.
