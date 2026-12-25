# 36. Demand growth: consumption (`/demand?view=consumption`): labels, buttons and messages

Part of [the new words for every page](../review-2026-12-25-words.md), chain 1007, 25 December 2026. Internal.

A visitor asks: Who is buying more electricity, homes or businesses?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 36.1 | **Title** | Consumption by sector | Who is buying more electricity, state by state | |
| 36.2 | **Under the title** | Electricity sold to homes, businesses, industry and transport in every state, monthly, from EIA's monthly survey of utilities and retail sellers (Form EIA-861M). | Businesses in Nebraska bought 20.0 percent more electricity in the twelve months to October 2026 than in the twelve before, against 4.2 percent across the country. | |
| 36.3 | **Try first** | (nothing) | Find your state under Every state to see whose buying grew there: homes, businesses or industry. | |
| 36.4 | the first block | United States | The whole country | |
| 36.5 | the second block | Where industrial and commercial load is growing fastest | The ten states where businesses, and industry, buy more | |
| 36.6 | the second block, over each table | Commercial | Businesses | |
| 36.7 | the two tables of ten | MWh, 2025-11 to 2026-10 | Bought from {month year} to {month year}, million MWh | |
| 36.8 | all four tables | Change | Change on the twelve months before | |
| 36.9 | the third block | Sector shares and growth, by state | Every state | |
| 36.10 | the table of states | All sectors, MWh | All customers, million MWh | |
| 36.11 | the table of states | Residential: share (change) | Homes: share of sales, and change | |
| 36.12 | the kinds of customer | Residential | Homes | |
| 36.13 | the kinds of customer | Commercial | Businesses | |
| 36.14 | the kinds of customer | Industrial | Industry | |
| 36.15 | the kinds of customer | Transportation | Trains | |
| 36.16 | the fourth block | Industrial and commercial energy, all fuels (US) | All the energy US industry and businesses use, not only electricity | |
| 36.17 | the table of all energy | Series (Monthly Energy Review) | What is counted | |
| 36.18 | the table of all energy | TBtu, 2025-09 to 2026-08 | Trillion Btu, {month year} to {month year} | |
| 36.19 | the table of all energy | Industrial: total energy consumed | Industry: all energy | |
| 36.20 | under the title | Method, sources and gaps | Sources, method and what is missing | |
| 36.21 | Message, when above the title | Retail sales are not demand at the grid. Demand at the grid, as metered is the first view. | This is what customers were billed for, month by month. What the grid delivered, hour by hour, is under Growth by grid. | |
| 36.22 | Message, when what is compared | The sector shares, the change over the latest 12 months against the 12 before | Every change is twelve months against the twelve before, so summer and winter count once in each. The newest month EIA has published is {month year}. | |
| 36.23 | Message, when the sentence on the whole country | Retail sales, MWh, on. Residential; Commercial; Industrial; Transportation | US customers bought {n} million MWh from {month year} to {month year}, {percent} percent more than in the twelve months before. Homes bought {percent} percent more, businesses {percent}, industry {percent}. | |
| 36.24 | Message, under the two tables of ten | States that sold at least 1,000,000 MWh (1 TWh) to the sector in the earlier 12 months, so a small base does not lead. | Only states that sold a million MWh or more to that kind of customer are ranked. Utilities decide who counts as a business and who as industry, and move some between them: read both tables. | |
| 36.25 | Message, under the two tables of ten, on the newest months | The months are EIA's estimates from its monthly sample of sellers, revised when the annual survey is in | EIA estimates each month from a sample of sellers, and corrects it once a year. | |
| 36.26 | Message, when a state without twelve whole months | no data | EIA left out {month year} | |
| 36.27 | Message, when a state without electric trains | Blank: EIA reports no such sector for the state. | none | |
| 36.28 | Message, when a state whose trains use almost nothing | Transportation is electric rail and transit; EIA counts it only in some states. | too little to compare | |
| 36.29 | Message, under the table of all energy | A sector's total energy consumed holds its share of the electrical system's losses in making and delivering the power it buys | All energy includes what power plants and power lines lose in making and delivering the electricity these customers buy. These figures come out some months after the sales above. | |
| 36.30 | Message, when the sales did not load | the table returned no rows | The sales figures could not be loaded. Reload the page in a minute. | |

**Defined on this page, on pointing at the word:**

- homes: customers billed as households; the trade says residential
- businesses: shops, offices, schools, hospitals and the like; the trade says commercial
- industry: factories, mines, farms and building sites; the trade says industrial
- trains: electric railways and transit, not cars; EIA says transportation
- megawatt-hour (MWh): one megawatt for one hour, about what a US home uses in five weeks
- trillion Btu (TBtu): a trillion British thermal units, about the energy in 28,000 homes' yearly electricity
- EIA: U.S. Energy Information Administration, the federal government's energy statistics office
- demand: the power customers are using at one moment
- we have no figure: nobody has published one that we have found, or we have not collected it

**Where the figure comes from:**

- 20.0 percent, October 2026, from `site/data/states/ne.json`. 17,477,860 MWh against 14,566,807. The page prints the same change, worked out from the same federal series in a database; the state files hold that series for all to read. The largest rise of any state that sold a million MWh or more to businesses.
- 4.2 percent, October 2026, from `site/data/states/us.json`. The same for the whole country.

**To know:**

- Not in the menu by itself, so 'menu' is empty.
- The page has nothing to press: 'first' says what to look at. A menu of states would serve it better than a table of fifty rows.
- Why Nebraska's businesses buy so much more is not in the source, so the page must not say datacenters.
- Industry in EIA's sense includes farms and building sites; 'Factories' would be shorter and wrong.
