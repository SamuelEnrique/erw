# `lbnl_interconnection_queue`

One interconnection request (a project's request to connect to the grid) in Berkeley Lab and GridTracker's Queued Up data file, 2026 edition, requests through the end of 2025, across the seven ISOs and the West and Southeast outside them.

| | |
|---|---|
| Shape | entities (lbnl family; tier source) |
| Keys | entity_id |
| Time | No time column; status_date is the online date (operating), the withdrawal date (withdrawn) or the request date; vintage is the edition ('2026 edition (through 2025)'). |
| Span | 2026-10-02T09:16:25Z to 2026-10-02T09:16:25Z (snapshot) |
| Rows | 38,201 in the staged file; 38,201 in coverage.csv; 38,201 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-02T09:16:25Z to 2026-10-02T09:16:25Z (each row's retrieved_at); header: Retrieved: 2026-10-02T09:16:25Z (UTC) from https://eta-publications.lbl.gov/sites/default/files/2026-05/lbnl_ix_queue_data_file_thru2025.xlsx (Last-Modified Thu, 07 May 2026 18:07:07 GMT); written by warehouse/connectors/lbnl_queues.py, run 20261002T091835Z |
| Revisions | A snapshot of one edition; a run replaces the table. Rebuilt from the ERW archive in session 305. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261004T023527Z-local (2026-10-04T02:35:27Z) |
| Units | MW; degree |
| Publishers | Berkeley Lab |
| Source | Lawrence Berkeley National Laboratory and GridTracker, Queued Up: 2026 Edition, data file (requests through 2025), https://eta-publications.lbl.gov/publications/queued-2026-edition-characteristics |
| License | CC BY 4.0 (Berkeley Lab: "The Queued Up data file is licensed CC BY 4.0... You may use, share, or adapt the dataset as long as you attribute it to Lawrence Berkeley National Laboratory and GridTracker.") Copyright (c) 2026, The Regents of the University of California, through Lawrence Berkeley National Laboratory & GridTracker. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/lbnl_interconnection_queue.md |

## Cite

Lawrence Berkeley National Laboratory and GridTracker. Queued Up: 2026 Edition, data file (requests through 2025). Via the Energy Research Warehouse (ERW), table `lbnl_interconnection_queue`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: lbnl:<Berkeley Lab's entity>:<q_id>; a repeated pair takes its row number after a colon. Type: text. for example lbnl:AEC:GI-100, lbnl:AEC:GI-101, lbnl:AEC:GI-102; more than 5000 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: Always project. Type: text. values: project (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Here: The project name, else the q_id. Type: text. for example (Offshore wind Increase (Q700 +Q1154), (SolarReserve), 0; more than 5000 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>; empty where the file gives no state. Type: text. for example US-AL, US-AR, US-AZ; 52 distinct values (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Here: mw_1 + mw_2 + mw_3, as Berkeley Lab adds them for a hybrid; 16 rows negative as the file gives them. Unit: MW. Type: number. lowest -75.0, highest 16875.0; more than 5000 distinct values (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: From q_status: active, withdrawn, suspended, operational written operating; empty for unknown. Type: text. values: active, operating, suspended, withdrawn (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Here: on_date for operating, wd_date for withdrawn, else q_date. Type: date. earliest 1982-06-30, latest 2026-01-16; more than 5000 distinct values (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Here: The utility. Type: text. for example ABB Equity Ventures Inc, AEC, AECC; 386 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: lbnl:queued_up (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://eta-publications.lbl.gov/sites/default/files/2026-05/lbnl_ix_queue_data_file_thru2025.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-02T09:16:25Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The edition, as text. Type: text. values: 2026 edition (through 2025) (read 2026-11-20). |
| `q_id` | The request's queue identifier as Berkeley Lab's file gives it (9 are dates as Excel turned them) | none | Type: text. for example 0, 0089A, 0089B; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. |
| `q_status` | Berkeley Lab's status of the request: active, suspended, operational, withdrawn or unknown | none | Type: text. values: active, operational, suspended, unknown, withdrawn (read 2026-11-20). An empty cell: never empty. |
| `q_date` | The date the request entered the queue | none | Type: date. earliest 1995-11-08, latest 2025-12-24; more than 5000 distinct values (read 2026-11-20). An empty cell: The file gives no request date. |
| `prop_date` | The proposed operation date of the request | none | Type: date. earliest 1980-12-31, latest 2057-09-01; 3723 distinct values (read 2026-11-20). An empty cell: The file gives no proposed date. |
| `on_date` | The date the project began operating (its online date) | none | Type: date. earliest 1982-06-30, latest 2025-12-31; 1891 distinct values (read 2026-11-20). An empty cell: Not operating, or no online date given. |
| `wd_date` | The date the request was withdrawn | none | Type: date. earliest 1999-06-26, latest 2026-01-16; 4119 distinct values (read 2026-11-20). An empty cell: Not withdrawn, or no withdrawal date given. |
| `ia_date` | The date of the signed interconnection agreement | none | Type: date. earliest 1999-08-25, latest 2025-12-31; 2741 distinct values (read 2026-11-20). An empty cell: The file gives no agreement date. |
| `ia_phase` | The study phase of the request (Feasibility Study, System Impact Study, Facility Study, IA Executed meaning a signed agreement, and the others) | none | Type: text. values: Cluster Study, Construction, Facility Study, Feasibility Study, IA Executed, IA Pending, In Progress (unknown study), Not Started, Suspended, System Impact Study, Withdrawn (read 2026-11-20). An empty cell: The file gives no phase. The source's name: IA_phase_clean. |
| `region` | Berkeley Lab's region: the seven ISOs, West and Southeast (outside the ISOs) | none | Type: text. values: CAISO, ERCOT, ISO-NE, MISO, NYISO, PJM, SPP, Southeast, West (read 2026-11-20). An empty cell: never empty. |
| `lbnl_entity` | The transmission provider whose queue holds the request: Berkeley Lab's entity field | none | Type: text. for example AEC, APS, Avista; 57 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: entity. |
| `utility` | The file's own utility field | none | Type: text. for example ABB Equity Ventures Inc, AEC, AECC; 386 distinct values (read 2026-11-20). An empty cell: The file names no utility. |
| `state` | The state as the file gives it | none | Type: text. for example AL, AR, AZ; 52 distinct values (read 2026-11-20). An empty cell: The file gives no state. |
| `county` | The county as the file gives it | none | Type: text. for example Abbeville, Acadia Parish, Accomack; 1673 distinct values (read 2026-11-20). An empty cell: The file gives no county. |
| `fips_code` | The FIPS code the file gives, which places the request with its state and county (filled values end in '.0' on the data machine) | none | Type: number. lowest 1001.0, highest 3610136003.0; 2637 distinct values (read 2026-11-20). An empty cell: The file gives no code. |
| `poi_name` | The point of interconnection's name: may be a substation name or a transmission line tap | none | Type: text. for example "18CAMPBELLW‚Äù, ‚Äú18CAMPBELLB, # 7044 Marion 345kV, # 79601 Stillman Substation 138 kV; more than 5000 distinct values (read 2026-11-20). An empty cell: The file's cell is blank. The source's name: poi_name. |
| `service` | The interconnection service type: one of NRIS, ERIS, NRIS/ERIS or Other | none | Type: text. values: ERIS, NRIS, NRIS/ERIS, Other (read 2026-11-20). An empty cell: The file's cell is blank. The source's name: service. |
| `project_type` | The type of project or interconnection request: one of Generation, Surplus, Upgrade or Replacement (Berkeley Lab: not all upgrades or uprates are identified) | none | Type: text. values: Generation, Replacement, Surplus, Upgrade (read 2026-11-20). An empty cell: The file's cell is blank. The source's name: project_type. |
| `type_clean` | Berkeley Lab's clean type of the request (Solar, Battery, Gas, Wind, Solar+Battery and the others) | none | Type: text. for example Battery, Battery+Other Storage, Coal; 49 distinct values (read 2026-11-20). An empty cell: never empty. |
| `type_1` | The type of the request's first part | none | Type: text. values: Battery, Coal, Diesel, Gas, Geothermal, Hydro, Hydrogen, Nuclear, Offshore Wind, Oil, Other, Other Storage, Solar, Wind (read 2026-11-20). An empty cell: never empty. |
| `type_2` | The type of the request's second part (a hybrid's) | none | Type: text. values: Battery, Coal, Diesel, Gas, Geothermal, Hydro, Oil, Other, Other Storage, Wind (read 2026-11-20). An empty cell: The request has one part. |
| `type_3` | The type of the request's third part | none | Type: text. values: Battery, Diesel, Other, Other Storage (read 2026-11-20). An empty cell: The request has fewer than three parts. |
| `mw_1` | The capacity of the request's first part, as filed | MW | Unit: MW. Type: number. lowest -75.0, highest 16875.0; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. |
| `mw_2` | The capacity of the request's second part, as filed | MW | Unit: MW. Type: number. lowest 1.0, highest 2107.4; 431 distinct values (read 2026-11-20). An empty cell: The request has one part. |
| `mw_3` | The capacity of the request's third part, as filed | MW | Unit: MW. Type: number. values: 1.0, 100.0, 1200.0, 1403.0, 151.6, 1650.0, 185.0, 203.94, 204.16, 204.93, 205.92, 207.92, 252.0, 28.38, 304.668, 310.3, 375.0, 405.9, 406.098, 500.0, 515.1, 60.0, 600.0, 90.0, 990.0 (read 2026-11-20). An empty cell: The request has fewer than three parts. |
| `q_year` | The year the request entered the queue (filled values end in '.0' on the data machine) | none | Type: number. lowest 1995.0, highest 2025.0; 30 distinct values (read 2026-11-20). An empty cell: The file gives no year entered. |
| `prop_year` | The proposed online year from the interconnection application, derived from prop_date | none | Type: number. lowest 1980.0, highest 2057.0; 50 distinct values (read 2026-11-20). An empty cell: The file gives none (as prop_date). The source's name: prop_year. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/lbnl_interconnection_queue.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
