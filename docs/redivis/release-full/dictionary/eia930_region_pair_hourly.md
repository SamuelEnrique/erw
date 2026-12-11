# `eia930_region_pair_hourly`

One pair of EIA's regions with a tie and one hour, the interchange between them with each region's report summed from its balancing authorities' reports, July 2018 on.

| | |
|---|---|
| Shape | series (eia930 family; tier derived) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the hour's start, UTC. |
| Span | 2018-07-01T04:00:00Z to 2026-12-10T07:00:00Z (PT1H) |
| Rows | 1,834,509 in the staged file; 1,830,934 in coverage.csv; 1,834,509 in the Redivis draft |
| Checked | draft = file; file 1,834,509 rows against coverage 1,830,934 (coverage's run 2026-12-05T19:13:40Z, to 2026-12-04T07:00:00Z; the file's run 2026-12-11T18:43:54Z, to 2026-12-10T07:00:00Z): the file is from a later run on this machine, not yet recorded in coverage on main |
| Read from the source | n/a to n/a (each row's retrieved_at); header: Retrieved: 20261211T184354Z (UTC) by warehouse/connectors/eia930_ba_interchange_hourly.py |
| Revisions | Rebuilt whole by each run from the newest saved copies of EIA's six-month INTERCHANGE files; no vintage column, x_file names each row's file. |
| Staged from | this machine's warehouse/output |
| Units | MW |
| Publishers | EIA |
| Source | Energy Research Warehouse (from U.S. Energy Information Administration data), EIA-930 interchange summed by region pair, https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia930_region_hourly.md |
| License | public (derived by the ERW from U.S. Energy Information Administration data). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia930_region_hourly.md |

## Cite

Energy Research Warehouse (from U.S. Energy Information Administration data). EIA-930 interchange summed by region pair. Via the Energy Research Warehouse (ERW), table `eia930_region_pair_hourly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia930:<first region>-<second region>, first before second by EIA's code. Type: text. values: eia930:CAL-MEX, eia930:CAL-NW, eia930:CAL-SW, eia930:CAN-CENT, eia930:CAN-MIDW, eia930:CAN-NE, eia930:CAN-NW, eia930:CAN-NY, eia930:CAR-MIDA, eia930:CAR-SE, eia930:CAR-TEN, eia930:CENT-MIDW, eia930:CENT-NW, eia930:CENT-SW, eia930:CENT-TEX, eia930:FLA-SE, eia930:MEX-TEX, eia930:MIDA-MIDW, eia930:MIDA-NY, eia930:MIDA-TEN, eia930:MIDW-SE, eia930:MIDW-TEN, eia930:NE-NY, eia930:NW-SW, eia930:SE-TEN (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2018-07-01T04:00:00Z, latest 2026-11-18T07:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: integer. lowest -5378863, highest 57499; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:eia930_ba_interchange_hourly (read 2026-11-20). |
| `x_first` | The first region of the pair, EIA's code | none | Type: text. values: CAL, CAN, CAR, CENT, FLA, MEX, MIDA, MIDW, NE, NW, SE (read 2026-11-20). An empty cell: never empty. |
| `x_second` | The second region of the pair, EIA's code | none | Type: text. values: CENT, MEX, MIDA, MIDW, NE, NW, NY, SE, SW, TEN, TEX (read 2026-11-20). An empty cell: never empty. |
| `x_basis` | Which side value is: first (the first region's report) or second (the second's, where the first is not held) | none | Type: text. values: first, second (read 2026-11-20). An empty cell: never empty. |
| `x_first_report` | The sum of every report a balancing authority of the first region filed about one of the second, as power from the first to the second | MW | Unit: MW. Type: integer. lowest -5378863, highest 33212; more than 5000 distinct values (read 2026-11-20). An empty cell: Not every tie appearing in the hour has the first side's value. |
| `x_second_report` | The sum of every report an authority of the second region filed about one of the first, its sign turned | MW | Unit: MW. Type: integer. lowest -32500, highest 57499; more than 5000 distinct values (read 2026-11-20). An empty cell: Not every tie appearing in the hour has the second side's value. |
| `x_gap` | The first side less the second, where both are held | MW | Unit: MW. Type: integer. lowest -5380057, highest 34160; more than 5000 distinct values (read 2026-11-20). An empty cell: One side is not held. |
| `x_ties` | How many ties between the two regions appear in the hour | count | Unit: count. Type: integer. values: 1, 10, 12, 2, 3, 4, 6, 7, 8, 9 (read 2026-11-20). An empty cell: never empty. |
| `x_file` | The six-month INTERCHANGE file the row was read from (<year>_<Jan_Jun or Jul_Dec>) | none | Type: text. values: 2018_Jul_Dec, 2019_Jan_Jun, 2019_Jul_Dec, 2020_Jan_Jun, 2020_Jul_Dec, 2021_Jan_Jun, 2021_Jul_Dec, 2022_Jan_Jun, 2022_Jul_Dec, 2023_Jan_Jun, 2023_Jul_Dec, 2024_Jan_Jun, 2024_Jul_Dec, 2025_Jan_Jun, 2025_Jul_Dec, 2026_Jan_Jun, 2026_Jul_Dec (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `interchange_mw` | Power sent from the first region to the second: the first side's report where held, else the second's (x_basis) | MW | 1,834,509 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia930_region_pair_hourly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
