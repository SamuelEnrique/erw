# US homes with solar on net metering, by month

Table: `eia_net_metering_monthly`. One row per place, month and measure. Places: the United States (50 states and the District of Columbia) and each state. Months: January 2026 on.

## Source

US Energy Information Administration (EIA), Form EIA-861M, net metering, the workbook of the year now open, from https://www.eia.gov/electricity/data/eia861m/. EIA renews it each month, about two months after the month it covers. Its figures for 2026 are preliminary. A US government work, free to use with credit.

## What is measured

- `homes`: residential customers with solar panels on net metering at the end of the month (EIA's column Photovoltaic, Customers, Residential).
- `capacity`: the capacity of their panels, MW in alternating current (EIA's column Photovoltaic, Capacity MW, Residential).
- `third_party_homes`: homes whose panels belong to a company that files this form as a third party owner, the sum of those companies' reports. Seven report homes in 2026: Sunrun, Tesla, Palmetto, SunStrong, EverBright, Spruce and Greenbacker.
- `homes_added`, `capacity_added`, `third_party_homes_added`: the change from the month before. It is a net figure: new homes less those taken off.
- `homes_added_steps_out`, `third_party_homes_added_steps_out` (United States only): the same change without a utility or an owner whose own count stepped in that month (below).

## A sample, not a census

Each month EIA asks a sample of about 300 utilities. It estimates the capacity of the others and adds it to `capacity`. It adds no homes for them, so `homes` counts the sampled utilities only. It follows that:

- **The monthly and the yearly tables are never joined.** EIA's yearly census counts 5,513,622 homes at the end of 2025; the sample counts 5,266,157 at the end of January 2026. The gap is utilities outside the sample, most of them in Texas, Florida, California and Colorado. No homes were lost.
- **`capacity` is not divided by `homes`.** One holds the estimate and the other does not.
- **A January can be a change of the sample.** EIA sets the sample anew each year. We write a January's change only when December and January hold the same utilities with the same data status, final or preliminary. January 2026 has no change here, because December 2025 is not in the file.

## Steps that are not homes

A step is one report whose count moves by more than 1,000 homes and by more than 20 percent of the larger count in one month. Two are in the 2026 file:

- **March 2026, Green Mountain Power, Vermont:** 6,410 homes to 16,238. The month's change is 39,101 homes with this utility and 29,273 without it.
- **July 2026, EverBright, a third party owner:** 54,978 homes to 77,514, across many states at once. The month's change in homes owned by a third party is 33,322 with this company and 10,786 without it.

EIA gives no reason for either. The rule finds large steps only: a smaller correction, such as United Illuminating's fall of 2,093 homes in April 2026, stays in the change. A state's change keeps its steps, so Vermont's March 2026 should not be read as homes.

## Third party owners: a count, not a share

Only the companies that file the form are counted. An owner that does not file is missing, so the count is a lower bound. A company reports its homes wherever they are, while `homes` holds the sampled utilities only. In Texas the owners report 38,480 homes in September 2026, against 81,749 in the utilities' sample and 138,081 in the 2025 census. So we publish no share, and the change in one is not a share of the change in the other. EIA's own US total of the owners includes Puerto Rico; ours leaves it out, as `homes` does.

## Checks

Each run stops unless the US homes equal the sum of the states and the sum of the utilities in every month, the owners' reports by state add to EIA's total of them, and the states' capacity adds to the US figure within 0.1 percent. EIA's Electric Power Monthly prints no count of homes. Its table 6.1.B, held as `eia_small_scale_solar_monthly`, gives an estimate of all residential small-scale solar, on net metering or not: 42,896.8 MW in September 2026, against 40,297.3 MW here.

## What it leaves out

- **Years before 2026.** EIA keeps those files in a part of its site that it closes to automated readers, so we have not read them. The December to January step of earlier years is therefore not checked either.
- Homes served by utilities outside the sample.
- Homes with solar that are not on net metering, such as those that sell all their output.
- Subscribers to shared solar (virtual net metering), which EIA counts apart: 134,615 residential customers in September 2026. Its estimate for utilities outside the sample does include small shared systems in `capacity`.
- Puerto Rico and the other territories.
- What EIA marks as not reported or not meaningful has no row: Alabama. Nothing is filled.
