# 51. Batteries in every authority and state (`/storage/places`): labels, buttons and messages

Part of [the new words for every page](../review-2026-12-25-words.md), chain 1007, 25 December 2026. Internal.

A visitor asks: How much battery power does my state have, and what is being built there?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 51.1 | **Title** | Batteries in every authority and state | Large batteries, state by state | |
| 51.2 | **Under the title** | Every battery of EIA's monthly generator inventory, by the balancing authority and the state EIA gives it: what operates, in power and energy, when it started, and what is planned. Any two side by side; the seven grids are among the authorities, as the storage page counts them. What one earns is on the battery tab. | Texas's large batteries could give more power at any one moment than any other state's in November 2026, 19,855 MW, but a full battery in California runs about twice as many hours. | |
| 51.3 | **Try first** | (nothing) | Pick your own state under First place and another under Compare with to see their large batteries side by side. | |
| 51.4 | above the title | Battery storage | Storage | |
| 51.5 | under the title | What is counted | What these figures count | |
| 51.6 | on that hint | Every battery unit (prime mover BA) of EIA-860M, placed by its own balancing authority and state as EIA prints them | Every battery at a site of one megawatt or more; none in homes. | |
| 51.7 | under the first sentences | (nothing) | They store power when it is plentiful and sell it when it is scarce. | |
| 51.8 | under the title | License: public (EIA). EIA-860M edition 2026-11; file built 2026-12-25. | From EIA's monthly list of power plants and batteries, {month}; free to reuse | |
| 51.9 | above the first table | Place A | First place | |
| 51.10 | above the first table | Place B | Compare with | |
| 51.11 | both menus | Authority: {name} ({code}), {grid} | Balancing authority: ERCOT, for most of Texas | |
| 51.12 | both menus | No authority named in EIA-860M | Batteries with no balancing authority given | |
| 51.13 | the first table | Side by side | The two side by side | |
| 51.14 | the first table, and the table by year | A: {name}; B: {name} | {first place}; {second place} | |
| 51.15 | the first table | Operating, MW | Most they can give at any one moment, MW | |
| 51.16 | the first table | Operating units | Battery units already built | |
| 51.17 | the first table | Operating energy, MWh (where EIA gives it) | What they store when full, MWh | |
| 51.18 | the first table | MW of the units that give MWh | Hours a full battery lasts, on average (MWh divided by MW) | |
| 51.19 | the first table | Planned and under construction, MW | Being built or planned, MW | |
| 51.20 | the first table | Planned units | Battery units being built or planned | |
| 51.21 | the chart | Operating battery MW by year of start (units operating today) | Batteries in place in {month}, added up by the year they started, MW | |
| 51.22 | after the chart's title | (source) | Source | |
| 51.23 | the second table | Planned battery MW by EIA's planned year | Being built or planned, MW, by the year it is due to start | |
| 51.24 | on a number of that table | Of which under construction: {mw} MW. | {mw} MW of it is being built already. | |
| 51.25 | the list of balancing authorities | Every authority | Every balancing authority | |
| 51.26 | the list of balancing authorities | Grid | Its regional power market, if any | |
| 51.27 | both lists | MWh (where given) | Stored when full, MWh | |
| 51.28 | both lists | Planned MW | Being built or planned, MW | |
| 51.29 | every name in the two lists | {rank}. {name} ({code}) | The name; pressing it puts the place under First place | |
| 51.30 | every number | edition 2026-11, as the ERW's tables eia860m_operating_generators and eia860m_planned_generators hold it. | From EIA's monthly list of power plants, batteries included (Form EIA-860M), {month} | |
| 51.31 | Message: no battery in the place reports how much it stores | not held | not published | |
| 51.32 | Message: nothing is being built or planned for that year | not held | none | |
| 51.33 | Message: a balancing authority in no regional market | none of the seven | none | |
| 51.34 | Message: under the list: batteries that name no balancing authority | Units with no authority in EIA-860M: {mw} MW operating. | For batteries adding up to {mw} MW, EIA's list gives no balancing authority. | |

**Kept as they are:** Show; Every state.

**Defined on this page, on pointing at the word:**

- large battery: a battery at a site of one megawatt or more, not one at home
- megawatt (MW): one million watts; while it flows, enough for about eight hundred US homes
- megawatt-hour (MWh): one megawatt for one hour, about what a US home uses in five weeks
- battery hours: how many hours a full battery lasts at full power
- battery unit: one entry on EIA's list, from a single container to a whole site
- being built or planned: reported to the federal government by its developer; some are never built
- balancing authority: whoever keeps supply equal to demand in one area; the largest are grid operators
- grid operator: whoever runs a region's high-voltage grid; in seven regions, also its market
- EIA: U.S. Energy Information Administration, the federal government's energy statistics office
- ERCOT: Electric Reliability Council of Texas, the grid operator for most of Texas
- CAISO: California Independent System Operator, the grid operator for most of California

**Where the figure comes from:**

- 19,855, November 2026, from `site/data/storage/places.json`. The first row of the page's own table of states; California is second with 16,534 MW. 'About twice as many hours': the same file's MWh over the MW that report it, 3.43 hours in California and 1.68 in Texas. Where the second state's hours are not longer, the template ends at the MW.

**To know:**

- The page also lists 45 balancing authorities; the title names only the states, because that is what a visitor looks for. If both must stand: 'Large batteries by state and balancing authority'.
- The page opens on ERCOT and CAISO as balancing authorities, 19,655 and 17,502 MW; the sentence speaks of the states of Texas and California, 19,855 and 16,534. Opening on the two states would keep the sentence and the table alike.
- 'Hours a full battery runs' replaces a row the page prints today; the figure is not on the page yet, but both its parts are in the file.
- Two of three readers want what is being built apart from what is only planned. The data file has it for every year (under_construction_mw), and today it shows only on hover: two rows in place of one (code).
- An investor looks first for growth. The file has it: Texas put in 5,816 MW in 2025 and 5,746 MW so far in 2026.
- All three found 'one battery on EIA's list' circular. A truer definition of a battery unit: one entry on EIA's list, from a single container to a whole site.
- EIA gives four batteries in Texas and Arizona the code of a utility in Washington state, so the page shows them under its name and leaves 200 MW out of Texas's grid (row C1003-147). The line's 19,855 MW is of the state of Texas and stands. No sentence names that utility.

**What its last readers took it for:**

- The venture partner, who would click: It lets me put any two US states, or two grid regions, next to each other and see how much grid-scale battery capacity each has running, how many hours it can deliver, and what is in the pipeline.
- The graduate student, who would click: You look up how much very big battery capacity (the kind at power sites, not in houses) each American state has, and set two states next to each other to see who has more now, how that grew, and what is supposed to be built next.
- The grid engineer, who would click: It puts any two US states or balancing authority areas next to each other and shows how much grid-scale storage each has running, how much energy it can hold, and what is in the pipeline.
