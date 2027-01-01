# The front page

Pages: `/design/front`, in review. What each figure on it counts, where it comes from and what it does not say. The page
itself carries a small mark beside each figure, chart and table; the mark's card names the table and the time it was
read, and leads to the section here. These words stood at the foot of the page until 1 January 2027.

## The week's imports

The hourly power each grid operator reports to EIA, the federal energy agency, on Form EIA-930, over one week, each day
midnight to midnight, Eastern time. A region's imports are what came in over its borders, less what went out, as a share
of what was used there.

The bars of earlier years, and the words beside them, are the same form's daily totals, from the region's own side: one
method for every year. They do not say why flows change. A neighbor whose net flow is small is counted in each year's
total and share, and has no bar of its own.

**Two counts of one week.** A line on the map adds up the ties between pairs of operators, each tie from one side's
report, which is not always the region's own. So the map can give a slightly different figure for the week than the bars
do; where it does, the card beside the bars gives both.

Tables: `eia930_all_interchange`, `eia930_ba_demand_hourly`, `eia930_daily_interchange`, `eia930_daily_demand`.

## The map

The map draws the same hours, first as their average, then one by one. A circle's area is the region's net flow; very
small flows share one smallest circle. Two operators report each exchange. The map uses the one first in the alphabet,
and adds the operators up to EIA's thirteen regions. Only the largest flows have their figures written on the map; the
others give theirs when pointed at or tapped.

The demand line is EIA's own total for the Lower 48. Where a region has hours missing, its note on the map says so. The
regions' outlines follow the balancing authorities' boundaries in the Homeland Infrastructure Foundation-Level Data,
most drawn in 2021.

Tables: `eia930_all_interchange`, `eia930_all_demand`, `ba_boundaries`.

## The price board

Prices as their publishers post them, except power, which is our mean of a day's hourly day-ahead prices. Power swings by
the day, so its move compares the mean of seven days with the seven before.

- Power is from each grid's operator. The Texas price is ERCOT's average of its hubs.
- Oil, fuels and gas are from EIA, whose spot prices come from Refinitiv.
- Fuel credits are from the California Air Resources Board, and the Treasury rate from the Federal Reserve.
- The refining margin is our own sum: two barrels of gasoline and one of diesel, less three of WTI, divided by three.

Tables: power, `iso_hub_prices_history` and `ercot_all_hub_prices_history`, with the newest days from the rolling hub
tables; oil and natural gas, `eia_fuel_spot_prices`; fuels, `eia_product_spot_prices`; gas in storage,
`eia_gas_storage_weekly`; credits, `carb_lcfs_credit_prices`; the Treasury rate, `frb_treasury_yields`.

## The year of prices

Real-time prices averaged to the hour, from each grid's operator, at one trading hub or zone for each place: ERCOT's north
load zone for North Texas, CAISO's SP15 trading hub for Southern California, and SPP's North hub for the northern Plains.
Hours that are missing are striped grey and counted on the card.

We dated the cold spell from the days of high demand on the grids it covers, six in all. A strip whose grid is not one of
the six is not marked, though its prices may have been high on the same days.

Tables: `ercot_zone_prices_history` for North Texas, `iso_hub_prices_history` for the other two, and the rolling tables
for the newest days.

## One day of generation

Form EIA-930 again, by source. "Everything else" is EIA's total less the seven named: oil, geothermal, what the grid
operators put under other, and any output given no source. Panels on rooftops are not counted.

Storage is batteries, pumped water and storage whose type EIA does not give; it is below zero while it fills.
California's main grid reports its batteries under other, so they are in "Everything else", and those of New York and the
Mid-Atlantic report no battery series.

Table: `eia930_all_generation`.

## The tools' figures

Each figure beside a tool's name is from the ERW's own files, and each tool's page names its source. Where an entry gives
no date, the card gives the days its figure runs to.

- Texas means ERCOT's grid, except in Severance tax.
- Storage adds up the batteries on EIA's latest list by the year each started, so those retired since are not in it.
- The Texas prices in What a generator earns, The battery game and What is on a bill, and in the study that Research
  shows, are ERCOT's average of its hubs. Those in A datacenter's power and Power prices are for the north load zone.
- The forecast's misses are over two years, by EIA region.
- Congestion counts a line once for each outage it guards against, on the grid SPP runs, which since April 2026 reaches
  into the West.
- Queues uses Berkeley Lab's regions. The Texas sample bills assume an energy charge.
