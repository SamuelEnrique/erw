# `desnz_uk_mpp_capacity_countries_annual`

The major power producers' de-rated capacity of one fuel or thermal plant type in England and Wales, Scotland or Northern Ireland, or the country's share of their capacity, in one year, 1999 to 2025 (DUKES table 5.8).

| | |
|---|---|
| Shape | series (desnz family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's first day at 00:00:00Z (a year, not an instant); freq P1Y. |
| Span | 1999-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 1,539 in the staged file; 1,539 in coverage.csv; 1,539 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-25T20:58:43Z to 2026-10-25T20:58:43Z (each row's retrieved_at); header: Retrieved: 20261025T210025Z (UTC) by warehouse/connectors/desnz_dukes_mpp_countries.py; the workbook retrieved 2026-10-25T20:58:43Z; last modified 2026-07-29T17:19:45Z |
| Revisions | Rewritten whole by each run (a snapshot of the DUKES edition read, here 2026); vintage is the workbook's last-modified time. |
| Staged from | this machine's warehouse/output |
| Units | MW; ratio |
| Publishers | UK Department for Energy Security and Net Zero (DESNZ) |
| Source | UK Department for Energy Security and Net Zero (DESNZ), Digest of UK Energy Statistics (DUKES) 2026, table 5.8, Major power producers plant capacity by country, https://www.gov.uk/government/statistics/electricity-chapter-5-digest-of-united-kingdom-energy-statistics-dukes |
| License | Open Government Licence v3.0. Credit: Department for Energy Security and Net Zero. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/desnz_uk_mpp_capacity_countries_annual.md |

## Cite

UK Department for Energy Security and Net Zero (DESNZ). Digest of UK Energy Statistics (DUKES) 2026, table 5.8, Major power producers plant capacity by country. Via the Energy Research Warehouse (ERW), table `desnz_uk_mpp_capacity_countries_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: desnz_mppr:<country>:<item> (england_wales, scotland, northern_ireland). Type: text. for example desnz_mppr:england_wales:bioenergy_and_waste, desnz_mppr:england_wales:ccgt_stations, desnz_mppr:england_wales:coal_fired; 51 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1999-01-01T00:00:00Z, latest 2025-01-01T00:00:00Z; 27 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 70668.5042; 651 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, ratio (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: GB-ENG,GB-WLS for England and Wales, GB-SCT or GB-NIR. Type: text. values: GB-ENG,GB-WLS, GB-NIR, GB-SCT (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The sheet's labels, not a pricing node. Type: text. for example England and Wales: Bioenergy and waste, England and Wales: CCGT stations, England and Wales: Coal fired; 54 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: desnz:dukes_5_8_mpp_capacity_countries (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://assets.publishing.service.gov.uk/media/6a6a3631862aaf18d9c629ec/DUKES_5.8.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-25T20:58:43Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's last-modified time. Type: utc time. values: 2026-07-29T17:19:45Z (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `capacity_share` | The country's share of the major power producers' capacity (table 5.8.B), ratio (the sheet's heading says per cent, its cells hold fractions) | ratio | 81 |
| `derated_capacity` | The major power producers' de-rated capacity by fuel (table 5.8.A), MW | MW | 972 |
| `thermal_capacity` | The major power producers' capacity by thermal plant type (table 5.8.C), MW | MW | 486 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/desnz_uk_mpp_capacity_countries_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
