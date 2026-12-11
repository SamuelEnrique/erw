# `interconnection_durations`

One interconnection request that reached operation and gives both a request date and an operation date, with the months between them, from Berkeley Lab's Queued Up file (2026 edition, through 2025).

| | |
|---|---|
| Shape | entities (interconnection family; tier derived) |
| Keys | entity_id |
| Time | No time column; status_date is the operation date. vintage is the edition ('2026 edition (through 2025)'). |
| Span | 2026-10-02T09:16:25Z to 2026-10-02T09:16:25Z (snapshot) |
| Rows | 3,098 in the staged file; 3,098 in coverage.csv; 3,098 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-02T09:16:25Z to 2026-10-02T09:16:25Z (each row's retrieved_at); header: Retrieved: 20261022T094656Z (UTC), computed from the tables held; no request was made. |
| Revisions | Rewritten whole by each run of the builder (warehouse/derived/interconnection_durations.py) from lbnl_interconnection_queue, one edition. |
| Staged from | this machine's warehouse/output |
| Units | MW; degree; month |
| Publishers | Berkeley Lab |
| Source | Energy Research Warehouse (ERW), derived, Interconnection request to operation, completed projects, from Berkeley Lab's Queued Up file (docs/methods/interconnection_durations.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/interconnection_durations.md |
| License | CC BY 4.0 (Berkeley Lab: "The Queued Up data file is licensed CC BY 4.0"; attribute it to Lawrence Berkeley National Laboratory and GridTracker). The durations are the ERW's arithmetic on it. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/interconnection_durations.md |

## Cite

Energy Research Warehouse (ERW), derived. Interconnection request to operation, completed projects, from Berkeley Lab's Queued Up file (docs/methods/interconnection_durations.md). Via the Energy Research Warehouse (ERW), table `interconnection_durations`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: The queue table's (lbnl_interconnection_queue's) own entity_id. Type: text. for example lbnl:Avista:17, lbnl:Avista:45, lbnl:CAISO:1003A; 3098 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: Always project. Type: text. values: project (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Type: text. for example 1, 10230, 105; 2839 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. for example US-AL, US-AR, US-AZ; 43 distinct values (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Unit: MW. Type: number. lowest -15.0, highest 3576.0; 925 distinct values (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: Always operating. Type: text. values: operating (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Here: The operation date. Type: date. earliest 1999-06-30, latest 2025-12-31; 1734 distinct values (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Type: text. for example AEC, AEP, AMEREN ILLINOIS; 95 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:interconnection_durations (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://eta-publications.lbl.gov/sites/default/files/2026-05/lbnl_ix_queue_data_file_thru2025.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-02T09:16:25Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The Queued Up edition, as text. Type: text. values: 2026 edition (through 2025) (read 2026-11-20). |
| `queue_id` | The request's queue identifier as Berkeley Lab's file gives it | none | Type: text. for example 0160A, 0201A, 0201B; 2964 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: q_id. |
| `grid` | Berkeley Lab's region: the seven ISOs, West and Southeast | none | Type: text. values: CAISO, ERCOT, MISO, NYISO, PJM, SPP, Southeast, West (read 2026-11-20). An empty cell: never empty. The source's name: region. |
| `state` | The state as the file gives it | none | Type: text. for example AL, AR, AZ; 43 distinct values (read 2026-11-20). An empty cell: The file gives no state. The source's name: state. |
| `county` | The county as the file gives it | none | Type: text. for example Accomack, Ada, Adair; 714 distinct values (read 2026-11-20). An empty cell: The file gives no county. The source's name: county. |
| `utility` | The file's own utility field | none | Type: text. for example AEC, AEP, AMEREN ILLINOIS; 95 distinct values (read 2026-11-20). An empty cell: The file names no utility. The source's name: utility. |
| `transmission_provider` | The transmission provider: Berkeley Lab's entity field | none | Type: text. values: Avista, CAISO, CSU, Duke, ERCOT, FPL, IP, LADWP, LGE-KU, MISO, MPC, NWMT, NYISO, OUC, PJM, PSE, SOCO, SPP, SRP, SRP_ANPP, SRP_PV-PC, TEC, TSGT (read 2026-11-20). An empty cell: never empty. The source's name: entity. |
| `fuel` | Berkeley Lab's clean type of the request (Solar, Battery, Gas, Wind, Solar+Battery and the others) | none | Type: text. values: Battery, Coal, Diesel, Gas, Gas+Battery, Gas+Oil, Geothermal, Geothermal+Other, Hydro, Nuclear, Offshore Wind, Oil, Other, Other Storage, Solar, Solar+Battery, Solar+Gas, Wind, Wind+Battery (read 2026-11-20). An empty cell: never empty. The source's name: type_clean. |
| `request_date` | The date the request entered the queue | none | Type: date. earliest 1997-04-01, latest 2025-06-06; 1771 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: q_date. |
| `operation_date` | The date the project began operating | none | Type: date. earliest 1999-06-30, latest 2025-12-31; 1734 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: on_date. |
| `months_to_operation` | Days from request_date to operation_date divided by 30.4375 (the mean month), one decimal | month | Unit: month. Type: number. lowest 0.0, highest 217.8; 1009 distinct values (read 2026-11-20). An empty cell: never empty. |
| `request_year` | The year of request_date | none | Type: integer. lowest 1997, highest 2025; 29 distinct values (read 2026-11-20). An empty cell: never empty. |
| `operation_year` | The year of operation_date | none | Type: integer. lowest 1999, highest 2025; 27 distinct values (read 2026-11-20). An empty cell: never empty. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/interconnection_durations.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
