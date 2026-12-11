# `utility_service_territories`

One utility serving one county of one state or territory, as EIA's Form EIA-861 service territory sheet lists the pair for 2025.

| | |
|---|---|
| Shape | entities (utility family; tier source) |
| Keys | entity_id |
| Time | No time column; vintage is 'EIA-861 2025', the data year. A snapshot as read on its retrieved_at. |
| Span | 2026-10-21T16:56:34Z to 2026-10-21T16:56:34Z (snapshot) |
| Rows | 11,893 in the staged file; 11,893 in coverage.csv; 11,893 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T16:56:34Z to 2026-10-21T16:56:34Z (each row's retrieved_at); header: Retrieved: 20261022T094654Z (UTC) by warehouse/connectors/eia861_territories.py (the zip as saved by an earlier run: 2026-10-21T16:56:34Z) |
| Revisions | One data year a run; a run replaces the table whole, so it holds one year. |
| Staged from | this machine's warehouse/output |
| Units | MW; degree |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Form EIA-861 Annual Electric Power Industry Report, service territories, https://www.eia.gov/electricity/data/eia861/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Form EIA-861"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/utility_service_territories.md |

## Cite

U.S. Energy Information Administration (EIA). Form EIA-861 Annual Electric Power Industry Report, service territories. Via the Energy Research Warehouse (ERW), table `utility_service_territories`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: eia861:<utility number>:<state>:<county>. Type: text. for example eia861:10000:KS:Anderson, eia861:10000:KS:Bourbon, eia861:10000:KS:Coffey; more than 5000 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: Always utility. Type: text. values: utility (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Here: The utility's name as EIA writes it. Type: text. for example 4-County Electric Power Assn, A & N Electric Coop, AEP Texas Central Company; 2909 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state> of the county. Type: text. for example US-AK, US-AL, US-AR; 56 distinct values (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Unit: MW. Type: empty. no cell holds a value (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:eia861_territory (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/electricity/data/eia861/zip/f8612025.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T16:56:34Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: EIA-861 <data year>, not a time. Type: text. values: EIA-861 2025 (read 2026-11-20). |
| `x_utility_number` | EIA's utility identifier, the key of eia861_utility_sales and of OpenEI's eiaid | none | Type: integer. lowest 34, highest 66866; 2909 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Utility Number. |
| `x_state` | The state or territory, two-letter postal code | none | Type: text. for example AK, AL, AR; 56 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: State. |
| `x_county` | EIA's county name (no FIPS code) | none | Type: text. for example Abbeville, Acadia, Accomack; 1932 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: County. |
| `x_short_form` | Y when the utility filed EIA's short form | none | Type: text. values: Y (read 2026-11-20). An empty cell: The utility did not file the short form. The source's name: Short Form. |
| `x_data_year` | The data year of EIA's sheet | none | Type: integer. values: 2025 (read 2026-11-20). An empty cell: never empty. The source's name: Data Year. |
| `x_sheet` | The sheet of EIA's workbook the row is from: Counties_States, or Counties_Territories (Puerto Rico and the other territories) | none | Type: text. values: Counties_States, Counties_Territories (read 2026-11-20). An empty cell: never empty. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/utility_service_territories.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
