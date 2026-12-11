# `eia_refinery_capacity_annual`

One refinery capacity figure as of 1 January of a year (operable distillation or downstream charge capacity of one process, or the number of refineries), for a state, PADD or the U.S.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year at 00:00:00Z (freq P1Y); capacity as of that day. |
| Span | 1982-01-01T00:00:00Z to 2026-01-01T00:00:00Z (P1Y) |
| Rows | 62,804 in the staged file; 62,804 in coverage.csv; 62,804 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-22T02:42:37Z to 2026-10-22T02:42:37Z (each row's retrieved_at); header: Retrieved: 20261022T024237Z (UTC) by warehouse/connectors/eia_refinery_capacity.py; 0 requests of 5 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | count; kbbl/d |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Refinery Capacity Report, Form EIA-820 (API v2), https://www.eia.gov/petroleum/refinerycapacity/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Refinery Capacity Report"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_refinery_capacity_annual.md |

## Cite

U.S. Energy Information Administration (EIA). Refinery Capacity Report, Form EIA-820 (API v2). Via the Energy Research Warehouse (ERW), table `eia_refinery_capacity_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_refinery_capacity:<EIA series id>. Type: text. for example eia_refinery_capacity:8_NA_8CCF_NGQ_4, eia_refinery_capacity:8_NA_8CCF_NGQ_5, eia_refinery_capacity:8_NA_8CCF_NPZ_4; 2009 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1982-01-01T00:00:00Z, latest 2026-01-01T00:00:00Z; 45 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 20092.219; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: count, kbbl/d (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. for example US, US-AK, US-AL; 44 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's series name (the process, area and unit). Type: text. for example Alabama Number of Idle Refineries as of January 1 (Count), Alabama Number of Operable Refineries as of January 1 (Count), Alabama Number of Operating Refineries as of January 1 (Count); 2009 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:petroleum/pnp/cap1 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/petroleum/pnp/cap1/data/?api_key=REDACTED&frequency=annual&data%5B%5D=value&start=1982&end=1994, https://api.eia.gov/v2/petroleum/pnp/cap1/data/?api_key=REDACTED&frequency=annual&data%5B%5D=value&start=1995 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-22T02:42:37Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `capacity_per_calendar_day` | Capacity in barrels per calendar day (allowing for downtime), thousand barrels a day | kbbl/d | 11,006 |
| `capacity_per_stream_day` | Capacity in barrels per stream day (a day running without downtime), thousand barrels a day | kbbl/d | 45,699 |
| `refineries` | Number of refineries (operable, operating or idle, as the series names) | count | 6,099 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_refinery_capacity_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
