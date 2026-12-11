# `interconnection_agreements_signed`

One interconnection request still in the queue (active or suspended) that has a signed interconnection agreement (study phase IA Executed, or an agreement date) and gives no operation date, from Berkeley Lab and GridTracker's Queued Up, 2026 edition (through 2025).

| | |
|---|---|
| Shape | entities (interconnection family; tier derived) |
| Keys | entity_id |
| Time | No time column; status_date is the agreement date where the file gives one. vintage is the edition, as text. |
| Span | 2026-10-02T09:16:25Z to 2026-10-02T09:16:25Z (snapshot) |
| Rows | 2,522 in the staged file; 2,522 in coverage.csv; 2,522 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-02T09:16:25Z to 2026-10-02T09:16:25Z (each row's retrieved_at); header: Retrieved: 20261023T015246Z (UTC), computed from the tables held; no request was made. |
| Revisions | Rebuilt whole from lbnl_interconnection_queue by each run of the builder; one edition. |
| Staged from | this machine's warehouse/output |
| Units | MW; degree |
| Publishers | Berkeley Lab |
| Source | Energy Research Warehouse (ERW), derived, Generation with a signed interconnection agreement, from Berkeley Lab's Queued Up file (docs/methods/interconnection_agreements.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/interconnection_agreements.md |
| License | CC BY 4.0 (Berkeley Lab: "The Queued Up data file is licensed CC BY 4.0"; attribute it to Lawrence Berkeley National Laboratory and GridTracker). The selection and sums are the ERW's arithmetic on it. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/interconnection_agreements.md |

## Cite

Energy Research Warehouse (ERW), derived. Generation with a signed interconnection agreement, from Berkeley Lab's Queued Up file (docs/methods/interconnection_agreements.md). Via the Energy Research Warehouse (ERW), table `interconnection_agreements_signed`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: The queue table's own entity_id (lbnl:<Berkeley Lab's entity>:<q_id>). Type: text. for example lbnl:AEC:GI-101, lbnl:AEC:GI-102, lbnl:AEC:GI-103; 2522 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: Always project. Type: text. values: project (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Type: text. for example 1, 1008, 11; 2428 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>; empty where the file gives no state. Type: text. for example US-AL, US-AR, US-AZ; 49 distinct values (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Here: The request's MW, as the queue table gives it. Unit: MW. Type: number. lowest -27.0, highest 4357.4; 1008 distinct values (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: Berkeley Lab's status: active or suspended. Type: text. values: active, suspended (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Here: The agreement date (ia_date) where given, else empty. Type: date. earliest 2002-06-10, latest 2025-12-31; 785 distinct values (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Type: text. for example AEC, AEP, AMEREN ILLINOIS; 133 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:interconnection_agreements (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://eta-publications.lbl.gov/sites/default/files/2026-05/lbnl_ix_queue_data_file_thru2025.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-02T09:16:25Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The edition as text ('2026 edition (through 2025)'), not a UTC time. Type: text. values: 2026 edition (through 2025) (read 2026-11-20). |
| `queue_id` | The request's queue identifier as Berkeley Lab's file gives it (q_id) | none | Type: text. for example 1, 1002, 1003; 2499 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: q_id. |
| `grid` | Berkeley Lab's region: the seven ISOs, West and Southeast (outside the ISOs) | none | Type: text. values: CAISO, ERCOT, ISO-NE, MISO, NYISO, PJM, SPP, Southeast, West (read 2026-11-20). An empty cell: never empty. The source's name: region. |
| `state` | The state as the file gives it, two-letter postal code | none | Type: text. for example AL, AR, AZ; 49 distinct values (read 2026-11-20). An empty cell: The file gives no state. |
| `county` | The county as the file gives it | none | Type: text. for example Acadia Parish, Accomack, Ada; 758 distinct values (read 2026-11-20). An empty cell: The file gives no county. |
| `utility` | The file's own utility field | none | Type: text. for example AEC, AEP, AMEREN ILLINOIS; 133 distinct values (read 2026-11-20). An empty cell: The file names no utility. |
| `transmission_provider` | The transmission provider whose queue holds the request (Berkeley Lab's entity field) | none | Type: text. for example AEC, APS, Avista; 37 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: entity. |
| `fuel` | Berkeley Lab's clean type of the request (Solar, Battery, Gas, Wind, Solar+Battery and the others) | none | Type: text. values: Battery, Coal, Diesel, Gas, Gas+Battery, Gas+Diesel, Gas+Oil, Geothermal, Hydro, Hydro+Battery, Nuclear, Offshore Wind, Oil, Other, Other Storage, Other+Battery, Solar, Solar+Battery, Solar+Gas+Battery, Solar+Geothermal, Solar+Other, Solar+Wind+Battery, Wind, Wind+Battery (read 2026-11-20). An empty cell: never empty. The source's name: type_clean. |
| `ia_date` | The date of the signed interconnection agreement | none | Type: date. earliest 2002-06-10, latest 2025-12-31; 785 distinct values (read 2026-11-20). An empty cell: The file gives no agreement date (the request is counted by its IA Executed phase). |
| `ia_phase` | The request's study phase as the file gives it (IA Executed meaning a signed agreement; other phases on rows counted by their agreement date) | none | Type: text. values: Cluster Study, Construction, Facility Study, IA Executed, IA Pending, In Progress (unknown study), Suspended, System Impact Study (read 2026-11-20). An empty cell: The file gives no phase. The source's name: IA_phase_clean. |
| `request_date` | The date the request entered the queue | none | Type: date. earliest 2001-02-06, latest 2025-11-05; 1003 distinct values (read 2026-11-20). An empty cell: The file gives no request date. The source's name: q_date. |
| `proposed_date` | The request's proposed operation date | none | Type: date. earliest 1990-12-03, latest 2036-12-31; 836 distinct values (read 2026-11-20). An empty cell: The file gives no proposed date. The source's name: prop_date. |
| `signed_by` | Which mark counts the request as signed: phase (study phase IA Executed), date (an agreement date) or phase+date (both) | none | Type: text. values: date, phase, phase+date (read 2026-11-20). An empty cell: never empty. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/interconnection_agreements_signed.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
