# `eia860_generator_owners`

One owner's share of one jointly owned generator, from Form EIA-860's owner schedule (schedule 4), data year 2025.

| | |
|---|---|
| Shape | entities (eia860 family; tier source) |
| Keys | entity_id |
| Time | No time column; vintage is the data year (2025). status_date is empty. |
| Span | 2026-10-23T03:33:49Z to 2026-10-23T03:33:49Z (snapshot) |
| Rows | 5,680 in the staged file; 5,680 in coverage.csv; 5,680 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T03:33:49Z to 2026-10-23T03:33:49Z (each row's retrieved_at); header: Retrieved: 20261023T071356Z (UTC) by warehouse/connectors/eia860_schedules.py (the zip retrieved 2026-10-23T03:33:49Z) |
| Revisions | A snapshot; each run replaces the table whole with the newest final year EIA's page links, so an earlier year is not kept. |
| Staged from | this machine's warehouse/output |
| Units | MW; degree; ratio |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Form EIA-860 Annual Electric Generator Report, the owners of jointly owned generators, https://www.eia.gov/electricity/data/eia860/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Form EIA-860"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia860_schedules.md |

## Cite

U.S. Energy Information Administration (EIA). Form EIA-860 Annual Electric Generator Report, the owners of jointly owned generators. Via the Energy Research Warehouse (ERW), table `eia860_generator_owners`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: eia860_owner:<plant code>:<generator id>:<ownership id>. Type: text. for example eia860_owner:10013:GEN1:60055, eia860_owner:10018:GEN1:2129, eia860_owner:10018:GEN2:54852; more than 5000 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: Always company: an owner's share of one generator. Type: text. values: company (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Here: The owner's name. Type: text. for example 126 Grove Solar LLC, 174 Power Global Corp., 1951 Hamburg Turnpike, LLC; 2038 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<plant state>. Type: text. for example US-AK, US-AL, US-AR; 51 distinct values (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Unit: MW. Type: empty. no cell holds a value (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: The generator's status, from EIA's code in x_eia_status. Type: text. values: operating, planned, retired, suspended, under_construction, withdrawn (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Here: The reporting utility's name (EIA's Utility Name). Type: text. for example 1001 Ebenezer Church Solar, LLC, 1008 Matthews Solar, LLC, 1009 Yadkin Solar, LLC; 827 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:eia860:owner (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T03:33:49Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The data year. Type: integer. values: 2025 (read 2026-11-20). |
| `x_plant_code` | EIA's plant code | none | Type: integer. lowest 10, highest 70444; 2534 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Plant Code. |
| `x_generator_id` | EIA's generator identifier within the plant | none | Type: text. for example 0000B, 0000G, 0000H; 2032 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_state` | The plant's state, two-letter postal code | none | Type: text. for example AK, AL, AR; 51 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_eia_status` | EIA's status code of the generator (OP, SB, OA, OS operating; P, L, T planned; U, V, TS under construction; RE retired; CN canceled; IP indefinitely postponed) | none | Type: text. values: CN, IP, L, OA, OP, OS, P, RE, SB, T, TS, U, V (read 2026-11-20). An empty cell: never empty. |
| `x_sheet` | The sheet of EIA's workbook the row came from (Ownership) | none | Type: text. values: Ownership (read 2026-11-20). An empty cell: never empty. |
| `x_utility_id` | EIA's identifier of the reporting utility | none | Type: integer. lowest 195, highest 68031; 827 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_owner_street_address` | The owner's street address as EIA gives it | none | Type: text. for example 1 Ashburton Place 15th Flr, 1 Energy Plaza, 1 Franklin Parkway; 1077 distinct values (read 2026-11-20). An empty cell: EIA gives none. |
| `x_owner_city` | The owner's city as EIA gives it | none | Type: text. for example ALPAUGH, Akron, Albany; 542 distinct values (read 2026-11-20). An empty cell: EIA gives none. |
| `x_owner_state` | The owner's state (or province) as EIA gives it | none | Type: text. for example AB, AK, AL; 54 distinct values (read 2026-11-20). An empty cell: EIA gives none. |
| `x_owner_zip` | The owner's ZIP code as read (a ZIP beginning with 0 has lost its first digit) | none | Type: text. for example 10001, 10004, 10007; 755 distinct values (read 2026-11-20). An empty cell: EIA gives none. |
| `x_percent_owned` | The owner's share of the generator, EIA's fraction (0.6 is 60 percent) | ratio | Unit: ratio. Type: number. lowest 0.0001, highest 1.0; 421 distinct values (read 2026-11-20). An empty cell: EIA gives none (1 row). |
| `x_plant_name` | The plant's name | none | Type: text. for example 100 Brook Hill Drive Solar, 1001 Ebenezer Church Solar, 1008 Matthews Solar; 2534 distinct values (read 2026-11-20). An empty cell: never empty. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia860_generator_owners.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
