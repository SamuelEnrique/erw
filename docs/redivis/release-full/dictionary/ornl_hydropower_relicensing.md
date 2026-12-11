# `ornl_hydropower_relicensing`

One hydropower project in FERC relicensing or license surrender on 31 December 2025, from ORNL's U.S. Hydropower Relicensing and License Surrender data, 2026 (sheets Relicenses and Surrenders).

| | |
|---|---|
| Shape | events (ornl family; tier source) |
| Keys | event_id |
| Time | event_date is FERC's issuance date where given, else the application's date, else the notice of intent's (x_date_kind says which); a date. |
| Span | 2001-08-30T00:00:00Z to 2025-12-23T00:00:00Z (event) |
| Rows | 559 in the staged file; 559 in coverage.csv; 559 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T10:14:02Z to 2026-10-23T10:14:02Z (each row's retrieved_at); header: Retrieved: 20261023T101607Z (UTC) by warehouse/connectors/ornl_hydro_relicensing.py; the workbook retrieved 2026-10-23T10:14:02Z, last modified 2026-05-06T15:13:33Z |
| Revisions | A snapshot of one yearly edition, replaced whole by each run. |
| Staged from | this machine's warehouse/output |
| Units | MW; degree; the row's currency per MWh, unless the table's file says otherwise |
| Publishers | Oak Ridge National Laboratory (ORNL), HydroSource |
| Source | Oak Ridge National Laboratory (ORNL), HydroSource, U.S. Hydropower Relicensing and License Surrender Data, https://hydrosource.ornl.gov/data/datasets/us-hydropower-relicensing-and-license-surrender-data-2026/ |
| License | HydroSource's Data Use Policy: data hosted on HydroSource is openly shared, without restriction, in accordance with the Department of Energy's Public Access Plan; cite the authors, title, publisher and DOI. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ornl_hydropower.md |

## Cite

Oak Ridge National Laboratory (ORNL), HydroSource. U.S. Hydropower Relicensing and License Surrender Data. Via the Energy Research Warehouse (ERW), table `ornl_hydropower_relicensing`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `event_id` | The identifier of the event, as namespace:native_id or a stable hash the connector documents | none | Here: ornl_relicense:<FERC docket>:<relicense/surrender>, with -2 for a docket a sheet gives twice. Type: text. for example ornl_relicense:P-1005:relicense, ornl_relicense:P-10198:relicense, ornl_relicense:P-10200:surrender; 559 distinct values (read 2026-11-20). |
| `event_date` | The date the event happened or was announced (each table's file says which) | none | Type: date. earliest 2001-08-30, latest 2025-12-23; 439 distinct values (read 2026-11-20). |
| `event_type` | What kind of event the row is (ppa, interconnection_request, filing, announcement, acquisition, financing and others) | none | Here: hydro_relicense or hydro_license_surrender. Type: text. values: hydro_license_surrender, hydro_relicense (read 2026-11-20). |
| `parties` | The parties to the event, as the publisher names them, separated by semicolons | none | Here: The project's current licensee. Type: text. for example ALABAMA POWER CO, ALABAMA POWER COMPANY, ALASKA POWER & TELEPHONE CO; 430 distinct values (read 2026-11-20). |
| `entity_ids` | The entity_id values of the things involved, separated by semicolons | none | Here: ornl_eha:<EHA_PtID>, the plant in ornl_eha_hydropower_plants, where ORNL gives one. Type: text. for example ornl_eha:hc0124_p02, ornl_eha:hc0125_p01, ornl_eha:hc0126_p01; 546 distinct values (read 2026-11-20). |
| `mw` | The capacity involved, in megawatts | MW | Here: The new license's capacity (relicense) or the surrendered project's capacity (surrender). Unit: MW. Type: number. lowest 0.0, highest 2755.5; 403 distinct values (read 2026-11-20). |
| `price` | The price, in the row's currency per MWh unless the table's file says otherwise | the row's currency per MWh, unless the table's file says otherwise | Unit: the row's currency per MWh, unless the table's file says otherwise. Type: empty. no cell holds a value (read 2026-11-20). |
| `currency` | The currency of the price, as an ISO 4217 code (USD) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: ORNL's own status on 31 December 2025 (Issued Relicense, Pending Relicense, Issued Surrender and the others). Type: text. values: Converted to Exemption, Issued Exemption Termination, Issued License Termination, Issued Relicense, Issued Surrender, Pending Relicense, Pending Surrender, Submitted NOI to Relicense, Submitted NOI to Surrender (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: ornl:hydro_relicensing (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://hydrosource.s3.us-east-2.amazonaws.com/files/data/datasets/us-hydropower-relicensing-and-license-surrender-data-2026/ORNL_US_Hydropower_Relicensing_and_License_Surrender_2026.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T10:14:02Z (read 2026-11-20). |
| `x_record` | Which of ORNL's sheets the row is from: relicense or surrender | none | Type: text. values: relicense, surrender (read 2026-11-20). An empty cell: never empty. |
| `x_date_kind` | Which date event_date is: ferc_issued, application or notice_of_intent | none | Type: text. values: application, ferc_issued, notice_of_intent (read 2026-11-20). An empty cell: never empty. |
| `x_ferc_docket` | The project's FERC docket number (P- a project seeking a FERC license) | none | Type: text. for example P-1005, P-10198, P-10200; 558 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: FERC_docket. |
| `x_eha_plant_id` | ORNL's EHA identifier of the plant, the key to ornl_eha_hydropower_plants | none | Type: text. for example hc0124_p02, hc0125_p01, hc0126_p01; 546 distinct values (read 2026-11-20). An empty cell: ORNL gives no EHA plant. The source's name: EHA_PtID. |
| `x_project_name` | The hydropower project's name | none | Type: text. for example 5 in 1 Dame hydropower facility, ALICE FALLS, AMES; 558 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Project_name. |
| `x_licensee_type` | The type of licensee (Private Non-utility, Investor-Owned Utility, Publicly Owned Utility and the others), as ORNL writes it | none | Type: text. values: Cooperative, Industrial, Investor-Owned Utility, Municipality, Political subdivision, Private Non-utility, Private non-utility, Publicly Owned Utility, State, Wholesale Power Marketer, private non-utility (read 2026-11-20). An empty cell: never empty. The source's name: Licensee_type. |
| `x_waterway` | The water source where the project is located | none | Type: text. for example Allegheny River, Androscoggin River, Angels Creek; 340 distinct values (read 2026-11-20). An empty cell: ORNL gives none. The source's name: Waterway. |
| `x_project_type` | HY hydropower, PS pumped storage, or HY/PS both | none | Type: text. values: HY, HY/PS, PS (read 2026-11-20). An empty cell: never empty. The source's name: Project_type. |
| `x_lat` | The project's latitude, decimal degrees | degree | Unit: degree. Type: number. lowest 29.13, highest 61.09; 539 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Latitude. |
| `x_lon` | The project's longitude, decimal degrees (west negative) | degree | Unit: degree. Type: number. lowest -153.046, highest -67.734; 544 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Longitude. |
| `x_state` | The project's state, two-letter postal code | none | Type: text. for example AK, AL, AZ; 41 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: State. |
| `x_noi_date` | The date the licensee filed its notice of intent to seek a relicense or to surrender | none | Type: date. earliest 1989-03-07, latest 2025-12-17; 363 distinct values (read 2026-11-20). An empty cell: ORNL gives no notice date. The source's name: NOI_date. |
| `x_application_date` | The date the licensee filed its relicense or surrender application | none | Type: date. earliest 1991-12-10, latest 2025-12-23; 364 distinct values (read 2026-11-20). An empty cell: No application date given (not yet filed, or not given). The source's name: Application_date. |
| `x_process` | The type of licensing process: ALP, TLP or ILP | none | Type: text. values: ALP, ILP, TLP (read 2026-11-20). An empty cell: ORNL gives none (surrender rows and some relicenses). The source's name: Proc_type. |
| `x_ferc_issued` | The date FERC issued the relicense or surrender (covers those issued since 2007) | none | Type: date. earliest 2007-01-19, latest 2025-12-18; 274 distinct values (read 2026-11-20). An empty cell: Not issued, or issued before 2007. The source's name: FcIssue. |
| `x_ferc_expires` | The date the relicense FERC issued expires | none | Type: date. earliest 2037-08-29, latest 2074-08-31; 132 distinct values (read 2026-11-20). An empty cell: No relicense issued, or ORNL gives none. The source's name: FcExpire. |
| `x_mode_new` | The operating mode under the newest relicense, as ORNL writes it | none | Type: text. values: Run-of-river, canal/conduit, flow-based_regime_target discharges, intermediate peaking, peaking, peaking/reregulating, peaking/run-of-river, reregulating, run-of-release, run-of-river, run-of-river/peaking (read 2026-11-20). An empty cell: A surrender row, or ORNL gives none. The source's name: Mode_new. |
| `x_settlement` | 1 if a settlement agreement was submitted to FERC in the relicensing, 0 if not | none | Type: integer. values: 0, 1 (read 2026-11-20). An empty cell: A surrender row. The source's name: Settlement. |
| `x_construction` | 1 if construction is planned as part of the relicense, 0 if not | none | Type: integer. values: 0, 1 (read 2026-11-20). An empty cell: A surrender row. The source's name: Construction. |
| `x_turbine_generator_investment` | 1 if investment in turbines or generators is planned as part of the relicense, 0 if not | none | Type: integer. values: 0, 1 (read 2026-11-20). An empty cell: A surrender row. The source's name: T_G_investment. |
| `x_capacity_new_mw` | The project's total hydro turbine-generator capacity under the new license (equal to mw on relicense rows) | MW | Unit: MW. Type: number. lowest 0.0, highest 2755.5; 335 distinct values (read 2026-11-20). An empty cell: A surrender row. The source's name: Capacity_new_MW. |
| `x_capacity_old_mw` | The surrendered project's total hydro turbine-generator capacity (equal to mw on surrender rows) | MW | Unit: MW. Type: number. lowest 0.0, highest 168.973; 103 distinct values (read 2026-11-20). An empty cell: A relicense row. The source's name: Capacity_old_MW. |
| `x_dam_removal` | Whether a dam was removed as part of the surrender: Yes or No | none | Type: text. values: No, Yes (read 2026-11-20). An empty cell: A relicense row. The source's name: Dam_removal. |
| `x_reason` | Why the owner decided to surrender the project, as ORNL writes it | none | Type: text. for example Abandoned, Aboonded project and no replies, Aquatic ecosystem restoration project; 90 distinct values (read 2026-11-20). An empty cell: A relicense row, or ORNL gives no reason (1 surrender). The source's name: Reason_category. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ornl_hydropower_relicensing.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
