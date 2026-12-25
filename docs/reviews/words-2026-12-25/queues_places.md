# 55. Queues outside the seven grids (`/queues/places`): labels, buttons and messages

Part of [the new words for every page](../review-2026-12-25-words.md), chain 1007, 25 December 2026. Internal.

A visitor asks: Where no big grid operator runs the system, which utilities have the longest lists of projects waiting?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 55.1 | **Title** | Queues outside the seven grids | Power projects waiting to connect, utility by utility | |
| 55.2 | **Under the title** | The public interconnection queues of the utilities and federal power marketers of the West and the Southeast, outside the seven grid operators, each under the name Lawrence Berkeley National Laboratory gives its owner; and every state with people outside the seven grids, with what its queues hold. Two owners side by side. | The largest waiting list outside the big grid operators belonged to Bonneville Power, a federal agency in the Northwest, with 129,878 MW at the end of 2025: more than everything running in California. | |
| 55.3 | **Try first** | (nothing) | Pick Florida Power & Light under Second utility and see its waiting list beside Bonneville's, year by year. | |
| 55.4 | **In the menu** | Queues outside the seven grids | Waiting to connect, by utility | |
| 55.5 | above the title | Interconnection queues | Power projects waiting to connect, the whole country | |
| 55.6 | on that word | Each queue owner under LBNL's own name; MW is LBNL's capacity of the entry; nothing matched by name. | Berkeley Lab's list of projects, added up by utility and by state. | |
| 55.7 | under the first sentences | License: public (LBNL). {vintage}; file built {day}. | From Berkeley Lab's record through {year}, free to use with credit | |
| 55.8 | above the first table | Queue A | First utility | |
| 55.9 | above the first table | Queue B | Second utility | |
| 55.10 | in both menus | {owner}, {region} | {Utility}, {West or Southeast} | |
| 55.11 | the first table | Two queues side by side | Two waiting lists side by side | |
| 55.12 | the first table | Entries, every status | Projects that ever asked | |
| 55.13 | the first table | Active, MW; Suspended, MW; Operational, MW; Withdrawn, MW; Status unknown, MW | Waiting; On hold; Running; Dropped out; Not known (each in MW) | |
| 55.14 | the first table | Active {type}, MW | Waiting, {fuel or technology}, MW | |
| 55.15 | the first table | Years entered | First and last year one asked | |
| 55.16 | the first table | States named | States the projects are in | |
| 55.17 | the chart | Active MW by the year each entry entered the queue | MW still waiting, by the year each project asked | |
| 55.18 | the second table | Every queue owner | Every utility with a waiting list | |
| 55.19 | the second table | Owner; Region; Active MW | Utility; Region; Waiting, MW | |
| 55.20 | the second table | Operational MW; Withdrawn MW; Entries | Running, MW; Dropped out, MW; Projects that ever asked | |
| 55.21 | on a name in that table | {code} in the laboratory's file | {code} in Berkeley Lab's own record | |
| 55.22 | the third table | States with people outside the seven grids | States with people outside the big grid operators' areas | |
| 55.23 | the third table | State; People outside the seven grids; Entries | State; People outside those areas, percent; Projects that ever asked | |
| 55.24 | the third table | Active MW; Queue owners | Waiting, MW; Utilities with a list there | |
| 55.25 | under the third table | A share is of the state's people by county (eia_county_region and the Census Bureau's county estimates). | The percent counts people county by county, from Census Bureau estimates. | |
| 55.26 | the source line at the foot | LBNL's entries counted and summed by owner and state; nothing estimated. | Berkeley Lab's projects, added up by utility and state; nothing estimated. | |
| 55.27 | Message, when a utility has no project of that kind or standing | not held | none | |
| 55.28 | Message, when the hover on such a cell | No active entry of this type. | No project of this kind is waiting here. | |
| 55.29 | Message, when a state that none of these utilities has a project in | no public queue in the compilation | no public list | |
| 55.30 | Message, when the sentence under the third table, when every state has a project | Every state with people outside the seven grids is named by at least one entry of LBNL's West or Southeast. | Every state in this table has at least one project on some utility's list. | |

**Kept as they are:** What is counted; Show.

**Defined on this page, on pointing at the word:**

- interconnection queue: projects waiting for permission to connect to the grid
- utility: the company or agency that delivers power to an area's homes and businesses
- the big grid operators: those of California, Texas, the Plains, the Midwest, the Mid-Atlantic, New York, New England
- Bonneville Power Administration: a federal agency that sells the power of dams in the Northwest
- West and Southeast: here, the parts of both where no big grid operator runs the system
- power project: a power plant or battery that a company wants to build
- dropped out (withdrawn): taken off the list by its developer, or struck off by the utility
- on hold (suspended): paused by its developer, and still on the list
- running (operational): built and at work, by the utility's own list
- developer: a company that finds sites, builds on them, and often sells them on
- Berkeley Lab: Lawrence Berkeley National Laboratory, a federal research laboratory in California
- megawatt (MW): one million watts of power, the average use of about eight hundred US homes
- grid operator: the body that runs a region's power system and its market

**Where the figure comes from:**

- 129,878, 2025, from `site/data/queue_places.json`. The first row of the page's own table of 49 utilities and agencies, over twice the next, PacifiCorp's 49,019 MW. From Berkeley Lab's record, free to reuse with credit (CC BY 4.0). What runs in California: 110,658 MW of power plants and batteries (site/data/states/index.json, CA, capacity_mw). Row C1003-83 of the numbers review moves some of this page's figures, not the MW waiting.

**To know:**

- Four places are about the same thing, and the titles now say how they differ. /queues: the whole country, from Berkeley Lab's yearly record, how many get built and how long it takes. /queues/places: the same record for the utilities of the West and Southeast, where no large grid operator keeps the list. /map?tab=queues: one grid operator's own list, each year's requests and what became of them. /explore/interconnection: those same lists, counted in projects or MW, for the years you pick, and the operators side by side. The last two draw one table and could be one page.
- What the Tennessee Valley Authority has running is wrong until the table is built again (row C1003-83: 31,683 MW, should be 18,850). No sentence here uses it.
- Nine of the names in the menus still carry codes: the Western Area Power Administration's five parts (DSW, IS, MPP, RM, SN) and the Salt River Project's four. The laboratory's file does not spell them out.
- Its record counts Bonneville's list by the year a project asked; the chart draws only what is still waiting, so old years look small because their projects were built or dropped, not because few asked.
- The button Show serves only a browser without scripts: the menus act by themselves.
