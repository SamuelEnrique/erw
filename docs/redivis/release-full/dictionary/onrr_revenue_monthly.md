# `onrr_revenue_monthly`

The revenue ONRR collected of one revenue type (royalties, rents, bonuses and the rest) for one lease type, commodity and product, in one county, offshore region or no place, in one month, from ONRR's Natural Resources Revenue Data.

| | |
|---|---|
| Shape | series (onrr family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z; freq P1M. |
| Span | 2003-01-01T00:00:00Z to 2026-08-01T00:00:00Z (P1M) |
| Rows | 413,554 in the staged file; 413,554 in coverage.csv; 413,554 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T12:11:31Z to 2026-10-23T12:11:31Z (each row's retrieved_at); header: Retrieved: 20261023T121618Z (UTC) by warehouse/connectors/onrr.py; the file retrieved 2026-10-23T12:11:31Z, last modified 2026-10-21T17:11:24Z |
| Revisions | A snapshot; each run replaces the table whole. vintage is the file's last-modified time. A negative value is ONRR's adjustment of an earlier month, kept. |
| Staged from | this machine's warehouse/output |
| Units | USD |
| Publishers | U.S. Department of the Interior, Office of Natural Resources Revenue (ONRR) |
| Source | U.S. Department of the Interior, Office of Natural Resources Revenue (ONRR), Natural Resources Revenue Data (production and revenue downloads), https://revenuedata.doi.gov/downloads/ |
| License | a work of the U.S. Department of the Interior (see license_verdicts.csv); cite ONRR, Natural Resources Revenue Data. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/onrr.md |

## Cite

U.S. Department of the Interior, Office of Natural Resources Revenue (ONRR). Natural Resources Revenue Data (production and revenue downloads). Via the Energy Research Warehouse (ERW), table `onrr_revenue_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: onrr_revenue:<class>:<category>:<place>:<revenue type>:<lease type>:<commodity>:<product>, none where ONRR leaves a part empty. Type: text. for example onrr_revenue:federal:not_tied_to_a_lease:none:bonus:none:not_tied_to_a_commodity:none, onrr_revenue:federal:not_tied_to_a_lease:none:civil_penalties:none:not_tied_to_a_commodity:none, onrr_revenue:federal:not_tied_to_a_lease:none:other_revenues:none:not_tied_to_a_commodity:none; more than 5000 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2003-01-01T00:00:00Z, latest 2026-08-01T00:00:00Z; 284 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -507476156.7, highest 4370000000.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>, or empty (offshore, not tied to a lease, or Native American revenue ONRR gives no state for). Type: text. for example US-AK, US-AL, US-AR; 40 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Place: revenue type, commodity in ONRR's words, not a pricing node. Type: text. for example Abbeville, South Carolina: Other revenues, Hardrock, Abbeville, South Carolina: Rents, Hardrock, Abbeville, South Carolina: Royalties, Gold, Gold Ore; more than 5000 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: onrr:revenue_data (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://revenuedata.onrr.gov/downloads/monthly_revenue.csv (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T12:11:31Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The file's last-modified time, one value. Type: utc time. values: 2026-10-21T17:11:24Z (read 2026-11-20). |
| `x_land_class` | ONRR's land class: Federal or Native American | none | Type: text. values: Federal, Native American (read 2026-11-20). An empty cell: never empty. The source's name: Land Class. |
| `x_land_category` | ONRR's land category: Onshore, Offshore or Not Tied to a Lease | none | Type: text. values: Not Tied to a Lease, Offshore, Onshore (read 2026-11-20). An empty cell: never empty. The source's name: Land Category. |
| `x_state` | The state, as ONRR names it | none | Type: text. for example Alabama, Alaska, Arizona; 40 distinct values (read 2026-11-20). An empty cell: Offshore, not tied to a lease, or ONRR gives no state. The source's name: State. |
| `x_county` | The county, as ONRR names it | none | Type: text. for example Abbeville, Adams, Alamosa; 602 distinct values (read 2026-11-20). An empty cell: Offshore, not tied to a lease, or ONRR gives no county. The source's name: County. |
| `x_fips` | The county's FIPS code | none | Type: integer. lowest 1003, highest 56045; 745 distinct values (read 2026-11-20). An empty cell: Offshore, not tied to a lease, or ONRR gives no county. The source's name: FIPS Code. |
| `x_offshore_region` | The offshore region (Alaska, Atlantic, Gulf of America, Pacific) | none | Type: text. values: Alaska, Atlantic, Gulf of America, Pacific (read 2026-11-20). An empty cell: Not an offshore row. The source's name: Offshore Region. |
| `x_revenue_type` | ONRR's revenue type: Royalties, Rents, Bonus, Other revenues, Civil penalties, Inspection fees | none | Type: text. values: Bonus, Civil penalties, Inspection fees, Other revenues, Rents, Royalties (read 2026-11-20). An empty cell: never empty. The source's name: Revenue Type. |
| `x_lease_type` | ONRR's mineral lease type (Coal, Asphalt, Clay and the others) | none | Type: text. for example Asphalt, Chat, Cinders; 27 distinct values (read 2026-11-20). An empty cell: ONRR gives none. The source's name: Mineral Lease Type. |
| `x_commodity` | ONRR's commodity the revenue is paid on | none | Type: text. for example Asbestos, Asphalt, Carbon dioxide; 43 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Commodity. |
| `x_product` | ONRR's product the revenue is paid on | none | Type: text. for example Anhydrous Sodium Sulfate, Asbestos, Asphaltic Crude; 116 distinct values (read 2026-11-20). An empty cell: ONRR gives none. The source's name: Product. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `revenue` | The revenue ONRR collected in the month, USD (negative for an adjustment of an earlier month) | USD | 413,554 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/onrr_revenue_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
