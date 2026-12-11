# `eia_coal_production_annual`

One producing state's, region's or the nation's yearly coal production, number of mines or average employees, by coal rank and mine type, from EIA's Annual Coal Report.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year at 00:00:00Z (freq P1Y). |
| Span | 2001-01-01T00:00:00Z to 2024-01-01T00:00:00Z (P1Y) |
| Rows | 22,630 in the staged file; 22,630 in coverage.csv; 22,630 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-22T10:51:47Z to 2026-10-22T10:51:47Z (each row's retrieved_at); header: Retrieved: 20261022T105147Z (UTC) by warehouse/connectors/eia_coal_production.py; 0 requests of 8 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | count; short_ton |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Annual Coal Report, state aggregate production (API v2), https://www.eia.gov/coal/annual/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Annual Coal Report"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_coal_production_annual.md |

## Cite

U.S. Energy Information Administration (EIA). Annual Coal Report, state aggregate production (API v2). Via the Energy Research Warehouse (ERW), table `eia_coal_production_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_coal_production:<stateRegionId>:<coalRankId>:<mineTypeId>. Type: text. for example eia_coal_production:AK:SUB:ALL, eia_coal_production:AK:SUB:SUR, eia_coal_production:AK:TOT:ALL; 422 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2001-01-01T00:00:00Z, 2002-01-01T00:00:00Z, 2003-01-01T00:00:00Z, 2004-01-01T00:00:00Z, 2005-01-01T00:00:00Z, 2006-01-01T00:00:00Z, 2007-01-01T00:00:00Z, 2008-01-01T00:00:00Z, 2009-01-01T00:00:00Z, 2010-01-01T00:00:00Z, 2011-01-01T00:00:00Z, 2012-01-01T00:00:00Z, 2013-01-01T00:00:00Z, 2014-01-01T00:00:00Z, 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 1171808669.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: count, short_ton (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state> for a state; US for a region or the U.S.. Type: text. for example US, US-AK, US-AL; 27 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's area, rank and mine type names. Type: text. for example Alabama All All, Alabama All Surface, Alabama All Underground; 422 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:coal/aggregate-production (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/coal/aggregate-production/data/?api_key=REDACTED&frequency=annual&data%5B%5D=production&data%5B%5D=number-of-mines&data%5B%5D=average-employees&start=2001 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-22T10:51:47Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `employees` | Average employees, as EIA gives them | count | 3,808 |
| `mines` | Number of mines | count | 9,399 |
| `production` | Coal produced, short tons | short_ton | 9,423 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_coal_production_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
