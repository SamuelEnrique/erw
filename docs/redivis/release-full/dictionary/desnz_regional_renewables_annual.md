# `desnz_regional_renewables_annual`

One UK region's renewable electricity generation from one technology in one year, 2003 to 2025.

| | |
|---|---|
| Shape | series (desnz family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's first day at 00:00:00Z (a year, not an instant); freq P1Y. |
| Span | 2003-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 3,002 in the staged file; 3,002 in coverage.csv; 3,002 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-25T12:00:30Z to 2026-10-25T12:00:30Z (each row's retrieved_at); header: Retrieved: 20261025T120249Z (UTC) by warehouse/connectors/desnz_regional_renewables.py; the workbook retrieved 2026-10-25T12:00:30Z; last modified 2026-09-28T13:43:18Z |
| Revisions | Rewritten whole by each run (DESNZ republishes the whole series each year); vintage is the workbook's last-modified time. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | UK Department for Energy Security and Net Zero (DESNZ) |
| Source | UK Department for Energy Security and Net Zero (DESNZ), Regional Renewable Statistics: Regional generation GWh 2003-2025, https://www.gov.uk/government/statistics/regional-renewable-statistics |
| License | Open Government Licence v3.0. Credit: Department for Energy Security and Net Zero. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/desnz_regional_renewables_annual.md |

## Cite

UK Department for Energy Security and Net Zero (DESNZ). Regional Renewable Statistics: Regional generation GWh 2003-2025. Via the Energy Research Warehouse (ERW), table `desnz_regional_renewables_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: desnz_re:<region>:<technology>. Type: text. for example desnz_re:east_midlands:anaerobic_digestion, desnz_re:east_midlands:biomass_waste, desnz_re:east_midlands:hydro; 194 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2003-01-01T00:00:00Z, 2004-01-01T00:00:00Z, 2005-01-01T00:00:00Z, 2006-01-01T00:00:00Z, 2007-01-01T00:00:00Z, 2008-01-01T00:00:00Z, 2009-01-01T00:00:00Z, 2010-01-01T00:00:00Z, 2011-01-01T00:00:00Z, 2012-01-01T00:00:00Z, 2013-01-01T00:00:00Z, 2014-01-01T00:00:00Z, 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 152909011.524; 2472 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: GB for the UK and the other sites, GB-SCT, GB-WLS, GB-NIR, or GB-ENG for England and its regions. Type: text. values: GB, GB-ENG, GB-NIR, GB-SCT, GB-WLS (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The region and the workbook's column, not a pricing node. Type: text. for example East Midlands: AD, East Midlands: Biomass and waste, East Midlands: Hydro; 194 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: desnz:regional_renewable_generation_2003_2025 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://assets.publishing.service.gov.uk/media/6aba6ef6fe72ed1e2b02f152/Regional_generation_GWh_2003-2025.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-25T12:00:30Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's last-modified time. Type: utc time. values: 2026-09-28T13:43:18Z (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `generation` | Renewable electricity generated in the year, MWh (the workbook's GWh times 1,000) | MWh | 3,002 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/desnz_regional_renewables_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
