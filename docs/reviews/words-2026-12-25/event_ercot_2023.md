# 68. Event: Texas heat, 2023 (`/events/ercot-heat-2023`): labels, buttons and messages

Part of [the new words for every page](../review-2026-12-25-words.md), chain 1007, 25 December 2026. Internal.

A visitor asks: What happened to the power in Texas in the heat of August and September 2023?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 68.1 | **Title** | The summer 2023 heat: ERCOT | What happened to power in the Texas heat of 2023 | |
| 68.2 | **Under the title** | This page sets ERCOT's demand served, its peak hour each day, the carbon intensity of its generation and its hub prices over 2023-08-01 to 2023-09-10 against the same weekdays 364 and 728 days earlier. | On 6 September 2023 Texas's grid operator declared an emergency but ordered no blackouts; real-time wholesale power reached USD 5.08 a kilowatt-hour, against about three cents in a typical hour of those weeks. | |
| 68.3 | **Try first** | (nothing) | Compare the chart of price with the chart of demand: the emergency did not come on the day of the highest demand. | |
| 68.4 | the lines of the charts, the small headings and the tables | ERCOT | Texas (ERCOT) | |
| 68.5 | Message: always, under the opening line | On September 6, 2023 ERCOT issued an Energy Emergency Alert Level 2; that evening it exited emergency operations, and wrote that "No power outages associated with the ERCOT power grid were necessary". ERCOT's chief executive named the cause: "High demand, lower wind generation, and the declining solar generation during sunset ... (58 words in all) | It was a level two emergency (EEA 2) out of three, one step short of ordered blackouts, and was over the same evening. ERCOT's chief executive put it down to high demand, less wind and solar power fading at sunset, which lowered its reserves. | |
| 68.6 | Message: always, after that | (nothing) | The market monitor names another cause as well: ERCOT itself had kept {1,500} MW of supply off its lines that day, so as not to overload them. | |
| 68.7 | Message: always, after that too | Eight days later ERCOT wrote that it "set an all-time peak demand record of 85,464 MW on August 10, 2023" and a September record of 84,182 MW on September 8; it adds that the records are unofficial until settlement | The highest demand of {2023}, a record then and passed since, had come almost four weeks before, on {10 August}: {85,508} MW by ERCOT's own final count. On the day of the emergency it counted {82,705} MW. | |
| 68.8 | Message: always, last under the opening line | Demand here is demand served, from EIA's hourly data, which need not equal ERCOT's own peak figures. Days are ERCOT operating days (Central time). | Demand in the charts is what ERCOT reported to EIA, hour by hour. The figures ERCOT publishes itself can differ a little. Days run midnight to midnight, Central time. | |
| 68.9 | Message: always, under the first chart | The emergency did not come on the day of the highest demand. On 2023-09-06 EIA's highest hour was {n} MW, beside the 82,705 MW ERCOT announced that evening as its September record; the highest hour of the window came on {day}, {n} MW. The price tells the emergency: the highest 15-minute real-time price of the window was {n} ... (61 words in all) | On {6 September} demand peaked at {n} MW, against {n} MW on {10 August}. Wind power averaged {7,727} MW that day, less than half of the day before. | |
| 68.10 | Message: always, under the price chart, after its highest prices | (nothing) | On {6 September} the price averaged USD {5,036} per megawatt-hour from {7} to {8 p.m.}, five dollars a kilowatt-hour and about the ceiling the rules then set. Half of all hours in these weeks cost less than USD {29}, three cents a kilowatt-hour. | |
| 68.11 | Message: always, after that | (nothing) | The price alone does not tell an emergency: it passed USD {5,000} per megawatt-hour on {17} and {30 August} too, without one. | |
| 68.12 | Message: a reader points at why Texas comes first | Texas is drawn first: the page above is about ERCOT, the one balancing authority of EIA's Texas region. | Texas comes first: the emergency was there. | |

**Defined on this page, on pointing at the word:**

- wholesale price: what power costs before a utility delivers it, not what most homes pay
- price of power in Texas: here, the plain average of prices at Texas's four main trading hubs
- kilowatt-hour (kWh): the unit on a home power bill; a thousand make one megawatt-hour
- real-time price: the price set every few minutes as the power is used
- day-ahead price: the price an auction sets the day before for each hour's power
- demand: the power the grid has to supply, averaged over each hour
- earlier years: the matching days of the two years before, Sunday against Sunday, averaged
- megawatt (MW): one million watts; while it flows, enough for about eight hundred US homes
- grid operator: whoever runs a region's high-voltage grid; in seven regions, also its market
- ERCOT: Electric Reliability Council of Texas, the grid operator for most of Texas
- EIA: U.S. Energy Information Administration, the federal government's energy statistics office
- EEA: Energy Emergency Alert, the grid operators' own name for these emergencies
- reserves: standby power, and fine adjustments, that a grid operator pays for
- UTC, in summer: the world's standard clock, in summer five hours ahead of Texas

**Where the figure comes from:**

- 5.08, 6 September 2023, from `docs/methods/events.md`. The highest price of any quarter of an hour from 1 August to 10 September 2023, for the Texas average: USD 5,075.46 a megawatt-hour. The grid operator wrote that evening that no power outages were necessary.
- about three cents, 6 September 2023, from `site/data/datacenter/ercot_2023.json`. The middle price of the 984 hours from 1 August to 10 September 2023, for the Texas average: USD 29.31 a megawatt-hour. Half of the hours cost less.

**To know:**

- The labels and messages this page shares with the other event pages are in event_uri.
- The title carries the year because the site has other summers; it cannot go out of date.
- ERCOT's final count of 85,508 MW is in our note on demand growth, which does not say where it was read. The page now gives the first count, 85,464.
- The price from 7 to 8 p.m. and the middle price come from the file behind the datacenter page. The ceiling of USD 5,000 is in our note on the battery game.
- These 41 days are drawn with one point a day. One chart of the evening itself, with wind and sun by the hour, would show what a day's average hides: work for code.
- The market monitor's cause is taken from our review of the numbers (row 176). Its report should be linked beside it.

**What its last readers took it for:**

- The venture partner, who would click: It looks back at one bad evening on the Texas power grid, 6 September 2023, when electricity got absurdly expensive and the grid came close to running short, even though people had used more power on other days.
- The graduate student, who would click: It uses charts of price and use to show how the Texas electricity system got into trouble on one evening in September 2023, which was not the day people used the most.
- The grid engineer, who would click: It uses that summer's price and load on the ERCOT grid to show that the one close call came on a September evening, not on the August day when load was highest.
