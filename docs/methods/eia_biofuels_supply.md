# US biodiesel and renewable diesel: what US plants made and what was imported

Table: `eia_biofuels_supply_monthly`. One row per series and month, four series for the United States.

## Source

US Energy Information Administration (EIA), Petroleum Supply Monthly, supply and disposition (`https://www.eia.gov/petroleum/supply/monthly/`), read through EIA's public data service, route `petroleum/sum/snd`. A US government work, free to use with credit.

## What is measured

| Variable | EIA's name of the series | EIA's series | First month | Latest month |
|---|---|---|---|---|
| `biofuels_plant_net_production` | U.S. Biofuels Plant Net Production of Biodiesel | `M_EPOORDB_YNP_NUS_MBBL` | January 2011 | September 2026 |
| `biofuels_plant_net_production` | U.S. Biofuels Plant Net Production of Renewable Diesel Fuel | `M_EPOORDO_YNP_NUS_MBBL` | January 2021 | September 2026 |
| `imports` | U.S. Imports of Biodiesel | `M_EPOORDB_IM0_NUS-Z00_MBBL` | January 2009 | September 2026 |
| `imports` | U.S. Imports of Renewable Diesel Fuel | `M_EPOORDO_IM0_NUS-Z00_MBBL` | April 2012 | March 2026 |

- The unit is `kbbl`, thousand barrels in the month, as EIA publishes it. A barrel is 42 US gallons.
- EIA names the two fuels apart in this source: neither figure is part of a group such as "renewable diesel fuel and other biofuels", the name EIA's plant capacity report uses.
- Net production is what the biofuels plants made. Imports are fuel made abroad. Credits under the Renewable Fuel Standard are counted on both, so a count of credits is not a count of fuel made in the United States.

Read on 21 December 2026. EIA revises past months, and each new reading replaces the whole table.

## Months without a figure

EIA lists no record of imports for some months: for biodiesel, February and March 2010, July and August 2025 and April 2026; for renewable diesel, July and August 2012, June and November 2014, January 2026, and every month from April to September 2026. Those months have no row here, and we do not write them as zero.

EIA does not say why. Its own balance suggests there was nothing to list: in each such month of 2025 and 2026, the fuel used, blended, exported and put into stock less the fuel produced leaves imports of zero, within one thousand barrels of rounding. The months of 2010 to 2014 cannot be checked this way, because EIA's production series for the fuel had not begun. So the renewable diesel import series ends in March 2026 although the source runs to September.

## Check

- The number of records read must equal the number EIA says it holds, and the reading stops if a series, its name or its unit is not as expected, or if a month is missing from inside a production series.
- For the 476 months and series both hold, from January 2015 to July 2026, the values equal those of `eia_petroleum_snd_monthly`, read from the same source two months earlier.

## What it leaves out

- Renewable diesel made before 2021: EIA's production series for it begins in January 2021.
- Exports, stocks, blending and use of the two fuels, which are in `eia_petroleum_snd_monthly`.
- Regions, states and single plants. Plant capacity is in `eia_biofuel_plants`.
- Renewable jet fuel and other biofuels.
