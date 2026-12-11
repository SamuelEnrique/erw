# `node_basis_daily`

One ERCOT settlement point's value of one price measure (mean, four-hour spread, or basis against the hub average) for one operating day, day-ahead or real time.

| | |
|---|---|
| Shape | series (erw_derived family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the Central operating day at 00:00:00Z; freq P1D. A day is written only whole, for the point and the hub. |
| Span | 2025-10-01T00:00:00Z to 2026-12-10T00:00:00Z (P1D) |
| Rows | 1,093,455 in the staged file; 1,077,525 in coverage.csv; 1,093,455 in the Redivis draft |
| Checked | draft = file; file 1,093,455 rows against coverage 1,077,525 (coverage's run 2026-12-05T18:29:35Z, to 2026-12-04T00:00:00Z; the file's run 2026-12-11T18:04:14Z, to 2026-12-10T00:00:00Z): the file is from a later run on this machine, not yet recorded in coverage on main |
| Read from the source | 2026-12-11T18:07:14Z to 2026-12-11T18:07:14Z (each row's retrieved_at); header: Retrieved: 20261211T180414Z (UTC) by warehouse/derived/node_basis.py |
| Revisions | Rewritten whole by each run from ERCOT's saved files (the old file removed first); vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | USD/MWh |
| Publishers | ERCOT |
| Source | Energy Research Warehouse (ERW), derived, ERCOT's settlement points against the hub, by day and by month (warehouse/derived/node_basis.py), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/node_basis.md |
| License | public. ERCOT's terms of use (https://www.ercot.com/help/terms): raw data in public portions of the website may be used, reproduced and redistributed in compilations, charts and analyses. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/node_basis.md |

## Cite

Energy Research Warehouse (ERW), derived. ERCOT's settlement points against the hub, by day and by month (warehouse/derived/node_basis.py). Via the Energy Research Warehouse (ERW), table `node_basis_daily`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ercot:<settlement point>. Type: text. for example ercot:7RNCHSLR_ALL, ercot:A4_DGR1_RN, ercot:A4_DGR2_RN; 888 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2025-10-01T00:00:00Z, latest 2026-11-18T00:00:00Z; 383 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -650.1554, highest 16571.1625; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD/MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1D (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: ercot_dam or ercot_rtm. Type: text. values: ercot_dam, ercot_rtm (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Type: text. for example 7RNCHSLR_ALL, A4_DGR1_RN, A4_DGR2_RN; 888 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:node_basis (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/node_basis.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-19T17:34:43Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_hub` | The hub the basis is taken against: HB_HUBAVG, the hub average, for every point (the ERW holds no list of each node's zone and zonal hub) | none | Type: text. values: HB_HUBAVG (read 2026-11-20). An empty cell: never empty. |
| `x_resource_type` | ERCOT's resource types at the point in the day's files, joined by + (PWRSTR, ESR, PVGR, WIND, CCGT90, SCGT90 and others); HU for a hub, LZ for a load zone | none | Type: text. for example CCGT90, CCLE90, CLLIG; 33 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_class` | The point's class: storage, solar, wind, gas, other or mixed (a resource node, by its types), hub, zone, or unknown (a point no disclosure names) | none | Type: text. values: gas, hub, mixed, other, solar, storage, wind, zone (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `dam_basis` | Day-ahead: the point's daily mean less HB_HUBAVG's daily mean over the same hours | USD/MWh | 299,831 |
| `dam_mean` | Day-ahead: the day's mean hourly price at the point | USD/MWh | 299,831 |
| `dam_spread_4h` | Day-ahead: the mean of the day's four dearest hours less the mean of its four cheapest | USD/MWh | 299,831 |
| `rtm_basis` | Real time: the point's daily mean less HB_HUBAVG's daily mean over the same hours | USD/MWh | 64,654 |
| `rtm_mean` | Real time: the day's mean hourly price at the point | USD/MWh | 64,654 |
| `rtm_spread_4h` | Real time: the mean of the day's four dearest hours less the mean of its four cheapest | USD/MWh | 64,654 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/node_basis_daily.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
