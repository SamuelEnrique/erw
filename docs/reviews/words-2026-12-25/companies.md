# 51. Companies (`/companies`): labels, buttons and messages

Part of [the new words for every page](../review-2026-12-25-words.md), chain 1007, 25 December 2026. Internal.

A visitor asks: Which companies run US power plants, how big is each, and where is mine?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 51.1 | **Title** | Companies | US power companies, and what each one runs | |
| 51.2 | **Under the title** | Every company the warehouse names in a public row: EIA's operators, owners and utilities, ERCOT's interconnection queue and the NRC's licensees. The policy actions' agencies are not listed while policy_actions is held for a license. | The largest of more than twelve thousand company names in US power is Florida Power & Light, whose plants came to 40,818 MW in October 2026, more than all of Ohio's. | |
| 51.3 | **Try first** | (nothing) | Type the company on your power bill under Name, or pick your state, then press Show to see who runs what. | |
| 51.4 | the panel at the left (first on a phone) | Choose | Find a company | |
| 51.5 | the panel | Name | Name, or any word of it | |
| 51.6 | the panel, beside Name | Every word typed must be in the company's name or in another name its rows give it. | Every word you type must be in one of the company's names. | |
| 51.7 | the panel | Kind | What it is | |
| 51.8 | in that menu | regulator; lab or hyperscaler; OEM; utility; IPP; lender or investor; developer; operator; power marketer; other | Utility; independent power producer; developer; power marketer; equipment maker; and so on | |
| 51.9 | the panel, beside that menu | The first of regulator, lab or hyperscaler, OEM, utility, IPP, lender or investor, developer, operator, power marketer, other that the company's rows show | ERW sorts each company by the federal forms that name it. | |
| 51.10 | the panel | Segment | Main fuel or business | |
| 51.11 | the panel, beside that menu | The fuel or line with the most MW across the company's plants, plans and queue positions; a utility or a government body with none is its kind's line. | The fuel with the most megawatts among its plants and plans. | |
| 51.12 | in that menu | TX (2,404) | Texas (2,404 companies) | |
| 51.13 | the panel | Grid | Grid operator | |
| 51.14 | the panel, beside that menu | The grids its plants' balancing authorities, its queue positions and EIA-861's RTO flags name. | Where its plants are, or where it sells power. | |
| 51.15 | the panel | Has | Only companies with | |
| 51.16 | in that menu | Operating plants; ERCOT queue positions; Reactors; Policy actions; Deals; Datacenter facilities | Plants running; projects waiting in Texas; nuclear reactors; and so on | |
| 51.17 | the panel, beside that menu | Deals and datacenter facilities are held for a license: which company has them is not shown until a permission is recorded. | Deals, datacenters and policy news by company are not shown without their publishers' permission. | |
| 51.18 | the panel | Every kind; Every segment; Every state; Every grid; Anything | Any | |
| 51.19 | under the panel's title | every listed company, the largest footprint first. | every company, the largest first | |
| 51.20 | above the table | {number} of {number} companies match; page {page} of {pages}. | {number} of {number} companies, page {page} of {pages} | |
| 51.21 | beside the count | Held for a license (the publishers ask for permission; warehouse/metadata/license_status.csv) | Companies named only in deals, datacenter lists or policy news are not shown. | |
| 51.22 | beside the count | A parent's figures are not summed and a group's companies are rows of their own | A parent and its companies stand apart; their megawatts are not added together. | |
| 51.23 | above the table | Footprint MW is the sum of what a company operates, owns, plans and has in the queue. A generator it both owns and operates counts once. | Total adds what it runs, part-owns, plans, and has waiting in Texas. | |
| 51.24 | the table | Company; Kind; Segment; States | Company; What it is; Main fuel or business; States | |
| 51.25 | the table | Operating MW; Planned MW; Queue MW; Footprint MW | Running, MW; Planned, MW; Waiting in Texas, MW; Total, MW | |
| 51.26 | on a column head | Order {the largest footprint first} | Sort by this column | |
| 51.27 | on a number | company_directory, {column}: summed from the public rows of company_links | Added up by ERW from EIA's list of generators, {month} | |
| 51.28 | after a name that two companies share | EIA utility id {number} | EIA's own number for this company | |
| 51.29 | under the table | Previous {50}; Next {50} | Previous 50; Next 50 | |
| 51.30 | beside the first sentence | Built from the warehouse's own tables and nothing else: no figure is typed in and no model is asked. | One entry for each EIA number, or for each name without one. | |
| 51.31 | the source line at the foot | Built {day} from the public rows of {8} of the {13} tables it reads ({5} held for a license add nothing) | From EIA's lists, Texas's list of waiting projects and the nuclear regulator's; dates differ | |
| 51.32 | Message: the list could not be read | The company database's file could not be read; the tables are on Data and methods. | The list of companies did not load. Reload the page in a minute. | |
| 51.33 | Message: no company fits what was typed or picked | No listed company matches. Every company. | No company fits. Try one word of its full name, as EIA writes it: Consolidated Edison, not Con Ed. Or go back to every company. | |
| 51.34 | Message: a choice we may not show | {Deals} (license needed) | {Deals}: not shown without the publishers' permission | |
| 51.35 | Message: a company with nothing of that kind | 0 | none | |

**Kept as they are:** State; Show.

**Defined on this page, on pointing at the word:**

- megawatt (MW): one million watts; while it flows, enough for about eight hundred US homes
- utility: a company or agency that sells power or runs the wires in one area
- independent power producer: a company that makes power to sell and has no homes to serve
- power marketer: a company that buys and resells power, often with no plants of its own
- developer: a company that finds sites, builds on them, and often sells them on
- operator: the company that runs a plant, whether it owns it or not
- parent company: a company that owns other companies; one parent may have many names here
- planned: on EIA's list and not yet in service; some are never built
- waiting in Texas: asking the Texas grid operator for permission to connect, and not yet cleared
- part-owned: the company's share of a plant that has more than one owner
- nuclear regulator (NRC): U.S. Nuclear Regulatory Commission, the federal agency that licenses reactors
- EIA: U.S. Energy Information Administration, the federal government's energy statistics office
- grid operator: whoever runs a region's high-voltage grid; in seven regions, also its market
- ERCOT: Electric Reliability Council of Texas, the grid operator for most of Texas
- not shown without its publisher's permission: its publisher must agree in writing before we show it, and has not yet

**Where the figure comes from:**

- 40,818, October 2026, from `site/data/companies/index.json`. The first row of the page's own table when it is sorted by what each company runs: EIA's list of generators in service, which is public domain. The list has 12,708 names. Ohio's plants: 36,131 MW (site/data/states/index.json, OH, capacity_mw).

**To know:**

- The license record marks the company tables 'license needed' as a whole, because deals, datacenters and policy news feed them. The file this page reads has only the public rows, and the figure of the line is EIA's own. If the page must wait for the license, so must the line.
- A row does not add up to its total: Florida Power & Light runs 40,818 and plans 969, and the total says 42,015, because the plants it owns part of have no column. A column would mend what no word can.
- These are company names, not owners: a parent and its companies stand apart. The line says 'names' for that reason.
- On a phone every MW column, the one that ranks the list included, is off the screen.
- The file was built on 30 November from the October list; the storage pages and the map have November's.
- Two of the kinds are the trade's initials (IPP, OEM) and two are ERW's own words (lab or hyperscaler); the page of one company already spells them out, and the same words should stand here.
