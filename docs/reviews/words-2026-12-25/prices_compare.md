# 15. Where power is cheap (`/prices/compare`): labels, buttons and messages

Part of [the new words for every page](../review-2026-12-25-words.md), chain 1007, 25 December 2026. Internal.

A visitor asks: Where in the country is wholesale power cheapest?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 15.1 | **Title** | Where power is cheap | Where wholesale power is cheapest | |
| 15.2 | **Under the title** | side by side: the average price, how often it falls below zero or climbs above USD 200, how far the dearest hours of the day stand above the cheapest, and how clean the grid behind it is. | Of the places shown, wholesale power was cheapest on the southern central plains, at USD 28.95 per megawatt-hour over the twelve months to October 2026, a quarter less than in Austin. | |
| 15.3 | **Try first** | (nothing) | Press the heading Hours below zero, to see where sellers most often paid to have their power taken. | |
| 15.4 | under the title | prices by hub | the newest price at every place | |
| 15.5 | under the title | what a battery earns | what a battery could have earned | |
| 15.6 | the panel on the left | Choose | Choose what to compare | |
| 15.7 | under Period | Twelve months to | The twelve months to {month} | |
| 15.8 | under Period | hubs and zones | {month} alone | |
| 15.9 | the panel on the left | Market | Which price | |
| 15.10 | under Sort by, and the table's fifth column | Spread, dearest four hours less cheapest four | Gap between the day's four most expensive hours and its four cheapest | |
| 15.11 | under Sort by | Lowest first: show highest first | Show the highest first | |
| 15.12 | the three large numbers | Most hours below zero | Most often below zero | |
| 15.13 | the three large numbers | Widest daily spread | Widest gap within a day | |
| 15.14 | under the large numbers | A and B, side by side | Two places, side by side | |
| 15.15 | Two places, side by side | A | First place | |
| 15.16 | the first option of both menus | none | Choose a place | |
| 15.17 | Two places, side by side; this one must be pressed | Set side by side | Compare them | |
| 15.18 | Two places, side by side, the table | B less A | Second less first | |
| 15.19 | Two places, side by side, the table | Hours held | Hours counted | |
| 15.20 | the table | Hub or zone | Place | |
| 15.21 | the table, last column | Hours held | Hours counted | |
| 15.22 | the table and the chart, a place's name | South hub | Central plains, south | |
| 15.23 | the table, the hover of the Texas average | the simple average of the prices of its four trading hubs, North, South, Houston and West | The average of ERCOT's four trading hubs: North, South, Houston and West | |
| 15.24 | the table, a grid with carbon and no prices | , the grid | {grid}, carbon only | |
| 15.25 | near the foot | Held, not shown | Places we cannot show | |
| 15.26 | near the foot | How it is computed | How these figures are worked out | |
| 15.27 | Message, always, under the line | are named in the table with no figure: license needed. | Texas, California and the central plains are compared here. New York, New England, the Midwest and the Mid-Atlantic are missing: their prices need a license or are paused. | |
| 15.28 | Message, always, above the tool | A hub is not a site. A hub or zone price is an average over many points of a grid. The price at one substation differs from it by congestion and losses, sometimes by a lot | These are averages over whole areas, not prices at an address. One substation can differ by a lot, and a bill adds delivery and other charges that are not here. | |
| 15.29 | Message, always, in the panel on the left | Twelve months of history are held for | A place appears when we have nearly every hour of the period, so the month can list more places than the year. | |
| 15.30 | Message, when no two places chosen yet | Choose A and B to set two hubs or zones side by side over | Choose two places and press Compare them: both prices, how often each fell below zero, and the difference. | |
| 15.31 | Message, when a figure left out for want of hours | Fewer than 95 percent of the period's hours are held | Too many hours of the period are missing for a fair average, so none is given. | |
| 15.32 | Message, when a place chosen that has no year of history | not in this period | We do not have a full year of prices for this place. Choose {month} alone, and it appears. | |
| 15.33 | Message, when no price at all for the choices made | price for | We have no {real-time} prices for {period}. Choose the other price or the other period. | |
| 15.34 | Message, when places left out of the table for want of hours | Not held for | Left out, with too many hours missing: {places}. | |
| 15.35 | Message, when a grid without a carbon intensity | not held for this period: | No carbon intensity for {grid} in this period: too many days are missing. | |
| 15.36 | Message, when the list of places that cannot be shown, one line each | Held, not shown: license needed. | {grid}: license needed. Its publisher asks for written permission before its prices appear anywhere else, and we do not have it yet. | |
| 15.37 | Message, always, under the table | It is not the mean of each day's own spread, which is larger, since the dearest and the cheapest hours move from day to day. | The gap is read off the average day of the period. On any single day it is usually wider, because the most expensive hours move. | |

**Kept as they are:** Period; Day-ahead; Sort by; Average price; Hours below zero; Hours above USD 200; The grid's carbon intensity; Lowest average price; What this does not tell you; "license needed".

**Defined on this page, on pointing at the word:**

- wholesale price: what power costs before a utility delivers it, not what a home pays
- hub: a group of points whose average price stands for an area
- zone: an area whose buyers pay one average price for power
- day-ahead price: the price set the day before for each hour's power
- real-time price: the price set minutes before the power is used
- USD per megawatt-hour: the wholesale price of power; ten of these is one cent a kilowatt-hour
- price below zero: an hour when sellers pay buyers to take power, as when wind outruns demand
- carbon intensity: the CO2 released for each megawatt-hour made
- congestion: full lines that keep cheap power from reaching some places
- grid: here, the area one grid operator runs, such as Texas or California
- license needed: the publisher's permission is needed before this figure can be shown here
- not in ERW: we do not have this figure

**Where the figure comes from:**

- 28.95, October 2026, from `site/data/price_compare.json`. The page's own first headline number, 'Lowest average price', as the page opens: the day-ahead price of the SPP South hub, averaged over every hour from 1 November 2025 to 31 October 2026. 'A quarter less than in Austin' compares it with the dearest place in the same table, 39.01 at the Austin Energy load zone. The numbers review does not name this page.

**To know:**

- 'Cheapest' covers Texas, California and the central plains only. If the title must stand alone, as in a shared link, 'Where wholesale power is cheapest' claims more than the page can show.
- The heading for the central plains is this chain's settled name; the SPP South hub stands for Oklahoma and parts of the states around it.
- 'Sellers paid to have their power taken' is what a price below zero means at the hub. Many wind plants still earn a tax credit on that hour; the page does not say so, and nor do these words.
- 'As when wind outruns demand' is one common cause, given as an example. The page itself names none.
- The file ends with October 2026 and was made on 30 November. The line moves only when the file is made again.

**What its last readers took it for:**

- The venture partner, who would click: It lets you rank a few American regions by what electricity costs in bulk, and see where it is cheap, where it jumps around, and where it sometimes goes for less than nothing.
- The graduate student, who would click: It compares what electricity sells for in bulk, before it reaches anybody's bill, across areas of Texas, California and the plains over the past year or a single month, so you can see who pays least and where the price swings or drops under nothing.
- The grid engineer, who would click: It ranks pricing points in the Texas, California and central plains markets by average wholesale price, negative-price hours, price spikes and daily spread, and lets me set any two side by side.
