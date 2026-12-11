# `interchange_event_pairs`

One pair of balancing authorities, or of EIA's regions, over the window of one of the nine events of /events in one year (the event's own year or the same calendar dates in another year held), interchange summed over the window.

| | |
|---|---|
| Shape | series (interchange family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the window's first hour (midnight of its first day in Eastern time), x_window_end the hour after its last (midnight after its last day in Pacific time); freq PT1H, hourly data summed. |
| Span | 2018-08-01T04:00:00Z to 2026-08-31T04:00:00Z (PT1H) |
| Rows | 13,574 in the staged file; 13,574 in coverage.csv; 13,574 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | n/a to n/a (each row's retrieved_at); header: Retrieved: 20261211T190807Z (UTC) by warehouse/derived/interchange_pairs.py |
| Revisions | One build, rebuilt whole by each run of the builder; no vintage column. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | EIA |
| Source | Energy Research Warehouse (ERW), derived, Who trades with whom: interchange by pair of balancing authorities and of regions, partners, events (docs/methods/interchange_pairs.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/interchange_pairs.md |
| License | public (derived by the ERW from U.S. Energy Information Administration data, Form EIA-930). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/interchange_pairs.md |

## Cite

Energy Research Warehouse (ERW), derived. Who trades with whom: interchange by pair of balancing authorities and of regions, partners, events (docs/methods/interchange_pairs.md). Via the Energy Research Warehouse (ERW), table `interchange_event_pairs`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia930:<A>-<B>, A before B by code. Type: text. for example eia930:AEC-MISO, eia930:AEC-SOCO, eia930:AECI-MISO; 204 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2018-08-01T04:00:00Z, latest 2026-08-31T04:00:00Z; 75 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -216228202.5, highest 93783010.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:interchange_pairs (read 2026-11-20). |
| `x_level` | The level of the pair: ba for two balancing authorities, region for two of EIA's regions | none | Type: text. values: ba, region (read 2026-11-20). An empty cell: never empty. |
| `x_a` | A, the first party of the pair (the code that sorts first), EIA-930 code | none | Type: text. for example AEC, AECI, AESO; 73 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_b` | B, the second party of the pair, EIA-930 code | none | Type: text. for example BPAT, CENT, CHPD; 65 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_event` | The event of /events whose dates set the window (its dates in event_window.py) | none | Type: text. values: caiso_heat_2020, caiso_heat_2022, cold_2025, cold_2026, covid_2020, east_heat_2025, elliott_2022, ercot_heat_2023, uri_2021 (read 2026-11-20). An empty cell: never empty. |
| `x_year` | The year of the window | none | Type: integer. values: 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026 (read 2026-11-20). An empty cell: never empty. |
| `x_role` | event for the event's own window, other_year for the same calendar dates in another year | none | Type: text. values: event, other_year (read 2026-11-20). An empty cell: never empty. |
| `x_window_end` | The hour after the window's last hour, UTC | none | Type: utc time. earliest 2018-08-25T07:00:00Z, latest 2026-09-11T07:00:00Z; 75 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_basis` | What value is: mean (the mean of the two reports over the hours both reported), a or b (only that side reported) | none | Type: text. values: a, b, mean (read 2026-11-20). An empty cell: never empty. |
| `x_a_report_mwh` | The sum of A's reported hours, read as power from A to B | MWh | Unit: MWh. Type: integer. lowest -10739568, highest 190237466; more than 5000 distinct values (read 2026-11-20). An empty cell: A reported no hour of the window (x_basis b). |
| `x_b_report_mwh` | The sum of B's reported hours, turned to the direction from A to B | MWh | Unit: MWh. Type: integer. lowest -430973860, highest 11355054; more than 5000 distinct values (read 2026-11-20). An empty cell: B reported no hour of the window (x_basis a). |
| `x_gap_mwh` | Over the hours both reported, A's report less B's | MWh | Unit: MWh. Type: integer. lowest -18173777, highest 429491315; 3956 distinct values (read 2026-11-20). An empty cell: No hour of the window has both reports. |
| `x_hours_a` | The hours A reported | hour count | Unit: hour count. Type: integer. lowest 0, highest 2210; 107 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_hours_b` | The hours B reported | hour count | Unit: hour count. Type: integer. lowest 0, highest 2210; 126 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_hours_both` | The hours both reported | hour count | Unit: hour count. Type: integer. lowest 0, highest 2210; 163 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_direction` | a_to_b when value is above zero, b_to_a below, none at zero | none | Type: text. values: a_to_b, b_to_a, none (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `interchange_mwh` | Interchange from A to B summed over the window: the mean of the two sides' reports over the hours both reported, else the one side that reported (x_basis) | MWh | 13,574 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/interchange_event_pairs.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
