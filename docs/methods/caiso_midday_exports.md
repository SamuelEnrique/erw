# California's exports in the solar hours

Table: `caiso_midday_exports_monthly`. One row per month and measure, from July 2018.

## Source

U.S. Energy Information Administration, Form EIA-930, Hourly Electric Grid Monitor, the six-month files. Public domain. Only the balancing authority CISO (the California ISO) is used, and only what EIA publishes for it.

## What is counted

**Net interchange** is the power that leaves a balancing authority less the power that enters it. In EIA's data it is **positive when power flows out**: a positive hour is a net export. We checked the sign on CISO's own hours: generation less demand follows net interchange with this sign and not with the opposite one, and the neighbours' own reports of the same ties in 2026 have the opposite sign, as they should.

**The solar hours** are the hours ending 10 to 16 on the Pacific clock, 9 a.m. to 4 p.m., seven hours a day, with daylight saving time handled. A month is a Pacific calendar month.

For the solar hours (`midday_...`) and for all hours (`all_...`):

| Measure | Meaning |
|---|---|
| `net_interchange_mw` | average over the hours, MW; negative means a net import |
| `net_interchange_mwh` | the sum over the hours, MWh |
| `exporting_hours` | hours in which California was a net exporter |
| `exports_mwh` | net exports summed over those hours only, MWh |
| `hours_held`, `hours_in_month` | hours with a value, and hours in the month |
| `hours_from_ties` | hours taken from the ties (next section) |

`exports_mwh` is net: in an exporting hour California may still import on some lines.

## Gaps

EIA prints no total for CISO in 2,399 hours, most of them from June to October 2024. In those hours CISO did report its interchange with every one of its eleven neighbours, and we use the sum. It is the same quantity: where both exist they agree within 5 MW in 99.8 percent of hours. An hour missing any neighbour stays empty; nothing is estimated. A month with less than 95 percent of its hours, or not yet over, is left out. No finished month falls short. To use EIA's printed total alone, leave out the months in which `hours_from_ties` is above 5 percent of the hours: December 2023, January, March and May to October 2024.

EIA's California *generation* series is stamped one hour late from November 2023 to early December 2025. The interchange series is not: it matches the California ISO's own import figures best with no shift in every one of those months.

## Against the California ISO's own figures

The California ISO shows its imports on its public supply page. In every month since 2018 that page shows smaller net imports, or larger net exports, in the solar hours than EIA does: by 400 to 1,900 MW on average up to October 2026, and by about 2,000 MW in November 2026. The gap matters for the total: in the solar hours of 2025 the net exports add to 0.8 million MWh in EIA's data and 2.4 million MWh on the California ISO's page. We have not found the reason. Read this table for the direction and the seasons, treat its level as the lower of two published figures, and read the last months with care. In spring 2026 CISO and Salt River Project also reported different flows on their shared tie.

## What it does not say

It does not say which power was exported, solar or other, nor what would have been curtailed without the export.
