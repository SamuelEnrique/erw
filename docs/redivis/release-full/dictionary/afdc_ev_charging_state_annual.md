# `afdc_ev_charging_state_annual`

One state's count of public and private (non-residential) electric vehicle charging stations or ports, in total or by charging level, near the end of December of one year, 2014 to 2025, from AFDC's historical station counts.

| | |
|---|---|
| Shape | series (afdc family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year at 00:00:00Z; the count was taken near the end of that year's December; freq P1Y. |
| Span | 2014-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 3,060 in the staged file; 3,060 in coverage.csv; 3,060 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T00:01:46Z to 2026-10-24T00:01:46Z (each row's retrieved_at); header: Retrieved: 20261024T000246Z (UTC) by warehouse/connectors/afdc_ev_charging.py; the workbook retrieved 2026-10-24T00:01:46Z |
| Revisions | Rewritten whole by each run (a snapshot); vintage is the workbook's Last-Modified time. |
| Staged from | this machine's warehouse/output |
| Units | count |
| Publishers | U.S. Department of Energy (DOE) |
| Source | U.S. Department of Energy (DOE), Historical Alternative Fueling Station Counts (EV charging stations and ports by state), https://afdc.energy.gov/stations/states |
| License | public (DOE; cite "U.S. Department of Energy, Alternative Fuels Data Center, Station Locator"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/afdc_ev_charging_state_annual.md |

## Cite

U.S. Department of Energy (DOE). Historical Alternative Fueling Station Counts (EV charging stations and ports by state). Via the Energy Research Warehouse (ERW), table `afdc_ev_charging_state_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: afdc_ev:<state postal code, lower case>. Type: text. for example afdc_ev:ak, afdc_ev:al, afdc_ev:ar; 51 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2014-01-01T00:00:00Z, 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 74599.0; 1341 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>. Type: text. for example US-AK, US-AL, US-AR; 51 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The state's name, not a pricing node. Type: text. for example Alabama, Alaska, Arizona; 51 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: afdc:historical_station_counts (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://afdc.energy.gov/files/docs/historical-station-counts.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T00:01:46Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's Last-Modified time. Type: utc time. values: 2026-06-23T22:12:10Z (read 2026-11-20). |
| `x_counted_at` | AFDC's words for when the count was taken (near the end of December <year>) | none | Type: text. values: near the end of December 2014, near the end of December 2015, near the end of December 2016, near the end of December 2017, near the end of December 2018, near the end of December 2019, near the end of December 2020, near the end of December 2021, near the end of December 2022, near the end of December 2023, near the end of December 2024, near the end of December 2025 (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `ev_dcfast_ports` | DC fast charging ports, count | count | 612 |
| `ev_level1_ports` | Level 1 charging ports, count | count | 612 |
| `ev_level2_ports` | Level 2 charging ports, count | count | 612 |
| `ev_ports` | EV charging ports in the state, count (from 2021 an outlet is a port; before, a connector) | count | 612 |
| `ev_stations` | EV charging stations in the state, count | count | 612 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/afdc_ev_charging_state_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
