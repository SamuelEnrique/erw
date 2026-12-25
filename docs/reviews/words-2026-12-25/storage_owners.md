# 50. Storage: the owners (`/storage?tab=owners`): labels, buttons and messages

Part of [the new words for every page](../review-2026-12-25-words.md), chain 1007, 25 December 2026. Internal.

A visitor asks: Which company names are the large US batteries listed under, and does any one dominate?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 50.1 | **Title** | Who owns the batteries | Which companies the large US batteries are listed under | |
| 50.2 | **Under the title** | Operating and planned battery storage by the company that reports each plant, on each US grid, from the monthly generator inventory of the US Energy Information Administration. How much has been built is on the build-out; what a battery earns is on What a battery earns. Method. | In September 2026 EIA's list had the large US batteries under 662 company names, none with even four percent of the megawatts, though one owner can stand behind many names. | |
| 50.3 | **Try first** | (nothing) | Pick Texas (ERCOT) under Part of the country and see which company names have the most megawatts of batteries there. | |
| 50.4 | the panel at the left (first on a phone) | Choose | What to show | |
| 50.5 | the panel | Grid | Part of the country | |
| 50.6 | the panel | CAISO, ERCOT, PJM, MISO, SPP, NYISO, ISO-NE | California (CAISO), Texas (ERCOT), Mid-Atlantic to Illinois (PJM), and so on | |
| 50.7 | the panel | Outside the seven | The rest of the country | |
| 50.8 | under the panel's choices | EIA's inventory of September 2026. An owner here is the company that reports the plant to EIA, often a project company; parents are not named. | One owner can stand behind many names: EIA lists whoever reports the site. | |
| 50.9 | under the panel, after the Reset link | the United States. | the whole United States | |
| 50.10 | the three large numbers | Operating | Battery power in service | |
| 50.11 | the three large numbers | Held by the five largest | Share of the megawatts in service under the five biggest names (not owners) | |
| 50.12 | the three large numbers | Planned | Being built or planned | |
| 50.13 | the chart | The largest owners, operating MW | The fifteen company names with the most megawatts in service | |
| 50.14 | under the chart | The fifteen largest of the United States by nameplate MW, as EIA names the reporting company. Two project companies of one developer are two bars. | Two companies with the same parent are two bars. | |
| 50.15 | the first table | Operating: the largest owners | Batteries in service: the names with the most megawatts | |
| 50.16 | both tables | Company, as EIA names it | Company, as listed | |
| 50.17 | the first table | Hours | Hours a full battery lasts, on average | |
| 50.18 | the first table | Planned MW | Being built or planned, MW | |
| 50.19 | the second table | Planned: the largest owners | Being built or planned: the names with the most megawatts | |
| 50.20 | the second table | Operating MW today | MW already in service | |
| 50.21 | every number | series/storage_owners_monthly/{company}/{grid}_{figure}/{month} | From EIA's monthly list of power plants, batteries included, {month} | |
| 50.22 | the folds at the foot | What an owner is here | Whose name is on the list | |
| 50.23 | the folds at the foot | What is counted | What these figures count | |
| 50.24 | Message: the place chosen has no battery | no data: {grid.name} has no operating battery storage in EIA's inventory of {month}. | {Place} had no large battery in service on EIA's list of {month}. Pick another part of the country. | |
| 50.25 | Message: a cell the federal list leaves blank | not held | not published | |
| 50.26 | Message: a company with plans and no battery yet | none | none yet | |
| 50.27 | Message: nothing planned in the place chosen | No planned battery storage in {grid.name} in EIA's inventory of {month}. | No large battery was being built or planned here on EIA's list of {month}. | |
| 50.28 | Message: under the third large number: the energy of batteries not yet built | EIA's planned inventory gives no MWh. | EIA's list does not give the MWh of a battery until it is in service. | |

**Kept as they are:** "none".

**Defined on this page, on pointing at the word:**

- company name: whoever reports a site to EIA: owner or operator, the list does not say
- large battery: a battery at a site of one megawatt or more, not one at home
- megawatt (MW): one million watts; while it flows, enough for about eight hundred US homes
- megawatt-hour (MWh): one megawatt for one hour, about what a US home uses in five weeks
- battery hours: how many hours a full battery lasts at full power
- battery unit: one entry on EIA's list, from a single container to a whole site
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
- grid operator: whoever runs a region's high-voltage grid; in seven regions, also its market
- the rest of the country: everywhere outside the seven grids that run a market, such as Florida or Arizona
- full power (nameplate): the most its maker says a battery can deliver at any one moment

**Where the figure comes from:**

- 662, September 2026, from `site/data/storage_owners.json`. The page's own count, as it prints it. Engie North America: 1,988.5 of 56,120.7 MW, 3.54 percent, the first row of the page's own table. The file is two lists old (row C1003-7): November's has 682 companies, so the file must be built again before the page opens; the template then fills itself.

**To know:**

- The file is of September 2026, two lists behind the other two tabs (row C1003-7). If it is not built again before 4 January, the sentence still tells the truth, for it names its month.
- The shares on the page are rounded twice (row C1003-10): 18.1 percent for the ten largest is 18.0. The sentence gives no decimal for that reason.
- The tab is called 'Who owns them' in the shared menu of tabs. 'Whose names' would be truer there too.
- All six readers of two rounds want the parent company beside each name, or the names added up by parent. We do not have it: EIA's monthly list names no parent, and the owners' schedule of its yearly form does so in part. That is data work, not words. Until then the five biggest names' share is a floor on how concentrated the owners are (docs/methods/storage_owners.md), and the label says 'not owners'.
- Two readers want 'being built' and 'planned, not started' as two numbers. EIA gives each unit's stage, so the page could.

**What its last readers took it for:**

- The venture partner, who would click: To look up which companies have the big grid batteries in the US, ranked by size, for the whole country or one region, as far as a federal register shows it, plus what each one still has in the works.
- The graduate student, who would click: It lets you look up, for the whole country or one region, which companies the government has on file for the giant batteries that feed the electric grid, how much each has running and how much more each plans.
- The grid engineer, who would click: It ranks the companies that report US grid batteries to the federal energy statistics office by megawatts, both in service and still to come, for the whole country or one grid region.
