# 49. Storage: the owners (`/storage?tab=owners`): labels, buttons and messages

Part of [the new words for every page](../review-2026-12-25-words.md), chain 1007, 25 December 2026. Internal.

A visitor asks: Which company names are the large US batteries listed under, and does any one dominate?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 49.1 | **Title** | Who owns the batteries | Whose names the large US batteries are listed under | |
| 49.2 | **Under the title** | Operating and planned battery storage by the company that reports each plant, on each US grid, from the monthly generator inventory of the US Energy Information Administration. How much has been built is on the build-out; what a battery earns is on What a battery earns. Method. | In September 2026 the large batteries on the US grid were listed under 662 company names, and the biggest single name, Engie North America, had less than four percent of their megawatts. | |
| 49.3 | **Try first** | (nothing) | Pick Texas (ERCOT) under Part of the country and see which company names have the most megawatts of batteries there. | |
| 49.4 | the panel at the left (first on a phone) | Choose | What to show | |
| 49.5 | the panel | Grid | Part of the country | |
| 49.6 | the panel | CAISO, ERCOT, PJM, MISO, SPP, NYISO, ISO-NE | California (CAISO), Texas (ERCOT), Mid-Atlantic to Illinois (PJM), and so on | |
| 49.7 | the panel | Outside the seven | The rest of the country | |
| 49.8 | under the panel's choices | EIA's inventory of September 2026. An owner here is the company that reports the plant to EIA, often a project company; parents are not named. | One owner can stand behind many names: EIA lists whoever reports the site. | |
| 49.9 | under the panel, after the Reset link | the United States. | the whole United States | |
| 49.10 | the three large numbers | Operating | Battery power operating | |
| 49.11 | the three large numbers | Held by the five largest | Share of all megawatts under the five biggest names | |
| 49.12 | the three large numbers | Planned | Being built or planned | |
| 49.13 | the chart | The largest owners, operating MW | The fifteen company names with the most megawatts operating | |
| 49.14 | under the chart | The fifteen largest of the United States by nameplate MW, as EIA names the reporting company. Two project companies of one developer are two bars. | Two companies with the same parent are two bars. | |
| 49.15 | the first table | Operating: the largest owners | Batteries operating: the names with the most megawatts | |
| 49.16 | both tables | Company, as EIA names it | Company, as listed | |
| 49.17 | the first table | Hours | Average hours at full power | |
| 49.18 | the first table | Planned MW | Being built or planned, MW | |
| 49.19 | the second table | Planned: the largest owners | Being built or planned: the names with the most megawatts | |
| 49.20 | the second table | Operating MW today | MW already operating | |
| 49.21 | every number | series/storage_owners_monthly/{company}/{grid}_{figure}/{month} | From EIA's list of generators, {month} | |
| 49.22 | the folds at the foot | What an owner is here | Whose name is on the list | |
| 49.23 | Message, when the place chosen has no battery | no data: {grid.name} has no operating battery storage in EIA's inventory of {month}. | {Place} had no large battery in service on EIA's list of {month}. Pick another part of the country. | |
| 49.24 | Message, when a cell the federal list leaves blank | not held | not published | |
| 49.25 | Message, when a company with plans and no battery yet | none | none yet | |
| 49.26 | Message, when nothing planned in the place chosen | No planned battery storage in {grid.name} in EIA's inventory of {month}. | No large battery was being built or planned here on EIA's list of {month}. | |
| 49.27 | Message, under the third large number: the energy of batteries not yet built | EIA's planned inventory gives no MWh. | EIA's list does not give the MWh of a battery until it is in service. | |

**Kept as they are:** What is counted; "none".

**Defined on this page, on pointing at the word:**

- company name: the company that reports a site to EIA, its owner or its operator
- large battery: a battery at a site of one megawatt or more, not one at home
- megawatt (MW): one million watts of power, the average use of about eight hundred US homes
- megawatt-hour (MWh): one megawatt for one hour, about what a US home uses in five weeks
- battery hours: how many hours a full battery lasts at full power
- battery unit: one battery on EIA's list; a site may have several
- being built or planned: on EIA's list and not yet in service; some are never built
- EIA: U.S. Energy Information Administration, the federal government's energy statistics office
- balancing authority: whoever keeps supply equal to demand in one area; the largest are grid operators
- ERCOT: Electric Reliability Council of Texas, the grid operator for most of Texas
- CAISO: California Independent System Operator, the grid operator for most of California
- PJM: PJM Interconnection, the grid operator from New Jersey to Illinois
- MISO: Midcontinent Independent System Operator, the grid operator from Minnesota to Louisiana
- SPP: Southwest Power Pool, the grid operator from North Dakota to the Texas Panhandle
- NYISO: New York Independent System Operator, the grid operator for New York State
- ISO-NE: ISO New England, the grid operator for the six New England states
- parent company: a company that owns other companies; one parent may have many names here
- grid operator: the body that runs a region's power system and its market
- the rest of the country: everywhere no large grid operator runs the system, such as Florida or Arizona

**Where the figure comes from:**

- 662, September 2026, from `site/data/storage_owners.json`. The page's own count, as it prints it. Engie North America: 1,988.5 of 56,120.7 MW, 3.54 percent, the first row of the page's own table. The file is two lists old (row C1003-7): November's has 682 companies, so the file must be built again before the page opens; the template then fills itself.

**To know:**

- The file is of September 2026, two lists behind the other two tabs (row C1003-7). If it is not built again before 4 January, the sentence still tells the truth, for it names its month.
- The shares on the page are rounded twice (row C1003-10): 18.1 percent for the ten largest is 18.0. The sentence gives no decimal for that reason.
- The tab is called 'Who owns them' in the shared menu of tabs. 'Whose names' would be truer there too.
- All three readers would add the one-site companies up under their parents. EIA's list does not name a parent; the yearly form's owners' schedule does in part. That is data work, not words.
- Two readers want 'being built' and 'planned, not started' as two numbers. EIA gives each unit's stage, so the page could.

**What its last readers took it for:**

- The venture partner, who would click: It ranks the companies behind the big grid batteries in the US, both running and in the pipeline, so I can see region by region who the main players are and how scattered the market is.
- The graduate student, who would click: It shows which company names the big grid batteries are registered under with the federal government, for the whole country or one region, and how much each name has running or on the way.
- The grid engineer, who would click: It takes the government's monthly list of generators, keeps the batteries, and ranks the companies that reported them by megawatts, for the whole country or for one grid operator's area, with what each has planned next to what it has running.
