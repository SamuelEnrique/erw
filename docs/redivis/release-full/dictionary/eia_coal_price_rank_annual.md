# `eia_coal_price_rank_annual`

One state's, region's or the nation's yearly average sales price of coal of one rank, from EIA's Annual Coal Report.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year at 00:00:00Z (freq P1Y). |
| Span | 2001-01-01T00:00:00Z to 2024-01-01T00:00:00Z (P1Y) |
| Rows | 2,843 in the staged file; 2,843 in coverage.csv; 2,843 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T23:48:37Z to 2026-10-21T23:48:37Z (each row's retrieved_at); header: Retrieved: 20261021T234837Z (UTC) by warehouse/connectors/eia_coal_price_rank.py; 0 requests of 8 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | USD/short_ton |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Annual Coal Report, average sales price by rank (API v2), https://www.eia.gov/coal/annual/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Annual Coal Report"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_coal_prices.md |

## Cite

U.S. Energy Information Administration (EIA). Annual Coal Report, average sales price by rank (API v2). Via the Energy Research Warehouse (ERW), table `eia_coal_price_rank_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_coal_price_rank:<stateRegionId>:<coalRankId>. Type: text. for example eia_coal_price_rank:AL:BIT, eia_coal_price_rank:AL:TOT, eia_coal_price_rank:APC:BIT; 128 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2001-01-01T00:00:00Z, 2002-01-01T00:00:00Z, 2003-01-01T00:00:00Z, 2004-01-01T00:00:00Z, 2005-01-01T00:00:00Z, 2006-01-01T00:00:00Z, 2007-01-01T00:00:00Z, 2008-01-01T00:00:00Z, 2009-01-01T00:00:00Z, 2010-01-01T00:00:00Z, 2011-01-01T00:00:00Z, 2012-01-01T00:00:00Z, 2013-01-01T00:00:00Z, 2014-01-01T00:00:00Z, 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 5.68, highest 269.0; 1521 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD/short_ton (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state> for a state; US for a region or the U.S.. Type: text. values: US, US-AL, US-CO, US-IL, US-IN, US-KY, US-MD, US-MT, US-ND, US-NM, US-OH, US-OK, US-PA, US-TN, US-TX, US-UT, US-VA, US-WA, US-WV, US-WY (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's area and rank names. Type: text. for example Alabama, All, Alabama, Bituminous, Appalachia Central, All; 128 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:coal/price-by-rank (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/coal/price-by-rank/data/?api_key=REDACTED&frequency=annual&data%5B%5D=price&start=2001 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T23:48:37Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `price` | Average sales price of the coal, USD per short ton | USD/short_ton | 2,843 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_coal_price_rank_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
