# `msha_coal_mines`

One US coal mine in MSHA's Mines data set, with its current status, operator, place and type.

| | |
|---|---|
| Shape | entities (other_sources family; tier source) |
| Keys | entity_id |
| Time | No time column; status_date is the current status date; the table is a snapshot as read on its retrieved_at. |
| Span | 2026-10-23T19:29:29Z to 2026-10-23T19:29:29Z (snapshot) |
| Rows | 35,736 in the staged file; 35,736 in coverage.csv; 35,736 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T19:29:29Z to 2026-10-23T19:29:29Z (each row's retrieved_at); header: Retrieved: 20261023T193441Z (UTC) by warehouse/connectors/msha_mines.py |
| Revisions | Rewritten whole as one snapshot by each run from MSHA's Mines.zip; vintage is the file's Last-Modified. |
| Staged from | this machine's warehouse/output |
| Units | MW; count; degree |
| Publishers | U.S. Department of Labor, Mine Safety and Health Administration (MSHA) |
| Source | U.S. Department of Labor, Mine Safety and Health Administration (MSHA), Open Government Data: Mines; Quarterly Mine Employment and Production, https://arlweb.msha.gov/OpenGovernmentData/OGIMSHA.asp |
| License | public (a work of the U.S. Department of Labor; cite "Mine Safety and Health Administration, Open Government Data"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/msha_coal_mines.md |

## Cite

U.S. Department of Labor, Mine Safety and Health Administration (MSHA). Open Government Data: Mines; Quarterly Mine Employment and Production. Via the Energy Research Warehouse (ERW), table `msha_coal_mines`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: msha_mine:<MINE_ID>, seven digits (EIA's coal tables drop the leading zero). Type: text. for example msha_mine:0100114, msha_mine:0100153, msha_mine:0100163; more than 5000 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: plant on every row (a mine). Type: text. values: plant (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Here: The current mine name. Type: text. for example # 1, # 1 Refuse, # 2; more than 5000 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>. Type: text. for example US-AK, US-AL, US-AR; 33 distinct values (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Here: As MSHA gives it; empty where zero or out of range. Unit: degree. Type: number. lowest 0.000278, highest 89.6297; more than 5000 distinct values (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Here: As MSHA gives it; empty where zero or out of range. Unit: degree. Type: number. lowest -148.966111, highest -0.000278; more than 5000 distinct values (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Here: Not filled: a mine has no MW. Unit: MW. Type: empty. no cell holds a value (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: active (Active, New Mine), suspended (Temporarily Idled, NonProducing) or retired (Abandoned, Abandoned and Sealed), from MSHA's current status. Type: text. values: active, retired, suspended (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Here: The current status date. Type: date. earliest 1925-01-01, latest 2026-10-22; more than 5000 distinct values (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Here: The current operator. Type: text. for example 10-Creek Mining Company, 10-Tucky Farms & Stables Inc, 101 Coal Inc.; more than 5000 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: msha:open_government_data (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://arlweb.msha.gov/OpenGovernmentData/DataSets/Mines.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T19:29:29Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The file's Last-Modified (UTC). Type: utc time. values: 2026-10-23T11:58:31Z (read 2026-11-20). |
| `x_mine_status` | MSHA's current mine status in its words (Active, New Mine, Temporarily Idled, NonProducing, Abandoned, Abandoned and Sealed) | none | Type: text. values: Abandoned, Abandoned and Sealed, Active, New Mine, NonProducing, Temporarily Idled (read 2026-11-20). An empty cell: never empty. The source's name: CURRENT_MINE_STATUS. |
| `x_mine_type` | MSHA's current mine type: Surface, Underground or Facility | none | Type: text. values: Facility, Surface, Underground (read 2026-11-20). An empty cell: MSHA leaves it empty. The source's name: CURRENT_MINE_TYPE. |
| `x_controller` | The current controller's name, as published | none | Type: text. for example (Donald) Todd Kiscaden; Scott Kiscaden, (Harold) Lynn Keene; Larry Stinson, (Landon) Keller Smith; Karl Singer; more than 5000 distinct values (read 2026-11-20). An empty cell: MSHA leaves it empty. The source's name: CURRENT_CONTROLLER_NAME. |
| `x_county_fips` | The county's FIPS code, as published | none | Type: integer. lowest 1, highest 999; 131 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: FIPS_CNTY_CD. |
| `x_county` | The county's name, as published | none | Type: text. for example Accomack, Adams, Albany; 373 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: FIPS_CNTY_NM. |
| `x_district` | MSHA's district code, as published | none | Type: text. values: C03, C04, C05, C07, C08, C09, C10, M2, M3, M5, M6, M7 (read 2026-11-20). An empty cell: never empty. The source's name: DISTRICT. |
| `x_primary_sic` | The primary SIC (industry) of the mine: Coal (Anthracite), Coal (Bituminous) or Coal (Lignite) | none | Type: text. values: Coal (Anthracite), Coal (Bituminous), Coal (Lignite) (read 2026-11-20). An empty cell: MSHA leaves it empty. The source's name: PRIMARY_SIC. |
| `x_employees` | The number of employees, as published | count | Unit: count. Type: integer. lowest 0, highest 1207; 162 distinct values (read 2026-11-20). An empty cell: MSHA leaves it empty. The source's name: NO_EMPLOYEES. |
| `x_nearest_town` | The nearest town, as published | none | Type: text. for example (Near Bishop Tazewell), --Sutton, .Bickmore; 4245 distinct values (read 2026-11-20). An empty cell: MSHA leaves it empty. The source's name: NEAREST_TOWN. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/msha_coal_mines.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
