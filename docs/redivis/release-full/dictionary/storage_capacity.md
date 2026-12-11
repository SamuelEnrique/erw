# `storage_capacity`

One battery generator (EIA prime mover BA) of the US, operating, planned or retired, from the EIA-860M tables.

| | |
|---|---|
| Shape | entities (storage family; tier derived) |
| Keys | entity_id |
| Time | No time column; vintage is the month of the EIA-860M inventory read (YYYY-MM), and the table is that inventory as read on its retrieved_at. |
| Span | 2026-12-11T15:03:42Z to 2026-12-11T15:03:42Z (snapshot) |
| Rows | 1,658 in the staged file; 1,658 in coverage.csv; 1,658 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-11-25T15:07:37Z to 2026-11-25T15:07:37Z (each row's retrieved_at); header: Retrieved: 20261211T150342Z (UTC) by warehouse/derived/storage_capacity.py |
| Revisions | A snapshot, replaced whole by each run, so a unit EIA drops leaves the table. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| Units | MW; MWh; degree |
| Publishers | EIA |
| Source | Energy Research Warehouse (ERW), derived, Battery storage units from EIA-860M (docs/methods/storage.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/storage.md |
| License | public. A derived table inherits the most restrictive license of its inputs (Decision 23). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/storage.md |

## Cite

Energy Research Warehouse (ERW), derived. Battery storage units from EIA-860M (docs/methods/storage.md). Via the Energy Research Warehouse (ERW), table `storage_capacity`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: eia860:<plant id>:<generator id>. Type: text. for example eia860:10156:BESS1, eia860:1016:11, eia860:10444:LHC1; 1648 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Type: text. values: generator (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Type: text. for example 0 Hammond St CSG, 0 Middle, 1 Commercial; 1571 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. for example US-AK, US-AL, US-AR; 51 distinct values (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: number. lowest 17.963472, highest 66.837778; 1519 distinct values (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: number. lowest -162.5569, highest -65.9045; 1512 distinct values (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Here: EIA's nameplate MW. Unit: MW. Type: number. lowest 0.1, highest 1200.0; 344 distinct values (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Type: text. values: operating, planned, retired, under_construction (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Here: As carried from the EIA-860M tables; empty on every planned unit (484 rows). Type: date. earliest 2003-12-01, latest 2026-09-01; 139 distinct values (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Type: text. for example 0HAM WHAM8 Solar, LLC, 147 Williamsville Solar 1, LLC, 160TIH WHAM8 Solar, LLC; 958 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:storage_capacity (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/storage.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T14:50:25Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The EIA-860M inventory month (YYYY-MM), not a UTC time. Type: text. values: 2026-09 (read 2026-11-20). |
| `plant_id` | EIA's plant code | none | Type: integer. lowest 141, highest 70584; 1571 distinct values (read 2026-11-20). An empty cell: never empty. |
| `generator_id` | EIA's generator code within the plant | none | Type: text. for example 013A, 013B, 09170; 1296 distinct values (read 2026-11-20). An empty cell: Not given for one unit. |
| `state` | The plant's state, two-letter code | none | Type: text. for example AK, AL, AR; 51 distinct values (read 2026-11-20). An empty cell: never empty. |
| `county` | The plant's county as EIA writes it | none | Type: text. for example Ada, Adams, Addison; 456 distinct values (read 2026-11-20). An empty cell: Not given for one unit. |
| `balancing_authority` | The unit's balancing authority, EIA's code as written | none | Type: text. for example AVRN, AZPS, BANC; 43 distinct values (read 2026-11-20). An empty cell: EIA gives no balancing authority code for the unit. |
| `iso` | The ISO of the unit's balancing authority where it is one of the seven (CISO CAISO, ERCO ERCOT, ISNE ISO-NE, MISO, NYIS NYISO, PJM, SWPP SPP) | none | Type: text. values: CAISO, ERCOT, ISO-NE, MISO, NYISO, PJM, SPP (read 2026-11-20). An empty cell: The balancing authority is not one of the seven ISOs, or is not given. |
| `net_summer_mw` | EIA's net summer capacity of the unit | MW | Unit: MW. Type: number. lowest 0.1, highest 1200.0; 328 distinct values (read 2026-11-20). An empty cell: never empty. |
| `eia_status` | EIA's own status code of the unit (OP, SB, OS, OA, P, L, T, U, V, TS, RE) | none | Type: text. values: L, OA, OP, OS, P, RE, SB, T, TS, U, V (read 2026-11-20). An empty cell: never empty. |
| `operating_year` | EIA's operating year (operating and retired units) | none | Type: integer. values: 2003, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026 (read 2026-11-20). An empty cell: A planned unit. |
| `planned_year` | The year of EIA's planned operation date (planned units) | none | Type: integer. values: 2026, 2027, 2028, 2029, 2030, 2031 (read 2026-11-20). An empty cell: An operating or retired unit. |
| `retirement_date` | EIA's retirement date of the unit | none | Type: date. values: 2025-01-01, 2025-06-01, 2025-07-01, 2025-08-01, 2025-09-01, 2026-02-01 (read 2026-11-20). An empty cell: The unit is not retired. |
| `source_table` | The ERW table the row was read from (eia860m_operating_generators, eia860m_planned_generators or eia860m_retired_generators) | none | Type: text. values: eia860m_operating_generators, eia860m_planned_generators, eia860m_retired_generators (read 2026-11-20). An empty cell: never empty. |
| `input_source_url` | The address of the EIA-860M workbook the input table was read from | none | Type: text. values: https://www.eia.gov/electricity/data/eia860m/xls/september_generator2026.xlsx (read 2026-11-20). An empty cell: never empty. |
| `energy_capacity_mwh` | EIA's Nameplate Energy Capacity of the unit, never estimated from MW | MWh | Unit: MWh. Type: number. lowest 0.2, highest 2000.0; 316 distinct values (read 2026-11-20). An empty cell: A planned unit (EIA's Planned sheet has no energy column), or an operating unit EIA gives no energy for. The source's name: Nameplate Energy Capacity (MWh). |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/storage_capacity.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
