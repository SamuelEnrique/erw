# `ercot_cdr_units`

One generating or storage unit (or one planned group of small generators) listed on the Unit Details sheet of ERCOT's Capacity, Demand and Reserves report (CDR).

| | |
|---|---|
| Shape | entities (ercot family; tier source) |
| Keys | entity_id |
| Time | No time column. vintage is the report's posting date; the table is a snapshot of the newest report as read on its retrieved_at. |
| Span | 2026-10-23T01:40:30Z to 2026-10-23T01:40:30Z (snapshot) |
| Rows | 1,772 in the staged file; 1,772 in coverage.csv; 1,772 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T01:40:30Z to 2026-10-23T01:40:30Z (each row's retrieved_at); header: Retrieved: 20261023T033049Z (UTC) by warehouse/connectors/ercot_cdr_units.py (the workbook as saved: 2026-10-23T01:40:30Z) |
| Revisions | A snapshot replaced whole by each run with the newest CDR workbook ERCOT's resource adequacy page links; earlier editions are not kept. |
| Staged from | this machine's warehouse/output |
| Units | MW; degree |
| Publishers | ERCOT |
| Source | Electric Reliability Council of Texas (ERCOT), Capacity, Demand and Reserves Report, Unit Details, https://www.ercot.com/gridinfo/resource |
| License | public (ERCOT, licenses.md #2; cite "ERCOT, Capacity, Demand and Reserves Report"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_cdr_units.md |

## Cite

Electric Reliability Council of Texas (ERCOT). Capacity, Demand and Reserves Report, Unit Details. Via the Energy Research Warehouse (ERW), table `ercot_cdr_units`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: ercot_cdr_unit:<unit code, else INR, else the unit's name>:<fuel>. Type: text. for example ercot_cdr_unit:16INR0049:SOLAR_W, ercot_cdr_unit:19599_1_GOLD_SPIKE:SOLAR_O, ercot_cdr_unit:19599_2_GOLD_SPIKE:SOLAR_O; 1772 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: generator in every row. Type: text. values: generator (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Here: ERCOT's unit name. Type: text. for example 7V SOLAR U1, 7V SOLAR U2, 7V SOLAR U3; 1755 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-TX in every row. Type: text. values: US-TX (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Here: Empty in every row: the sheet gives no coordinates. Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Here: Empty in every row: the sheet gives no coordinates. Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Here: ERCOT's installed capacity of the unit. Unit: MW. Type: number. lowest -400.0, highest 1390.0; 989 distinct values (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: Mapped from the first part of ERCOT's CDR status (x_cdr_status): OPER and RMR to operating, PLAN to planned, MOTH and EXT to suspended. Type: text. values: operating, planned, suspended (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Here: The in-service date as ERCOT gives it; empty for the four DC ties and the planned group row. Type: date. earliest 1928-01-01, latest 2029-07-01; 873 distinct values (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Here: Empty in every row: the sheet names no operator. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: ercot:cdr:unit_details (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.ercot.com/files/docs/2025/12/19/CapacityDemandandReservesReport_December2025.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T01:40:30Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The report's posting date (from the workbook's address). Type: utc time. values: 2025-12-19T00:00:00Z (read 2026-11-20). |
| `x_unit_code` | ERCOT's unit code | none | Type: text. for example 19599_1_GOLD_SPIKE, 19599_2_GOLD_SPIKE, 19599_GOLD_SPIKE; 1458 distinct values (read 2026-11-20). An empty cell: ERCOT gives no unit code (312 planned units, keyed by their INR). The source's name: Unit Code. |
| `x_inr` | The interconnection request number (INR) of the unit | none | Type: text. for example 12INR0059b, 15INR0064b, 16INR0049; 431 distinct values (read 2026-11-20). An empty cell: ERCOT gives no INR. The source's name: Interconnection Request Number (INR). |
| `x_technology` | ERCOT's technology type of the unit: PV photovoltaic solar, BA battery energy storage, WT wind turbine, CC combined-cycle, GT combustion (gas) turbine not part of a combined cycle, ST steam turbine other than combined-cycle, IC internal combust [...] | none | Type: text. values: BA, CC, GT, HY, IC, MWH, PV, ST, WT (read 2026-11-20). An empty cell: never empty. The source's name: Technology. |
| `x_fuel` | ERCOT's fuel type of the unit (GAS natural gas, STORAGE, COAL, NUCLEAR, DIESEL diesel or fuel oil, BIOMASS, HYDRO water, MWH direct current asynchronous tie); SOLAR-FW, SOLAR-W and SOLAR-O solar of the Far West, West and Other CDR solar regions [...] | none | Type: text. values: BIOMASS, COAL, DIESEL, GAS, HYDRO, MWH, NUCLEAR, SOLAR-FW, SOLAR-O, SOLAR-W, STORAGE, WIND-C, WIND-O, WIND-P (read 2026-11-20). An empty cell: never empty. The source's name: Fuel. |
| `x_cdr_status` | ERCOT's own CDR status code (OPER, PLAN, OPER-SYN, MOTH-IND, EXT-OUT and others), from which status is mapped | none | Type: text. values: EXT-OUT, MOTH-IND, MOTH-SEA, OPER, OPER-SLF, OPER-SYN, OPER-SYN-SLF, OPER-UNFC, OPER-UNR, PLAN, PLAN-RPR, PLAN-SLF, RMR (read 2026-11-20). An empty cell: never empty. The source's name: CDR Status. |
| `x_attribute` | ERCOT's CDR resource attribute: CONV conventional generation resource, CONV-DGR distributed generation resource, CONV-SLF self-limiting facility, CONV-SODG settlement only distribution generator, CONV-TGR transmission generation resource, DC-TI [...] | none | Type: text. values: CONV, CONV-DGR, CONV-SLF, CONV-SODG, CONV-TGR, DC-TIE, SWGR-AVA, SWGR-UNA (read 2026-11-20). An empty cell: never empty. The source's name: CDR Resource Attribute. |
| `x_county` | The county of the unit, as ERCOT prints it | none | Type: text. for example ANDERSON, ANDREWS, ANGELINA; 184 distinct values (read 2026-11-20). An empty cell: The planned group row of small generators, which has no county. The source's name: County. |
| `x_zone` | ERCOT's zone of the unit (COASTAL, HOUSTON, NORTH, PANHANDLE, SOUTH, WEST) | none | Type: text. values: COASTAL, HOUSTON, NORTH, PANHANDLE, SOUTH, WEST (read 2026-11-20). An empty cell: The planned group row of small generators, which has no zone. The source's name: Zone. |
| `x_summer_2026` | The capability ERCOT lists for the unit at the start of summer 2026 | MW | Unit: MW. Type: number. lowest -400.0, highest 1293.2; 679 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_summer_2027` | The capability ERCOT lists for the unit at the start of summer 2027 | MW | Unit: MW. Type: number. lowest -400.0, highest 1293.2; 747 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_summer_2028` | The capability ERCOT lists for the unit at the start of summer 2028 | MW | Unit: MW. Type: number. lowest -400.0, highest 1293.2; 803 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_summer_2029` | The capability ERCOT lists for the unit at the start of summer 2029 | MW | Unit: MW. Type: number. lowest -400.0, highest 1300.0; 818 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_summer_2030` | The capability ERCOT lists for the unit at the start of summer 2030 | MW | Unit: MW. Type: number. lowest -400.0, highest 1300.0; 817 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_winter_2026_2027` | The capability ERCOT lists for the unit at the start of winter 2026-2027 | MW | Unit: MW. Type: number. lowest -389.0, highest 1353.2; 700 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_winter_2027_2028` | The capability ERCOT lists for the unit at the start of winter 2027-2028 | MW | Unit: MW. Type: number. lowest -389.0, highest 1353.2; 772 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_winter_2028_2029` | The capability ERCOT lists for the unit at the start of winter 2028-2029 | MW | Unit: MW. Type: number. lowest -389.0, highest 1353.2; 806 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_winter_2029_2030` | The capability ERCOT lists for the unit at the start of winter 2029-2030 | MW | Unit: MW. Type: number. lowest -389.0, highest 1353.2; 812 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_winter_2030_2031` | The capability ERCOT lists for the unit at the start of winter 2030-2031 | MW | Unit: MW. Type: number. lowest -389.0, highest 1353.2; 810 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_spring_2026` | The capability ERCOT lists for the unit at the start of spring 2026 | MW | Unit: MW. Type: number. lowest -179.0, highest 1323.2; 653 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_spring_2027` | The capability ERCOT lists for the unit at the start of spring 2027 | MW | Unit: MW. Type: number. lowest -389.0, highest 1323.2; 722 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_spring_2028` | The capability ERCOT lists for the unit at the start of spring 2028 | MW | Unit: MW. Type: number. lowest -389.0, highest 1323.2; 793 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_spring_2029` | The capability ERCOT lists for the unit at the start of spring 2029 | MW | Unit: MW. Type: number. lowest -389.0, highest 1350.0; 815 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_spring_2030` | The capability ERCOT lists for the unit at the start of spring 2030 | MW | Unit: MW. Type: number. lowest -389.0, highest 1350.0; 818 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_fall_2026` | The capability ERCOT lists for the unit at the start of fall 2026 | MW | Unit: MW. Type: number. lowest -195.0, highest 1323.2; 696 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_fall_2027` | The capability ERCOT lists for the unit at the start of fall 2027 | MW | Unit: MW. Type: number. lowest -195.0, highest 1323.2; 769 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_fall_2028` | The capability ERCOT lists for the unit at the start of fall 2028 | MW | Unit: MW. Type: number. lowest -195.0, highest 1323.2; 808 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_fall_2029` | The capability ERCOT lists for the unit at the start of fall 2029 | MW | Unit: MW. Type: number. lowest -195.0, highest 1350.0; 815 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_fall_2030` | The capability ERCOT lists for the unit at the start of fall 2030 | MW | Unit: MW. Type: number. lowest -195.0, highest 1350.0; 815 distinct values (read 2026-11-20). An empty cell: never empty. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ercot_cdr_units.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
