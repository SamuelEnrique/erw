# `eia_biofuel_plants`

One fuel ethanol, biodiesel or renewable diesel plant's production capacity as of 1 January of one year (Form EIA-819); a plant appears once a year.

| | |
|---|---|
| Shape | entities (eia family; tier source) |
| Keys | entity_id |
| Time | No time column. status_date is the 1 January the capacity is as of; x_year names that year. |
| Span | 2026-10-23T18:54:11Z to 2026-10-23T18:54:53Z (snapshot) |
| Rows | 511 in the staged file; 511 in coverage.csv; 511 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T18:54:11Z to 2026-10-23T18:54:53Z (each row's retrieved_at); header: Retrieved: 20261023T185742Z (UTC) by warehouse/connectors/eia_biofuels_capacity.py |
| Revisions | Rewritten whole by each run (write_snapshot); vintage is each workbook's last-modified time. |
| Staged from | this machine's warehouse/output |
| Units | MW; degree; kbbl/d; million gallons per year |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), U.S. Biofuels Plant Production Capacity; U.S. Fuel Ethanol, Biodiesel, and Renewable Diesel Fuel and Other Biofuels Plant Production Capacity, https://www.eia.gov/biofuels/capacity/ |
| License | public (EIA: "U.S. government publications are in the public domain"; cite "U.S. Energy Information Administration"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_biofuel_plants.md |

## Cite

U.S. Energy Information Administration (EIA). U.S. Biofuels Plant Production Capacity; U.S. Fuel Ethanol, Biodiesel, and Renewable Diesel Fuel and Other Biofuels Plant Production Capacity. Via the Energy Research Warehouse (ERW), table `eia_biofuel_plants`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: eia_biofuel:<year>:<fuel>:<state>:<n>, n the plant's place among its year, fuel and state in EIA's workbook. Type: text. for example eia_biofuel:2025:biodiesel:al:1, eia_biofuel:2025:biodiesel:ar:1, eia_biofuel:2025:biodiesel:ca:1; 511 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: plant on every row. Type: text. values: plant (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Here: The facility (2026); the city for 2025, whose sheets name no facility. Type: text. for example ABERDEEN II, ADAMS, ADKINS ENERGY; 469 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state> of the plant. Type: text. for example US-AL, US-AR, US-CA; 39 distinct values (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Here: Not filled: the capacities are in gallons and barrels, in x_ columns. Unit: MW. Type: empty. no cell holds a value (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: active on every row. Type: text. values: active (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Here: The 1 January the capacity is as of. Type: date. values: 2025-01-01, 2026-01-01 (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Here: The entity or respondent as EIA writes it. Type: text. for example ABSOLUTE ENERGY LLC, ACE ETHANOL LLC, ADKINS ENERGY LLC; 462 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:biofuels_capacity (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/biofuels/biodiesel/capacity/biodieselcapacity.xlsx, https://www.eia.gov/biofuels/capacity/biofuelscapacity.xlsx, https://www.eia.gov/biofuels/renewable/capacity/renewablescapacity.xlsx, https://www.eia.gov/petroleum/ethanolcapacity/ethanolcapacity.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T18:54:11Z, 2026-10-23T18:54:13Z, 2026-10-23T18:54:14Z, 2026-10-23T18:54:53Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's last-modified time from EIA's server. Type: utc time. values: 2025-09-19T19:11:44Z, 2025-09-19T20:23:45Z, 2025-09-22T16:47:13Z, 2026-09-09T21:16:23Z (read 2026-11-20). |
| `x_year` | The year whose 1 January the capacity is as of | none | Type: integer. values: 2025, 2026 (read 2026-11-20). An empty cell: never empty. |
| `x_fuel` | The fuel: ethanol, biodiesel, or renewable diesel and other biofuels | none | Type: text. values: biodiesel, ethanol, renewable_diesel_and_other (read 2026-11-20). An empty cell: never empty. |
| `x_facility_type` | EIA's facility type (2026); for 2025 the workbook's fuel in the combined report's words | none | Type: text. values: Biodiesel, Ethanol, Renewable Diesel Fuel and Other Biofuels (read 2026-11-20). An empty cell: never empty. The source's name: Facility type. |
| `x_padd` | The Petroleum Administration for Defense District (PADD, EIA's fuel-supply region) of the plant | none | Type: text. values: PADD 1, PADD 2, PADD 3, PADD 4, PADD 5 (read 2026-11-20). An empty cell: never empty. The source's name: PADD. |
| `x_city` | The plant's city as the 2025 workbooks print it | none | Type: text. for example Aberdeen, Adams, Adrian; 231 distinct values (read 2026-11-20). An empty cell: A 2026 row (the 2026 workbook names the facility, not the city). The source's name: City. |
| `x_capacity_mmgal_per_year` | What the plant can make in a year, million gallons, as published ((s) is less than 0.5) | million gallons per year | Unit: million gallons per year. Type: text. for example (s), 0, 1; 142 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Capacity (MMgal/yr). |
| `x_capacity_kbbl_per_day` | What the plant can make in a day, thousand barrels, as published ((s) is less than 0.5) | kbbl/d | Unit: kbbl/d. Type: text. for example (s), 0, 1; 29 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Capacity (Mb/d). |
| `x_coprocessing` | yes where EIA's footnote marks a refinery co-processing renewable feedstock with petroleum | none | Type: text. values: yes (read 2026-11-20). An empty cell: EIA marks no co-processing. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_biofuel_plants.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
