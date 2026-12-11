# `usgs_mcs_critical_minerals`

One statistic of one energy-transition mineral (U.S. salient statistics, world production, reserves or capacity by country, or a U.S. import source's share) for one year, or for 2021 to 2024, from the USGS Mineral Commodity Summaries 2026 data release.

| | |
|---|---|
| Shape | series (usgs family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's 1 January at 00:00:00Z (freq P1Y); the import shares cover 2021 to 2024 (ts_utc 2021-01-01, freq P4Y). 2025 is USGS's estimate. |
| Span | 2021-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y;P4Y) |
| Rows | 1,600 in the staged file; 1,600 in coverage.csv; 1,600 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T12:33:41Z to 2026-10-23T12:33:41Z (each row's retrieved_at); header: Retrieved: 20261023T135654Z (UTC) by warehouse/connectors/usgs_mcs.py; the file retrieved 2026-10-23T12:33:41Z |
| Revisions | A snapshot of one edition; each run replaces the table whole. A new edition is a new ScienceBase item. vintage is the file's time (one value). |
| Staged from | this machine's warehouse/output |
| Units | USD/kg; USD/lb; USD/t; count; pct; t |
| Publishers | U.S. Geological Survey (USGS) |
| Source | U.S. Geological Survey (USGS), Mineral Commodity Summaries 2026 Data Release, Commodity Salient U.S. and World Statistics, https://www.sciencebase.gov/catalog/item/69837e43b66b01367d7ec7c7 |
| License | U.S. public domain (USGS-authored data, license_verdicts.csv); cite the data release. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/usgs_mcs_critical_minerals.md |

## Cite

U.S. Geological Survey (USGS). Mineral Commodity Summaries 2026 Data Release, Commodity Salient U.S. and World Statistics. Via the Energy Research Warehouse (ERW), table `usgs_mcs_critical_minerals`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: usgs_mcs:<chapter>:<country>:<the statistic's detail>, slugs of USGS's words. Type: text. for example usgs_mcs:aluminum:australia:smelter_production, usgs_mcs:aluminum:australia:yearend_capacity, usgs_mcs:aluminum:bahrain:all; 653 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.001, highest 1700000000.0; 967 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD/kg, USD/lb, USD/t, count, pct, t (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Here: P1Y, or P4Y for the import shares of 2021 to 2024. Type: text. values: P1Y, P4Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US for the United States, empty for every other country and the world. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Commodity, country: detail, in USGS's words (what is weighed is here), not a pricing node. Type: text. for example Aluminum, Australia: Smelter production, Aluminum, Australia: Yearend capacity, Aluminum, Bahrain: All; 653 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: usgs:mcs_2026_data (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.sciencebase.gov/catalog/file/get/69837e43b66b01367d7ec7c7?f=__disk__d3%2Fac%2F84%2Fd3ac8466552946c5e8caa2c2c6338d9e1aff655d (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T12:33:41Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: One value, the data file's time. Type: utc time. values: 2026-10-23T12:33:39Z (read 2026-11-20). |
| `x_chapter` | The chapter of the Mineral Commodity Summaries (ALUMINUM, COBALT and the others) | none | Type: text. values: ALUMINUM, COBALT, COPPER, GALLIUM, GERMANIUM, GRAPHITE (NATURAL), INDIUM, LITHIUM, MANGANESE, NICKEL, PLATINUM-GROUP METALS, RARE EARTHS, RARE EARTHS (Heavy), SILICON, TELLURIUM, VANADIUM (read 2026-11-20). An empty cell: never empty. The source's name: MCS chapter. |
| `x_section` | The chapter's section the figure is printed in (Salient Statistics: United States, World Mine Production and Reserves, Import Sources and the others) | none | Type: text. values: Import Sources, Salient Statistics: United States, World Low-Purity Production and Production Capacity, World Mine Production (manganese content) and Reserves, World Mine Production and Reserves, World Mine and Refinery Production and Reserves, World Production, World Refinery Production and Capacity, World Smelter Production and Capacity (read 2026-11-20). An empty cell: never empty. The source's name: Section. |
| `x_commodity` | The commodity, as USGS names it | none | Type: text. for example Aluminum, Cerium, Cobalt; 35 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Commodity. |
| `x_country` | The country (or United States, or the world), as USGS names it | none | Type: text. for example Argentina, Australia, Austria; 64 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_statistic` | USGS's statistic (Production, Reserves, Price, Import and the others) | none | Type: text. values: Capacity, Consumption, Employment, Export, Import, Import sources 2021-2024, Net import reliance, Price, Production, Reserves, Shipment, Stock, Supply (read 2026-11-20). An empty cell: never empty. The source's name: Statistics. |
| `x_detail` | USGS's detail of the statistic (what is measured or weighed) | none | Type: text. for example All, Combined total, Consumption (includes secondary): Apparent; 226 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_usgs_unit` | The unit as USGS prints it, before the ERW's conversion | none | Type: text. values: cents per pound, dollars per kilogram, dollars per metric ton, dollars per pound, dollars per troy ounce, kilograms, metric tons, number, percent, thousand metric tons (read 2026-11-20). An empty cell: never empty. The source's name: Unit. |
| `x_notes` | USGS's note on the figure | none | Type: text. for example Alumina and aluminum production workers (North American Industry Classification System: 3313). Source: U.S. Department of Labor, Bureau of Labor Statistics., Average European price for minimum 99.999% purity. Source: Argus Media group, Argus Non-Ferrous Markets., Chinese annual average V2O5 prices (98% V2O5 content). Source Argus Media, Argus Non-Ferrous Markets.; 151 distinct values (read 2026-11-20). An empty cell: USGS gives no note. The source's name: Notes. |
| `x_critical_2025` | Whether the commodity is on the 2025 critical minerals list, Yes or No | none | Type: text. values: No, Yes (read 2026-11-20). An empty cell: never empty. The source's name: Is critical mineral 2025. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `capacity` | Smelter and refinery capacity, t (metric tons) | t | 50 |
| `consumption` | U.S. consumption, t (metric tons) | t | 106 |
| `employment` | U.S. employment, count | count | 25 |
| `export` | U.S. exports, t (metric tons) | t | 165 |
| `import` | U.S. imports, t (metric tons) | t | 196 |
| `import_share` | A source country's share of U.S. imports, 2021 to 2024, percent | pct | 146 |
| `net_import_reliance` | U.S. net import reliance, percent | pct | 62 |
| `price` | The chapter's price series, USD/t, USD/kg or USD/lb as the row's unit says | USD/kg | 135 |
| `price` | The chapter's price series, USD/t, USD/kg or USD/lb as the row's unit says | USD/lb | 51 |
| `price` | The chapter's price series, USD/t, USD/kg or USD/lb as the row's unit says | USD/t | 30 |
| `production` | U.S. production, or a country's mine (and refinery or smelter) production, t (metric tons) | t | 465 |
| `reserves` | A country's reserves, t (metric tons) | t | 98 |
| `shipment` | Shipments, t (metric tons) | t | 3 |
| `stock` | U.S. stocks, t (metric tons) | t | 63 |
| `supply` | Supply, t (metric tons) | t | 5 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/usgs_mcs_critical_minerals.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
