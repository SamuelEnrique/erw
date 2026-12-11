# `desnz_uk_derated_capacity_annual`

One kind of company's (major power producers, other generators, or all) de-rated generating capacity of one fuel or thermal station type in one year, 1996 to 2025 (DUKES table 5.7).

| | |
|---|---|
| Shape | series (desnz family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's first day at 00:00:00Z (a year, not an instant); freq P1Y. |
| Span | 1996-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 1,680 in the staged file; 1,680 in coverage.csv; 1,680 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-25T19:40:40Z to 2026-10-25T19:40:40Z (each row's retrieved_at); header: Retrieved: 20261025T194323Z (UTC) by warehouse/connectors/desnz_dukes_capacity.py; the workbook retrieved 2026-10-25T19:40:40Z; last modified 2026-07-29T17:19:30Z |
| Revisions | Rewritten whole by each run (a snapshot of the DUKES edition read, here 2026); vintage is the workbook's last-modified time. |
| Staged from | this machine's warehouse/output |
| Units | MW |
| Publishers | UK Department for Energy Security and Net Zero (DESNZ) |
| Source | UK Department for Energy Security and Net Zero (DESNZ), Digest of UK Energy Statistics (DUKES) 2026, table 5.7, Plant capacity: United Kingdom, https://www.gov.uk/government/statistics/electricity-chapter-5-digest-of-united-kingdom-energy-statistics-dukes |
| License | Open Government Licence v3.0. Credit: Department for Energy Security and Net Zero. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/desnz_uk_derated_capacity_annual.md |

## Cite

UK Department for Energy Security and Net Zero (DESNZ). Digest of UK Energy Statistics (DUKES) 2026, table 5.7, Plant capacity: United Kingdom. Via the Energy Research Warehouse (ERW), table `desnz_uk_derated_capacity_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: desnz_cap:<mpp/other/all>:<item>. Type: text. for example desnz_cap:all:bioenergy_and_waste, desnz_cap:all:ccgt_stations, desnz_cap:all:coal_fired; 50 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1996-01-01T00:00:00Z, latest 2025-01-01T00:00:00Z; 30 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 90393.3079; 1158 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Always GB, standing for the UK. Type: text. values: GB (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The sheet's two labels (company group and item), not a pricing node. Type: text. for example All generating companies: Bioenergy and waste, All generating companies: CCGT stations, All generating companies: Coal fired; 53 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: desnz:dukes_5_7_plant_capacity (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://assets.publishing.service.gov.uk/media/6a6a3622cceb23e8678976bf/DUKES_5.7.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-25T19:40:40Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's last-modified time. Type: utc time. values: 2026-07-29T17:19:30Z (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `derated_capacity` | De-rated generating capacity by fuel (table 5.7.A): small hydro, wind and solar multiplied by 0.365, 0.43 and 0.17 for intermittency, MW | MW | 1,200 |
| `thermal_capacity` | Capacity of thermal power stations by type (table 5.7.B), MW | MW | 480 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/desnz_uk_derated_capacity_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
