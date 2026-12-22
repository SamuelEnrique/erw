# US exports of wood pellets by country, a month

Table: `census_wood_pellet_exports_monthly`. One row per country, measure and month, and the same for all countries together. Months January 2023 to October 2026.

## Source

US Census Bureau, Merchandise Trade Exports: one ZIP file a month, free to download without a key or an account. The files are listed at `https://www.census.gov/foreign-trade/data/dataproducts.html` (the current year) and `https://www.census.gov/foreign-trade/data/EXDB.html` (earlier years), and each stands at an address such as `https://www.census.gov/trade/downloads/2026/Merch/ex_m/EXDB2610.ZIP`. They are US government works, free to use with credit; the Bureau endorses nothing made from them.

The figures come from the records of commodity 4401.31.0000 of Schedule B, the US list of export codes: wood pellets, the whole of heading 4401.31 of the Harmonized System that customs services share. Read on 22 December 2026 (UTC).

## What is measured

| Variable | Unit | What it is |
|---|---|---|
| `export_quantity` | `t` | Metric tons of wood pellets that left the United States in the month, by country of destination |
| `export_value` | `USD` | Their value at the US port of export, loading and ocean freight not included |
| `domestic_export_quantity` | `t` | For all countries only: the same without foreign goods that were brought in and sent on |

- `entity` is `census_wood_pellets:` and the Bureau's four-digit country code (4120 the United Kingdom, 5880 Japan, 4210 the Netherlands, 4099 Denmark, 4231 Belgium, 5800 South Korea), or `census_wood_pellets:all`. `node` is the country's name as the Bureau writes it.
- The Bureau gives the quantity in kilograms. `x_quantity_kg` holds that figure, and `export_quantity` is it divided by 1,000. Nothing is rounded.
- Exports are domestic and foreign goods together, which the Bureau calls total exports. Foreign goods are 0.01% of the tonnage.
- `ts_utc` is the first day of the month. `vintage` is when the Bureau last saved the month's file.
- A zero is the Bureau's own: it lists a country with exports earlier in the year and none in the month. A country with no exports yet in that year is not in the file and has no row. The Netherlands, for example, has no row for January and February 2026.
- The country is the one the exporter declared as the destination when the goods left. Pellets landed in one country can be sent on to another.

## Not the same as EIA's figure

`eia_wood_pellets_monthly` holds what US manufacturers tell EIA they sold for export in the month (Form EIA-63C). It is a survey of producers, in short tons. This table is the customs record of goods leaving, in metric tons. They differ in level and from month to month:

| | EIA, manufacturers' export sales | Census Bureau, customs record |
|---|---|---|
| January to September 2025 | 6,987,838 short tons (6.34 million t) | 7,579,105 t |
| January to September 2026 | 7,087,937 short tons (6.43 million t) | 8,280,820 t |
| Change | up 1.4% | up 9.3% |
| September 2025 | 762,453 short tons (0.69 million t) | 862,287 t |
| September 2026 | 857,856 short tons (0.78 million t) | 857,259 t |
| Change | up 12.5% | down 0.6% |

In metric tons the customs record is higher than EIA's figure in every month both hold, by 2% to 64%. Neither publisher's pages read here explain the gap. What the two sources say of themselves accounts for some difference: a sale and the ship that carries it can fall in different months, EIA's monthly survey takes only plants that can make 10,000 tons a year or more, and it counts sales by manufacturers. How much each of these weighs is not known. A change in one source should not be read as a change in the other.

## Check

- In every month the countries add up, to the kilogram and the dollar, to the commodity's own total in the same file.
- In every year the months add up to the year-to-date figure of the year's newest file (2023, 2024, 2025 and January to October 2026).
- The reading stops if the file is damaged, if the unit of quantity is not one it knows, if a country has no name, or if a month between two others is missing.

## Revisions

The Bureau issues a past year's files again once a year, about the end of June. When that happens the year is read again. Within a year, if the months stop adding up to the year to date, the year's months are read again.

## What it leaves out

- The customs district and the means of transport, which the files give.
- Months before January 2023, which the Bureau's files hold back to 2010 (wood pellets have had this code since 2012).
- Other wood fuels: briquettes, chips and logs have codes of their own.
