# `eia930_daily_interchange`

One directed pair's interchange over one Eastern day as the reporting balancing authority filed it, every pair EIA-930 reports, from 2019.

| | |
|---|---|
| Shape | series (eia930 family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the day at 00:00:00Z, a label for EIA's Eastern day (x_timezone), not a UTC day. |
| Span | 2019-01-01T00:00:00Z to 2026-12-09T00:00:00Z (P1D) |
| Rows | 967,189 in the staged file; 967,189 in coverage.csv; 967,189 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-02T09:21:31Z to 2026-12-11T15:31:18Z (each row's retrieved_at); header: Retrieved: 20261211T153116Z (UTC) by warehouse/connectors/eia930_daily_interchange.py --days 5 (1,302 rows pulled this run and merged; the earlier days as the earlier runs wrote them) |
| Revisions | Merged by key (entity, variable, ts_utc): each run asks again for the last days and replaces them, earlier rows are kept. vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| Units | MWh |
| Publishers | EIA |
| Source | U.S. Energy Information Administration, Form EIA-930, daily interchange (electricity/rto/daily-interchange-data), https://www.eia.gov/electricity/gridmonitor/ |
| License | public domain (U.S. Government data, EIA). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia930_daily_interchange.md |

## Cite

U.S. Energy Information Administration. Form EIA-930, daily interchange (electricity/rto/daily-interchange-data). Via the Energy Research Warehouse (ERW), table `eia930_daily_interchange`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia930:<FROM>-<TO>, FROM the reporting balancing authority. Type: text. for example eia930:AEC-MISO, eia930:AEC-SOCO, eia930:AECI-MISO; 390 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2019-01-01T00:00:00Z, latest 2026-11-14T00:00:00Z; 2823 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -10746671.0, highest 429515551.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1D (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia930:daily_interchange (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://api.eia.gov/v2/electricity/rto/daily-interchange-data/data/?api_key=REDACTED&frequency=daily&data%5B0%5D=value&facets%5Btimezone%5D%5B%5D=Eastern&start=2019-01-01&end=2019-01-31&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=fromba&sort%5B1%5D%5Bdirection%5D=asc&sort%5B2%5D%5Bcolumn%5D=toba&sort%5B2%5D%5Bdirection%5D=asc&offset=0&length=5000, https://api.eia.gov/v2/electricity/rto/daily-interchange-data/data/?api_key=REDACTED&frequency=daily&data%5B0%5D=value&facets%5Btimezone%5D%5B%5D=Eastern&start=2019-01-01&end=2019-01-31&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=fromba&sort%5B1%5D%5Bdirection%5D=asc&sort%5B2%5D%5Bcolumn%5D=toba&sort%5B2%5D%5Bdirection%5D=asc&offset=10000&length=5000, https://api.eia.gov/v2/electricity/rto/daily-interchange-data/data/?api_key=REDACTED&frequency=daily&data%5B0%5D=value&facets%5Btimezone%5D%5B%5D=Eastern&start=2019-01-01&end=2019-01-31&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=fromba&sort%5B1%5D%5Bdirection%5D=asc&sort%5B2%5D%5Bcolumn%5D=toba&sort%5B2%5D%5Bdirection%5D=asc&offset=5000&length=5000; 286 distinct values (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-10-02T09:21:31Z, latest 2026-11-16T15:18:26Z; 263 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `ba` | The balancing authority (the grid operator of an area) in EIA's code, lowercase (ciso, erco, us48) | none | Here: The reporting balancing authority (EIA's fromba), lowercase. Type: text. for example aec, aeci, ava; 83 distinct values (read 2026-11-20). |
| `x_to_ba` | The neighbour (EIA's toba), EIA-930 code in lowercase | none | Type: text. for example aec, aeci, aeso; 93 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: toba. |
| `x_timezone` | The time zone of EIA's day: Eastern in every row | none | Type: text. values: Eastern (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `interchange_mwh` | Interchange over the day, positive when the reporting authority exports to the neighbour | MWh | 967,189 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia930_daily_interchange.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
