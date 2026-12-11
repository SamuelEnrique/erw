# `eia_petroleum_stocks_weekly`

One week's U.S. ending stocks of crude oil (with or without the Strategic Petroleum Reserve) or one petroleum product, from EIA's Weekly Petroleum Status Report.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the week-ending date EIA reports at 00:00:00Z (freq P1W). |
| Span | 1982-08-20T00:00:00Z to 2026-12-04T00:00:00Z (P1W) |
| Rows | 16,887 in the staged file; 16,887 in coverage.csv; 16,887 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-09-29T00:59:54Z to 2026-12-10T05:43:31Z (each row's retrieved_at); header: Retrieved: 20261210T054300Z (UTC) by warehouse/connectors/eia_series.py via the EIA API v2 |
| Revisions | Each run asks for the full history and merges it on (entity, variable, ts_utc), keeping EIA's newest value; a row EIA stops giving is kept. The copy held was rebuilt from the ERW archive by restore_tables.py. vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261210T065912Z-github (2026-12-10T06:59:12Z) |
| Units | kbbl |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Weekly Petroleum Status Report: stocks, https://www.eia.gov/petroleum/supply/weekly/ |
| License | public (EIA: may be public; docs/licenses.md). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_petroleum_stocks_weekly.md |

## Cite

U.S. Energy Information Administration (EIA). Weekly Petroleum Status Report: stocks. Via the Energy Research Warehouse (ERW), table `eia_petroleum_stocks_weekly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia:<EIA series id>. Type: text. values: eia:WCESTUS1, eia:WCRSTUS1, eia:WCSSTUS1, eia:WDISTUS1, eia:WGTSTUS1, eia:WKJSTUS1, eia:WPRSTUS1, eia:WTTSTUS1 (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1982-08-20T00:00:00Z, latest 2026-11-06T00:00:00Z; 2302 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 18167.0, highest 2117643.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: kbbl (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1W (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: EIA's series names are in the header's Series line. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:petroleum/stoc/wstk (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/petroleum/stoc/wstk/data/?api_key=REDACTED&frequency=weekly&data%5B0%5D=value&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=0&length=5000&facets%5Bseries%5D%5B%5D=WCESTUS1&facets%5Bseries%5D%5B%5D=WCSSTUS1&facets%5Bseries%5D%5B%5D=WCRSTUS1&facets%5Bseries%5D%5B%5D=WGTSTUS1&facets%5Bseries%5D%5B%5D=WDISTUS1&facets%5Bseries%5D%5B%5D=WKJSTUS1&facets%5Bseries%5D%5B%5D=WPRSTUS1&facets%5Bseries%5D%5B%5D=WTTSTUS1, https://api.eia.gov/v2/petroleum/stoc/wstk/data/?api_key=REDACTED&frequency=weekly&data%5B0%5D=value&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=10000&length=5000&facets%5Bseries%5D%5B%5D=WCESTUS1&facets%5Bseries%5D%5B%5D=WCSSTUS1&facets%5Bseries%5D%5B%5D=WCRSTUS1&facets%5Bseries%5D%5B%5D=WGTSTUS1&facets%5Bseries%5D%5B%5D=WDISTUS1&facets%5Bseries%5D%5B%5D=WKJSTUS1&facets%5Bseries%5D%5B%5D=WPRSTUS1&facets%5Bseries%5D%5B%5D=WTTSTUS1, https://api.eia.gov/v2/petroleum/stoc/wstk/data/?api_key=REDACTED&frequency=weekly&data%5B0%5D=value&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=15000&length=5000&facets%5Bseries%5D%5B%5D=WCESTUS1&facets%5Bseries%5D%5B%5D=WCSSTUS1&facets%5Bseries%5D%5B%5D=WCRSTUS1&facets%5Bseries%5D%5B%5D=WGTSTUS1&facets%5Bseries%5D%5B%5D=WDISTUS1&facets%5Bseries%5D%5B%5D=WKJSTUS1&facets%5Bseries%5D%5B%5D=WPRSTUS1&facets%5Bseries%5D%5B%5D=WTTSTUS1, https://api.eia.gov/v2/petroleum/stoc/wstk/data/?api_key=REDACTED&frequency=weekly&data%5B0%5D=value&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=5000&length=5000&facets%5Bseries%5D%5B%5D=WCESTUS1&facets%5Bseries%5D%5B%5D=WCSSTUS1&facets%5Bseries%5D%5B%5D=WCRSTUS1&facets%5Bseries%5D%5B%5D=WGTSTUS1&facets%5Bseries%5D%5B%5D [...] |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-09-29T00:59:54Z, 2026-09-29T00:59:56Z, 2026-09-29T00:59:58Z, 2026-09-29T01:00:00Z, 2026-09-30T19:21:53Z, 2026-10-08T14:28:34Z, 2026-10-19T15:01:28Z, 2026-10-22T14:37:47Z, 2026-10-29T14:37:36Z, 2026-11-05T23:10:52Z, 2026-11-12T21:47:57Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `stocks` | U.S. ending stocks of the product the series names, thousand barrels | kbbl | 16,887 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_petroleum_stocks_weekly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
