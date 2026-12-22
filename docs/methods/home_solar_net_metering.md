# US homes with solar on net metering

Table: `home_solar_net_metering_annual`. One row per place, year and measure. Places: the United States and each state with at least 1,000 such homes.

## Source

US Energy Information Administration, Form EIA-861, the net metering schedule, 2015 to 2025: each utility's own report, by state. A US government work, free to use with credit.

## What is measured

- `systems`: homes with solar panels on a net metering tariff at the end of the year, the sum of the utilities' reports.
- `systems_added`: the change from the end of the year before. It is a net figure: new systems less those taken off, and it also moves when a utility reports in one year and not in the next.

## Check

For the United States (50 states and the District of Columbia) the sum equals EIA's own published total, Electric Power Annual table 4.10, in every year from 2015 to 2025, to the customer. The build stops if it ever does not. EIA renamed the column in 2021, from customers to installations; its published table runs across the change as one series, and so does this one.

## What it leaves out

- **Capacity.** Utilities may report megawatts in direct or alternating current, and EIA converts them for its own table. A sum over the public file stands 2 to 4 percent above EIA's figure, so we do not publish one.
- **Homes that are not on net metering**, such as those that sell all their output or send none to the grid. A state that has closed net metering, like Hawaii, is therefore undercounted, and a year's added systems is a little below what installers built.
- Puerto Rico and the other territories are not in the US total, as in EIA's. Puerto Rico has its own row.
- The price of a system. EIA does not collect it here.
