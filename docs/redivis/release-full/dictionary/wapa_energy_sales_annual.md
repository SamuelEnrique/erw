# `wapa_energy_sales_annual`

One WAPA project's (or WAPA's total) energy sold or power rate in one federal fiscal year, from WAPA's Rates and Sales Data.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the fiscal year's first day (1 October of the year before) at 00:00:00Z; freq P1Y; FY 2008 to FY 2025. |
| Span | 2007-10-01T00:00:00Z to 2024-10-01T00:00:00Z (P1Y) |
| Rows | 307 in the staged file; 307 in coverage.csv; 307 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-25T21:59:36Z to 2026-10-25T21:59:36Z (each row's retrieved_at); header: Retrieved: 20261025T220440Z (UTC) by warehouse/connectors/wapa_rates_sales.py; the workbook retrieved 2026-10-25T21:59:36Z; last modified 2026-03-20T21:16:04Z |
| Revisions | Rewritten whole as one snapshot by each run from WAPA's workbook; vintage is the workbook's Last-Modified. |
| Staged from | this machine's warehouse/output |
| Units | MWh; USD/MWh |
| Publishers | Western Area Power Administration (WAPA) |
| Source | Western Area Power Administration (WAPA), Rates and Sales Data FY 2008-2025: energy sold and power rate by project, https://www.wapa.gov/wp-content/uploads/2026/03/3-Rates-and-Sales-Data-FY-2008-2025.xlsx |
| License | public domain (DOE: "Government information at DOE websites is in the public domain"). Credit: Western Area Power Administration. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/wapa_energy_sales_annual.md |

## Cite

Western Area Power Administration (WAPA). Rates and Sales Data FY 2008-2025: energy sold and power rate by project. Via the Energy Research Warehouse (ERW), table `wapa_energy_sales_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: wapa_proj:<project> or wapa_proj:wapa_total. Type: text. values: wapa_proj:boulder_canyon_project, wapa_proj:central_arizona_project, wapa_proj:central_valley_project, wapa_proj:falcon_amistad_project, wapa_proj:loveland_area_projects, wapa_proj:olmsted, wapa_proj:parker_davis_project, wapa_proj:pick_sloan_missouri_basin_program_eastern_division, wapa_proj:provo_river_project, wapa_proj:salt_lake_city_area_integrated_projects, wapa_proj:wapa_total, wapa_proj:washoe_project (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2007-10-01T00:00:00Z, 2008-10-01T00:00:00Z, 2009-10-01T00:00:00Z, 2010-10-01T00:00:00Z, 2011-10-01T00:00:00Z, 2012-10-01T00:00:00Z, 2013-10-01T00:00:00Z, 2014-10-01T00:00:00Z, 2015-10-01T00:00:00Z, 2016-10-01T00:00:00Z, 2017-10-01T00:00:00Z, 2018-10-01T00:00:00Z, 2019-10-01T00:00:00Z, 2020-10-01T00:00:00Z, 2021-10-01T00:00:00Z, 2022-10-01T00:00:00Z, 2023-10-01T00:00:00Z, 2024-10-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 42428128.0; 271 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh, USD/MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The row's label (the project), not a pricing node. Type: text. values: Boulder Canyon Project, Central Arizona Project, Central Valley Project, Falcon-Amistad Project, Loveland Area Projects, Olmsted, Parker-Davis Project, Pick-Sloan Missouri Basin Program - Eastern Division, Provo River Project, Salt Lake City Area/Integrated Projects, WAPA Total, Washoe Project (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: wapa:rates_and_sales_data (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.wapa.gov/wp-content/uploads/2026/03/3-Rates-and-Sales-Data-FY-2008-2025.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-25T21:59:36Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's Last-Modified (UTC). Type: utc time. values: 2026-03-20T21:16:04Z (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `energy_sold` | Energy sold in the fiscal year | MWh | 199 |
| `power_rate` | Power rate (WAPA's cents/kWh times 10); see the header for the surcharges a rate excludes | USD/MWh | 108 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/wapa_energy_sales_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
