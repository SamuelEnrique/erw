# `desnz_uk_co2_intensity_annual`

The estimated carbon dioxide intensity of the UK's electricity supplied from one fuel group (coal, gas, all non-renewable fuels, all fuels) in one year, 1996 to 2025 (DUKES table 5.14).

| | |
|---|---|
| Shape | series (desnz family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's first day at 00:00:00Z (a year, not an instant); freq P1Y. |
| Span | 1996-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 119 in the staged file; 119 in coverage.csv; 119 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-25T19:33:21Z to 2026-10-25T19:33:21Z (each row's retrieved_at); header: Retrieved: 20261025T193527Z (UTC) by warehouse/connectors/desnz_dukes_co2_intensity.py; the workbook retrieved 2026-10-25T19:33:21Z; last modified 2026-07-29T17:21:08Z |
| Revisions | Rewritten whole by each run (a snapshot of the DUKES edition read, here 2026); vintage is the workbook's last-modified time. 2025's emissions are provisional (DESNZ's note 3). |
| Staged from | this machine's warehouse/output |
| Units | kgCO2/MWh |
| Publishers | UK Department for Energy Security and Net Zero (DESNZ) |
| Source | UK Department for Energy Security and Net Zero (DESNZ), Digest of UK Energy Statistics (DUKES) 2026, table 5.14, Carbon dioxide intensity of electricity supplied, https://www.gov.uk/government/statistics/electricity-chapter-5-digest-of-united-kingdom-energy-statistics-dukes |
| License | Open Government Licence v3.0. Credit: Department for Energy Security and Net Zero. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/desnz_uk_co2_intensity_annual.md |

## Cite

UK Department for Energy Security and Net Zero (DESNZ). Digest of UK Energy Statistics (DUKES) 2026, table 5.14, Carbon dioxide intensity of electricity supplied. Via the Energy Research Warehouse (ERW), table `desnz_uk_co2_intensity_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: desnz_ci:<fuel> (coal, gas, non_renewable, all_fuels). Type: text. values: desnz_ci:all_fuels, desnz_ci:coal, desnz_ci:gas, desnz_ci:non_renewable (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1996-01-01T00:00:00Z, latest 2025-01-01T00:00:00Z; 30 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 147.25, highest 1020.99; 119 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: kgCO2/MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Always GB, standing for the UK. Type: text. values: GB (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The sheet's row label, not a pricing node. Type: text. values: All fuels (including nuclear and renewables), All non renewable fuels, Coal, Gas (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: desnz:dukes_5_14_co2_intensity (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://assets.publishing.service.gov.uk/media/6a6a3684bf4a7aca8f8976c4/DUKES_5.14.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-25T19:33:21Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's last-modified time. Type: utc time. values: 2026-07-29T17:21:08Z (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `co2_intensity` | Estimated CO2 emitted per unit of electricity supplied, kgCO2/MWh (the sheet's tonnes per GWh supplied) | kgCO2/MWh | 119 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/desnz_uk_co2_intensity_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
