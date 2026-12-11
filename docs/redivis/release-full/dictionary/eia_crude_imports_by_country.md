# `eia_crude_imports_by_country`

One month's U.S. crude oil imports from one country of origin (or in all), as EIA reports them.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the month at 00:00:00Z (freq P1M). |
| Span | 1920-01-01T00:00:00Z to 2026-09-01T00:00:00Z (P1M) |
| Rows | 22,680 in the staged file; 22,680 in coverage.csv; 22,680 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-09-29T00:59:35Z to 2026-12-03T15:08:21Z (each row's retrieved_at); header: Retrieved: 20261210T054300Z (UTC) by warehouse/connectors/eia_series.py via the EIA API v2 |
| Revisions | Each run asks for the full history and merges it on (entity, variable, ts_utc), keeping EIA's newest value; a row EIA stops giving is kept. The copy held was rebuilt from the ERW archive by restore_tables.py. vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261210T065912Z-github (2026-12-10T06:59:12Z) |
| Units | kbbl/d |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), U.S. Imports by Country of Origin (crude oil), https://www.eia.gov/dnav/pet/pet_move_impcus_a2_nus_ep00_im0_mbbl_m.htm |
| License | public (EIA: may be public; docs/licenses.md). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_crude_imports_by_country.md |

## Cite

U.S. Energy Information Administration (EIA). U.S. Imports by Country of Origin (crude oil). Via the Energy Research Warehouse (ERW), table `eia_crude_imports_by_country`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia:<EIA series id>. Type: text. for example eia:ESM_EPC0_IM0_NUS-NSS_MBBLD, eia:MCRIMGB2, eia:MCRIMIT2; 82 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1920-01-01T00:00:00Z, latest 2026-08-01T00:00:00Z; 1280 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 10765.0; 3340 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: kbbl/d (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: EIA's series names are in the header's Series line. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:petroleum/move/impcus (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/petroleum/move/impcus/data/?api_key=REDACTED&frequency=monthly&data%5B0%5D=value&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=0&length=5000&facets%5Bproduct%5D%5B%5D=EPC0&facets%5Bprocess%5D%5B%5D=IM0, https://api.eia.gov/v2/petroleum/move/impcus/data/?api_key=REDACTED&frequency=monthly&data%5B0%5D=value&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=10000&length=5000&facets%5Bproduct%5D%5B%5D=EPC0&facets%5Bprocess%5D%5B%5D=IM0, https://api.eia.gov/v2/petroleum/move/impcus/data/?api_key=REDACTED&frequency=monthly&data%5B0%5D=value&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=15000&length=5000&facets%5Bproduct%5D%5B%5D=EPC0&facets%5Bprocess%5D%5B%5D=IM0, https://api.eia.gov/v2/petroleum/move/impcus/data/?api_key=REDACTED&frequency=monthly&data%5B0%5D=value&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=20000&length=5000&facets%5Bproduct%5D%5B%5D=EPC0&facets%5Bprocess%5D%5B%5D=IM0, https://api.eia.gov/v2/petroleum/move/impcus/data/?api_key=REDACTED&frequency=monthly&data%5B0%5D=value&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=25000&length=5000&facets%5Bproduct%5D%5B%5D=EPC0&facets%5Bprocess%5D%5B%5D=IM0, https://api.eia.gov/v2/petroleum/move/impcus/data/?api_key=REDACTED&frequency=monthly&data%5B0%5D=value&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=30000&length=5000&facets%5Bproduct%5D%5B%5D=EPC0&facets%5Bprocess%5D%5B%5D=IM0, https://api.eia.gov/v2/petroleum/move/impcus/data/?api_key=REDACTED&frequency=monthly&da [...] |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-09-29T00:59:35Z, 2026-09-29T00:59:37Z, 2026-09-29T00:59:39Z, 2026-09-29T00:59:41Z, 2026-09-29T00:59:43Z, 2026-09-29T00:59:45Z, 2026-09-29T00:59:47Z, 2026-09-29T00:59:48Z, 2026-09-30T19:21:27Z, 2026-11-05T23:10:41Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `imports` | U.S. crude oil imports from the country the series names, thousand barrels a day | kbbl/d | 22,680 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_crude_imports_by_country.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
