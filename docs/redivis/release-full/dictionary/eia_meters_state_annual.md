# `eia_meters_state_annual`

One state's (or the nation's) yearly count of electricity meters of one technology in one sector.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year at 00:00:00Z (freq P1Y). |
| Span | 2013-01-01T00:00:00Z to 2024-01-01T00:00:00Z (P1Y) |
| Rows | 8,578 in the staged file; 8,578 in coverage.csv; 8,578 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T23:48:23Z to 2026-10-21T23:48:23Z (each row's retrieved_at); header: Retrieved: 20261021T234823Z (UTC) by warehouse/connectors/eia_meters.py; 0 requests of 8 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | count |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), State Electricity Profiles, advanced metering (API v2), https://www.eia.gov/electricity/state/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, State Electricity Profiles"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_meters_state_annual.md |

## Cite

U.S. Energy Information Administration (EIA). State Electricity Profiles, advanced metering (API v2). Via the Energy Research Warehouse (ERW), table `eia_meters_state_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_meters:<state>:<technology slug>:<sector>; technologies all_meters, advanced_meter_infrastructure, automatic_meter_reading, standard_meters; sectors RES, COM, IND, TRN, TOT. Type: text. for example eia_meters:AK:advanced_meter_infrastructure:COM, eia_meters:AK:advanced_meter_infrastructure:IND, eia_meters:AK:advanced_meter_infrastructure:RES; 1040 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2013-01-01T00:00:00Z, 2014-01-01T00:00:00Z, 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 168085999.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>, or US for the nation. Type: text. for example US, US-AK, US-AL; 52 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's names of state, technology and sector. Type: text. for example Alabama, Advanced Meter Infrastructure, all sectors, Alabama, Advanced Meter Infrastructure, commercial, Alabama, Advanced Meter Infrastructure, industrial; 1040 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:electricity/state-electricity-profiles/meters (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/electricity/state-electricity-profiles/meters/data/?api_key=REDACTED&frequency=annual&data%5B%5D=meters&start=2013 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T23:48:23Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `meters` | Number of electricity meters of the technology in the sector; a sum takes one level | count | 8,578 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_meters_state_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
