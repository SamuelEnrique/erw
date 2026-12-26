# 67. Event: California heat, 2022 (`/events/caiso-heat-2022`): labels, buttons and messages

Part of [the new words for every page](../review-2026-12-25-words.md), chain 1007, 25 December 2026. Internal.

A visitor asks: What happened to the power in California in the heat wave of September 2022?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 67.1 | **Title** | The September 2022 heat wave: CAISO | What happened to power in California's September 2022 heat wave | |
| 67.2 | **Under the title** | Ten days of heat across the West, 2022-08-31 to 2022-09-09. CAISO called Flex Alerts, asking Californians to conserve, and on one evening declared its highest emergency, an Energy Emergency Alert 3. | On 6 September 2022 California's grid operator declared its highest emergency but ordered no blackouts, as demand peaked 32 percent above the same weekday of the two years before. | |
| 67.3 | **Try first** | (nothing) | Under "Look at one region hour by hour", find the evening of the emergency: solar power fades while demand is still near its peak. | |
| 67.4 | the lines of the charts, the small headings and the tables | CAISO | California (CAISO) | |
| 67.5 | over the list of the grid operator's notices | CAISO's notices, day by day | What the grid operator asked and declared, day by day | |
| 67.6 | in that list: calls to the public and emergencies | Flex Alert; EEA Watch; Energy Emergency Alert 1; Energy Emergency Alert 2; Energy Emergency Alert 3 | Flex Alert; Emergency watch (EEA Watch); Emergency, level {1}, {2} or {3} (EEA) | |
| 67.7 | in that list: the other two notices | Restricted Maintenance Operations; Transmission Emergency | Maintenance postponed (Restricted Maintenance Operations); Power line emergency (Transmission Emergency) | |
| 67.8 | Message: always, under the opening line | Ten days of heat across the West, 2022-08-31 to 2022-09-09. CAISO called Flex Alerts, asking Californians to conserve, and on one evening declared its highest emergency, an Energy Emergency Alert 3 | The heat lay over the West from {31 August} to {9 September 2022}, and every day the grid operator asked people to use less power. Its highest emergency ran from {5:17} to {8 p.m.} on {6 September}. Its list names no ordered blackouts. | |
| 67.9 | Message: always, after that | Demand here is demand served (EIA-930, CAISO's balancing authority). CAISO's prices for 2022 are not in the warehouse, so this page has no price chart. Days are Pacific time. | We have no wholesale power prices for California in {2022}, so there is no price chart. Days run midnight to midnight, Pacific time. | |
| 67.10 | Message: always, under the first chart | The peak. CAISO's highest hour of demand served in the window was {n} MW on {day}; against the baseline, the peak hour rose most on {day}, {n}% above it, and on 2022-09-06 it was {n}% above. | The highest hour averaged {n} MW, on {6 September}, {n} percent above the same weekday of the two years before. The grid operator's record that day, {52,061} MW, is for a single moment. The widest gap in percent, {n}, came on {day}. | |
| 67.11 | Message: the notices did not load | The notices of these days could not be read | The grid operator's notices of these days did not load. Reload the page in a minute. | |
| 67.12 | Message: always, under the notices | From the warehouse's caiso_grid_emergencies, read from the California ISO, Grid Emergencies History Report. Every notice since 1998: CAISO's grid page, Reliability. | Taken from the grid operator's own history of emergencies. Every notice since {1998} is on our page about California's grid. | |
| 67.13 | Message: a reader points at why California comes first | California is drawn first: the page above is about CAISO, which is among California's balancing authorities. | California comes first: the emergency was there. | |

**Defined on this page, on pointing at the word:**

- Flex Alert: a call from California's grid operator to use less power for some hours
- highest emergency: the third of three levels a grid operator declares; ordered blackouts are then near
- EEA: Energy Emergency Alert, the grid operators' own name for these emergencies
- demand: the power the grid has to supply, averaged over each hour
- megawatt (MW): one million watts; while it flows, enough for about eight hundred US homes
- earlier years: the matching days of the two years before, Sunday against Sunday, averaged
- grid operator: whoever runs the high-voltage lines of an area; seven also run its market
- CAISO: California Independent System Operator, the grid operator for most of California
- EIA: U.S. Energy Information Administration, the federal government's energy statistics office
- region: one of the thirteen areas EIA splits the Lower 48 into

**Where the figure comes from:**

- 32, 6 September 2022, from `site/data/conditions/caiso.json`. The highest hour of 6 September 2022 in the grid operator's area, 51,104 MW, against the average of the highest hours of the matching Tuesdays of 2021 and 2020 (EIA's hourly demand), as the first chart draws it. The grid operator's own list of emergencies names no ordered blackouts that day.

**To know:**

- The labels and messages this page shares with the other event pages are in event_uri.
- The page promises the temperature at Sacramento and Los Angeles and draws no chart of it. The new words leave the promise out.
- "Ordered no blackouts" rests on the grid operator's own list of emergencies, which names none for these days, and on our note on its alerts. I recall that some city utilities cut customers off by mistake that evening; no file of ours says so.
- The hours of the emergency, 5:17 to 8 p.m., stand in our own page on grid conditions, not on this page yet. The grid operator's reading of 4:57 p.m. is in our note on the event pages.
- The year is in the title because the August 2020 heat has a page of its own; it cannot go out of date.
- The charts by the hour print the world's standard clock. The first thing to try needs them in California's own time, which is work for code.
- California's hours stand one hour late in the region charts of this event (row 175 of our review of the numbers). That must be mended before a visitor is sent to them: work for code.

**What its last readers took it for:**

- The venture partner, who would click: It replays the ten days in 2022 when California came one step from cutting people's power, and shows why early evening was the dangerous part.
- The graduate student, who would click: It lets someone who wasn't there go back over ten very hot days in California in 2022 and see how close the state came to cutting people's electricity, through the warnings sent out each day and charts of how much power was being used.
- The grid engineer, who would click: It goes back over the ten days of the 2022 California heat wave with hourly grid data and CAISO's notices: how far demand rose, which alerts went out, and how close the evening of 6 September came to load shedding.
