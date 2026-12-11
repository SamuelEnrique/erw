# `eia930_event_hourly_interchange`

One directed pair's hourly interchange, or one balancing authority's hourly demand, in one hour of one of the two historical events of /network (Winter Storm Uri 2021, the June 2025 heat).

| | |
|---|---|
| Shape | series (eia930 family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the hour's start, UTC (EIA's period is its end). |
| Span | 2021-02-07T06:00:00Z to 2025-06-29T03:00:00Z (PT1H) |
| Rows | 266,833 in the staged file; 266,833 in coverage.csv; 266,833 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-02T22:56:24Z to 2026-10-02T22:58:40Z (each row's retrieved_at); header: Retrieved: 20261002T225619Z (UTC) by warehouse/connectors/eia930_event_hourly.py |
| Revisions | One pull (2 October 2026), not refreshed: it holds EIA's figures as read that evening; the key holds event (entity, variable, ts_utc, event). vintage is empty. |
| Staged from | this machine's warehouse/output |
| Units | MW |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Form EIA-930, Hourly Electric Grid Monitor: hourly demand, day-ahead demand forecast, net generation and interchange by balancing authority, https://www.eia.gov/electricity/gridmonitor/; U.S. Energy Information Administration (EIA), Form EIA-930, Hourly Electric Grid Monitor: hourly interchange between balancing authorities, https://www.eia.gov/electricity/gridmonitor/ |
| License | public domain (U.S. Government data, EIA). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia930_event_hourly_interchange.md |

## Cite

U.S. Energy Information Administration (EIA). Form EIA-930, Hourly Electric Grid Monitor: hourly demand, day-ahead demand forecast, net generation and interchange by balancing authority; Form EIA-930, Hourly Electric Grid Monitor: hourly interchange between balancing authorities. Via the Energy Research Warehouse (ERW), table `eia930_event_hourly_interchange`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia930:<FROM>-<TO> on interchange_mw rows; eia930:<respondent> on demand_mw rows. Type: text. for example eia930:AEC, eia930:AEC-MISO, eia930:AEC-SOCO; 424 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2021-02-07T06:00:00Z, latest 2025-06-29T03:00:00Z; 648 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: integer. lowest -9809, highest 731196; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:electricity/rto/interchange-data, eia:electricity/rto/region-data (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://api.eia.gov/v2/electricity/rto/interchange-data/data/?api_key=REDACTED&frequency=hourly&data%5B0%5D=value&start=2021-02-07T07&end=2021-02-25T06&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=fromba&sort%5B1%5D%5Bdirection%5D=asc&sort%5B2%5D%5Bcolumn%5D=toba&sort%5B2%5D%5Bdirection%5D=asc&offset=0&length=5000, https://api.eia.gov/v2/electricity/rto/interchange-data/data/?api_key=REDACTED&frequency=hourly&data%5B0%5D=value&start=2021-02-07T07&end=2021-02-25T06&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=fromba&sort%5B1%5D%5Bdirection%5D=asc&sort%5B2%5D%5Bcolumn%5D=toba&sort%5B2%5D%5Bdirection%5D=asc&offset=10000&length=5000, https://api.eia.gov/v2/electricity/rto/interchange-data/data/?api_key=REDACTED&frequency=hourly&data%5B0%5D=value&start=2021-02-07T07&end=2021-02-25T06&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=fromba&sort%5B1%5D%5Bdirection%5D=asc&sort%5B2%5D%5Bcolumn%5D=toba&sort%5B2%5D%5Bdirection%5D=asc&offset=100000&length=5000; 55 distinct values (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-10-02T22:56:24Z, latest 2026-10-02T22:58:40Z; 55 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `ba` | The balancing authority (the grid operator of an area) in EIA's code, lowercase (ciso, erco, us48) | none | Here: FROM on interchange rows, the respondent on demand rows, lowercase. Type: text. for example aec, aeci, ava; 79 distinct values (read 2026-11-20). |
| `x_to_ba` | The neighbour (TO) of an interchange row, EIA-930 code in lowercase | none | Type: text. for example aec, aeci, aeso; 87 distinct values (read 2026-11-20). An empty cell: Empty on the demand_mw rows. |
| `event` | The event window the hour belongs to: uri_2021 (Winter Storm Uri, 2021-02-07 to 2021-02-24, Central days) or east_heat_2025 (the June 2025 heat, 2025-06-20 to 2025-06-28, Eastern days) | none | Type: text. values: east_heat_2025, uri_2021 (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `demand_mw` | The authority's hourly demand (EIA type D) | MW | 43,657 |
| `interchange_mw` | The reporting authority's net flow with the neighbour, positive when it exports | MW | 223,176 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia930_event_hourly_interchange.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
