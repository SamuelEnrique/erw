# `desnz_gb_regional_consumption_annual`

One Great Britain country's or region's electricity consumption or number of meters, for one kind of customer (domestic, non-domestic, total and Economy 7 splits), in one year, 2005 to 2024.

| | |
|---|---|
| Shape | series (desnz family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's first day at 00:00:00Z (a year, not an instant); freq P1Y. |
| Span | 2005-01-01T00:00:00Z to 2024-01-01T00:00:00Z (P1Y) |
| Rows | 2,608 in the staged file; 2,608 in coverage.csv; 2,608 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-25T13:03:48Z to 2026-10-25T13:03:48Z (each row's retrieved_at); header: Retrieved: 20261025T130818Z (UTC) by warehouse/connectors/desnz_subnational_consumption.py; the workbook retrieved 2026-10-25T13:03:48Z; last modified 2025-12-17T08:49:20Z |
| Revisions | Rewritten whole by each run (a snapshot of DESNZ's latest workbook, which DESNZ republishes with each new year); vintage is the workbook's last-modified time. |
| Staged from | this machine's warehouse/output |
| Units | MWh; count |
| Publishers | UK Department for Energy Security and Net Zero (DESNZ) |
| Source | UK Department for Energy Security and Net Zero (DESNZ), Subnational electricity consumption statistics, 2005 to 2024 (countries and regions), https://www.gov.uk/government/statistics/regional-and-local-authority-electricity-consumption-statistics |
| License | Open Government Licence v3.0. Credit: Department for Energy Security and Net Zero. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/desnz_gb_regional_consumption_annual.md |

## Cite

UK Department for Energy Security and Net Zero (DESNZ). Subnational electricity consumption statistics, 2005 to 2024 (countries and regions). Via the Energy Research Warehouse (ERW), table `desnz_gb_regional_consumption_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: desnz_sub:<area>:<item>; from 2015 Great Britain, England and Wales and Scotland carry _inc_unallocated (their rows include consumption not placed in a local authority). Type: text. for example desnz_sub:east_midlands:consumption_domestic, desnz_sub:east_midlands:consumption_domestic_e7, desnz_sub:east_midlands:consumption_domestic_standard; 190 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2005-01-01T00:00:00Z, 2006-01-01T00:00:00Z, 2007-01-01T00:00:00Z, 2008-01-01T00:00:00Z, 2009-01-01T00:00:00Z, 2010-01-01T00:00:00Z, 2011-01-01T00:00:00Z, 2012-01-01T00:00:00Z, 2013-01-01T00:00:00Z, 2014-01-01T00:00:00Z, 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 4041.0, highest 320314370.706; 2608 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh, count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: GB, GB-ENG (England and its regions), GB-WLS, GB-SCT, or GB-ENG,GB-WLS for England and Wales. Type: text. values: GB, GB-ENG, GB-ENG,GB-WLS, GB-SCT, GB-WLS (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The area and the workbook's column heading, not a pricing node. Type: text. for example East Midlands: Number of meters (thousands): All Domestic, East Midlands: Number of meters (thousands): All Non-Domestic, East Midlands: Number of meters (thousands): All meters; 246 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: desnz:subnational_electricity_consumption_2005_2024 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://assets.publishing.service.gov.uk/media/69426e905431f4f94d7f0b5e/Subnational_electricity_consumption_statistics_2005-2024.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-25T13:03:48Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's last-modified time. Type: utc time. values: 2025-12-17T08:49:20Z (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `consumption` | Electricity consumption in the year, MWh (the workbook's GWh times 1,000) | MWh | 1,304 |
| `meters` | Number of electricity meters, count (the workbook's thousands times 1,000) | count | 1,304 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/desnz_gb_regional_consumption_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
