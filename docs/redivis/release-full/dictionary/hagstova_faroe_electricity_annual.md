# `hagstova_faroe_electricity_annual`

SEV's electricity production from one source, or its sales to one consumer group, in one year, from Statistics Faroe Islands tables UO03020 and UO03030.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's 1 January at 00:00:00Z; freq P1Y; 1990 to 2025. |
| Span | 1990-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 421 in the staged file; 421 in coverage.csv; 421 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T15:23:19Z to 2026-10-24T15:23:23Z (each row's retrieved_at); header: Retrieved: 20261024T163010Z (UTC) by warehouse/connectors/hagstova_faroe_electricity.py; UO03020 2026-10-24T15:23:19Z; UO03030 2026-10-24T15:23:23Z |
| Revisions | Rewritten whole as one snapshot by each run from one JSON-stat query a table; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Statistics Faroe Islands (Hagstova Foroya) |
| Source | Statistics Faroe Islands (Hagstova Foroya), Tables UO03020 (SEV's electricity production by source) and UO03030 (SEV's electricity sales by consumer group), https://statbank.hagstova.fo/pxweb/en/H2/H2__UO__UO03/ |
| License | CC BY 4.0 (Statistics Faroe Islands' terms of use, https://hagstova.fo/en/terms-use); credit: Statistics Faroe Islands. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/hagstova_faroe_electricity_annual.md |

## Cite

Statistics Faroe Islands (Hagstova Foroya). Tables UO03020 (SEV's electricity production by source) and UO03030 (SEV's electricity sales by consumer group). Via the Energy Research Warehouse (ERW), table `hagstova_faroe_electricity_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: hagstova:fo:<source or consumer group>. Type: text. values: hagstova:fo:biogas, hagstova:fo:finance_business_services, hagstova:fo:fisheries_aquaculture, hagstova:fo:households, hagstova:fo:hydro, hagstova:fo:production_construction, hagstova:fo:public_private_services, hagstova:fo:shops_hotels, hagstova:fo:solar, hagstova:fo:street_lights, hagstova:fo:thermal, hagstova:fo:tidal, hagstova:fo:total, hagstova:fo:total_sales, hagstova:fo:transport_communication, hagstova:fo:wind (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1990-01-01T00:00:00Z, latest 2025-01-01T00:00:00Z; 36 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 506249.0; 419 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: FO on every row. Type: text. values: FO (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The category as Statistics Faroe Islands names it, not a pricing node. Type: text. values: Agric., fish. ind., aquac., ressource comp., Biogas, Finance, insurance a.o. industrial serv., Houses, apts, summer and boat houses, Hydro, Production and construction, Publ. and priv. serv., church., meet. h., etc., Shops, restaurants and hotels, etc., Solar PV, Street lights, Thermal, Tidal energy, Total, Total sale of electricity, Transport, mail, and communication, Wind (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: hagstova:UO03 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://statbank.hagstova.fo/api/v1/en/H2/UO/UO03/ork_elgerd.px, https://statbank.hagstova.fo/api/v1/en/H2/UO/UO03/ork_elsola.px (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T15:23:19Z, 2026-10-24T15:23:23Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_table` | The table's code: UO03020 (production by source) or UO03030 (sales by consumer group) | none | Type: text. values: UO03020, UO03030 (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `generation` | SEV's electricity production from the source in the year (table UO03020) | MWh | 160 |
| `sales` | SEV's electricity sales to the consumer group in the year (table UO03030) | MWh | 261 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/hagstova_faroe_electricity_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
