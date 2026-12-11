# `eia_county_region`

One county of the lower 48 states and the District of Columbia, with the balancing authority (grid operator area) and EIA region it is assigned to by the ERW's rule from EIA-861.

| | |
|---|---|
| Shape | entities (eia family; tier derived) |
| Keys | entity_id |
| Time | No time column. vintage names the EIA-861 data year (2025); the table is a snapshot as built on its retrieved_at. |
| Span | 2026-11-18T01:27:47Z to 2026-11-18T01:27:52Z (snapshot) |
| Rows | 3,117 in the staged file; 3,117 in coverage.csv; 3,117 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-11-18T01:27:47Z to 2026-11-18T01:27:52Z (each row's retrieved_at); header: Retrieved: 20261118T012746Z (UTC) by warehouse/derived/eia_county_region.py |
| Revisions | Rewritten whole by each run of the builder (write_snapshot); vintage holds the EIA-861 data year used. |
| Staged from | this machine's warehouse/output |
| Units | MW; degree |
| Publishers | Census Bureau |
| Source | Energy Research Warehouse (from EIA-861, EIA-930 and Census Bureau data), County to balancing authority and EIA region, https://github.com/SamuelEnrique/erw/blob/main/docs/methods/county_population_and_regions.md |
| License | public (derived by the ERW from U.S. Energy Information Administration and U.S. Census Bureau data). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/county_population_and_regions.md |

## Cite

Energy Research Warehouse (from EIA-861, EIA-930 and Census Bureau data). County to balancing authority and EIA region. Via the Energy Research Warehouse (ERW), table `eia_county_region`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: census:county:<five-digit FIPS code>. Type: text. for example census:county:01001, census:county:01003, census:county:01005; 3117 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: county on every row. Type: text. values: county (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Here: The Census Bureau's county name (the newest it prints). Type: text. for example Abbeville County, Acadia Parish, Accomack County; 1852 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state> of the county. Type: text. for example US-AL, US-AR, US-AZ; 49 distinct values (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Unit: MW. Type: empty. no cell holds a value (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:eia_county_region (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Here: The ERW method note of the rule, since the table is derived. Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/county_population_and_regions.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-18T01:27:47Z, 2026-11-18T01:27:48Z, 2026-11-18T01:27:49Z, 2026-11-18T01:27:50Z, 2026-11-18T01:27:51Z, 2026-11-18T01:27:52Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Text naming the EIA-861 data year (EIA-861 2025), not a UTC time. Type: text. values: EIA-861 2025 (read 2026-11-20). |
| `x_state` | The county's state, two-letter postal code | none | Type: text. for example AL, AR, AZ; 49 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_fips` | The county's five-digit FIPS code (state and county), the Census Bureau's | none | Type: integer. lowest 1001, highest 56045; 3117 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_ba_primary` | The county's primary balancing authority, EIA-930 code: the one whose serving utilities have the most retail customers in the state | none | Type: text. for example AECI, AVA, AZPS; 37 distinct values (read 2026-11-20). An empty cell: No balancing authority: EIA-861 lists no utility for the county, or its utilities name none (x_basis says which). |
| `x_region` | The primary balancing authority's EIA-930 region (CAL, TEX, MIDW and the others), from the newest EIA-930 BALANCE file | none | Type: text. values: CAL, CAR, CENT, FLA, MIDA, MIDW, NE, NW, NY, SE, SW, TEN, TEX (read 2026-11-20). An empty cell: No primary balancing authority, or the newest EIA-930 BALANCE file gives it no region. The source's name: Region. |
| `x_shared` | Y when EIA-861 lists utilities of more than one balancing authority in the county, else N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: never empty. |
| `x_bas` | Every balancing authority listed in the county, each with its serving utilities' retail customers in the state and how many utilities, separated by semicolons, primary first | none | Type: text. for example AECI (104,240 customers, 3 utilities), AECI (111,764 customers, 4 utilities), AECI (124,585 customers, 4 utilities); 2115 distinct values (read 2026-11-20). An empty cell: No balancing authority (see x_basis). |
| `x_regions` | The EIA-930 regions of every listed balancing authority, separated by semicolons | none | Type: text. for example CAL, CAL;NW, CAL;NW;SW; 37 distinct values (read 2026-11-20). An empty cell: No balancing authority, or none of the listed ones has a region in the BALANCE file. |
| `x_ba_by_count` | The balancing authority with the most serving utilities in the county (the other rule, kept for a reader who prefers it) | none | Type: text. for example AECI, AVA, AZPS; 40 distinct values (read 2026-11-20). An empty cell: No balancing authority (see x_basis). |
| `x_utilities` | EIA-861 utility numbers of every utility EIA lists as serving the county, separated by semicolons | none | Type: text. for example 10000;10005;15336;16854;1726, 10000;10005;16854;22500;2551, 10000;10005;16854;2270; 2624 distinct values (read 2026-11-20). An empty cell: EIA-861 lists no utility for the county. |
| `x_basis` | How the county's balancing authority was decided (one, shared with the primary by customers, or why there is none) | none | Type: text. values: its utilities name no balancing authority in EIA-861's sales file, no utility listed by EIA-861 for this county, one balancing authority, shared: primary by the serving utilities' customers in the state (read 2026-11-20). An empty cell: never empty. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_county_region.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
