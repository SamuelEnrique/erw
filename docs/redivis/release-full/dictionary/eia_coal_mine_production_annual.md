# `eia_coal_mine_production_annual`

One coal mine's (by MSHA id, coal rank and mine type) yearly production or average employees, from EIA's Annual Coal Report.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year at 00:00:00Z (freq P1Y). |
| Span | 2001-01-01T00:00:00Z to 2024-01-01T00:00:00Z (P1Y) |
| Rows | 72,852 in the staged file; 72,852 in coverage.csv; 72,852 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T00:35:18Z to 2026-10-23T00:35:18Z (each row's retrieved_at); header: Retrieved: 20261023T003518Z (UTC) by warehouse/connectors/eia_coal_mine_production.py; 0 requests of 12 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | count; short_ton |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Annual Coal Report, mine-level production (API v2), https://www.eia.gov/coal/data.php |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Annual Coal Report"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_coal_mine_production_annual.md |

## Cite

U.S. Energy Information Administration (EIA). Annual Coal Report, mine-level production (API v2). Via the Energy Research Warehouse (ERW), table `eia_coal_mine_production_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_coal_mine:<mineMSHAId>:<coalRankId>:<mineTypeId>. Type: text. for example eia_coal_mine:100163:BIT:SUR, eia_coal_mine:100163:BIT:UND, eia_coal_mine:100329:PRP:SUR; more than 5000 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2001-01-01T00:00:00Z, 2002-01-01T00:00:00Z, 2003-01-01T00:00:00Z, 2004-01-01T00:00:00Z, 2005-01-01T00:00:00Z, 2006-01-01T00:00:00Z, 2007-01-01T00:00:00Z, 2008-01-01T00:00:00Z, 2009-01-01T00:00:00Z, 2010-01-01T00:00:00Z, 2011-01-01T00:00:00Z, 2012-01-01T00:00:00Z, 2013-01-01T00:00:00Z, 2014-01-01T00:00:00Z, 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 117965515.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: count, short_ton (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>; EIA's regions KYE, KYW, PAA, PAB, WVN and WVS put in their state. Type: text. for example US-AK, US-AL, US-AR; 26 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The mine's name. Type: text. for example # 1, # 1 Loading Dock, # 1 Plant; more than 5000 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:coal/mine-production (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/coal/mine-production/data/?api_key=REDACTED&frequency=annual&data%5B%5D=production&data%5B%5D=average-employees&data%5B%5D=latitude&data%5B%5D=longitude&data%5B%5D=operating-company&data%5B%5D=refuse-flag&start=2001 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T00:35:18Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_msha_id` | The mine's identifier at the Mine Safety and Health Administration (MSHA) | none | Type: integer. lowest 100163, highest 5001977; 4665 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: mineMSHAId. |
| `x_state` | EIA's state code of the mine, its regions (KYE, KYW, PAA, PAB, WVN, WVS) kept | none | Type: text. for example AK, AL, AR; 29 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_county` | The mine's county as EIA writes it | none | Type: text. for example Adair, Adams, Allegany; 229 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: mineCountyName. |
| `x_supply_region` | EIA's coal supply region of the mine (Powder River Basin, Appalachia Central and the others) | none | Type: text. values: Appalachia Central, Appalachia Northern, Appalachia Southern, Illinois Basin, Other Interior, Other Western, Powder River Basin, Uinta Basin (read 2026-11-20). An empty cell: never empty. The source's name: supplyRegionDescription. |
| `x_rank` | The coal rank (anthracite, bituminous, subbituminous, lignite) or Preparation Plant, as EIA writes it | none | Type: text. values: Anthracite, Bituminous, Lignite, Preparation Plant, Subbituminous (read 2026-11-20). An empty cell: never empty. The source's name: coalRankDescription. |
| `x_mine_type` | The mine type (surface, underground, refuse) | none | Type: text. values: Refuse, Surface, Underground (read 2026-11-20). An empty cell: never empty. The source's name: mineTypeDescription. |
| `x_status` | The mine's status as EIA writes it (Active, Temporarily closed, Permanently abandoned and the others) | none | Type: text. values: Active, Active, men not working, not producing, Active, men working, not producing, Mine closed by MSHA, New, under construction, Permanently abandoned, Temporarily closed (read 2026-11-20). An empty cell: never empty. The source's name: mineStatusDescription. |
| `x_operator` | The operating company, cut at 30 characters by EIA | none | Type: text. for example 101 Coal Inc., 101 Coal, Inc., 17 West Mining Inc; 4926 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: operating-company. |
| `x_latitude` | The mine's latitude as EIA gives it | degree | Unit: degree. Type: number. lowest 28.683056, highest 63.856944; 3402 distinct values (read 2026-11-20). An empty cell: EIA gives no latitude. The source's name: latitude. |
| `x_longitude` | The mine's longitude as EIA gives it | degree | Unit: degree. Type: number. lowest -148.966111, highest -5.4625; 3540 distinct values (read 2026-11-20). An empty cell: EIA gives no longitude. The source's name: longitude. |
| `x_refuse` | Yes for a refuse recovery operation (coal recovered from waste piles) | none | Type: text. values: Yes (read 2026-11-20). An empty cell: EIA gives no refuse flag. The source's name: refuse-flag. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `employees` | The mine's average employees in the year, as EIA gives them | count | 35,367 |
| `production` | Coal produced by the mine in the year, short tons (a 0 EIA gives is kept) | short_ton | 37,485 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_coal_mine_production_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
