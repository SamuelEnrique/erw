# `nrc_power_reactors`

One US power reactor unit, operating (on the NRC's List of Power Reactor Units) or in decommissioning (the NRC's decommissioning dataset), with the NRC datasets' licensing dates and capacity.

| | |
|---|---|
| Shape | entities (nrc family; tier source) |
| Keys | entity_id |
| Time | No time column; status_date is the shutdown date for a retired unit. vintage is when the NRC's list or dataset was published or modified (UTC). |
| Span | 2026-10-23T09:52:20Z to 2026-10-23T09:53:52Z (snapshot) |
| Rows | 130 in the staged file; 130 in coverage.csv; 130 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T09:52:20Z to 2026-10-23T09:53:52Z (each row's retrieved_at); header: Retrieved: 20261023T095524Z (UTC) by warehouse/connectors/nrc_reactors.py; the list retrieved 2026-10-23T09:53:52Z, the datasets 2026-10-23T09:52:19Z (last modified 2025-09-02T06:36:30Z and 2025-09-02T06:28:09Z) |
| Revisions | A snapshot; each run replaces the table whole, asking for the list again and reusing the saved datasets. |
| Staged from | this machine's warehouse/output |
| Units | MW; MWt; degree |
| Publishers | NRC |
| Source | U.S. Nuclear Regulatory Commission (NRC), List of Power Reactor Units; operating and decommissioning reactors datasets, https://www.nrc.gov/reactors/operating/list-power-reactor-units.html |
| License | public (the NRC's website is a U.S. Government Work, not subject to copyright; read 16 of license_reads.csv). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/nrc_power_reactors.md |

## Cite

U.S. Nuclear Regulatory Commission (NRC). List of Power Reactor Units; operating and decommissioning reactors datasets. Via the Energy Research Warehouse (ERW), table `nrc_power_reactors`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: nrc_reactor:<docket number>. Type: text. for example nrc_reactor:00500010, nrc_reactor:05000003, nrc_reactor:05000016; 130 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: Always generator (a reactor unit). Type: text. values: generator (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Here: The list's name (the dataset's for a retired unit). Type: text. for example Arkansas Nuclear 1, Arkansas Nuclear 2, Beaver Valley 1; 130 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state> from the location's last two letters; empty where none is read. Type: text. for example US-AL, US-AR, US-AZ; 36 distinct values (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Here: The operating dataset's Capacity MWe. Unit: MW. Type: number. lowest 519.0, highest 1401.0; 84 distinct values (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: operating (on the list) or retired (in decommissioning). Type: text. values: operating, retired (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Here: A retired unit's shutdown date. Type: date. earliest 1963-12-19, latest 2021-04-30; 33 distinct values (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Here: The list's owner and operator. Type: text. for example Ameren UE, Arizona Public Service Co., Constellation Energy Generation, LLC; 29 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: nrc:power_reactors (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.nrc.gov/reactors/operating/list-power-reactor-units.html, https://www.nrc.gov/sites/default/files/doc_library/cdn/legacy/reading-rm/doc-collections/datasets/reactors-decommissioning.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T09:52:20Z, 2026-10-23T09:53:52Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: utc time. values: 2025-09-02T06:28:09Z, 2026-10-22T21:29:39Z (read 2026-11-20). |
| `x_docket` | The NRC docket number of the unit | none | Type: integer. lowest 500010, highest 50000289; 130 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_license_number` | The unit's NRC license number, from the list | none | Type: text. for example DPR-18, DPR-19, DPR-20; 95 distinct values (read 2026-11-20). An empty cell: A unit in decommissioning (not on the list). The source's name: License Number. |
| `x_reactor_type` | The reactor type (PWR, BWR and others), from the list or the dataset | none | Type: text. values: BWR, BWR-MARK 1, Experimental Superheat Reactor, HTG, PWR, PWR CE, SCF (read 2026-11-20). An empty cell: never empty. The source's name: Reactor Type. |
| `x_location` | The unit's location in the NRC's words (for example '11 miles SE of Ottawa, IL') | none | Type: text. for example 10 miles SE of Ft. Pierce, FL, 11 miles SE of Ottawa, IL, 12 miles WSW of San Luis Obispo, CA; 82 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Location. |
| `x_nrc_region` | The NRC region (1 to 4), from the list | none | Type: integer. values: 1, 2, 3, 4 (read 2026-11-20). An empty cell: A unit in decommissioning. The source's name: NRC Region. |
| `x_dataset_year` | The datasets' Year of Update | none | Type: integer. values: 2022 (read 2026-11-20). An empty cell: On the list but not in the dataset (2 units). The source's name: Year of Update. |
| `x_architect_engineer` | The unit's architect-engineer, as the operating dataset abbreviates it | none | Type: text. values: AEP, B&R, BECH, DBDB, DUKE, EBSO, FLUR, G&H, GIL, NIAG, PG&E, PSEG, S&L, S&W, SBEC, SSI, TVA, UE&C, Westinghouse (read 2026-11-20). An empty cell: A unit in decommissioning, or not in the dataset. The source's name: Architect-Engineer. |
| `x_closure_estimate` | The estimated closure year of a unit in decommissioning | none | Type: integer. values: 2019, 2020, 2025, 2030, 2031, 2032, 2034, 2036, 2053, 2056, 2073, 2074, 2076, 2078, 2079, 2080 (read 2026-11-20). An empty cell: An operating unit, or no estimate given. The source's name: Closure Date Est.. |
| `x_commercial_operation` | The date the unit began commercial operation | none | Type: date. earliest 1969-12-01, latest 2016-10-19; 91 distinct values (read 2026-11-20). An empty cell: A unit in decommissioning, or not in the dataset. The source's name: Commercial Operation. |
| `x_construction_permit` | The date the construction permit was issued | none | Type: date. earliest 1965-04-12, latest 1978-01-27; 63 distinct values (read 2026-11-20). An empty cell: A unit in decommissioning, or not in the dataset. The source's name: Construction Permit Issued. |
| `x_constructor` | The unit's constructor, as the operating dataset abbreviates it | none | Type: text. values: AEP, B&R, B&W, BALD, BECH, BRRT, CWE, DANI, DUKE, EBSO, GPC, KAIS, NSP, PG&E, S&W, SNC, TVA, UE&C (read 2026-11-20). An empty cell: A unit in decommissioning, or not in the dataset. The source's name: Constructor Name. |
| `x_containment_type` | The reactor and containment type | none | Type: text. values: BWR-MARK 1, BWR-MARK 2, BWR-MARK 3, PWR - Freestanding steel vessel with shield building, PWR-DRYAMB, PWR-DRYSUB, PWR-ICECND (read 2026-11-20). An empty cell: A unit in decommissioning, or not in the dataset. The source's name: Reactor and Containment Type. |
| `x_dataset_name` | The unit's name in the NRC dataset | none | Type: text. for example Arkansas Nuclear One, Unit 1, Arkansas Nuclear One, Unit 2, Beaver Valley Power Station, Unit 1; 128 distinct values (read 2026-11-20). An empty cell: On the list but not in the dataset (2 units). The source's name: Plant Name, Unit Number (operating); Unit (decommissioning). |
| `x_decommissioning_alternative` | The decommissioning alternative selected (DECON or SAFSTOR) | none | Type: text. values: DECON, SAFSTOR (read 2026-11-20). An empty cell: An operating unit. The source's name: Decommissioning Alternative Selected. |
| `x_license_expires` | The date the operating license expires | none | Type: date. earliest 2024-11-02, latest 2062-08-03; 90 distinct values (read 2026-11-20). An empty cell: A unit in decommissioning, or not in the dataset. The source's name: Operating License Expires. |
| `x_license_status` | The current license status of a unit in decommissioning (DECON Completed, DECON In Progress, SAFSTOR) | none | Type: text. values: DECON Completed, DECON In Progress, SAFSTOR (read 2026-11-20). An empty cell: An operating unit, or none given. The source's name: Current License Status. |
| `x_license_terminated` | The date the operating license was terminated (a unit in decommissioning) | none | Type: date. values: 1995-04-11, 1997-08-05, 2005-05-23, 2005-09-30, 2005-11-07, 2007-01-08, 2007-07-27, 2007-08-10, 2007-11-26, 2009-09-25 (read 2026-11-20). An empty cell: An operating unit, or the license not terminated. The source's name: Operating License (OL) Terminated. |
| `x_licensed_mwt` | The licensed thermal power of the reactor | MWt | Unit: MWt. Type: number. lowest 12.5, highest 4408.0; 79 distinct values (read 2026-11-20). An empty cell: On the list but not in the dataset (2 units). The source's name: Licensed MWt (operating); MWt (decommissioning). |
| `x_licensee` | The licensee | none | Type: text. for example Arizona Public Service Company, Calvert Cliffs Nuclear Power Plant, LLC – Owner<br> Constellation Energy Generation, LLC – Operator, Comanche Peak Power Company LLC – Owner<br>Vistra Operations Company LLC – Operator; 30 distinct values (read 2026-11-20). An empty cell: A unit in decommissioning, or not in the dataset. The source's name: Licensee. |
| `x_nsss` | The nuclear steam system supplier and design type (the vendor, as the dataset abbreviates it) | none | Type: text. values: AC, B&W, B&W LLP, B&W RLP, CE, CE80-2L, COMB CE, GA, GE, GE 2, GE 3, GE 4, GE 5, GE 6, WEST 2LP, WEST 3LP, WEST 4LP, West, West 2LP, Westinghouse (read 2026-11-20). An empty cell: On the list but not in the dataset (2 units). The source's name: Nuclear Steam System Supplier and Design Type (operating); NSSS Vendor (decommissioning). |
| `x_operating_license` | The date the operating license was issued | none | Type: date. earliest 1957-08-31, latest 2022-08-03; 123 distinct values (read 2026-11-20). An empty cell: On the list but not in the dataset (2 units). The source's name: Operating License Issued. |
| `x_parent_company` | The parent company, as the dataset names it (its Parent Company Utility Name) | none | Type: text. values: AmerenUE, Arizona Public Service Company, Constellation Energy Corporation, DTE Electric Company (DTE), Dominion Generation, Duke Energy, Energy Harbor Corp., Energy Northwest, Entergy Nuclear Operations, Inc., Indiana Michigan Power Company, Nebraska Public Power District, NextEra Energy, Inc. with principal subsidiaries Florida Power & Light Co. and NextEra Energy Resources, LLC, Northern States Power Company Minnesota doing business as Xcel Energy, PSEG Nuclear, LLC, Pacific Gas & Electric Company, STP Nuclear Operating Company, Southern Nuclear Operating Company, Talen Energy Corporation, Tennessee Valley Authority, Vistra Energy Corp., Wolf Creek Nuclear Operating Corporation (read 2026-11-20). An empty cell: A unit in decommissioning, or not in the dataset. The source's name: Parent Company Utility Name. |
| `x_renewed_license` | The date the renewed operating license was issued, or words where the dataset holds words (Application Withdrawn) | none | Type: text. for example 2000-03-23, 2000-05-23, 2001-06-20; 49 distinct values (read 2026-11-20). An empty cell: A unit in decommissioning, not in the dataset, or no renewal. The source's name: Renewed Operating License Issued. |
| `x_shut_down` | The date a unit in decommissioning shut down | none | Type: date. earliest 1963-12-19, latest 2021-04-30; 33 distinct values (read 2026-11-20). An empty cell: An operating unit. The source's name: Shut Down. |
| `x_subsequent_renewal` | The date the subsequent renewed operating license was issued | none | Type: date. values: 2019-12-04, 2020-03-05, 2021-05-04 (read 2026-11-20). An empty cell: No subsequent renewal issued. The source's name: Subsequent Renewed Operating License Issued. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/nrc_power_reactors.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
