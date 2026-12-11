# `statcan_power_disposition_annual`

One area's value of one component of electricity supply and disposition (generation, trade, sales, losses) in one year, from Statistics Canada table 25-10-0021-01.

| | |
|---|---|
| Shape | series (statcan family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's 1 January at 00:00:00Z (a year, not an instant); freq P1Y. |
| Span | 2005-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 3,909 in the staged file; 3,909 in coverage.csv; 3,909 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T11:45:47Z to 2026-10-24T11:45:47Z (each row's retrieved_at); header: Retrieved: 20261024T114729Z (UTC) by warehouse/connectors/statcan_power_disposition.py; the file retrieved 2026-10-24T11:45:47Z |
| Revisions | Every run that is not offline asks again and writes the whole table again; vintage is the zip's Last-Modified time. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Statistics Canada |
| Source | Statistics Canada, Table 25-10-0021-01, Electric power, electric utilities and industry, annual supply and disposition, https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=2510002101 |
| License | public (the Statistics Canada Open Licence; see license_verdicts.csv). Source: Statistics Canada, Table 25-10-0021-01. This does not constitute an endorsement by Statistics Canada of this product. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/statcan_power_disposition_annual.md |

## Cite

Statistics Canada. Table 25-10-0021-01, Electric power, electric utilities and industry, annual supply and disposition. Via the Energy Research Warehouse (ERW), table `statcan_power_disposition_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: statcan_pd:<area>, the area ca or a province's or territory's postal code in lower case. Type: text. values: statcan_pd:ab, statcan_pd:bc, statcan_pd:ca, statcan_pd:mb, statcan_pd:nb, statcan_pd:nl, statcan_pd:ns, statcan_pd:nt, statcan_pd:nu, statcan_pd:on, statcan_pd:pe, statcan_pd:qc, statcan_pd:sk, statcan_pd:yt (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2005-01-01T00:00:00Z, 2006-01-01T00:00:00Z, 2007-01-01T00:00:00Z, 2008-01-01T00:00:00Z, 2009-01-01T00:00:00Z, 2010-01-01T00:00:00Z, 2011-01-01T00:00:00Z, 2012-01-01T00:00:00Z, 2013-01-01T00:00:00Z, 2014-01-01T00:00:00Z, 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -8356860.0, highest 649482181.0; 3528 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: CA for Canada, CA-<province> for a province or territory. Type: text. values: CA, CA-AB, CA-BC, CA-MB, CA-NB, CA-NL, CA-NS, CA-NT, CA-NU, CA-ON, CA-PE, CA-QC, CA-SK, CA-YT (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: <area>: <component> as StatCan names them, not a pricing node. Type: text. for example Alberta: Agriculture sales of electricity, Alberta: Electricity used by producers, Alberta: Exports of electricity to the United States, firm; 229 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: statcan:25-10-0021-01 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www150.statcan.gc.ca/n1/tbl/csv/25100021-eng.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T11:45:47Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The Last-Modified time of StatCan's zip. Type: utc time. values: 2026-10-16T12:30:33Z (read 2026-11-20). |
| `x_component` | The component of supply and disposition, StatCan's name (the variable is its slug) | none | Type: text. values: Agriculture sales of electricity, Electricity used by producers, Exports of electricity to the United States, exchanged, Exports of electricity to the United States, firm, Exports of electricity to the United States, secondary, Imports of electricity from the United States, exchanged, Imports of electricity from the United States, purchased, Interprovincial deliveries of electricity, firm, Interprovincial deliveries of electricity, secondary, Interprovincial receipts of electricity, purchased, Mining and manufacturing sales of electricity, Other industries sales of electricity, Residential sales of electricity, Total electricity available for use within specific geographic border, Total exports of electricity to the United States, Total generation of electricity, Total imports of electricity from the United States, Total interprovincial deliveries of electricity, Total interprovincial receipts of electricity, Total sales of electricity to ultimate customers, Unallocated electricity (read 2026-11-20). An empty cell: never empty. The source's name: Electric power, components. |
| `x_vector` | StatCan's vector identifier of the series | none | Type: text. for example v1014073248, v1014074049, v1079014831; 229 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: VECTOR. |
| `x_revised` | r where StatCan marks the figure revised | none | Type: text. values: r (read 2026-11-20). An empty cell: StatCan gives no revision mark. The source's name: SYMBOL. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `agriculture_sales_of_electricity` | Agriculture sales of electricity, MWh | MWh | 231 |
| `electricity_used_by_producers` | Electricity used by producers, MWh | MWh | 294 |
| `exports_of_electricity_to_the_united_states_exchanged` | Exports of electricity to the United States, exchanged, MWh | MWh | 24 |
| `exports_of_electricity_to_the_united_states_firm` | Exports of electricity to the United States, firm, MWh | MWh | 70 |
| `exports_of_electricity_to_the_united_states_secondary` | Exports of electricity to the United States, secondary, MWh | MWh | 78 |
| `imports_of_electricity_from_the_united_states_exchanged` | Imports of electricity from the United States, exchanged, MWh | MWh | 22 |
| `imports_of_electricity_from_the_united_states_purchased` | Imports of electricity from the United States, purchased, MWh | MWh | 81 |
| `interprovincial_deliveries_of_electricity_firm` | Interprovincial deliveries of electricity, firm, MWh | MWh | 90 |
| `interprovincial_deliveries_of_electricity_secondary` | Interprovincial deliveries of electricity, secondary, MWh | MWh | 48 |
| `interprovincial_receipts_of_electricity_purchased` | Interprovincial receipts of electricity, purchased, MWh | MWh | 93 |
| `mining_and_manufacturing_sales_of_electricity` | Mining and manufacturing sales of electricity, MWh | MWh | 270 |
| `other_industries_sales_of_electricity` | Other industries sales of electricity, MWh | MWh | 294 |
| `residential_sales_of_electricity` | Residential sales of electricity, MWh | MWh | 294 |
| `total_electricity_available_for_use_within_specific_geographic_border` | Total electricity available for use within the area's border, MWh | MWh | 294 |
| `total_exports_of_electricity_to_the_united_states` | Total exports of electricity to the United States, MWh | MWh | 199 |
| `total_generation_of_electricity` | Total generation of electricity in the year, MWh | MWh | 294 |
| `total_imports_of_electricity_from_the_united_states` | Total imports of electricity from the United States, MWh | MWh | 199 |
| `total_interprovincial_deliveries_of_electricity` | Total interprovincial deliveries of electricity, MWh | MWh | 221 |
| `total_interprovincial_receipts_of_electricity` | Total interprovincial receipts of electricity, MWh | MWh | 225 |
| `total_sales_of_electricity_to_ultimate_customers` | Total sales of electricity to ultimate customers, MWh | MWh | 294 |
| `unallocated_electricity` | Unallocated electricity, MWh | MWh | 294 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/statcan_power_disposition_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
