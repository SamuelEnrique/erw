# `eia930_all_interchange`

One directed pair's hourly interchange as the reporting party filed it, for every pair EIA reports (balancing authorities, EIA's regions and the Lower 48, and neighbours abroad).

| | |
|---|---|
| Shape | series (eia930 family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the hour's start, UTC. |
| Span | 2026-09-13T00:00:00Z to 2026-12-09T23:00:00Z (PT1H) |
| Rows | 644,640 in the staged file; 644,640 in coverage.csv; 644,640 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-01T03:26:22Z to 2026-12-11T14:51:13Z (each row's retrieved_at); header: Retrieved: 20261211T145052Z (UTC) by warehouse/connectors/eia930_interchange.py via the EIA API v2 |
| Revisions | Merged by key (entity, variable, ts_utc): a run's rows replace earlier rows with the same key, earlier rows are kept; a pair-day with any hour missing is not written. vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| Units | MW |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Form EIA-930, Hourly Electric Grid Monitor: hourly interchange between balancing authorities, https://www.eia.gov/electricity/gridmonitor/ |
| License | public (EIA: may be public; docs/licenses.md). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia930_all_interchange.md |

## Cite

U.S. Energy Information Administration (EIA). Form EIA-930, Hourly Electric Grid Monitor: hourly interchange between balancing authorities. Via the Energy Research Warehouse (ERW), table `eia930_all_interchange`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia930:<FROM>-<TO>, FROM the reporting party. Type: text. for example eia930:AECI-MISO, eia930:AECI-SIKE, eia930:AECI-SPA; 348 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2026-09-13T00:00:00Z, latest 2026-11-14T23:00:00Z; 1344 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -2148660.0, highest 9697.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:electricity/rto/interchange-data (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://api.eia.gov/v2/electricity/rto/interchange-data/data/?api_key=REDACTED&frequency=hourly&data%5B0%5D=value&start=2026-09-13T01&end=2026-09-14T00&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=fromba&sort%5B1%5D%5Bdirection%5D=asc&sort%5B2%5D%5Bcolumn%5D=toba&sort%5B2%5D%5Bdirection%5D=asc&offset=0&length=5000, https://api.eia.gov/v2/electricity/rto/interchange-data/data/?api_key=REDACTED&frequency=hourly&data%5B0%5D=value&start=2026-09-13T01&end=2026-09-14T00&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=fromba&sort%5B1%5D%5Bdirection%5D=asc&sort%5B2%5D%5Bcolumn%5D=toba&sort%5B2%5D%5Bdirection%5D=asc&offset=5000&length=5000, https://api.eia.gov/v2/electricity/rto/interchange-data/data/?api_key=REDACTED&frequency=hourly&data%5B0%5D=value&start=2026-09-14T01&end=2026-09-15T00&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=fromba&sort%5B1%5D%5Bdirection%5D=asc&sort%5B2%5D%5Bcolumn%5D=toba&sort%5B2%5D%5Bdirection%5D=asc&offset=0&length=5000; 112 distinct values (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-10-01T03:26:22Z, latest 2026-11-16T14:37:48Z; 151 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `ba` | The balancing authority (the grid operator of an area) in EIA's code, lowercase (ciso, erco, us48) | none | Here: The reporting party (FROM), lowercase. Type: text. for example aeci, ava, avrn; 74 distinct values (read 2026-11-20). |
| `x_to_ba` | The neighbour (TO) the reporting party reports its interchange with, EIA-930 code in lowercase | none | Type: text. for example aeci, aeso, ava; 85 distinct values (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `interchange_mw` | Interchange with the neighbour, the hour's mean MW as EIA publishes it: positive when the reporting party exports to the neighbour | MW | 644,640 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia930_all_interchange.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
