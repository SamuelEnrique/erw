# `desnz_regional_renewable_capacity_annual`

One UK region's installed renewable electricity capacity of one technology at the end of one year, 2003 to 2025.

| | |
|---|---|
| Shape | series (desnz family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's first day at 00:00:00Z; the capacity is as at 31 December of that year; freq P1Y. |
| Span | 2003-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 3,157 in the staged file; 3,157 in coverage.csv; 3,157 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-25T12:56:48Z to 2026-10-25T12:56:48Z (each row's retrieved_at); header: Retrieved: 20261025T130035Z (UTC) by warehouse/connectors/desnz_regional_renewable_capacity.py; the workbook retrieved 2026-10-25T12:56:48Z; last modified 2026-09-28T13:43:02Z |
| Revisions | Rewritten whole by each run (DESNZ republishes the whole series each year); vintage is the workbook's last-modified time. |
| Staged from | this machine's warehouse/output |
| Units | MW |
| Publishers | UK Department for Energy Security and Net Zero (DESNZ) |
| Source | UK Department for Energy Security and Net Zero (DESNZ), Regional Renewable Statistics: Regional installed capacity MW 2003-2025, https://www.gov.uk/government/statistics/regional-renewable-statistics |
| License | Open Government Licence v3.0. Credit: Department for Energy Security and Net Zero. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/desnz_regional_renewable_capacity_annual.md |

## Cite

UK Department for Energy Security and Net Zero (DESNZ). Regional Renewable Statistics: Regional installed capacity MW 2003-2025. Via the Energy Research Warehouse (ERW), table `desnz_regional_renewable_capacity_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: desnz_rc:<region>:<technology>. Type: text. for example desnz_rc:co_firing:biomass_waste, desnz_rc:co_firing:other_bioenergy, desnz_rc:co_firing:other_bioenergy_incl_sewage; 197 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2003-01-01T00:00:00Z, 2004-01-01T00:00:00Z, 2005-01-01T00:00:00Z, 2006-01-01T00:00:00Z, 2007-01-01T00:00:00Z, 2008-01-01T00:00:00Z, 2009-01-01T00:00:00Z, 2010-01-01T00:00:00Z, 2011-01-01T00:00:00Z, 2012-01-01T00:00:00Z, 2013-01-01T00:00:00Z, 2014-01-01T00:00:00Z, 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 65271.17; 2030 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: GB for the UK and the other sites, GB-SCT, GB-WLS, GB-NIR, or GB-ENG for England and its regions. Type: text. values: GB, GB-ENG, GB-NIR, GB-SCT, GB-WLS (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The region and the workbook's column, not a pricing node. Type: text. for example Co-firing: Biomass and waste, Co-firing: Other bioenergy, Co-firing: Other bioenergy (incl Sewage gas; 197 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: desnz:regional_renewable_capacity_2003_2025 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://assets.publishing.service.gov.uk/media/6aba6ee6997a4b2950ccefec/Regional_installed_capacity_MW_2003-2025.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-25T12:56:48Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's last-modified time. Type: utc time. values: 2026-09-28T13:43:02Z (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `capacity` | Installed renewable capacity at 31 December, MW | MW | 3,157 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/desnz_regional_renewable_capacity_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
