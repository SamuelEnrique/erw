# `eia_gas_pipeline_projects`

One natural gas pipeline project on EIA's tracker (current or historical sheet), as of the tracker of August 2026.

| | |
|---|---|
| Shape | events (eia family; tier source) |
| Keys | event_id |
| Time | event_date is EIA's completed date where it gives one, else 1 January of the year in service, else the date EIA last updated the record (x_date_basis says which). |
| Span | 1903-11-05T00:00:00Z to 2031-01-01T00:00:00Z (event) |
| Rows | 1,334 in the staged file; 1,334 in coverage.csv; 1,334 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T06:35:49Z to 2026-10-23T06:35:49Z (each row's retrieved_at); header: Retrieved: 20261023T071304Z (UTC) by warehouse/connectors/eia_gas_pipeline_projects.py |
| Revisions | Rewritten whole by each run from the newest tracker; there is no vintage column. Ids EIA gives twice with two rows are left out. |
| Staged from | this machine's warehouse/output |
| Units | MMcf/d; MW; inches; miles; million USD; the row's currency per MWh, unless the table's file says otherwise |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Natural gas pipeline projects, https://www.eia.gov/naturalgas/data.php |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, natural gas pipeline projects"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_gas_pipeline_projects.md |

## Cite

U.S. Energy Information Administration (EIA). Natural gas pipeline projects. Via the Energy Research Warehouse (ERW), table `eia_gas_pipeline_projects`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `event_id` | The identifier of the event, as namespace:native_id or a stable hash the connector documents | none | Here: eia_gas_pipeline:<project name slug>:<year in service slug>. Type: text. for example eia_gas_pipeline:134th_street_lateral_project:2021, eia_gas_pipeline:2010_system_enhancement_project:2010, eia_gas_pipeline:2011_system_expansion:2012; 1334 distinct values (read 2026-11-20). |
| `event_date` | The date the event happened or was announced (each table's file says which) | none | Here: Completed date, else the year in service's 1 January, else EIA's last update (x_date_basis). Type: date. earliest 1903-11-05, latest 2031-01-01; 781 distinct values (read 2026-11-20). |
| `event_type` | What kind of event the row is (ppa, interconnection_request, filing, announcement, acquisition, financing and others) | none | Here: pipeline_project on every row. Type: text. values: pipeline_project (read 2026-11-20). |
| `parties` | The parties to the event, as the publisher names them, separated by semicolons | none | Here: The pipeline operator. Type: text. for example 8 Star Alaska LLC, ANR Pipeline, ANR Pipeline Co. (TC Energy); 403 distinct values (read 2026-11-20). |
| `entity_ids` | The entity_id values of the things involved, separated by semicolons | none | Here: Not filled. Type: empty. no cell holds a value (read 2026-11-20). |
| `mw` | The capacity involved, in megawatts | MW | Here: Not filled. Unit: MW. Type: empty. no cell holds a value (read 2026-11-20). |
| `price` | The price, in the row's currency per MWh unless the table's file says otherwise | the row's currency per MWh, unless the table's file says otherwise | Here: Not filled. Unit: the row's currency per MWh, unless the table's file says otherwise. Type: empty. no cell holds a value (read 2026-11-20). |
| `currency` | The currency of the price, as an ISO 4217 code (USD) | none | Here: Not filled. Type: empty. no cell holds a value (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: EIA's status in lower case (completed, construction, approved, cancelled and the others). Type: text. values: announced, applied, approved, cancelled, cancelled/on hold, completed, construction, denied, on hold, part completed, pre-applied, proposed (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:naturalgas:pipeline_projects (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/naturalgas/pipelines/EIA-NaturalGasPipelineProjectsAug2026.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T06:35:49Z (read 2026-11-20). |
| `x_project_name` | The project's name as EIA writes it | none | Type: text. for example (SEML) Southeast Mainline System Reversal, 134th Street Lateral Project, 2010 System Enhancement Project; 1325 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Project Name. |
| `x_project_type` | The project type (Expansion, Lateral, New Pipeline, Reversal, Upgrade, Conversion, Abandonment) | none | Type: text. values: Abandonment, Conversion, Expansion, Lateral, New Pipeline, Reversal, Upgrade (read 2026-11-20). An empty cell: EIA gives no type. The source's name: Project Type. |
| `x_completed_date` | The date the project was completed, as EIA gives it | none | Type: date. earliest 1903-11-05, latest 2026-05-26; 734 distinct values (read 2026-11-20). An empty cell: EIA gives no completed date. The source's name: Completed Date. |
| `x_year_in_service` | The year the project entered or is to enter service, as EIA writes it | none | Type: text. for example 1996, 1997, 1998; 38 distinct values (read 2026-11-20). An empty cell: EIA gives no year in service. The source's name: Year In Service Date. |
| `x_states` | EIA's list of the states (and provinces) the project is in | none | Type: text. for example AB,MT, AK, AL; 294 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: State(s). |
| `x_beg_state` | The state where the project begins | none | Type: text. for example AB, AK, AL; 58 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Beg_State. |
| `x_end_state` | The state where the project ends | none | Type: text. for example AK, AL, AR; 58 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: End_State. |
| `x_regions` | EIA's list of the regions the project is in | none | Type: text. for example Canada, Canada, Midwest, Canada, Mountain; 49 distinct values (read 2026-11-20). An empty cell: EIA gives no region. The source's name: Region(s). |
| `x_beg_region` | The region where the project begins | none | Type: text. values: Canada, Gulf of America, Gulf of Mexico, Mexico, Midwest, Mountain, Northeast, Pacific, South Central, Southeast (read 2026-11-20). An empty cell: EIA gives no region. The source's name: Beg_Region. |
| `x_end_region` | The region where the project ends | none | Type: text. values: Canada, Gulf of America, Gulf of Mexico, Mexico, Midwest, Mountain, Northeast, Pacific, South Central, Southeast (read 2026-11-20). An empty cell: EIA gives no region. The source's name: End_Region. |
| `x_thru_region` | The regions the project passes through | none | Type: text. values: Midwest, Mountain, Mountain, Pacific, Northeast, Pacific, South Central, Southeast (read 2026-11-20). An empty cell: EIA names no region passed through. The source's name: Thru_Region. |
| `x_cost_million_usd` | The project's cost as EIA writes it, a range kept as a range | million USD | Unit: million USD. Type: text. for example 0, 0.03, 0.05; 693 distinct values (read 2026-11-20). An empty cell: EIA gives no cost. The source's name: Cost (millions). |
| `x_miles` | The project's length | miles | Unit: miles. Type: text. for example -500, -956.4, 0; 496 distinct values (read 2026-11-20). An empty cell: EIA gives no length. The source's name: Miles. |
| `x_capacity_mmcfd` | The capacity the project adds | MMcf/d | Unit: MMcf/d. Type: text. for example -150, -25, -255; 480 distinct values (read 2026-11-20). An empty cell: EIA gives no added capacity. The source's name: Additional Capacity. |
| `x_diameter_inches` | The pipeline's diameter (several where EIA lists several) | inches | Unit: inches. Type: text. for example 10, 10,12, 10,16; 110 distinct values (read 2026-11-20). An empty cell: EIA gives no diameter. The source's name: Pipeline Diameter. |
| `x_pipeline_type` | The pipeline type (Interstate, Intrastate, Foreign, Cross-border) | none | Type: text. values: Cross-border, Foreign, Interstate, Intrastate (read 2026-11-20). An empty cell: EIA gives no type. The source's name: Pipeline Type. |
| `x_authority` | The authority that regulates the project (FERC, a state commission and the others) | none | Type: text. for example AK DNR, AL PSC, CPUC; 26 distinct values (read 2026-11-20). An empty cell: EIA names no authority. The source's name: Authority. |
| `x_docket` | The authority's docket number for the project | none | Type: text. for example 6630-CG-138, CP 24-1, CP 26-18; 953 distinct values (read 2026-11-20). An empty cell: EIA gives no docket. The source's name: Docket. |
| `x_crosses_state_border` | Yes or No: whether the project crosses a state border | none | Type: text. values: No, Yes (read 2026-11-20). An empty cell: EIA does not say. The source's name: Crosses State Border. |
| `x_notes` | EIA's notes on the project | none | Type: text. for example 1.9 miles of 42-inch Chilton Loop in Coosa and Chilton Counties, AL plus new 11,110 HP Solar Taurus 70 compressor unit and modifications at existing Compressor Station 105 in Coosa County. Adds 150,000 Dth/d of firm transport from existing MS/AL supply points to the Gaston delivery meter station supporting Alabama Power's coal-to-gas conversion of Gaston Unit 5. Commissioned 4/1/2025., 10.2-mile 36-inch Line 31 loop parallel to existing Lines 14/18 plus a 1.6-mile 16-inch Line 14-P Lateral to Entergy Mississippi's planned Traceview Advanced Power Station, with a new Ridgeland Compressor Station (3 × 1,500 HP gas-driven units) and meter/regulator station - all in Madison County, MS. Adds 125,000 Dth/d of firm capacity. Application filed 1/23/2026 (CP26-75); total cost $131M. Construction planned 8/2027; target in-service 9/2028., 11/27/2024: VG Plaquemines rec'd FERC approval to place PH 1 facilities in service. Deliver feedgas to Plaquemines LNG via new interstate pipeline; interconnections with TGP (Southwest Lateral TGP) and TETCO.; 419 distinct values (read 2026-11-20). An empty cell: EIA gives no note. The source's name: Notes or Project Notes. |
| `x_demand_served` | The demand the project serves, as EIA gives it (Electric, LDC, Data Center and the others) | none | Type: text. for example Data Center, Electric, Electric, Industrial, LDC; 48 distinct values (read 2026-11-20). An empty cell: EIA does not say. The source's name: Demand Served. |
| `x_website` | The website or document EIA cites for the project, as EIA gives it | none | Type: text. for example 1Q 2025 Financial Results, 4Q22 Financial Results PR, Commencement of service announcement; 156 distinct values (read 2026-11-20). An empty cell: EIA cites none. The source's name: Website. |
| `x_last_updated` | When EIA last updated the record | none | Type: date. earliest 2009-06-26, latest 2026-11-14; 304 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Last Updated Date. |
| `x_sheet` | The tracker's sheet the project is on: current or historical | none | Type: text. values: current, historical (read 2026-11-20). An empty cell: never empty. |
| `x_date_basis` | Which date event_date is: completed, year_in_service or last_updated | none | Type: text. values: completed, last_updated, year_in_service (read 2026-11-20). An empty cell: never empty. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_gas_pipeline_projects.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
