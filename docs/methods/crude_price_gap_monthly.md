# What Brent crude costs above US crude, by month

Table: `crude_price_gap_monthly`. Unit: US dollars per barrel (`USD/bbl`), and a count of days.

## Source

U.S. Energy Information Administration, *Spot Prices for Crude Oil and Petroleum Products*, the two daily series the warehouse holds in `eia_fuel_spot_prices`: Europe Brent, FOB, and West Texas Intermediate (WTI) at Cushing, Oklahoma. EIA's figures are in the public domain.

## What is measured

The mean, over the days of a month, of Brent's price less WTI's on the same day. Only days for which EIA gives both prices are read: the two markets keep different holidays, and a difference of two monthly means would compare different days.

| Variable | Meaning |
|---|---|
| `brent_over_wti` | The mean of the days' differences, Brent less WTI. Below zero when US crude cost more |
| `brent`, `wti` | The mean of each price on those same days |
| `days` | How many days the means rest on |

The month under way when the prices were retrieved is not written.

## What it does and does not say

The gap is what a trader could earn, before freight, loading and quality differences, by selling US crude where Brent sets the price. It is not a margin: WTI here is priced inland at Cushing, not at the dock on the Gulf Coast, and the cost of the voyage is not taken off. The World Bank's monthly averages of the two prices, also in the warehouse, rest on other quotations and days, so their difference is not the same to the cent.

## Checks

- The build stops when a day has two prices, when a unit is not dollars per barrel, or when a finished month of the last ten years has fewer than 15 days with both prices.
- `brent_over_wti` equals `brent` less `wti` within a cent in every month, since both rest on the same days (a test).

Built by `warehouse/derived/crude_price_gap.py` (session 31020).
