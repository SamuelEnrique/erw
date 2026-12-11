# `eia930_subba_demand_hourly`

One sub-region's (sub-balancing-authority's) demand in one hour of the last 90 whole days, from EIA's API.

| | |
|---|---|
| Shape | series (eia930 family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the hour's start (EIA's hour-ending period less one hour), UTC. |
| Span | 2026-09-12T00:00:00Z to 2026-12-10T23:00:00Z (PT1H) |
| Rows | 189,015 in the staged file; 188,514 in coverage.csv; 189,015 in the Redivis draft |
| Checked | draft = file; file 189,015 rows against coverage 188,514 (coverage's run 2026-12-05T19:48:00Z, to 2026-12-04T23:00:00Z; the file's run 2026-12-11T19:16:05Z, to 2026-12-10T23:00:00Z): the file is from a later run on this machine, not yet recorded in coverage on main |
| Read from the source | 2026-12-11T19:16:05Z to 2026-12-11T19:16:05Z (each row's retrieved_at); header: Retrieved: 20261211T191605Z (UTC) by warehouse/connectors/eia930_subba.py; 38 requests of 59 |
| Revisions | A snapshot, the whole table replaced by each run (the last 90 whole UTC days before the run's day); vintage is empty. |
| Staged from | this machine's warehouse/output |
| Units | MW |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Form EIA-930, demand by subregion (API v2, hourly), https://www.eia.gov/electricity/gridmonitor/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Hourly Electric Grid Monitor"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia930_all_demand.md |

## Cite

U.S. Energy Information Administration (EIA). Form EIA-930, demand by subregion (API v2, hourly). Via the Energy Research Warehouse (ERW), table `eia930_subba_demand_hourly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia930_subba:<parent BA>:<sub-region>. Type: text. for example eia930_subba:BHBA:BASI, eia930_subba:BHBA:SDE, eia930_subba:BHBA:WYE; 89 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2026-07-24T00:00:00Z, latest 2026-10-21T06:00:00Z; 2143 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 33401.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The sub-region's name and its parent's name, not a pricing node. Type: text. for example AEPW American Electric Power West (Southwest Power Pool), Allegheny Power zone (PJM Interconnection, LLC), American Electric Power zone (PJM Interconnection, LLC); 89 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:electricity/rto/region-sub-ba-data (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/electricity/rto/region-sub-ba-data/data/?api_key=REDACTED&frequency=hourly&data%5B%5D=value&start=2026-07-24T01&end=2026-10-22T00 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-22T00:46:07Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `demand_mw` | Hourly demand of the sub-region, the hour's mean MW | MW | 189,015 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia930_subba_demand_hourly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
