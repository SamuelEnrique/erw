# `eia_petroleum_trade_weekly`

One week's U.S. imports, exports or net imports of crude oil, petroleum products or both, from EIA's Weekly Petroleum Status Report.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the week-ending date EIA reports at 00:00:00Z (freq P1W). |
| Span | 1990-01-05T00:00:00Z to 2026-12-04T00:00:00Z (P1W) |
| Rows | 12,642 in the staged file; 12,642 in coverage.csv; 12,642 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-09-29T01:00:06Z to 2026-12-10T05:43:37Z (each row's retrieved_at); header: Retrieved: 20261211T145221Z (UTC) by warehouse/connectors/eia_series.py via the EIA API v2 |
| Revisions | Each run asks for the full history and merges it on (entity, variable, ts_utc), keeping EIA's newest value; a row EIA stops giving is kept. The copy held was rebuilt from the ERW archive by restore_tables.py. vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| Units | kbbl/d |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Weekly Petroleum Status Report: imports and exports, https://www.eia.gov/petroleum/supply/weekly/ |
| License | public (EIA: may be public; docs/licenses.md). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_petroleum_trade_weekly.md |

## Cite

U.S. Energy Information Administration (EIA). Weekly Petroleum Status Report: imports and exports. Via the Energy Research Warehouse (ERW), table `eia_petroleum_trade_weekly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia:<EIA series id>. Type: text. values: eia:WCREXUS2, eia:WCRIMUS2, eia:WCRNTUS2, eia:WRPEXUS2, eia:WRPIMUS2, eia:WTTEXUS2, eia:WTTIMUS2 (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1990-01-05T00:00:00Z, latest 2026-11-06T00:00:00Z; 1923 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -688.0, highest 15217.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: kbbl/d (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1W (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: EIA's series names are in the header's Series line. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:petroleum/move/wkly (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/petroleum/move/wkly/data/?api_key=REDACTED&frequency=weekly&data%5B0%5D=value&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=0&length=5000&facets%5Bseries%5D%5B%5D=WCREXUS2&facets%5Bseries%5D%5B%5D=WRPEXUS2&facets%5Bseries%5D%5B%5D=WTTEXUS2&facets%5Bseries%5D%5B%5D=WCRIMUS2&facets%5Bseries%5D%5B%5D=WRPIMUS2&facets%5Bseries%5D%5B%5D=WTTIMUS2&facets%5Bseries%5D%5B%5D=WCRNTUS2, https://api.eia.gov/v2/petroleum/move/wkly/data/?api_key=REDACTED&frequency=weekly&data%5B0%5D=value&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=10000&length=5000&facets%5Bseries%5D%5B%5D=WCREXUS2&facets%5Bseries%5D%5B%5D=WRPEXUS2&facets%5Bseries%5D%5B%5D=WTTEXUS2&facets%5Bseries%5D%5B%5D=WCRIMUS2&facets%5Bseries%5D%5B%5D=WRPIMUS2&facets%5Bseries%5D%5B%5D=WTTIMUS2&facets%5Bseries%5D%5B%5D=WCRNTUS2, https://api.eia.gov/v2/petroleum/move/wkly/data/?api_key=REDACTED&frequency=weekly&data%5B0%5D=value&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=5000&length=5000&facets%5Bseries%5D%5B%5D=WCREXUS2&facets%5Bseries%5D%5B%5D=WRPEXUS2&facets%5Bseries%5D%5B%5D=WTTEXUS2&facets%5Bseries%5D%5B%5D=WCRIMUS2&facets%5Bseries%5D%5B%5D=WRPIMUS2&facets%5Bseries%5D%5B%5D=WTTIMUS2&facets%5Bseries%5D%5B%5D=WCRNTUS2 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-09-29T01:00:06Z, 2026-09-29T01:00:11Z, 2026-09-29T01:00:16Z, 2026-09-30T19:22:28Z, 2026-10-08T14:28:40Z, 2026-10-19T15:02:03Z, 2026-10-22T14:38:10Z, 2026-10-29T14:37:41Z, 2026-11-05T23:10:57Z, 2026-11-12T21:48:02Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `flow` | U.S. imports, exports or net imports of what the series names, thousand barrels a day | kbbl/d | 12,642 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_petroleum_trade_weekly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
