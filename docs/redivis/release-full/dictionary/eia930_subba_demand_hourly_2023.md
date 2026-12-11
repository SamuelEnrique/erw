# `eia930_subba_demand_hourly_2023`

One sub-region's (sub-balancing-authority's) demand in one hour of 2023, from EIA's API.

| | |
|---|---|
| Shape | series (eia930 family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the hour's start (EIA's hour-ending period less one hour), UTC; the table holds the hours of 2023. |
| Span | 2023-01-01T00:00:00Z to 2023-12-31T23:00:00Z (PT1H) |
| Rows | 717,332 in the staged file; 717,332 in coverage.csv; 717,332 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-22T04:39:25Z to 2026-10-22T04:39:25Z (each row's retrieved_at); header: Retrieved: 20261022T043925Z (UTC) by warehouse/connectors/eia930_subba.py; 0 requests of 89 |
| Revisions | A snapshot, the whole table replaced by each run of its window, so a figure EIA revises is replaced at the next run; vintage is empty. |
| Staged from | this machine's warehouse/output |
| Units | MW |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Form EIA-930, demand by subregion (API v2, hourly), https://www.eia.gov/electricity/gridmonitor/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Hourly Electric Grid Monitor"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia930_subba_demand.md |

## Cite

U.S. Energy Information Administration (EIA). Form EIA-930, demand by subregion (API v2, hourly). Via the Energy Research Warehouse (ERW), table `eia930_subba_demand_hourly_2023`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia930_subba:<parent BA>:<sub-region>. Type: text. for example eia930_subba:CISO:PGAE, eia930_subba:CISO:SCE, eia930_subba:CISO:SDGE; 82 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2023-01-01T00:00:00Z, latest 2023-12-31T23:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -7.0, highest 661194.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The sub-region's name and its parent's name, not a pricing node. Type: text. for example AEPW American Electric Power West (Southwest Power Pool), Allegheny Power zone (PJM Interconnection, LLC), American Electric Power zone (PJM Interconnection, LLC); 82 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:electricity/rto/region-sub-ba-data (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/electricity/rto/region-sub-ba-data/data/?api_key=REDACTED&frequency=hourly&data%5B%5D=value&start=2023-01-01T01&end=2023-02-01T00, https://api.eia.gov/v2/electricity/rto/region-sub-ba-data/data/?api_key=REDACTED&frequency=hourly&data%5B%5D=value&start=2023-02-01T01&end=2023-03-01T00, https://api.eia.gov/v2/electricity/rto/region-sub-ba-data/data/?api_key=REDACTED&frequency=hourly&data%5B%5D=value&start=2023-03-01T01&end=2023-04-01T00, https://api.eia.gov/v2/electricity/rto/region-sub-ba-data/data/?api_key=REDACTED&frequency=hourly&data%5B%5D=value&start=2023-04-01T01&end=2023-05-01T00, https://api.eia.gov/v2/electricity/rto/region-sub-ba-data/data/?api_key=REDACTED&frequency=hourly&data%5B%5D=value&start=2023-05-01T01&end=2023-06-01T00, https://api.eia.gov/v2/electricity/rto/region-sub-ba-data/data/?api_key=REDACTED&frequency=hourly&data%5B%5D=value&start=2023-06-01T01&end=2023-07-01T00, https://api.eia.gov/v2/electricity/rto/region-sub-ba-data/data/?api_key=REDACTED&frequency=hourly&data%5B%5D=value&start=2023-07-01T01&end=2023-08-01T00, https://api.eia.gov/v2/electricity/rto/region-sub-ba-data/data/?api_key=REDACTED&frequency=hourly&data%5B%5D=value&start=2023-08-01T01&end=2023-09-01T00, https://api.eia.gov/v2/electricity/rto/region-sub-ba-data/data/?api_key=REDACTED&frequency=hourly&data%5B%5D=value&start=2023-09-01T01&end=2023-10-01T00, https://api.eia.gov/v2/electricity/rto/region-sub-ba-data/data/?api_key=REDACTED&frequency=hourly&data%5B%5D=value&start=2023-10-01T01&end=2023-11-01T00, https://api.eia.gov/v2/electricity/rto/region-sub-ba-data/data/?api_key=REDACTED&frequency=hourly&data%5B%5D=value&start=2023-11-01T01&end=2023-12-01T00, https://api.eia.gov/v2/electricity/rto/region-sub-ba-data/data/?api_key=REDACTED&frequency=hourly&data%5B%5D=value&start=2023-12-01T01&end=2024-01-01T00 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-22T04:39:25Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `demand_mw` | Hourly demand of the sub-region, the hour's mean MW | MW | 717,332 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia930_subba_demand_hourly_2023.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
