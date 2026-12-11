# `rrc_lease_production_monthly`

One Texas Railroad Commission lease's reported production of oil, casinghead gas, gas or condensate in Martin County in one month.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the production month's first day at 00:00:00Z; freq P1M. |
| Span | 2024-08-01T00:00:00Z to 2026-07-01T00:00:00Z (P1M) |
| Rows | 212,252 in the staged file; 212,252 in coverage.csv; 212,252 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-01T04:38:43Z to 2026-10-01T04:38:43Z (each row's retrieved_at); header: Retrieved: 20261001T044613Z (UTC) by warehouse/connectors/rrc_production.py; dump downloaded 2026-10-01T04:38:43Z |
| Revisions | Replaced whole by each run: a snapshot of the dump's latest 24 months, as the dump revises; vintage is the dump's oil extract date. |
| Staged from | this machine's warehouse/output |
| Units | Mcf; bbl |
| Publishers | RRC |
| Source | Railroad Commission of Texas (RRC), Production Data Query dump (PDQ_DSV.zip), https://www.rrc.texas.gov/resource-center/research/data-sets-available-for-download/ |
| License | public (session 324, the document's clause wins: docs/licenses.md, read 19, the RRC "grants permission to copy and distribute the information on its website for noncommercial use, as long as the content remains unaltered"; noncommercial use only). Credit: Railroad Commission of Texas. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/rrc_lease_production_monthly.md |

## Cite

Railroad Commission of Texas (RRC). Production Data Query dump (PDQ_DSV.zip). Via the Energy Research Warehouse (ERW), table `rrc_lease_production_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: rrc:<oil or gas code>-<district no>-<lease no>, the RRC's lease id (a gas lease is one gas well). Type: text. for example rrc:G-10-149593, rrc:G-10-295113, rrc:G-10-299615; 4828 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2024-08-01T00:00:00Z, 2024-09-01T00:00:00Z, 2024-10-01T00:00:00Z, 2024-11-01T00:00:00Z, 2024-12-01T00:00:00Z, 2025-01-01T00:00:00Z, 2025-02-01T00:00:00Z, 2025-03-01T00:00:00Z, 2025-04-01T00:00:00Z, 2025-05-01T00:00:00Z, 2025-06-01T00:00:00Z, 2025-07-01T00:00:00Z, 2025-08-01T00:00:00Z, 2025-09-01T00:00:00Z, 2025-10-01T00:00:00Z, 2025-11-01T00:00:00Z, 2025-12-01T00:00:00Z, 2026-01-01T00:00:00Z, 2026-02-01T00:00:00Z, 2026-03-01T00:00:00Z, 2026-04-01T00:00:00Z, 2026-05-01T00:00:00Z, 2026-06-01T00:00:00Z, 2026-07-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: integer. lowest 0, highest 872591; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: Mcf, bbl (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: rrc:pdq_dump (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://mft.rrc.texas.gov/link/1f5ddb8d-329a-4459-b7f8-177b4f5ee60d (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-01T04:38:43Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The dump's oil extract date (2026-09-18). Type: utc time. values: 2026-09-18T00:00:00Z (read 2026-11-20). |
| `x_county` | The county (MARTIN) | none | Type: text. values: MARTIN (read 2026-11-20). An empty cell: never empty. The source's name: COUNTY_NAME. |
| `x_district` | The RRC district's name (08, 7C, 8A); the entity carries the district number | none | Type: text. values: 08, 7C, 8A (read 2026-11-20). An empty cell: never empty. The source's name: DISTRICT_NAME (from DISTRICT_NO). |
| `x_oil_gas_code` | O for an oil lease, G for a gas lease | none | Type: text. values: G, O (read 2026-11-20). An empty cell: never empty. The source's name: OIL_GAS_CODE. |
| `x_lease_no` | The lease's number | none | Type: integer. lowest 388, highest 299975; 4822 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: LEASE_NO. |
| `x_lease_name` | The lease's name | none | Type: text. for example A LLOYD 48, ABRAXAS "20", ABRAXAS "27"; 4715 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: LEASE_NAME. |
| `x_operator_no` | The number of the operator that reported the month | none | Type: integer. lowest 27200, highest 950523; 71 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: OPERATOR_NO. |
| `x_operator_name` | The name of the operator that reported the month | none | Type: text. for example ALAMAR VENTURES, INC., APACHE CORPORATION, ARYA RESOURCES, LLC; 71 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: OPERATOR_NAME. |
| `x_field_no` | The field's number | none | Type: integer. lowest 448200, highest 90557500; 51 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: FIELD_NO. |
| `x_field_name` | The field's name | none | Type: text. for example ACKERLY (DEAN SAND), BETTY SUE (DEVONIAN), BLOCK 7 (DEVONIAN); 50 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: FIELD_NAME. |
| `x_gas_well_no` | The gas well number, gas leases only | none | Type: text. values: 124, 1A, 1H, 2, 2H, 3H, 4H, 5, 6H (read 2026-11-20). An empty cell: Empty on oil leases. The source's name: GAS_WELL_NO. |
| `x_wells` | The wells the RRC lists on the lease in OG_WELL_COMPLETION (any status, any county; 0 where it lists none) | count | Unit: count. Type: integer. lowest 1, highest 919; 46 distinct values (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `casinghead_gas_mcf` | Casinghead gas produced by an oil lease in the county in the month, as reported by the operator | Mcf | 105,935 |
| `condensate_bbl` | Condensate produced by a gas lease in the county in the month, as reported by the operator | bbl | 191 |
| `gas_mcf` | Gas produced by a gas lease in the county in the month, as reported by the operator | Mcf | 191 |
| `oil_bbl` | Oil produced by an oil lease in the county in the month, as reported by the operator | bbl | 105,935 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/rrc_lease_production_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
