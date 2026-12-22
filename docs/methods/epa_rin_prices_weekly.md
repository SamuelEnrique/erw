# Prices of Renewable Fuel Standard credits (RINs), by week

Table: `epa_rin_prices_weekly`. One row per credit type, week and measure, for the United States. Weeks: 28 June 2010 on.

## Source

US Environmental Protection Agency (EPA), RIN Trades and Price Information, https://www.epa.gov/fuels-registration-reporting-and-compliance-help/rin-trades-and-price-information. The figures come from the trades that companies must report to EPA's Moderated Transaction System (EMTS). EPA adds a month of weeks at a time: on 17 December 2026 the data ran through 30 November. A US government work, free to use with credit.

EPA publishes these data only in the dashboard on that page, and tells its visitors to export the tables from it. We read the same three objects as an anonymous visitor: the price chart, the price table and the volume table. The dashboard's host has no robots file and shows no terms of its own.

## Which series to draw

For "the D3 price", draw entity `epa_rin:d3`, variable `price_weekly_avg`. It is the line EPA draws in its own chart: one average a week over credits of every vintage. `epa_rin:d4`, `epa_rin:d5` and `epa_rin:d6` are the same for the other types.

The D code is the kind of fuel: D3 cellulosic biofuel (most of it renewable natural gas), D4 biomass-based diesel, D5 other advanced biofuel, D6 other renewable fuel, nearly all of it ethanol. EPA gives no price for D7.

## What is measured

- `price_weekly_avg`: US dollars for one RIN. The unit column says `USD`; the price is of one credit, not of a gallon of fuel. It is EPA's average, weighted by volume, of the week's trades of separated RINs. We compute no price. EPA's screen shows two decimals; its export gives more, and we keep six.
- `volume_separated`, `volume_assigned`: RINs traded in the week. A separated RIN is sold on its own, an assigned one with its fuel. Each is our sum of EPA's rows over vintage, quality assurance type and transfer year. EPA applies no price filter to them. They count every trade, so a RIN sold three times counts three times.

The week is dated by its Monday, as EPA dates it. The first week, 28 June 2010, holds 1 July 2010, the day the system opened, so the date is the first day of the week and not the last.

## Vintages

EPA's table also splits the price by RIN year (the vintage) and by whether the RIN was verified under a quality assurance plan (QAP). These rows have entities such as `epa_rin:d3:rin2026:q_rin` and `epa_rin:d3:rin2015:unverified`. Do not mix them with the four series above.

EPA splits a week that holds 1 January in two, by the year of the transfer. For a vintage, the days from 1 January are the variable `price_weekly_avg_new_year`. The four main series have one figure for such a week, as EPA's chart does.

## EPA's price filters

EPA leaves out trades outside these prices, in dollars a RIN, to remove outliers:

| Type | Transfers before 2020 | Transfers from 2020 |
|---|---|---|
| D3 | 0.05 to 3.50 | 0.05 to 3.50 |
| D4, D5 | 0.05 to 2.00 | 0.05 to 3.00 |
| D6 | 0.01 to 2.00 | 0.05 to 3.00 |

The D3 average reached 3.34 in the week of 7 February 2022, close to the upper filter. Trades above 3.50 are not in it, so the true average of such weeks may be higher.

## How to read it

- **A transfer price, not a quote.** The week is the week the RINs changed hands. The price may have been agreed earlier, so this series can lag the daily quotes that price services sell, and it will not match them.
- **The D3 series starts thin.** It has one week in 2013, 11 in 2014 and 44 in 2015, and every week from November 2015. Begin a D3 chart in 2016.
- **Weeks without a price.** D4 and D6 have every week. D5 is a small market and misses 60 weeks, 15 of them since 2020. Nothing is filled.
- **The mix of vintages moves.** The average covers two or more vintages at once, so part of a week's change can be a change of mix.
- **EPA revises.** Companies correct their reports, and each run replaces the whole table with EPA's newest figures.

## Checks

Each run stops unless every row EPA's dashboard holds was read, all weeks are Mondays, no price is outside EPA's upper filter, the price chart and the price table hold the same weeks, each chart price lies between the lowest and the highest of the vintages it averages, and the volumes add to EPA's total (1,007,333,246,412 RINs in the reading of 22 December 2026).

By hand, on that reading, we weighted the vintage prices by the separated volumes. The result is within 0.012 dollars of EPA's chart in nine weeks of ten. It is not equal, because EPA filters the prices and not the volumes.

## What it leaves out

- Prices of assigned RINs, which EPA does not publish.
- Volumes by vintage and quality assurance type, which EPA's volume table gives and we add up.
- EPA's yearly sales by kind of company, on the same page.
