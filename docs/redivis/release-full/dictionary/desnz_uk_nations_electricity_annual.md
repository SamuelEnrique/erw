# `desnz_uk_nations_electricity_annual`

One item of the electricity generation by fuel or the supply balance of the UK or one of its nations (England, Scotland, Wales, Northern Ireland) in one year, 2004 to 2025.

| | |
|---|---|
| Shape | series (desnz family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's first day at 00:00:00Z (a year, not an instant); freq P1Y. |
| Span | 2004-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 4,167 in the staged file; 4,167 in coverage.csv; 4,167 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-25T11:46:03Z to 2026-10-25T11:46:03Z (each row's retrieved_at); header: Retrieved: 20261025T115017Z (UTC) by warehouse/connectors/desnz_uk_nations_electricity.py; the workbook retrieved 2026-10-25T11:46:03Z; last modified 2026-09-28T13:31:54Z |
| Revisions | Rewritten whole by each run (DESNZ republishes the whole series each year, with revisions); vintage is the workbook's last-modified time. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | UK Department for Energy Security and Net Zero (DESNZ) |
| Source | UK Department for Energy Security and Net Zero (DESNZ), Electricity generation and supply in Scotland, Wales, Northern Ireland and England, 2004 to 2025: data tables (Energy Trends, September 2026), https://www.gov.uk/government/statistics/energy-trends-september-2026-special-feature-article-electricity-generation-and-supply-in-scotland-wales-northern-ireland-and-england-2021-to-2025 |
| License | Open Government Licence v3.0 (the publication page). Credit: Department for Energy Security and Net Zero. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/desnz_uk_nations_electricity_annual.md |

## Cite

UK Department for Energy Security and Net Zero (DESNZ). Electricity generation and supply in Scotland, Wales, Northern Ireland and England, 2004 to 2025: data tables (Energy Trends, September 2026). Via the Energy Research Warehouse (ERW), table `desnz_uk_nations_electricity_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: desnz:<nation>:<item>, nation uk, england, scotland, wales or northern_ireland. Type: text. for example desnz:england:consumption_autogenerators, desnz:england:consumption_public, desnz:england:consumption_total; 200 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2004-01-01T00:00:00Z, 2005-01-01T00:00:00Z, 2006-01-01T00:00:00Z, 2007-01-01T00:00:00Z, 2008-01-01T00:00:00Z, 2009-01-01T00:00:00Z, 2010-01-01T00:00:00Z, 2011-01-01T00:00:00Z, 2012-01-01T00:00:00Z, 2013-01-01T00:00:00Z, 2014-01-01T00:00:00Z, 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -38480068.0, highest 398359717.2; 3517 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: GB on the UK's rows, GB-ENG, GB-SCT, GB-WLS or GB-NIR on a nation's. Type: text. values: GB, GB-ENG, GB-NIR, GB-SCT, GB-WLS (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The row's label (note marks dropped), not a pricing node. Type: text. for example Consumption by autogenerators, Consumption from public supply, Distribution losses and theft; 40 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: desnz:electricity_generation_supply_nations_2026 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://assets.publishing.service.gov.uk/media/6aba6c4afe72ed1e2b02f14b/Regional_Electricity_Generation_and_Supply_Timeseries_2026.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-25T11:46:03Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's last-modified time. Type: utc time. values: 2026-09-28T13:31:54Z (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `consumption` | Consumption from the public supply, by autogenerators, or in total, MWh | MWh | 330 |
| `generation` | Electricity generated, by fuel (table 2a) or in the supply balance (table 1), MWh (the tables' GWh times 1,000) | MWh | 2,517 |
| `losses` | Transmission or distribution losses, MWh | MWh | 220 |
| `net_supply` | Net supply of electricity of the major power producers, the other generators or all, MWh | MWh | 220 |
| `net_transfers` | Net transfers to England, Northern Ireland or Europe, net of receipts as published (negative a net import), MWh | MWh | 330 |
| `own_use` | Electricity used by the generators themselves, MWh | MWh | 220 |
| `sales` | Electricity sales, MWh | MWh | 110 |
| `statistical_difference` | Statistical difference of the supply balance, MWh | MWh | 110 |
| `transfers` | Transfers from other generators to the public supply, MWh | MWh | 110 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/desnz_uk_nations_electricity_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
