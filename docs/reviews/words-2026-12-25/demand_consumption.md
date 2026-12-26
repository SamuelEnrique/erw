# 37. Demand growth: consumption (`/demand?view=consumption`): labels, buttons and messages

Part of [the new words for every page](../review-2026-12-25-words.md), chain 1007, 25 December 2026. Internal.

A visitor asks: Who is buying more electricity, homes or businesses?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 37.1 | **Title** | Consumption by sector | Who is buying more electricity, state by state | |
| 37.2 | **Under the title** | Electricity sold to homes, businesses, industry and transport in every state, monthly, from EIA's monthly survey of utilities and retail sellers (Form EIA-861M). | Businesses in Nebraska bought 20 percent more electricity in the twelve months to October 2026 than in the twelve before, against 4 percent for businesses nationwide, and the state's industry bought more too. | |
| 37.3 | **Try first** | (nothing) | Look up your state in the table named Every state to see who buys more there: homes, businesses or industry. | |
| 37.4 | the first block | United States | The whole country | |
| 37.5 | the second block | Where industrial and commercial load is growing fastest | Where buying grew fastest, in percent: ten states for businesses, ten for industry | |
| 37.6 | the second block, over each table | Commercial | Businesses | |
| 37.7 | the two tables of ten | MWh, 2025-11 to 2026-10 | Bought from {month year} to {month year}, million MWh | |
| 37.8 | all four tables | Change | Change on the twelve months before | |
| 37.9 | the third block | Sector shares and growth, by state | Every state | |
| 37.10 | the table of states | All sectors, MWh | All customers, million MWh | |
| 37.11 | the table of states | Residential: share (change) | Homes: share of the electricity bought, and change in what they bought | |
| 37.12 | the kinds of customer | Residential | Homes | |
| 37.13 | the kinds of customer | Commercial | Businesses | |
| 37.14 | the kinds of customer | Industrial | Industry | |
| 37.15 | the kinds of customer | Transportation | Trains | |
| 37.16 | the fourth block | Industrial and commercial energy, all fuels (US) | All the energy US industry and businesses use, not only electricity | |
| 37.17 | the table of all energy | Series (Monthly Energy Review) | What is counted | |
| 37.18 | the table of all energy | TBtu, 2025-09 to 2026-08 | Trillion Btu, {month year} to {month year} | |
| 37.19 | the table of all energy | Industrial: total energy consumed | Industry: all energy | |
| 37.20 | under the title | Method, sources and gaps | How these figures are worked out, and what is missing | |
| 37.21 | Message: a small line under the sentence, always there | (nothing) | Datacenters are counted under businesses, and these figures do not show them apart. A jump can also be customers moved from one class to another: see whether industry fell in the same months. | |
| 37.22 | Message: above the title | Retail sales are not demand at the grid. Demand at the grid, as metered is the first view. | This counts what customers were billed for, month by month. Growth by grid, the first tab, counts what the grids had to supply, hour by hour, what the wires lose included. | |
| 37.23 | Message: what is compared | The sector shares, the change over the latest 12 months against the 12 before | Every change is twelve months against the twelve before, so each season counts once. The weather is not taken out, so a hotter summer or a colder winter still shows. The newest month EIA has published is {month year}. | |
| 37.24 | Message: the sentence on the whole country | Retail sales, MWh, on. Residential; Commercial; Industrial; Transportation | US customers bought {n} million MWh from {month year} to {month year}, {percent} percent more than in the twelve months before. Homes bought {percent} percent more, businesses {percent}, industry {percent}. | |
| 37.25 | Message: under the two tables of ten | States that sold at least 1,000,000 MWh (1 TWh) to the sector in the earlier 12 months, so a small base does not lead. | Only states where that kind of customer bought a million MWh or more in the earlier twelve months are ranked. Utilities move some customers between business and industry: a jump in one table beside a fall in the other can be such a move. | |
| 37.26 | Message: beside a state whose industry fell by about as much as its businesses rose, as Texas | (nothing) | Part of this may be customers moved from industry, which bought {percent} percent less. | |
| 37.27 | Message: under the two tables of ten, on the newest months | The months are EIA's estimates from its monthly sample of sellers, revised when the annual survey is in | EIA estimates each month from a sample of sellers, and corrects it once a year. | |
| 37.28 | Message: a state, or one kind of customer in it, without twelve whole months | no data | EIA has published no figure for {month year} | |
| 37.29 | Message: a state without electric trains | Blank: EIA reports no such sector for the state. | none | |
| 37.30 | Message: a state whose trains use almost nothing | Transportation is electric rail and transit; EIA counts it only in some states. | too little to compare | |
| 37.31 | Message: under the table of all energy | A sector's total energy consumed holds its share of the electrical system's losses in making and delivering the power it buys | All energy includes what power plants and power lines lose in making and delivering the electricity these customers buy. These figures end in {month year}, the sales above in {month year}. | |
| 37.32 | Message: the sales did not load | the table returned no rows | The sales figures did not load. Reload the page in a minute. | |

**Defined on this page, on pointing at the word:**

- homes: customers billed as households; utilities say residential
- businesses: shops, offices, schools, hospitals, datacenters and the like; utilities say commercial
- industry: factories, mines, farms and building sites; utilities say industrial
- trains: electric railways and transit, not cars; EIA says transportation
- megawatt-hour (MWh): one megawatt for one hour, about what a US home uses in five weeks
- trillion Btu (TBtu): a trillion British thermal units, about the energy in 28,000 homes' yearly electricity
- EIA: U.S. Energy Information Administration, the federal government's energy statistics office
- demand: the power the grid has to supply, averaged over each hour
- we have no figure: nobody has published one that we have found, or we have not collected it

**Where the figure comes from:**

- 20 percent, October 2026, from `site/data/states/ne.json`. 17,477,860 MWh against 14,566,807. The page prints the same change, worked out from the same federal series in a database; the state files hold that series for all to read. The largest rise of any state that sold a million MWh or more to businesses. Industry there bought 12,258,532 MWh against 11,829,710, 3.6 percent more, so the rise does not look like customers moved from industry to business, though a small move could hide in it. Whole percents, because EIA's newest months are estimates from a sample.
- 4 percent, October 2026, from `site/data/states/us.json`. The same for the whole country: 4.21 percent.

**To know:**

- Not in the menu by itself, so 'menu' is empty.
- The page has nothing to press: 'first' says what to look at. A menu of states would serve it better than a table of fifty rows.
- Why Nebraska's businesses buy so much more is not in the source, so the page must not say datacenters did it. What the source shows: they also rose 16.7 and 12.9 percent in the two years before, and industry rose 3.6 percent in the same months.
- Industry in EIA's sense includes farms and building sites; 'Factories' would be shorter and wrong.
- Oregon's 17.3 percent, first of the industrial list, is a change of billing class and not growth; so are the businesses of Texas and South Dakota (numbers review, C1003-91). A column for both classes together would show it at once; until then no word here points to them.

**What its last readers took it for:**

- The venture partner, who would click: It tells you which US states are using more power than a year ago, and whether households, commercial customers or factories are behind it, from government billing statistics.
- The graduate student, who would click: It lets you look up any state and see whether households, shops and offices, or factories used more electricity this past year than the year before, and by how much.
- The grid engineer, who would click: It takes the federal retail sales statistics and shows, for each state, which customer class (residential, commercial, industrial or rail) is behind the change in electricity sold over the past year.
