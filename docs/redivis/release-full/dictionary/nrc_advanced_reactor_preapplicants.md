# `nrc_advanced_reactor_preapplicants`

One applicant, vendor or research or test reactor that the NRC's pre-application table for advanced reactors lists, by technology.

| | |
|---|---|
| Shape | entities (nrc family; tier source) |
| Keys | entity_id |
| Time | No time column; the table is a snapshot of the NRC's pre-application page as read; vintage is the page's last-modified time (UTC). |
| Span | 2026-10-23T15:09:52Z to 2026-10-23T15:09:52Z (snapshot) |
| Rows | 43 in the staged file; 43 in coverage.csv; 43 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T15:09:52Z to 2026-10-23T15:09:52Z (each row's retrieved_at); header: Retrieved: 20261023T162442Z (UTC) by warehouse/connectors/nrc_new_reactors.py |
| Revisions | A snapshot, written whole by each run from the page as read. |
| Staged from | this machine's warehouse/output |
| Units | MW; degree |
| Publishers | NRC |
| Source | U.S. Nuclear Regulatory Commission (NRC), Advanced Reactors: application projects and pre-application activities, https://www.nrc.gov/facilities-safety/new-reactors/advanced-reactors/who-were-working-with |
| License | public (NRC: "a U.S. Government Work under federal copyright law and as such, it is not subject to copyright"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/nrc_new_reactors.md |

## Cite

U.S. Nuclear Regulatory Commission (NRC). Advanced Reactors: application projects and pre-application activities. Via the Energy Research Warehouse (ERW), table `nrc_advanced_reactor_preapplicants`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: nrc_preapp:<the name as the page writes it>. Type: text. for example nrc_preapp:aalo-atomics-idaho-nuclear-project, nrc_preapp:abilene-christian-university, nrc_preapp:advanced-float-co-ltd; 43 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: Always company. Type: text. values: company (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Here: As the NRC's table writes it; a link's text kept as written. Type: text. for example ARC Clean Technology, Aalo Atomics, Abilene Christian University; 43 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Unit: MW. Type: empty. no cell holds a value (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: Not filled: no cell holds a value (activity is in x_active). Type: empty. no cell holds a value (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: nrc:new_reactors (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.nrc.gov/facilities-safety/new-reactors/advanced-reactors/who-were-working-with/pre-application-activities (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T15:09:52Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The page's last-modified time as the NRC's server gave it, UTC. Type: utc time. values: 2026-10-23T13:32:13Z (read 2026-11-20). |
| `x_technology` | The technology column of the NRC's table the name sits in (High Temperature Gas Reactors, Light Water Reactors, Liquid Metal Cooled Reactors, Molten Salt Reactors, Other Designs) | none | Type: text. values: High Temperature Gas Reactors, Light Water Reactors, Liquid Metal Cooled Reactors, Molten Salt Reactors / Molten Chloride Fast Reactors, Other Designs/ Not Specified (read 2026-11-20). An empty cell: In no column of the table (Westinghouse eVinci, named only among the inactive projects). |
| `x_microreactor` | yes where the NRC's table marks the design a microreactor (its '*'), else no | none | Type: text. values: no, yes (read 2026-11-20). An empty cell: never empty. |
| `x_active` | no for the 'Inactive Projects' the page names after the table, else yes | none | Type: text. values: no, yes (read 2026-11-20). An empty cell: never empty. |
| `x_page` | The address of the NRC page the name links to | none | Type: text. for example https://www.nrc.gov/facilities-safety/new-reactors/advanced-reactors/who-were-working-with/pre-application-activities/aalo-atomics-idaho-nuclear-project, https://www.nrc.gov/facilities-safety/new-reactors/advanced-reactors/who-were-working-with/pre-application-activities/abilene-christian-university, https://www.nrc.gov/facilities-safety/new-reactors/advanced-reactors/who-were-working-with/pre-application-activities/advanced-float-co-ltd; 43 distinct values (read 2026-11-20). An empty cell: never empty. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/nrc_advanced_reactor_preapplicants.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
