# `onrr_production_monthly`

Oil, gas or coal produced on federal or Native American lands, onshore or offshore, in one month, nationally, from ONRR's Natural Resources Revenue Data.

| | |
|---|---|
| Shape | series (onrr family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z; freq P1M. |
| Span | 2003-01-01T00:00:00Z to 2026-07-01T00:00:00Z (P1M) |
| Rows | 2,264 in the staged file; 2,264 in coverage.csv; 2,264 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T12:11:09Z to 2026-10-23T12:11:09Z (each row's retrieved_at); header: Retrieved: 20261023T121559Z (UTC) by warehouse/connectors/onrr.py; the file retrieved 2026-10-23T12:11:09Z, last modified 2026-10-21T17:11:27Z |
| Revisions | A snapshot; each run replaces the table whole. vintage is the file's last-modified time. ONRR revises recent months. |
| Staged from | this machine's warehouse/output |
| Units | Mcf; bbl; short_ton |
| Publishers | U.S. Department of the Interior, Office of Natural Resources Revenue (ONRR) |
| Source | U.S. Department of the Interior, Office of Natural Resources Revenue (ONRR), Natural Resources Revenue Data (production and revenue downloads), https://revenuedata.doi.gov/downloads/ |
| License | a work of the U.S. Department of the Interior (see license_verdicts.csv); cite ONRR, Natural Resources Revenue Data. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/onrr.md |

## Cite

U.S. Department of the Interior, Office of Natural Resources Revenue (ONRR). Natural Resources Revenue Data (production and revenue downloads). Via the Energy Research Warehouse (ERW), table `onrr_production_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: onrr_production:<federal/native_american>:<onshore/offshore>:<oil/gas/coal>. Type: text. values: onrr_production:federal:offshore:gas, onrr_production:federal:offshore:oil, onrr_production:federal:onshore:coal, onrr_production:federal:onshore:gas, onrr_production:federal:onshore:oil, onrr_production:native_american:onshore:coal, onrr_production:native_american:onshore:gas, onrr_production:native_american:onshore:oil (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2003-01-01T00:00:00Z, latest 2026-07-01T00:00:00Z; 283 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 92760.0, highest 403639747.0; 2264 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: Mcf, bbl, short_ton (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Always US. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Land class and category, product (Federal Offshore, gas), not a pricing node. Type: text. values: Federal Offshore, gas, Federal Offshore, oil, Federal Onshore, coal, Federal Onshore, gas, Federal Onshore, oil, Native American Onshore, coal, Native American Onshore, gas, Native American Onshore, oil (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: onrr:revenue_data (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://revenuedata.onrr.gov/downloads/monthly_production.csv (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T12:11:09Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The file's last-modified time, one value. Type: utc time. values: 2026-10-21T17:11:27Z (read 2026-11-20). |
| `x_land_class` | ONRR's land class: Federal or Native American | none | Type: text. values: Federal, Native American (read 2026-11-20). An empty cell: never empty. The source's name: Land Class. |
| `x_land_category` | ONRR's land category: Onshore or Offshore | none | Type: text. values: Offshore, Onshore (read 2026-11-20). An empty cell: never empty. The source's name: Land Category. |
| `x_commodity` | ONRR's commodity with its unit (Oil Prod Vol (bbl), Gas Prod Vol (mcf), Coal Prod Vol (tons)) | none | Type: text. values: Coal Prod Vol (tons), Gas Prod Vol (mcf), Oil Prod Vol (bbl) (read 2026-11-20). An empty cell: never empty. The source's name: Commodity. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `production` | The oil, gas or coal produced in the month, bbl, Mcf or short_ton (ONRR's tons) as the row's unit says | Mcf | 849 |
| `production` | The oil, gas or coal produced in the month, bbl, Mcf or short_ton (ONRR's tons) as the row's unit says | bbl | 849 |
| `production` | The oil, gas or coal produced in the month, bbl, Mcf or short_ton (ONRR's tons) as the row's unit says | short_ton | 566 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/onrr_production_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
