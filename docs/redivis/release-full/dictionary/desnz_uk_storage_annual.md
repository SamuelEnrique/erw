# `desnz_uk_storage_annual`

The UK's electricity out of or into storage, or storage power capacity, for one storage type in one year, 1996 to 2025 (DUKES table 5.16).

| | |
|---|---|
| Shape | series (desnz family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's first day at 00:00:00Z (a year, not an instant); freq P1Y. |
| Span | 1996-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 360 in the staged file; 360 in coverage.csv; 360 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-25T17:17:29Z to 2026-10-25T17:17:29Z (each row's retrieved_at); header: Retrieved: 20261025T182559Z (UTC) by warehouse/connectors/desnz_dukes_storage.py; the workbook retrieved 2026-10-25T17:17:29Z; last modified 2026-07-29T17:21:36Z |
| Revisions | Rewritten whole by each run (a snapshot of the DUKES edition read, here 2026); vintage is the workbook's last-modified time. |
| Staged from | this machine's warehouse/output |
| Units | MW; MWh |
| Publishers | UK Department for Energy Security and Net Zero (DESNZ) |
| Source | UK Department for Energy Security and Net Zero (DESNZ), Digest of UK Energy Statistics (DUKES) 2026, table 5.16, Energy storage overview, https://www.gov.uk/government/statistics/electricity-chapter-5-digest-of-united-kingdom-energy-statistics-dukes |
| License | Open Government Licence v3.0. Credit: Department for Energy Security and Net Zero. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/desnz_uk_storage_annual.md |

## Cite

UK Department for Energy Security and Net Zero (DESNZ). Digest of UK Energy Statistics (DUKES) 2026, table 5.16, Energy storage overview. Via the Energy Research Warehouse (ERW), table `desnz_uk_storage_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: desnz_st:<type> (pumped_storage, battery_grid_scale, other_storage, total). Type: text. values: desnz_st:battery_grid_scale, desnz_st:other_storage, desnz_st:pumped_storage, desnz_st:total (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1996-01-01T00:00:00Z, latest 2025-01-01T00:00:00Z; 30 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 5371305.0; 118 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Always GB, standing for the UK. Type: text. values: GB (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The table and the storage type, not a pricing node. Type: text. values: Table 5.16.: Battery storage - grid scale, Table 5.16.: Other energy storage, Table 5.16.: Pumped storage, Table 5.16.: Total (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: desnz:dukes_5_16_energy_storage (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://assets.publishing.service.gov.uk/media/6a6a36a0bf4a7aca8f8976c6/DUKES_5.16.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-25T17:17:29Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's last-modified time. Type: utc time. values: 2026-07-29T17:21:36Z (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `input` | Electricity into storage in the year (table 5.16.B), MWh | MWh | 120 |
| `output` | Electricity out of storage in the year (table 5.16.A), MWh (the sheet's GWh times 1,000) | MWh | 120 |
| `power_capacity` | The rate at which the sites may supply their stored energy (table 5.16.C), MW | MW | 120 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/desnz_uk_storage_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
