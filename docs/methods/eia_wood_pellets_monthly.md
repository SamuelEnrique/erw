# Densified biomass (wood pellets): prices, export and production tonnage, feedstock cost, plants and employees, a month

Energy Research Warehouse (ERW), method note written in session 677 (chain 043) for tables first written on 21 or 22 October 2026.

Tables: `eia_wood_pellets_monthly`

Connector: `warehouse/connectors/eia_wood_pellets.py` (session 558; the feedstock cost added in session 575).

## Publisher and report

U.S. Energy Information Administration (EIA), Monthly Densified Biomass Fuel Report, read through EIA's API v2, routes under `densified-biomass`. The report's page is `https://www.eia.gov/biofuels/biomass/`. The connector asks each route:

`https://api.eia.gov/v2/densified-biomass/<route>/data/?frequency=monthly&data[]=<column>&start=2016-01`

| Route | EIA's column | Variable | Unit | Keyed by |
|---|---|---|---|---|
| `sales-and-price-by-region` | `average-price` | `domestic_price` | `USD/short_ton` | region |
| `export-sales-and-price` | `average-price` | `export_price` | `USD/short_ton` | the U.S. |
| `export-sales-and-price` | `quantity` | `export_quantity` | `short_ton` | the U.S. |
| `production-by-region` | `production` | `production` | `short_ton` | region and fuel type |
| `capacity-by-region` | `number-of-facilities` | `facilities` | `count` | region |
| `capacity-by-region` | `number-of-fte-employees` | `fte_employees` | `count` | region |
| `feedstocks-and-cost` | `cost` | `feedstock_cost` | `USD/short_ton` | fuel type |

Pages of 5,000 records sorted by period, 3 seconds apart. The key is read from `EIA_API_KEY` and is redacted in every `source_url`.

## The months EIA's API does not hold

EIA's API trails EIA's own report. On 22 December 2026 all five routes ended in May 2026, while the report released on 14 December gave September 2026. The API also has no export record, quantity or price, for the twelve months of 2019; its other series hold that year. These months are read from the report's own pages, and their rows carry the source `eia:densified-biomass-report`.

| What | Page | What is taken |
|---|---|---|
| Months after the API's last (June to September 2026) | the tables of the report's page, `https://www.eia.gov/biofuels/biomass/densified_biomass_data.json`, which hold the current year | every variable above, as EIA prints it |
| Exports of January to December 2019 | the page of each month, `https://www.eia.gov/biofuels/biomass/?year=2019&month=01` and so on | the export quantity and price in the page's highlights |

Three things to know of the 2019 exports:

- **The quantities are rounded.** EIA's highlights give them to 0.01 million tons, so a month is right to 5,000 tons either way. The prices are given to the cent.
- **They are first figures.** EIA revises a month in later reports, and these pages show each month as first published. For scale: EIA's first price for domestic sales in January 2019 was USD 162.17, and the API now gives USD 162.44.
- **Two pages have a slip.** February's page says "Exports in February 2018" where it means 2019: the figure adds up with the page's domestic sales to the total it gives for February 2019, and it is not the API's figure for February 2018. March's page gives 0.71 million tons sold in all, but its domestic sales (0.15) and exports (0.46) add up to 0.61; the export figure is held as printed.

EIA's exact 2019 tables stand in a folder that EIA's robots file asks automated readers not to open, so they are not read.

Where the API holds a month, its figure stands, and a report's row goes once the API has its month. In the 127 figures for January to May 2026 that the API and the report both held on 22 December 2026, none differed. A cell EIA marks N/A in the production table means no production and is held as zero, as the API writes it; W is withheld and has no row. The report's tables no longer list compressed bricks and logs, so that fuel type ends where the API does.

## Vintage and revision rule

Months January 2016 to September 2026 (read on 22 December 2026). EIA's records by API route: sales-and-price-by-region 500, export-sales-and-price 113, production-by-region 1,500, capacity-by-region 500, feedstocks-and-cost 496. The first month, 2016-01, is fixed in the connector. `vintage` is empty on the API's rows; on the report's rows it is the date EIA saved or released the page (empty for October 2019, whose page prints a date before the month it reports).

The table is written with `ip.write_snapshot`: each run replaces the whole table (3,827 rows), but keeps the report's rows until the API has their month, because the report's file starts again each January. A page an earlier run saved in `warehouse/raw/eia_wood_pellets/` is reused unless `--fresh`; `--offline` asks nothing. A new month or a revised figure reaches the table only through a page asked again. Ceiling: 13 requests to the API a run, and one to the report's page, with one more for each missing month not yet held. A read shorter than EIA's count on any route stops the run.

## Shape

Series. 25 entities.

- `entity`: `eia_wood_pellets:<route short name>:<region or fuel type>`: `sales:` and `capacity:` with `EAST`, `SOUTH`, `WEST` and `US-TOTAL`; `export:US`; `feedstocks:` with `RP` (Roundwood/Pulpwood), `SR` (Sawmill Residuals), `WPMR` (Wood Product Manufacturing Residuals) and `OR` (Other Residuals).
- `entity` of production: `eia_wood_pellets:production:<region>:<fuel type>`, with `WPU` (wood pellets for utilities), `WPPS` (premium and standard wood pellets) and `CBL` (compressed bricks and logs). EIA gives no total of the three.
- `variable` and unit as in the table above. EIA's tons are short tons (2,000 pounds, 0.907 metric tons).
- `ts_utc`: the month's first day at 00:00:00Z; `freq` `P1M`; `geo` `US`; `market` empty.
- `node`: EIA's region name, or the fuel type's name for the feedstocks.
- `source`, `source_url`, `retrieved_at`, `vintage`.

`US-TOTAL` holds the regions: a sum takes one level.

## License

ERW verdict: public (`docs/licenses.md`). Header: License: public (a work of the U.S. government; cite "U.S. Energy Information Administration, Monthly Densified Biomass Fuel Report").

## Cross-check

The report's figures against the API's in every month both hold (above). The connector stops on a unit not in its map, on a key given twice, and on a read shorter than EIA's count.

## What it does not hold

- Domestic sales, feedstock, inventories and capacity in tons.
- Where the exports went. `export_quantity` is what US manufacturers report as the month's export sales on Form EIA-63C. It is not a customs count of cargoes, and EIA says the protection of company data precludes naming countries and ports. The customs count, by country and in metric tons, is `census_wood_pellet_exports_monthly`.
- A figure EIA withholds has no row; nothing is filled. Other Residuals' feedstock cost ends in 2026-02.
- Prices by state or plant: only EIA's regions, the U.S. and the fuel types.
