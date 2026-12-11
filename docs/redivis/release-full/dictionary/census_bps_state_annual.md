# `census_bps_state_annual`

One state's (or DC's) count or value of new housing authorized by building permits for one structure type in one year, the Census Bureau's estimates.

| | |
|---|---|
| Shape | series (census family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year at 00:00:00Z (freq P1Y). |
| Span | 2015-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 6,732 in the staged file; 6,732 in coverage.csv; 6,732 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T23:53:30Z to 2026-10-23T23:55:56Z (each row's retrieved_at); header: Retrieved: 20261024T002021Z (UTC) by warehouse/connectors/census_bps.py; the latest file retrieved 2026-10-23T23:55:56Z |
| Revisions | A snapshot, replaced whole by each run; vintage is each year's file's Last-Modified time. |
| Staged from | this machine's warehouse/output |
| Units | USD; count |
| Publishers | Census Bureau |
| Source | Census Bureau, Building Permits Survey: annual state files, https://www2.census.gov/econ/bps/State/ |
| License | may be public (the Census Bureau, see license_verdicts.csv; its name is not to imply endorsement). Cite the U.S. Census Bureau, Building Permits Survey. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/census_bps_state_annual.md |

## Cite

Census Bureau. Building Permits Survey: annual state files. Via the Energy Research Warehouse (ERW), table `census_bps_state_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: census_bps:<state postal code, lowercase>. Type: text. for example census_bps:ak, census_bps:al, census_bps:ar; 51 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 46062625000.0; 4073 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD, count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. for example US-AK, US-AL, US-AR; 51 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The state as the Bureau names it, not a pricing node. Type: text. for example Alabama, Alaska, Arizona; 51 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: census:bps_state_annual (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www2.census.gov/econ/bps/State/st2015a.txt, https://www2.census.gov/econ/bps/State/st2016a.txt, https://www2.census.gov/econ/bps/State/st2017a.txt, https://www2.census.gov/econ/bps/State/st2018a.txt, https://www2.census.gov/econ/bps/State/st2019a.txt, https://www2.census.gov/econ/bps/State/st2020a.txt, https://www2.census.gov/econ/bps/State/st2021a.txt, https://www2.census.gov/econ/bps/State/st2022a.txt, https://www2.census.gov/econ/bps/State/st2023a.txt, https://www2.census.gov/econ/bps/State/st2024a.txt, https://www2.census.gov/econ/bps/State/st2025a.txt (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T23:53:30Z, 2026-10-23T23:54:24Z, 2026-10-23T23:55:39Z, 2026-10-23T23:55:42Z, 2026-10-23T23:55:44Z, 2026-10-23T23:55:46Z, 2026-10-23T23:55:48Z, 2026-10-23T23:55:50Z, 2026-10-23T23:55:52Z, 2026-10-23T23:55:54Z, 2026-10-23T23:55:56Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The Last-Modified time of the year's file. Type: utc time. values: 2016-09-30T13:17:03Z, 2017-05-01T12:06:07Z, 2018-05-01T11:26:06Z, 2019-06-20T12:29:57Z, 2020-05-01T15:09:42Z, 2021-05-03T11:37:40Z, 2022-04-27T21:02:59Z, 2024-04-23T19:28:45Z, 2025-05-01T12:10:36Z, 2025-09-18T15:15:30Z, 2026-05-14T13:30:25Z (read 2026-11-20). |
| `x_fips` | The state's FIPS code | none | Type: integer. lowest 1, highest 56; 51 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_code` | The code the year's file gives the state (areas are matched by it) | none | Type: integer. lowest 1, highest 56; 51 distinct values (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `buildings_1_unit` | One-unit buildings authorized | count | 561 |
| `buildings_2_units` | Two-unit buildings authorized | count | 561 |
| `buildings_3_4_units` | Buildings of three or four units authorized | count | 561 |
| `buildings_5_plus_units` | Buildings of five or more units authorized | count | 561 |
| `units_1_unit` | Housing units authorized in one-unit buildings | count | 561 |
| `units_2_units` | Housing units authorized in two-unit buildings | count | 561 |
| `units_3_4_units` | Housing units authorized in buildings of three or four units | count | 561 |
| `units_5_plus_units` | Housing units authorized in buildings of five or more units | count | 561 |
| `value_1_unit` | Value of the one-unit buildings authorized, USD (the Bureau's thousands times 1,000) | USD | 561 |
| `value_2_units` | Value of the two-unit buildings authorized, USD (the Bureau's thousands times 1,000) | USD | 561 |
| `value_3_4_units` | Value of the buildings of three or four units authorized, USD (the Bureau's thousands times 1,000) | USD | 561 |
| `value_5_plus_units` | Value of the buildings of five or more units authorized, USD (the Bureau's thousands times 1,000) | USD | 561 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/census_bps_state_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
