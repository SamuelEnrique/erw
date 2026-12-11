# `boem_renewable_leases`

One renewable energy lease or grant on the Outer Continental Shelf, as BOEM's Lease and Grant Information page lists it.

| | |
|---|---|
| Shape | entities (boem family; tier source) |
| Keys | entity_id |
| Time | No time column; status_date is not filled. |
| Span | 2026-10-21T18:33:10Z to 2026-10-21T18:33:10Z (snapshot) |
| Rows | 52 in the staged file; 52 in coverage.csv; 52 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T18:33:10Z to 2026-10-21T18:33:10Z (each row's retrieved_at); header: Retrieved: 20261021T183310Z (UTC) by warehouse/connectors/boem_leases.py |
| Revisions | A snapshot; each run replaces the table whole, and a lease that leaves BOEM's page leaves the table. vintage is not filled (the page carries no date). |
| Staged from | this machine's warehouse/output |
| Units | MW; degree |
| Publishers | Bureau of Ocean Energy Management (BOEM) |
| Source | Bureau of Ocean Energy Management (BOEM), Renewable energy Lease and Grant Information, https://www.boem.gov/renewable-energy/lease-and-grant-information |
| License | public (a work of the U.S. government; credit BOEM as the source). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/boem_renewable_leases.md |

## Cite

Bureau of Ocean Energy Management (BOEM). Renewable energy Lease and Grant Information. Via the Energy Research Warehouse (ERW), table `boem_renewable_leases`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: boem:<lease or grant number>. Type: text. for example boem:ocs-a_0472, boem:ocs-a_0473, boem:ocs-a_0474; 52 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: Always project. Type: text. values: project (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Type: text. for example Atlantic Offshore Wind, Atlantic Shores North, Atlantic Shores South; 43 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Always US: the page names no state. Type: text. values: US (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Unit: MW. Type: empty. no cell holds a value (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: active for BOEM's Active, empty for its other words (kept in boem_status). Type: text. values: active (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Here: The lessee or grantee. Type: text. for example Atlantic Shores Offshore Wind Bight, LLC, Atlantic Shores Offshore Wind Project 1, LLC; Atlantic Shores Offshore Wind Project 2, LLC, Atlantic Shores Offshore Wind, LLC; 48 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: boem:lease_and_grant_information (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.boem.gov/renewable-energy/lease-and-grant-information (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T18:33:10Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `lease_number` | BOEM's lease or grant number (OCS-A 0472) | none | Type: text. for example OCS-A 0472, OCS-A 0473, OCS-A 0474; 52 distinct values (read 2026-11-20). An empty cell: never empty. |
| `lessee` | The lessee or grantee, as BOEM names it | none | Type: text. for example Atlantic Shores Offshore Wind Bight, LLC, Atlantic Shores Offshore Wind Project 1, LLC; Atlantic Shores Offshore Wind Project 2, LLC, Atlantic Shores Offshore Wind, LLC; 48 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Lessee or Grantee. |
| `authorization` | BOEM's authorization resource type (Commercial Lease, Interim Policy Lease, Research Lease, Right of Way Grant); a trailing '*' is BOEM's mark for a non-competitive lease | none | Type: text. values: Commercial Lease, Commercial Lease*, Interim Policy Lease*, Research Lease, Research Lease*, Right of Way Grant (read 2026-11-20). An empty cell: never empty. The source's name: Authorization Resource Type. |
| `resource_type` | BOEM's resource type (Wind, Marine Hydrokinetic, Marine Hydrokinetic Wind) | none | Type: text. values: Marine Hydrokinetic, Marine Hydrokinetic Wind, Wind (read 2026-11-20). An empty cell: never empty. The source's name: Resource Type. |
| `effective_year` | The lease's effective year, as BOEM gives it | none | Type: integer. values: 2009, 2010, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024 (read 2026-11-20). An empty cell: never empty. |
| `boem_status` | BOEM's own status word (Active, Cancelled, Relinquished, Expired, Consolidated) | none | Type: text. values: Active, Cancelled, Consolidated, Expired, Relinquished (read 2026-11-20). An empty cell: never empty. The source's name: Status. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/boem_renewable_leases.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
