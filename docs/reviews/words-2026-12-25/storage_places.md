# 50. Batteries in every authority and state (`/storage/places`): labels, buttons and messages

Part of [the new words for every page](../review-2026-12-25-words.md), chain 1007, 25 December 2026. Internal.

A visitor asks: How much battery power does my state have, and what is being built there?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 50.1 | **Title** | Batteries in every authority and state | Large batteries, state by state | |
| 50.2 | **Under the title** | Every battery of EIA's monthly generator inventory, by the balancing authority and the state EIA gives it: what operates, in power and energy, when it started, and what is planned. Any two side by side; the seven grids are among the authorities, as the storage page counts them. What one earns is on the battery tab. | Texas had more large-battery power than any other state in November 2026, 19,855 MW, but a full battery in California runs for about twice as many hours. | |
| 50.3 | **Try first** | (nothing) | Pick your own state under Place A and see how its large batteries compare with California's. | |
| 50.4 | above the title | Battery storage | Storage | |
| 50.5 | on that hint | Every battery unit (prime mover BA) of EIA-860M, placed by its own balancing authority and state as EIA prints them | Every battery at a site of one megawatt or more; none in homes. | |
| 50.6 | under the title | License: public (EIA). EIA-860M edition 2026-11; file built 2026-12-25. | Federal figures, free to reuse: the list of {month} | |
| 50.7 | both menus | Authority: {name} ({code}), {grid} | Balancing authority: Texas (ERCOT) | |
| 50.8 | both menus | No authority named in EIA-860M | Balancing authority: none on EIA's list | |
| 50.9 | the first table | Side by side | The two side by side | |
| 50.10 | the first table | Operating, MW | Battery power operating, MW | |
| 50.11 | the first table | Operating units | Battery units operating | |
| 50.12 | the first table | Operating energy, MWh (where EIA gives it) | What they store when full, MWh | |
| 50.13 | the first table | MW of the units that give MWh | Hours a full battery lasts, on average | |
| 50.14 | the first table | Planned and under construction, MW | Being built or planned, MW | |
| 50.15 | the first table | Planned units | Battery units being built or planned | |
| 50.16 | the chart | Operating battery MW by year of start (units operating today) | Battery power at each year's end, MW, counting only batteries still operating | |
| 50.17 | after the chart's title | (source) | Source | |
| 50.18 | the second table | Planned battery MW by EIA's planned year | Being built or planned, MW, by the year its developer gives | |
| 50.19 | the list of balancing authorities | Every authority | Every balancing authority | |
| 50.20 | the list of balancing authorities | Grid | One of the seven large grid operators | |
| 50.21 | both lists | MWh (where given) | Stored when full, MWh | |
| 50.22 | both lists | Planned MW | Being built or planned, MW | |
| 50.23 | every name in the two lists | {rank}. {name} ({code}) | The name; pressing it puts the place in Place A | |
| 50.24 | every number | edition 2026-11, as the ERW's tables eia860m_operating_generators and eia860m_planned_generators hold it. | From EIA's list of generators, {month} | |
| 50.25 | Message, when no battery in the place reports how much it stores | not held | not published | |
| 50.26 | Message, when nothing is being built or planned for that year | not held | none | |
| 50.27 | Message, when a balancing authority that is not one of the seven large grid operators | none of the seven | no | |
| 50.28 | Message, under the list: batteries that name no balancing authority | Units with no authority in EIA-860M: {mw} MW operating. | Batteries adding up to {mw} MW name no balancing authority on EIA's list. | |

**Kept as they are:** What is counted; Place A; Place B; Show; Every state.

**Defined on this page, on pointing at the word:**

- large battery: a battery at a site of one megawatt or more, not one at home
- megawatt (MW): one million watts of power, the average use of about eight hundred US homes
- megawatt-hour (MWh): one megawatt for one hour, about what a US home uses in five weeks
- battery hours: how many hours a full battery lasts at full power
- battery unit: one battery on EIA's list; a site may have several
- being built or planned: reported to the federal government by its developer; some are never built
- balancing authority: whoever keeps supply equal to demand in one area; the largest are grid operators
- grid operator: the body that runs a region's power system and its market
- EIA: U.S. Energy Information Administration, the federal government's energy statistics office
- ERCOT: Electric Reliability Council of Texas, the grid operator for most of Texas
- CAISO: California Independent System Operator, the grid operator for most of California

**Where the figure comes from:**

- 19,855, November 2026, from `site/data/storage/places.json`. The first row of the page's own table of states; California is second with 16,534 MW. 'Last about twice as long': the same file's MWh over the MW that report it, 3.43 hours in California and 1.68 in Texas. Where the second state's hours are not longer, the template ends at the MW.

**To know:**

- The page also lists 45 balancing authorities; the title names only the states, because that is what a visitor looks for. If both must stand: 'Large batteries by state and balancing authority'.
- The page opens on ERCOT and CAISO as balancing authorities, 19,655 and 17,502 MW; the sentence speaks of the states of Texas and California, 19,855 and 16,534. Opening on the two states would keep the sentence and the table alike.
- 'Hours a full battery lasts' replaces a row the page prints today; the figure is not on the page yet, but both its parts are in the file.

**What its last readers took it for:**

- The venture partner, who would click: It lets me put any two US states, or two grid regions, next to each other and see how much grid-scale battery capacity each has running, how many hours it can deliver, and what is in the pipeline.
- The graduate student, who would click: You look up how much very big battery capacity (the kind at power sites, not in houses) each American state has, and set two states next to each other to see who has more now, how that grew, and what is supposed to be built next.
