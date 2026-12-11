# `ercot_cdr_reserve_margins`

One line of the Seasonal Summary of ERCOT's Capacity, Demand and Reserves report (CDR) for one season at its peak load hour or its peak net load hour.

| | |
|---|---|
| Shape | series (ercot family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the season's first day at 00:00:00Z (spring 1 March, summer 1 June, fall 1 September, winter 1 December of its first year). |
| Span | 2026-03-01T00:00:00Z to 2030-12-01T00:00:00Z (P3M) |
| Rows | 1,600 in the staged file; 1,600 in coverage.csv; 1,600 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T01:40:30Z to 2026-10-23T01:40:30Z (each row's retrieved_at); header: Retrieved: 20261023T014045Z (UTC) by warehouse/connectors/ercot_cdr.py |
| Revisions | A snapshot replaced whole by each run with the newest report ERCOT's page links; vintage is the report's posting date. |
| Staged from | this machine's warehouse/output |
| Units | MW; pct |
| Publishers | ERCOT |
| Source | Electric Reliability Council of Texas (ERCOT), Capacity, Demand and Reserves Report, https://www.ercot.com/gridinfo/resource |
| License | public (ERCOT, licenses.md #2; cite "ERCOT, Capacity, Demand and Reserves Report"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_cdr_reserve_margins.md |

## Cite

Electric Reliability Council of Texas (ERCOT). Capacity, Demand and Reserves Report. Via the Energy Research Warehouse (ERW), table `ercot_cdr_reserve_margins`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ercot_cdr:<season>:<peak_load / peak_net_load>: each season at ERCOT's peak load hour and at its peak net load hour. Type: text. values: ercot_cdr:fall:peak_load, ercot_cdr:fall:peak_net_load, ercot_cdr:spring:peak_load, ercot_cdr:spring:peak_net_load, ercot_cdr:summer:peak_load, ercot_cdr:summer:peak_net_load, ercot_cdr:winter:peak_load, ercot_cdr:winter:peak_net_load (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2026-03-01T00:00:00Z, 2026-06-01T00:00:00Z, 2026-09-01T00:00:00Z, 2026-12-01T00:00:00Z, 2027-03-01T00:00:00Z, 2027-06-01T00:00:00Z, 2027-09-01T00:00:00Z, 2027-12-01T00:00:00Z, 2028-03-01T00:00:00Z, 2028-06-01T00:00:00Z, 2028-09-01T00:00:00Z, 2028-12-01T00:00:00Z, 2029-03-01T00:00:00Z, 2029-06-01T00:00:00Z, 2029-09-01T00:00:00Z, 2029-12-01T00:00:00Z, 2030-03-01T00:00:00Z, 2030-06-01T00:00:00Z, 2030-09-01T00:00:00Z, 2030-12-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -3693.245562235888, highest 141703.70549374598; 608 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P3M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: ercot in every row. Type: text. values: ercot (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: ERCOT's season and hour as printed (Summer 2026, peak load hour 17), not a price node. Type: text. for example Fall 2026, peak load hour 17, Fall 2026, peak net load hour 20, Fall 2027, peak load hour 17; 40 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: ercot:cdr (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.ercot.com/files/docs/2025/12/19/CapacityDemandandReservesReport_December2025.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T01:40:30Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The report's posting date at 00:00:00Z (from its address). Type: utc time. values: 2025-12-19T00:00:00Z (read 2026-11-20). |
| `x_hour` | The hour ending ERCOT names for the season's peak load or peak net load | none | Type: integer. values: 17, 19, 20, 21, 8 (read 2026-11-20). An empty cell: never empty. |
| `x_report` | The file name of the CDR report | none | Type: text. values: CapacityDemandandReservesReport_December2025.xlsx (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `dc_ties` | Non-Synchronous Ties (ERCOT's DC ties), MW | MW | 40 |
| `energy_efficiency_savings` | Energy Efficiency Program Savings, MW | MW | 40 |
| `firm_peak_load` | Firm Peak Load: the load forecast after the adjustments, MW | MW | 40 |
| `less_controllable_load` | Less: Controllable Load Resources not included elsewhere, MW | MW | 40 |
| `less_emergency_response_service` | Less: Emergency Response Service, MW | MW | 40 |
| `less_load_resources_ecrs` | Less: Load Resources providing ERCOT Contingency Reserve Service, MW | MW | 40 |
| `less_load_resources_nonspin` | Less: Load Resources providing Non-Spinning Reserves, MW | MW | 40 |
| `less_load_resources_rrs` | Less: Load Resources providing Responsive Reserves, MW | MW | 40 |
| `less_rooftop_pv` | Less: Incremental Rooftop PV (rooftop solar), MW | MW | 40 |
| `less_tdsp_load_management` | Less: TDSP Standard Offer load management programs, MW | MW | 40 |
| `less_voltage_reduction` | Less: Distribution Voltage Reduction, MW | MW | 40 |
| `operational_coastal_wind` | Operational capacity: Coastal Wind, counted at ERCOT's ELCC, MW | MW | 40 |
| `operational_far_west_solar` | Operational capacity: Far West Solar, counted at ERCOT's ELCC, MW | MW | 40 |
| `operational_hydro` | Operational capacity: Hydroelectric, MW | MW | 40 |
| `operational_less_switchable_unavailable` | Operational capacity: less Switchable Capacity Unavailable to ERCOT, MW | MW | 40 |
| `operational_mothballed` | Operational capacity: Available Mothballed, MW | MW | 40 |
| `operational_other_solar` | Operational capacity: Other Solar, counted at ERCOT's ELCC, MW | MW | 40 |
| `operational_other_wind` | Operational capacity: Other Wind, counted at ERCOT's ELCC, MW | MW | 40 |
| `operational_panhandle_wind` | Operational capacity: Panhandle Wind, counted at ERCOT's ELCC, MW | MW | 40 |
| `operational_pending_retirement` | Operational capacity: Capacity Pending Retirement, MW | MW | 40 |
| `operational_private_use_networks` | Operational capacity: Private Use Networks, MW | MW | 40 |
| `operational_rmr` | Operational capacity: RMR Capacity, MW | MW | 40 |
| `operational_storage` | Operational capacity: Energy Storage, counted at ERCOT's ELCC, MW | MW | 40 |
| `operational_switchable` | Operational capacity: Switchable Capacity, MW | MW | 40 |
| `operational_thermal` | Operational capacity: Installed Seasonal-rated Thermal, MW | MW | 40 |
| `operational_total` | Operational Generation Capacity, Total, MW | MW | 40 |
| `operational_west_solar` | Operational capacity: West Solar, counted at ERCOT's ELCC, MW | MW | 40 |
| `planned_coastal_wind` | Planned resource additions: Coastal Wind, counted at ERCOT's ELCC, MW | MW | 40 |
| `planned_far_west_solar` | Planned resource additions: Far West Solar, counted at ERCOT's ELCC, MW | MW | 40 |
| `planned_other_solar` | Planned resource additions: Other Solar, counted at ERCOT's ELCC, MW | MW | 40 |
| `planned_other_wind` | Planned resource additions: Other Wind, counted at ERCOT's ELCC, MW | MW | 40 |
| `planned_panhandle_wind` | Planned resource additions: Panhandle Wind, counted at ERCOT's ELCC, MW | MW | 40 |
| `planned_storage` | Planned resource additions: Energy Storage, counted at ERCOT's ELCC, MW | MW | 40 |
| `planned_thermal` | Planned resource additions: Thermal Resources, MW | MW | 40 |
| `planned_total` | Planned Generation Capacity Total, MW | MW | 40 |
| `planned_unconfirmed_retirements` | Unconfirmed Planned Retirements, MW | MW | 40 |
| `planned_west_solar` | Planned resource additions: West Solar, counted at ERCOT's ELCC, MW | MW | 40 |
| `reserve_margin` | ERCOT's reserve margin: total capacity less firm peak load, over firm peak load, times 100 (pct) | pct | 40 |
| `total_capacity` | Total Capacity, MW | MW | 40 |
| `total_seasonal_load` | Total Seasonal Load: ERCOT's load forecast for the season, MW | MW | 40 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ercot_cdr_reserve_margins.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
