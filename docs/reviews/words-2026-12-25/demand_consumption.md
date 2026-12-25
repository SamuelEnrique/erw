# 37. Demand growth: consumption (`/demand?view=consumption`): labels, buttons and messages

Part of [the new words for every page](../review-2026-12-25-words.md), chain 1007, 25 December 2026. Internal.

A visitor asks: Who is buying more electricity, homes or businesses?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 37.1 | **Title** | Consumption by sector | Who is buying more electricity, state by state | |
| 37.2 | **Under the title** | Electricity sold to homes, businesses, industry and transport in every state, monthly, from EIA's monthly survey of utilities and retail sellers (Form EIA-861M). | Businesses in Nebraska bought 20.0 percent more electricity in the twelve months to October 2026 than in the twelve before, nearly five times the national rate. | |
| 37.3 | **Try first** | (nothing) | Find your state under Every state to see whose buying grew there: homes, businesses or industry. | |
| 37.4 | the first block | United States | The whole country | |
| 37.5 | the second block | Where industrial and commercial load is growing fastest | The ten states where businesses, and industry, buy more | |
| 37.6 | the second block, over each table | Commercial | Businesses | |
| 37.7 | the two tables of ten | MWh, 2025-11 to 2026-10 | Bought from {month year} to {month year}, million MWh | |
| 37.8 | all four tables | Change | Change on the twelve months before | |
| 37.9 | the third block | Sector shares and growth, by state | Every state | |
| 37.10 | the table of states | All sectors, MWh | All customers, million MWh | |
| 37.11 | the table of states | Residential: share (change) | Homes: share of sales, and change | |
| 37.12 | the kinds of customer | Residential | Homes | |
| 37.13 | the kinds of customer | Commercial | Businesses | |
| 37.14 | the kinds of customer | Industrial | Industry | |
| 37.15 | the kinds of customer | Transportation | Trains | |
| 37.16 | the fourth block | Industrial and commercial energy, all fuels (US) | All the energy US industry and businesses use, not only electricity | |
| 37.17 | the table of all energy | Series (Monthly Energy Review) | What is counted | |
| 37.18 | the table of all energy | TBtu, 2025-09 to 2026-08 | Trillion Btu, {month year} to {month year} | |
| 37.19 | the table of all energy | Industrial: total energy consumed | Industry: all energy | |
| 37.20 | under the title | Method, sources and gaps | How these figures are worked out, and what is missing | |
| 37.21 | Message: above the title | Retail sales are not demand at the grid. Demand at the grid, as metered is the first view. | This is what customers were billed for, month by month. What the grid delivered, hour by hour, is under Growth by grid. | |
| 37.22 | Message: what is compared | The sector shares, the change over the latest 12 months against the 12 before | Every change is twelve months against the twelve before, so summer and winter count once in each. The newest month EIA has published is {month year}. | |
| 37.23 | Message: the sentence on the whole country | Retail sales, MWh, on. Residential; Commercial; Industrial; Transportation | US customers bought {n} million MWh from {month year} to {month year}, {percent} percent more than in the twelve months before. Homes bought {percent} percent more, businesses {percent}, industry {percent}. | |
| 37.24 | Message: under the two tables of ten | States that sold at least 1,000,000 MWh (1 TWh) to the sector in the earlier 12 months, so a small base does not lead. | Only states that sold a million MWh or more to that kind of customer are ranked. Utilities decide who counts as a business and who as industry, and move some between them: a jump in one table can be a move out of the other. | |
| 37.25 | Message: under the two tables of ten, on the newest months | The months are EIA's estimates from its monthly sample of sellers, revised when the annual survey is in | EIA estimates each month from a sample of sellers, and corrects it once a year. | |
| 37.26 | Message: a state, or one kind of customer in it, without twelve whole months | no data | EIA left out {month year} | |
| 37.27 | Message: a state without electric trains | Blank: EIA reports no such sector for the state. | none | |
| 37.28 | Message: a state whose trains use almost nothing | Transportation is electric rail and transit; EIA counts it only in some states. | too little to compare | |
| 37.29 | Message: under the table of all energy | A sector's total energy consumed holds its share of the electrical system's losses in making and delivering the power it buys | All energy includes what power plants and power lines lose in making and delivering the electricity these customers buy. These figures end in {month year}, the sales above in {month year}. | |
| 37.30 | Message: the sales did not load | the table returned no rows | The sales figures did not load. Reload the page in a minute. | |

**Defined on this page, on pointing at the word:**

- homes: customers billed as households; utilities say residential
- businesses: shops, offices, schools, hospitals and the like; utilities say commercial
- industry: factories, mines, farms and building sites; utilities say industrial
- trains: electric railways and transit, not cars; EIA says transportation
- megawatt-hour (MWh): one megawatt for one hour, about what a US home uses in five weeks
- trillion Btu (TBtu): a trillion British thermal units, about the energy in 28,000 homes' yearly electricity
- EIA: U.S. Energy Information Administration, the federal government's energy statistics office
- demand: the power the grid has to supply, averaged over each hour
- we have no figure: nobody has published one that we have found, or we have not collected it

**Where the figure comes from:**

- 20.0 percent, October 2026, from `site/data/states/ne.json`. 17,477,860 MWh against 14,566,807. The page prints the same change, worked out from the same federal series in a database; the state files hold that series for all to read. The largest rise of any state that sold a million MWh or more to businesses.

**To know:**

- Not in the menu by itself, so 'menu' is empty.
- The page has nothing to press: 'first' says what to look at. A menu of states would serve it better than a table of fifty rows.
- Why Nebraska's businesses buy so much more is not in the source, so the page must not say datacenters.
- Industry in EIA's sense includes farms and building sites; 'Factories' would be shorter and wrong.
- Oregon's 17.3 percent, first of the industrial list, is a change of billing class and not growth; so are Texas's and South Dakota's businesses (numbers review, C1003-91). Rank both classes together; no word here points to them.

**What its last readers took it for:**

- The venture partner, who would click: It tells you which US states are using more power than a year ago, and whether households, commercial customers or factories are behind it, from government billing statistics.
- The graduate student, who would click: It lets you look up any state and see whether households, shops and offices, or factories used more electricity this past year than the year before, and by how much.
- The grid engineer, who would click: It takes the federal retail sales statistics and shows, for each state, which customer class (residential, commercial, industrial or rail) is behind the change in electricity sold over the past year.
