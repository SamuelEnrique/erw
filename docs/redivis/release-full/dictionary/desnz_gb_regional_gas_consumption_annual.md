# `desnz_gb_regional_gas_consumption_annual`

One Great Britain country's or region's weather-corrected gas consumption or number of consuming meters, for one kind of customer, in one gas year, 2005 to 2024.

| | |
|---|---|
| Shape | series (desnz family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the calendar year DESNZ labels the gas year with, at 00:00:00Z; the gas year itself runs October to September to 2015, then mid-year to mid-year (mid-May to mid-May from 2018), as DESNZ's cover sheet states. |
| Span | 2005-01-01T00:00:00Z to 2024-01-01T00:00:00Z (P1Y) |
| Rows | 1,966 in the staged file; 1,966 in coverage.csv; 1,966 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-25T13:14:17Z to 2026-10-25T13:14:17Z (each row's retrieved_at); header: Retrieved: 20261025T131751Z (UTC) by warehouse/connectors/desnz_subnational_gas_consumption.py; the workbook retrieved 2026-10-25T13:14:17Z; last modified 2026-05-05T09:57:52Z |
| Revisions | Rewritten whole by each run (a snapshot of DESNZ's latest workbook; DESNZ revises the years from 2015 each year); vintage is the workbook's last-modified time. |
| Staged from | this machine's warehouse/output |
| Units | MWh; count |
| Publishers | UK Department for Energy Security and Net Zero (DESNZ) |
| Source | UK Department for Energy Security and Net Zero (DESNZ), Subnational gas consumption statistics, 2005 to 2024 (countries and regions, weather corrected), https://www.gov.uk/government/statistics/regional-and-local-authority-gas-consumption-statistics |
| License | Open Government Licence v3.0. Credit: Department for Energy Security and Net Zero. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/desnz_gb_regional_gas_consumption_annual.md |

## Cite

UK Department for Energy Security and Net Zero (DESNZ). Subnational gas consumption statistics, 2005 to 2024 (countries and regions, weather corrected). Via the Energy Research Warehouse (ERW), table `desnz_gb_regional_gas_consumption_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: desnz_subgas:<area>:<item>; from 2015 Great Britain, England and Wales and Scotland include the unallocated consumption. Type: text. for example desnz_subgas:east_midlands:consumption_domestic, desnz_subgas:east_midlands:consumption_non_domestic, desnz_subgas:east_midlands:consumption_total; 130 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2005-01-01T00:00:00Z, 2006-01-01T00:00:00Z, 2007-01-01T00:00:00Z, 2008-01-01T00:00:00Z, 2009-01-01T00:00:00Z, 2010-01-01T00:00:00Z, 2011-01-01T00:00:00Z, 2012-01-01T00:00:00Z, 2013-01-01T00:00:00Z, 2014-01-01T00:00:00Z, 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 17.0, highest 667587368.386; 1965 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh, count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: GB, GB-ENG (England and its regions), GB-WLS, GB-SCT, or GB-ENG,GB-WLS for England and Wales. Type: text. values: GB, GB-ENG, GB-ENG,GB-WLS, GB-SCT, GB-WLS (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The area and the workbook's column heading, not a pricing node. Type: text. for example East Midlands: Number of meters (thousands): All meters, East Midlands: Number of meters (thousands): Domestic, East Midlands: Number of meters (thousands): Non-Domestic; 130 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: desnz:subnational_gas_consumption_2005_2024 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://assets.publishing.service.gov.uk/media/69f9bf208f3213f7384ecae6/Subnational_gas_consumption_statistics_2005-2024.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-25T13:14:17Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's last-modified time. Type: utc time. values: 2026-05-05T09:57:52Z (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `consumption` | Gas consumption in the gas year, weather corrected, MWh (the workbook's GWh times 1,000) | MWh | 903 |
| `meters` | Number of consuming gas meters, count (the workbook's thousands times 1,000) | count | 1,063 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/desnz_gb_regional_gas_consumption_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
