# `ornl_eha_hydropower_plants`

One U.S. hydropower or pumped storage plant in operation, from ORNL's Existing Hydropower Assets (EHA) Plant Database, 2026.

| | |
|---|---|
| Shape | entities (ornl family; tier source) |
| Keys | entity_id |
| Time | No time column; the table is a snapshot of the 2026 edition; vintage is the workbook's last-modified time (UTC). |
| Span | 2026-10-23T08:09:05Z to 2026-10-23T08:09:05Z (snapshot) |
| Rows | 2,257 in the staged file; 2,257 in coverage.csv; 2,257 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T08:09:05Z to 2026-10-23T08:09:05Z (each row's retrieved_at); header: Retrieved: 20261023T081107Z (UTC) by warehouse/connectors/ornl_eha.py; the workbook retrieved 2026-10-23T08:09:05Z, last modified 2026-07-17T16:30:08Z |
| Revisions | A snapshot of one yearly edition, replaced whole by each run; a new edition has a new address. |
| Staged from | this machine's warehouse/output |
| Units | MW; MWh; count; degree; pct |
| Publishers | Oak Ridge National Laboratory (ORNL), HydroSource |
| Source | Oak Ridge National Laboratory (ORNL), HydroSource, Existing Hydropower Assets (EHA) Plant Database, https://hydrosource.ornl.gov/data/datasets/eha-plant-2026/ |
| License | HydroSource's Data Use Policy: data hosted on HydroSource is openly shared, without restriction, in accordance with the Department of Energy's Public Access Plan; cite the authors, title, publisher and DOI. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ornl_hydropower.md |

## Cite

Oak Ridge National Laboratory (ORNL), HydroSource. Existing Hydropower Assets (EHA) Plant Database. Via the Energy Research Warehouse (ERW), table `ornl_eha_hydropower_plants`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: ornl_eha:<EHA_PtID>. Type: text. for example ornl_eha:hc0001_p01, ornl_eha:hc0002_p01, ornl_eha:hc0003_p01; 2257 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: Always plant. Type: text. values: plant (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Here: ORNL's plant name (PtName). Type: text. for example 29 Mile Creek Diversion, 45-Mile Hydroelectric Project, 92nd Avenue Pressure Relief Valve Facility Project; 2192 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>. Type: text. for example US-AK, US-AL, US-AR; 49 distinct values (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Here: NAD83 as ORNL gives it. Unit: degree. Type: number. lowest 18.017, highest 61.6; 2183 distinct values (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Here: NAD83 as ORNL gives it. Unit: degree. Type: number. lowest -174.197, highest -65.794; 2192 distinct values (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Here: hy_mw plus psh_mw: the plant's conventional hydro and pumped storage capacity. Unit: MW. Type: number. lowest 5e-05, highest 6809.0; 783 distinct values (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: Not filled: the database lists plants in operation. Type: empty. no cell holds a value (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Here: Not filled: the database names owners (plant_owner, dam_owner), not operators. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: ornl:eha_plant (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://hydrosource.s3.us-east-2.amazonaws.com/files/data/datasets/EHA2026/ORNL_EHAHydroPlant_PublicFY2026.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T08:09:05Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's last-modified time, UTC. Type: utc time. values: 2026-07-17T16:30:08Z (read 2026-11-20). |
| `eha_plant_id` | ORNL's EHA identifier of the plant, which links it to EHA's other datasets | none | Type: text. for example hc0001_p01, hc0002_p01, hc0003_p01; 2257 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: EHA_PtID. |
| `eia_plant_id` | EIA's plant identification code | none | Type: integer. lowest 2, highest 69673; 1624 distinct values (read 2026-11-20). An empty cell: ORNL gives no EIA plant id (608 plants, mostly small). The source's name: EIA_PtID. |
| `state` | The plant's state, two-letter postal code | none | Type: text. for example AK, AL, AR; 49 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: State. |
| `county` | The plant's U.S. county as ORNL writes it | none | Type: text. for example Abbeville, Ada, Ada, Owyhee; 610 distinct values (read 2026-11-20). An empty cell: ORNL gives no county. The source's name: County. |
| `county_fips` | The county's FIPS (Federal Information Processing Standards) code | none | Type: integer. lowest 1001, highest 56039; 639 distinct values (read 2026-11-20). An empty cell: ORNL gives no code. The source's name: FIPS_Census. |
| `plant_owner` | The owner of the plant facility | none | Type: text. for example 2C Land & Cattle Company, LLC, 5440 Hydro, Inc., 8 CHURCH LANE, LLC.; 1053 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Pt_Own. |
| `owner_type` | The type of the plant's owner (Investor-Owned Utility, Publicly Owned Utility, Private Non-utility, USACE and the others) | none | Type: text. values: Cooperative, Industrial, Investor-Owned Utility, Municipal, Political subdivision, Private Non-utility, Private non-utility, Publicly Owned Utility, Reclamation, State, TVA, USACE, Unknown, Wholesale Power Marketer (read 2026-11-20). An empty cell: never empty. The source's name: OwType. |
| `dam_owner` | The owner of the dam where the plant is located | none | Type: text. for example 5440 Hydro, Inc., 8 CHURCH LANE, LLC., A & D Hydro, Inc.; 946 distinct values (read 2026-11-20). An empty cell: ORNL names no dam owner. The source's name: Dam_Own. |
| `plant_type` | The type of facility: HY conventional hydro, PSH pumped storage, HY/PSH both | none | Type: text. values: HY, HY/PSH, PSH (read 2026-11-20). An empty cell: never empty. The source's name: Type. |
| `ferc_docket` | The plant's FERC (Federal Energy Regulatory Commission) license docket number | none | Type: text. for example CD13-1, CD13-4, CD13-7; 1556 distinct values (read 2026-11-20). An empty cell: ORNL gives no FERC docket (federal plants need no FERC authorization). The source's name: FC_Dock. |
| `ferc_issued` | The date FERC issued the plant's most recent authorization | none | Type: date. earliest 1952-07-21, latest 2025-11-26; 1151 distinct values (read 2026-11-20). An empty cell: ORNL gives no issue date. The source's name: FcIssue. |
| `ferc_expires` | The date the plant's most recent FERC authorization expires | none | Type: date. earliest 2003-04-26, latest 2074-08-31; 411 distinct values (read 2026-11-20). An empty cell: No expiry: exemptions and qualifying conduits do not expire, and federal plants need no FERC authorization. The source's name: FcExpire. |
| `mode` | The plant's mode of operation (Run-of-river, Peaking, Canal/Conduit and the others) | none | Type: text. values: Canal/Conduit, Intermediate Peaking, Peaking, Reregulating, Run-of-river, Run-of-river/Peaking, Run-of-river/Upstream Peaking, Unknown (read 2026-11-20). An empty cell: ORNL gives no mode. The source's name: Mode. |
| `permitting` | The permitting agency or authorization (FERC License, FERC Exemption, Reclamation, USACE, TVA and the others) | none | Type: text. values: FERC Exemption, FERC License, FERC Qualifying Conduit, LOPP, Non-FERC regulated, Not Required, Reclamation, Reclamation LOPP, Reclamation Others, Reclamation Transferred, TVA, USACE, Unknown (read 2026-11-20). An empty cell: ORNL gives none (2 plants). The source's name: Pm_Type. |
| `units` | The total number of generators in the plant | count | Unit: count. Type: integer. values: 1, 10, 11, 12, 13, 14, 15, 16, 19, 2, 20, 21, 24, 27, 3, 33, 4, 5, 6, 7, 73, 8, 9 (read 2026-11-20). An empty cell: ORNL gives no number (2 plants). The source's name: Number_of_Units. |
| `hy_mw` | The plant's conventional hydro capacity (its pumped storage units excluded) | MW | Unit: MW. Type: number. lowest 5e-05, highest 6495.0; 761 distinct values (read 2026-11-20). An empty cell: A pumped storage plant with no conventional units. The source's name: HY_MW. |
| `hy_avg_mwh` | The plant's average annual net hydro generation since 2002, or the estimate stated in its FERC authorization | MWh | Unit: MWh. Type: number. lowest 0.012, highest 19194991.32; 1808 distinct values (read 2026-11-20). An empty cell: ORNL gives none. The source's name: HY_MWh. |
| `hy_capacity_factor_pct` | The hydro capacity factor: net hydro generation over hydro capacity times the hours of a year, percent | pct | Unit: pct. Type: number. lowest 0.0273972602739726, highest 6019.85901826484; 1858 distinct values (read 2026-11-20). An empty cell: ORNL gives none (it blanks factors outside 0 to 120 percent). The source's name: HY_Pf. |
| `hy_first_year` | The year the plant's first conventional hydro generator came online | none | Type: integer. lowest 1891, highest 2024; 131 distinct values (read 2026-11-20). An empty cell: ORNL gives no year. The source's name: HY_OpYear. |
| `psh_mw` | The plant's pumped storage capacity | MW | Unit: MW. Type: number. lowest 0.14, highest 2862.0; 40 distinct values (read 2026-11-20). An empty cell: Not a pumped storage plant. The source's name: PSH_MW. |
| `psh_avg_mwh` | The plant's average annual gross pumped storage generation since 2002, or the estimate stated in its FERC authorization | MWh | Unit: MWh. Type: number. lowest 13908.04, highest 3809539.67; 39 distinct values (read 2026-11-20). An empty cell: Not a pumped storage plant, or ORNL gives none. The source's name: PSH_MWh. |
| `psh_capacity_factor_pct` | The pumped storage capacity factor: gross pumped storage generation over its capacity times the hours of a year, percent | pct | Unit: pct. Type: number. lowest 3.08618663039871, highest 34.2278807413376; 39 distinct values (read 2026-11-20). An empty cell: Not a pumped storage plant, or ORNL gives none. The source's name: PSH_Pf. |
| `psh_first_year` | The year the plant's first pumped storage generator came online | none | Type: integer. values: 1927, 1928, 1954, 1956, 1961, 1963, 1965, 1967, 1968, 1970, 1971, 1972, 1973, 1974, 1977, 1978, 1979, 1981, 1984, 1985, 1987, 1991, 1993, 1995, 2002 (read 2026-11-20). An empty cell: Not a pumped storage plant, or ORNL gives no year. The source's name: PSH_OpYear. |
| `waterway` | The waterway where the plant is located, as ORNL writes it | none | Type: text. for example -99 (canal), ALDER BROOK, ANCHORAGE WATER & WASTEWATER PL; 1149 distinct values (read 2026-11-20). An empty cell: ORNL gives none. The source's name: Water. |
| `huc` | The 12-digit hydrologic unit code (HUC12, the watershed) of the plant, held as a number as ORNL gives it (the plant file's field description says 10-digit, the unit file's says 12-digit) | none | Type: number. lowest 10100040901.0, highest 210100050202.0; 1621 distinct values (read 2026-11-20). An empty cell: ORNL gives none (3 plants). The source's name: HUC12_All. |
| `nerc_region` | The plant's North American Electric Reliability Corporation region (WECC, NPCC, SERC and the others) | none | Type: text. values: MRO, NPCC, RFC, SERC, SPP, TRE, WECC (read 2026-11-20). An empty cell: ORNL gives none. The source's name: NERC. |
| `balancing_authority` | The code of the plant's balancing authority (the grid operator of its area) | none | Type: text. for example AECI, AVA, BANC; 44 distinct values (read 2026-11-20). An empty cell: ORNL gives none. The source's name: BACode. |
| `eia_sector` | EIA's sector name of the plant (Electric Utility, IPP Non-CHP and the others) | none | Type: text. values: Commercial CHP, Commercial Non-CHP, Electric Utility, IPP, IPP CHP, IPP Non-CHP, Industrial, Industrial CHP, Industrial Non-CHP (read 2026-11-20). An empty cell: ORNL gives none. The source's name: Sector. |
| `transmission_owner` | The owner of the transmission or distribution system the plant connects to | none | Type: text. for example AEP Texas Central Company, ALLETE, Inc., Alabama Power Co; 232 distinct values (read 2026-11-20). An empty cell: ORNL gives none. The source's name: Trans. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ornl_eha_hydropower_plants.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
