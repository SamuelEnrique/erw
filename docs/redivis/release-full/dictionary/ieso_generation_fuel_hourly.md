# `ieso_generation_fuel_hourly`

Ontario's generation from one fuel (or the IESO's control actions line) in one hour, from the IESO's Generator Output by Fuel Type Hourly Report.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the hour's start in UTC (the IESO's hour ending in Eastern Standard Time, all year); freq PT1H. |
| Span | 2020-01-01T05:00:00Z to 2026-10-23T04:00:00Z (PT1H) |
| Rows | 371,781 in the staged file; 371,781 in coverage.csv; 371,781 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T01:57:52Z to 2026-10-24T01:58:57Z (each row's retrieved_at); header: Retrieved: 20261024T020132Z (UTC) by warehouse/connectors/ieso_genfuel.py; one file a year |
| Revisions | Rewritten whole as one snapshot by each run from the IESO's yearly files; vintage is each file's CreatedAt in UTC. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Independent Electricity System Operator (IESO), Ontario |
| Source | Independent Electricity System Operator (IESO), Ontario, Generator Output by Fuel Type Hourly Report, https://reports-public.ieso.ca/public/GenOutputbyFuelHourly/ |
| License | the IESO's Terms of Use, a licence to use and reproduce with its notice: Copyright © 2004-2022 Independent Electricity System Operator, all rights reserved. This information is subject to the Terms of Use set out in the IESO's website (www.ieso.ca). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ieso_generation_fuel_hourly.md |

## Cite

Independent Electricity System Operator (IESO), Ontario. Generator Output by Fuel Type Hourly Report. Via the Energy Research Warehouse (ERW), table `ieso_generation_fuel_hourly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ieso:ontario on every row. Type: text. values: ieso:ontario (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2020-01-01T05:00:00Z, latest 2026-10-23T04:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 12208.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: CA-ON on every row. Type: text. values: CA-ON (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The fuel as the IESO names it, not a pricing node. Type: text. values: BIOFUEL, CONTROL ACTIONS, GAS, HYDRO, NUCLEAR, OTHER, SOLAR, WIND (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: ieso:gen_output_by_fuel_hourly (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://reports-public.ieso.ca/public/GenOutputbyFuelHourly/PUB_GenOutputbyFuelHourly_2020.xml, https://reports-public.ieso.ca/public/GenOutputbyFuelHourly/PUB_GenOutputbyFuelHourly_2021.xml, https://reports-public.ieso.ca/public/GenOutputbyFuelHourly/PUB_GenOutputbyFuelHourly_2022.xml, https://reports-public.ieso.ca/public/GenOutputbyFuelHourly/PUB_GenOutputbyFuelHourly_2023.xml, https://reports-public.ieso.ca/public/GenOutputbyFuelHourly/PUB_GenOutputbyFuelHourly_2024.xml, https://reports-public.ieso.ca/public/GenOutputbyFuelHourly/PUB_GenOutputbyFuelHourly_2025.xml, https://reports-public.ieso.ca/public/GenOutputbyFuelHourly/PUB_GenOutputbyFuelHourly_2026.xml (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T01:57:52Z, 2026-10-24T01:58:04Z, 2026-10-24T01:58:15Z, 2026-10-24T01:58:25Z, 2026-10-24T01:58:36Z, 2026-10-24T01:58:47Z, 2026-10-24T01:58:57Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The year's file's CreatedAt (UTC). Type: utc time. values: 2021-01-01T11:50:49Z, 2022-01-01T11:50:44Z, 2023-01-01T11:50:41Z, 2024-01-01T11:50:48Z, 2025-01-01T11:50:47Z, 2026-01-01T11:50:43Z, 2026-10-23T11:50:49Z (read 2026-11-20). |
| `x_quality` | The report's OutputQuality for the value, as published: 0 when no generator behind it had a telemetry issue; below 0 when the value contains data from generators with telemetry issues (the IESO's help file for the report says such values are sh [...] | none | Type: integer. values: -1, -12, -2, -3, -30, -4, -5, -6, -7, -8, 0 (read 2026-11-20). An empty cell: never empty. The source's name: OutputQuality. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `control_actions` | The IESO's CONTROL ACTIONS line in the hour | MWh | 15 |
| `generation_biofuel` | Biofuel generation in the hour | MWh | 59,688 |
| `generation_gas` | Gas generation in the hour | MWh | 59,688 |
| `generation_hydro` | Hydro generation in the hour | MWh | 59,688 |
| `generation_nuclear` | Nuclear generation in the hour (the report's Output) | MWh | 59,688 |
| `generation_other` | Other generation in the hour | MWh | 13,638 |
| `generation_solar` | Solar generation in the hour | MWh | 59,688 |
| `generation_wind` | Wind generation in the hour | MWh | 59,688 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ieso_generation_fuel_hourly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
