# `eia930_ba_interchange_hourly_2019`

One balancing authority's report of its interchange with one directly connected neighbour in one hour of 2019 (UTC), from EIA's six-month files; the neighbour's own report is its own row.

| | |
|---|---|
| Shape | series (eia930 family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the hour's start (the file's UTC Time at End of Hour minus one hour); this table holds the hours of 2019, UTC. |
| Span | 2019-01-01T00:00:00Z to 2019-12-31T23:00:00Z (PT1H) |
| Rows | 2,649,713 in the staged file; 2,649,713 in coverage.csv; 2,649,713 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | n/a to n/a (each row's retrieved_at); header: Retrieved: 20261211T184354Z (UTC) by warehouse/connectors/eia930_ba_interchange_hourly.py |
| Revisions | Rebuilt whole by each run from the newest saved copies of EIA's six-month INTERCHANGE files, which EIA rewrites as authorities revise; no vintage column, x_file names each row's file. |
| Staged from | this machine's warehouse/output |
| Units | MW |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), EIA-930 six-month files (Hourly Electric Grid Monitor), https://www.eia.gov/electricity/gridmonitor/about |
| License | public (U.S. Energy Information Administration). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia930_region_hourly.md |

## Cite

U.S. Energy Information Administration (EIA). EIA-930 six-month files (Hourly Electric Grid Monitor). Via the Energy Research Warehouse (ERW), table `eia930_ba_interchange_hourly_2019`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia930:<reporting BA>-<neighbour>. Type: text. for example eia930:AEC-MISO, eia930:AEC-SOCO, eia930:AECI-MISO; 308 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2019-01-01T00:00:00Z, latest 2019-12-31T23:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: integer. lowest -105406, highest 3295697; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:gridmonitor/sixMonthFiles (read 2026-11-20). |
| `ba` | The balancing authority (the grid operator of an area) in EIA's code, lowercase (ciso, erco, us48) | none | Here: The reporting balancing authority, lowercase. Type: text. for example aec, aeci, ava; 65 distinct values (read 2026-11-20). |
| `x_diba` | The neighbour: EIA's Directly Interconnected Balancing Authority, its code | none | Type: text. for example AEC, AECI, AESO; 73 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Directly Interconnected Balancing Authority. |
| `x_region` | EIA's region the file names for the reporting authority | none | Type: text. values: CAL, CAR, CENT, FLA, MIDA, MIDW, NE, NW, NY, SE, SW, TEN, TEX (read 2026-11-20). An empty cell: never empty. The source's name: Region. |
| `x_diba_region` | EIA's region (or CAN, MEX for a neighbour abroad) the file names for the neighbour | none | Type: text. values: CAL, CAN, CAR, CENT, FLA, MEX, MIDA, MIDW, NE, NW, NY, SE, SW, TEN, TEX (read 2026-11-20). An empty cell: never empty. The source's name: DIBA_Region. |
| `x_file` | The six-month INTERCHANGE file the row was read from (<year>_<Jan_Jun or Jul_Dec>); the header gives each file's address | none | Type: text. values: 2018_Jul_Dec, 2019_Jan_Jun, 2019_Jul_Dec (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `interchange_mw` | Interchange with the neighbour as the reporting authority filed it: positive when it sends power to the neighbour (EIA's Interchange (MW)) | MW | 2,649,713 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia930_ba_interchange_hourly_2019.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
