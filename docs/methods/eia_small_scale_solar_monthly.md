# US small-scale solar capacity, by month

Table: `eia_small_scale_solar_monthly`. One row per month and measure, for the United States. Months: January 2024 on.

## Source

US Energy Information Administration (EIA), Electric Power Monthly, table 6.1.B, https://www.eia.gov/electricity/monthly/. EIA renews it each month, about two months after the month it covers. In the edition we read, the values for 2025 are final and those for 2026 preliminary. A US government work, free to use with credit.

## What is measured

- `residential_capacity`, `commercial_capacity`, `industrial_capacity`, `total_capacity`: the capacity of solar panels in systems under 1 MW at the end of the month, in MW (net summer capacity).
- `residential_capacity_added`: the change of the residential capacity from the month before. It is a net figure: new systems less those taken off, and any correction EIA makes.

It is an estimate, not a count. EIA takes the monthly reports of a sample of utilities, estimates the utilities outside it from the last yearly census of all of them, and adds the systems that are not on net metering.

## January has no added capacity

EIA's estimate rests on a yearly census and a monthly sample, and both change with the year. In 2026 the data also go from final to preliminary. A change from December to January therefore mixes a new base with new systems, and the table does not say how much is which. We leave `residential_capacity_added` empty in every January.

The steps themselves are 337.6 MW in January 2025 and 355.6 MW in January 2026. Neither stands out: the other months run from 161.5 to 475.3 MW. So we see no break, but we cannot rule one out.

A sum over a year's first months depends on this step:

| Residential capacity added, MW | 2025 | 2026 |
|---|---|---|
| February to September | 2,286.4 | 2,227.0 |
| January to September, with the January step | 2,624.0 | 2,582.6 |

## How it differs from the net metering table

`eia_net_metering_monthly` comes from the same monthly survey and holds a part of this one.

| | This table | `eia_net_metering_monthly` |
|---|---|---|
| Systems | under 1 MW, on net metering or not | on net metering, shared solar apart |
| Utilities | all, by estimate | homes: the sample only; capacity: all, by estimate |
| Homes | no | yes |
| States | no | yes |
| From | January 2024 | January 2026 |
| Residential, September 2026 | 42,896.8 MW | 40,297.3 MW, and 5,489,624 homes |

The two are not joined, and capacity here is not divided by homes there.

## Checks

Each run stops unless the three sectors add to EIA's total in every month and each December equals the annual figure in the same table. The nine months of 2026 also equal the US totals of the small-scale solar file EIA publishes with Form EIA-861M, in all four columns, to the last digit (checked by hand, 22 December 2026).

## What it leaves out

- Months before 2024. This table lists earlier years as annual totals only.
- States. EIA prints them by month and sector in another file, which for the years before 2026 it closes to automated readers.
- Systems of 1 MW and more.
- The number of homes, and who owns the panels.
- Revisions still to come: EIA revises the months of 2026 when it makes the year final. The added capacity of a single recent month can move.
