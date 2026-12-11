# `desnz_uk_power_stations`

One of the major power producers' power stations in the United Kingdom operational at the end of May 2026, as DUKES table 5.11 lists it.

| | |
|---|---|
| Shape | entities (desnz family; tier source) |
| Keys | entity_id |
| Time | No time column; status_date is 2026-05-31, the end of the month the sheet's title names. |
| Span | 2026-10-25T17:09:21Z to 2026-10-25T17:09:21Z (snapshot) |
| Rows | 1,364 in the staged file; 1,364 in coverage.csv; 1,364 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-25T17:09:21Z to 2026-10-25T17:09:21Z (each row's retrieved_at); header: Retrieved: 20261025T182127Z (UTC) by warehouse/connectors/desnz_dukes_power_stations.py; the workbook retrieved 2026-10-25T17:09:21Z; last modified 2026-07-29T17:20:27Z |
| Revisions | Rewritten whole by each run (a snapshot of the DUKES edition read, here 2026); vintage is the workbook's last-modified time. |
| Staged from | this machine's warehouse/output |
| Units | MW; degree; m |
| Publishers | UK Department for Energy Security and Net Zero (DESNZ) |
| Source | UK Department for Energy Security and Net Zero (DESNZ), Digest of UK Energy Statistics (DUKES) 2026, table 5.11, Power stations in the United Kingdom, https://www.gov.uk/government/statistics/electricity-chapter-5-digest-of-united-kingdom-energy-statistics-dukes |
| License | Open Government Licence v3.0. Credit: Department for Energy Security and Net Zero. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/desnz_uk_power_stations.md |

## Cite

UK Department for Energy Security and Net Zero (DESNZ). Digest of UK Energy Statistics (DUKES) 2026, table 5.11, Power stations in the United Kingdom. Via the Energy Research Warehouse (ERW), table `desnz_uk_power_stations`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: dukes:<DESNZ site code>. Type: text. for example dukes:BIO-000108, dukes:BIO-000134, dukes:BIO-000137; 1364 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: Always plant. Type: text. values: plant (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Here: The site name as DESNZ writes it. Type: text. for example 30Acres, A'Chruach, AOE; 1347 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: GB-ENG, GB-SCT, GB-WLS or GB-NIR from the sheet's country. Type: text. values: GB-ENG, GB-NIR, GB-SCT, GB-WLS (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Here: Converted from the sheet's British National Grid X and Y (EPSG:27700). Unit: degree. Type: number. lowest 50.046506, highest 60.339325; 1302 distinct values (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Here: Converted from the sheet's British National Grid X and Y (EPSG:27700). Unit: degree. Type: number. lowest -8.005005, highest 2.249319; 1302 distinct values (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Here: The sheet's installed capacity, as stated. Unit: MW. Type: number. lowest 0.05, highest 2580.0; 901 distinct values (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: Always operating. Type: text. values: operating (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Here: 2026-05-31, the day the list is as of. Type: date. values: 2026-05-31 (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Here: The company name as DESNZ writes it. Type: text. for example Anesco, Atmosclear, BayWa R.E; 61 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: desnz:dukes_5_11_power_stations (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://assets.publishing.service.gov.uk/media/6a6a365b0ddb7e4831c629f3/DUKES_5.11.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-25T17:09:21Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's last-modified time. Type: utc time. values: 2026-07-29T17:20:27Z (read 2026-11-20). |
| `technology` | DESNZ's technology of the station (Bioenergy, Fossil Fuel, Hydro, Nuclear, Pumped Hydro, Solar, Wind) | none | Type: text. values: Bioenergy, Fossil Fuel, Hydro, Nuclear, Pumped Hydro, Solar, Wind (read 2026-11-20). An empty cell: never empty. The source's name: Technology. |
| `type` | DESNZ's type of the station within its technology, as printed (CCGT, Single cycle, Onshore, Offshore, PV and the others); for nuclear, AGR an advanced gas-cooled reactor and PWR a pressurised water reactor, as the government's table of past and [...] | none | Type: text. values: AGR, Bioenergy, CCGT, Conventional steam, Large Hydro, Offshore, Onshore, PV, PWR, Pumped hydro, Single cycle, Small Hydro (read 2026-11-20). An empty cell: never empty. The source's name: Type. |
| `chp` | Whether the station is combined heat and power (CHP): Yes or No | none | Type: text. values: No, Yes (read 2026-11-20). An empty cell: never empty. The source's name: CHP. |
| `primary_fuel` | The station's main fuel as DESNZ writes it (Natural Gas, Wind, Solar, Nuclear, Biomass and the others) | none | Type: text. values: Biomass, Diesel/Gas Oil, Hydro, MSW, Natural Gas, Nuclear, Pumped hydro, Solar, Wind (read 2026-11-20). An empty cell: never empty. The source's name: Primary Fuel. |
| `secondary_fuel` | The station's second fuel as DESNZ writes it (Gas or Oil) | none | Type: text. values: Gas, Oil (read 2026-11-20). An empty cell: The sheet gives no secondary fuel (1,360 of 1,364 stations). The source's name: Secondary Fuel. |
| `grid_connection_type` | The sheet's grid connection type of the station, HV or LV as printed | none | Type: text. values: HV, LV (read 2026-11-20). An empty cell: never empty. The source's name: Grid Connection Type. |
| `country` | The UK country the station is in, as the sheet writes it (England, Scotland, Wales, Northern Ireland) | none | Type: text. values: England, Northern Ireland, Scotland, Wales (read 2026-11-20). An empty cell: never empty. The source's name: Country. |
| `region` | The region the station is in, as the sheet writes it (England's regions, Scotland, Wales, Northern Ireland) | none | Type: text. values: East Midlands, East of England, London, North East, North West, North west, Northern Ireland, Scotland, South East, South West, Wales, West Midlands, Yorkshire and the Humber (read 2026-11-20). An empty cell: never empty. The source's name: Region. |
| `postcode` | The station's postcode as the sheet prints it | none | Type: text. for example AB39 3TE, AB39 3XZ, AB393QH; 977 distinct values (read 2026-11-20). An empty cell: The sheet gives no postcode. The source's name: Postcode. |
| `os_reference` | The sheet's OS Reference of the station, as text as printed | none | Type: text. for example CF828FU, EX144RD, EX169QH; 654 distinct values (read 2026-11-20). An empty cell: The sheet gives none. The source's name: OS Reference. |
| `x_coordinate` | The station's British National Grid easting (EPSG:27700), as the sheet gives it | m | Unit: m. Type: number. lowest 10820.0, highest 690118.0; 1303 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: X-Coordinate. |
| `y_coordinate` | The station's British National Grid northing (EPSG:27700), as the sheet gives it | m | Unit: m. Type: number. lowest 21200.0, highest 1161960.0; 1302 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Y-Coordinate. |
| `year_commissioned` | The year the station was commissioned, as the sheet gives it | none | Type: integer. lowest 1906, highest 2026; 73 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Year Commissioned. |
| `desnz_site_code` | DESNZ's site code of the station, unique on the sheet (SOL-000443, WON-001539 and the like) | none | Type: text. for example BIO-000108, BIO-000134, BIO-000137; 1364 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: DESNZ site code. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/desnz_uk_power_stations.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
