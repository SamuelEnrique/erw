# `doe_useer_employment`

One count of energy workers in 2025 (or 2024's national total) for one place, sector, technology and industry, from DOE's 2026 U.S. Energy and Employment Report (USEER) public data.

| | |
|---|---|
| Shape | series (doe family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year (a year, not an instant); freq P1Y. |
| Span | 2024-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 3,311 in the staged file; 3,311 in coverage.csv; 3,311 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T15:04:44Z to 2026-10-23T15:04:44Z (each row's retrieved_at); header: Retrieved: 20261023T162241Z (UTC) by warehouse/connectors/doe_useer.py; the workbook retrieved 2026-10-23T15:04:44Z, last modified 2026-09-02T15:54:14Z |
| Revisions | A snapshot of one report, rewritten whole by each run; vintage is the workbook's Last-Modified (2 September 2026). DOE publishes a new report each year at a new address. |
| Staged from | this machine's warehouse/output |
| Units | count |
| Publishers | U.S. Department of Energy (DOE) |
| Source | U.S. Department of Energy (DOE), U.S. Energy and Employment Report 2026 (Office of Energy Jobs), public data, https://www.energy.gov/policy/us-energy-employment-jobs-report-useer |
| License | public (DOE web policies: "Government information at DOE websites is in the public domain"; cite "U.S. Department of Energy, 2026 U.S. Energy and Employment Report"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/doe_useer_employment.md |

## Cite

U.S. Department of Energy (DOE). U.S. Energy and Employment Report 2026 (Office of Energy Jobs), public data. Via the Energy Research Warehouse (ERW), table `doe_useer_employment`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: useer2026:<geo>:<sector>:<subsector>:<industry>. Type: text. for example useer2026:PR_VI:ee:advanced_materials:total, useer2026:PR_VI:ee:certified_and_efficient_lighting:total, useer2026:PR_VI:ee:high_efficiency_hvac_and_renewable_heating_and_cooling:total; 3229 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 2633128.0600793697; 3272 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US, US-<state>, or empty for USEER's one row of Puerto Rico and the U.S. Virgin Islands. Type: text. for example US, US-AK, US-AL; 52 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: USEER's row label and column heading (as 'Advanced Natural Gas, 2024 Employment Total'), not a pricing node. Type: text. for example Advanced Natural Gas, 2024 Employment Total, Advanced Natural Gas, 2025 Employment Total, Advanced Natural Gas, Construction (NAICS 23); 3269 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: doe:useer_2026_public_data (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.energy.gov/documents/2026-useer-public-data (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T15:04:44Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: utc time. values: 2026-09-02T15:54:14Z (read 2026-11-20). |
| `x_sector` | USEER's sector: fuels, epg (electric power generation), td (transmission and distribution), storage, tds (the state sheet's transmission, distribution and storage), ee (energy efficiency), mvcp (motor vehicles and component parts), or all (the [...] | none | Type: text. values: all, ee, epg, fuels, mvcp, storage, td, tds (read 2026-11-20). An empty cell: never empty. |
| `x_subsector` | USEER's technology within the sector (solar, land_based_wind, battery and the others), or total | none | Type: text. for example advanced_building_materials_insulation, advanced_materials, advanced_natural_gas; 102 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_industry` | USEER's industry (agriculture, mining, utilities, construction, manufacturing, trade, pipeline, professional_services, other_services and the others), or total | none | Type: text. values: agriculture, commodity_flows, construction, manufacturing, mining, other_services, pipeline, pipeline_and_commodity_flows, professional_services, total, trade, utilities (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `employment` | USEER's survey estimate of the number of workers, as published | count | 3,311 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/doe_useer_employment.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
