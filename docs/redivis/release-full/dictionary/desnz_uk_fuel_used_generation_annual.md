# `desnz_uk_fuel_used_generation_annual`

The fuel one group of generating companies used for UK electricity generation, by fuel, or the major power producers' by plant type, in one year, 1996 to 2025 (DUKES table 5.3).

| | |
|---|---|
| Shape | series (desnz family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's first day at 00:00:00Z (a year, not an instant); freq P1Y. |
| Span | 1996-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 900 in the staged file; 900 in coverage.csv; 900 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-25T21:04:25Z to 2026-10-25T21:04:25Z (each row's retrieved_at); header: Retrieved: 20261025T210701Z (UTC) by warehouse/connectors/desnz_dukes_fuel_used.py; the workbook retrieved 2026-10-25T21:04:25Z; last modified 2026-07-29T17:18:39Z |
| Revisions | Rewritten whole by each run (a snapshot of the DUKES edition read, here 2026); vintage is the workbook's last-modified time. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | UK Department for Energy Security and Net Zero (DESNZ) |
| Source | UK Department for Energy Security and Net Zero (DESNZ), Digest of UK Energy Statistics (DUKES) 2026, table 5.3, Fuel used in generation, https://www.gov.uk/government/statistics/electricity-chapter-5-digest-of-united-kingdom-energy-statistics-dukes |
| License | Open Government Licence v3.0. Credit: Department for Energy Security and Net Zero. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/desnz_uk_fuel_used_generation_annual.md |

## Cite

UK Department for Energy Security and Net Zero (DESNZ). Digest of UK Energy Statistics (DUKES) 2026, table 5.3, Fuel used in generation. Via the Energy Research Warehouse (ERW), table `desnz_uk_fuel_used_generation_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: desnz_fuel:<group>:<fuel> (groups mpp, other_transport, other_industrial, other, all). Type: text. for example desnz_fuel:all:coal, desnz_fuel:all:gas, desnz_fuel:all:hydro_natural_flow; 30 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1996-01-01T00:00:00Z, latest 2025-01-01T00:00:00Z; 30 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 1012550831.0; 749 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Always GB, standing for the UK. Type: text. values: GB (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The sheet's labels, not a pricing node. Type: text. for example All generating companies: Coal, All generating companies: Gas, All generating companies: Hydro (natural flow); 30 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: desnz:dukes_5_3_fuel_used (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://assets.publishing.service.gov.uk/media/6a6a35ef0ddb7e4831c629f0/DUKES_5.3.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-25T21:04:25Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's last-modified time. Type: utc time. values: 2026-07-29T17:18:39Z (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `fuel_used` | Fuel used in generation, by fuel (table 5.3.B), MWh (the sheet's million tonnes of oil equivalent times 11,630,000) | MWh | 840 |
| `fuel_used_by_plant` | Fuel used by the major power producers' plants, by plant type (table 5.3.C), MWh (million tonnes of oil equivalent times 11,630,000) | MWh | 60 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/desnz_uk_fuel_used_generation_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
