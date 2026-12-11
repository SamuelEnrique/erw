# `blm_oil_gas_statistics_annual`

One state's value of one federal onshore oil and gas measure (leases, acreage, drilling permits, wells) for one federal fiscal year, from BLM's Oil and Gas Statistics.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 October before the fiscal year at 00:00:00Z (FY 2025 begins 1 October 2024); freq P1Y. |
| Span | 2000-10-01T00:00:00Z to 2024-10-01T00:00:00Z (P1Y) |
| Rows | 12,500 in the staged file; 12,500 in coverage.csv; 12,500 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T21:20:34Z to 2026-10-23T21:20:34Z (each row's retrieved_at); header: Retrieved: 20261023T225941Z (UTC) by warehouse/connectors/blm_oil_gas_stats.py; the workbook retrieved 2026-10-23T21:20:34Z; its sheets as of 2025-10-01 |
| Revisions | Rewritten whole as one snapshot by each run from BLM's workbook; vintage is the workbook's Last-Modified. |
| Staged from | this machine's warehouse/output |
| Units | acre; count |
| Publishers | U.S. Department of the Interior, Bureau of Land Management (BLM) |
| Source | U.S. Department of the Interior, Bureau of Land Management (BLM), Oil and Gas Statistics: All Federal Oil and Gas Statistics by Year by State (Tables 1 to 10), https://www.blm.gov/programs/energy-and-minerals/oil-and-gas/oil-and-gas-statistics |
| License | may be public (the Department of the Interior's notice: materials produced by federal agencies are generally in the public domain; see license_verdicts.csv). Cite the Bureau of Land Management as the source. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/blm_oil_gas_statistics_annual.md |

## Cite

U.S. Department of the Interior, Bureau of Land Management (BLM). Oil and Gas Statistics: All Federal Oil and Gas Statistics by Year by State (Tables 1 to 10). Via the Energy Research Warehouse (ERW), table `blm_oil_gas_statistics_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: blm_oil_gas:<state postal code, lower case>. Type: text. for example blm_oil_gas:ak, blm_oil_gas:al, blm_oil_gas:ar; 50 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2000-10-01T00:00:00Z, 2001-10-01T00:00:00Z, 2002-10-01T00:00:00Z, 2003-10-01T00:00:00Z, 2004-10-01T00:00:00Z, 2005-10-01T00:00:00Z, 2006-10-01T00:00:00Z, 2007-10-01T00:00:00Z, 2008-10-01T00:00:00Z, 2009-10-01T00:00:00Z, 2010-10-01T00:00:00Z, 2011-10-01T00:00:00Z, 2012-10-01T00:00:00Z, 2013-10-01T00:00:00Z, 2014-10-01T00:00:00Z, 2015-10-01T00:00:00Z, 2016-10-01T00:00:00Z, 2017-10-01T00:00:00Z, 2018-10-01T00:00:00Z, 2019-10-01T00:00:00Z, 2020-10-01T00:00:00Z, 2021-10-01T00:00:00Z, 2022-10-01T00:00:00Z, 2023-10-01T00:00:00Z, 2024-10-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 15359523.0; 2821 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: acre, count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>. Type: text. for example US-AK, US-AL, US-AR; 50 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The state as BLM names it, not a pricing node. Type: text. for example Alabama, Alaska, Arizona; 50 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: blm:oil_gas_statistics (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.blm.gov/sites/default/files/docs/2026-04/All%20Fed%20O_G%20Statistics%20by%20Year%20by%20State_Web%20Stats_Tabs%20w%20Table%20Numbers_FY25.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T21:20:34Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's Last-Modified (UTC). Type: utc time. values: 2026-04-08T14:16:52Z (read 2026-11-20). |
| `x_fiscal_year` | The federal fiscal year (October to September) | none | Type: integer. values: 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 (read 2026-11-20). An empty cell: never empty. |
| `x_table` | BLM's table the value is read from (Table 1 to Table 10) | none | Type: text. values: Table 1, Table 10, Table 2, Table 3, Table 4, Table 5, Table 6, Table 7, Table 8, Table 9 (read 2026-11-20). An empty cell: never empty. |
| `x_as_of` | The date the workbook says its figures stand at | none | Type: date. values: 2025-10-01 (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `acres_newly_leased` | Acres newly leased during the fiscal year | acre | 1,250 |
| `acres_under_lease` | Acres under federal lease on the fiscal year's last day | acre | 1,250 |
| `apds_approved` | Applications for permit to drill approved during the fiscal year | count | 1,250 |
| `leases_in_effect` | Federal oil and gas leases in effect on the fiscal year's last day | count | 1,250 |
| `new_leases_issued` | New leases issued during the fiscal year | count | 1,250 |
| `producible_service_completions` | Producible and service well completions on the fiscal year's last day | count | 1,250 |
| `producible_service_well_bores` | Producible and service well bores on the fiscal year's last day | count | 1,250 |
| `producing_acres` | Producing acres on the fiscal year's last day | acre | 1,250 |
| `producing_leases` | Producing leases on the fiscal year's last day | count | 1,250 |
| `wells_spud` | Wells spud (drilling started) during the fiscal year | count | 1,250 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/blm_oil_gas_statistics_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
