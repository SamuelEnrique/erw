# `statcan_oil_gas_supply_monthly`

One area's value of one supply or disposition item of crude oil and equivalent (table 25-10-0063-01) or of natural gas (table 25-10-0086-01) in one month, from Statistics Canada.

| | |
|---|---|
| Shape | series (statcan family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z (a month, not an instant); freq P1M. |
| Span | 2016-01-01T00:00:00Z to 2026-08-01T00:00:00Z (P1M) |
| Rows | 56,007 in the staged file; 56,007 in coverage.csv; 56,007 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T01:35:55Z to 2026-10-24T01:37:35Z (each row's retrieved_at); header: Retrieved: 20261024T023308Z (UTC) by warehouse/connectors/statcan_oil_gas.py; the files retrieved 25-10-0063-01 2026-10-24T01:35:55Z, 25-10-0086-01 2026-10-24T01:37:35Z |
| Revisions | Each run writes the whole table again (a snapshot), both zips asked again; vintage is each zip's Last-Modified time (one for crude, one for gas). |
| Staged from | this machine's warehouse/output |
| Units | count; m3 |
| Publishers | Statistics Canada |
| Source | Statistics Canada, Table 25-10-0063-01, Supply and disposition of crude oil and equivalent, https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=2510006301; Statistics Canada, Table 25-10-0086-01, Natural gas supply and disposition, monthly, https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=2510008601 |
| License | public (the Statistics Canada Open Licence; see license_verdicts.csv). Source: Statistics Canada, Tables 25-10-0063-01 and 25-10-0086-01. This does not constitute an endorsement by Statistics Canada of this product. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/statcan_oil_gas_supply_monthly.md |

## Cite

Statistics Canada. Table 25-10-0063-01, Supply and disposition of crude oil and equivalent; Table 25-10-0086-01, Natural gas supply and disposition, monthly. Via the Energy Research Warehouse (ERW), table `statcan_oil_gas_supply_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: statcan_oil:<area> or statcan_gas:<area>, the area ca, atl (the Atlantic provinces) or a province's or territory's postal code in lower case. Type: text. values: statcan_gas:ab, statcan_gas:bc, statcan_gas:ca, statcan_gas:mb, statcan_gas:nb, statcan_gas:ns, statcan_gas:nt, statcan_gas:on, statcan_gas:qc, statcan_gas:sk, statcan_gas:yt, statcan_oil:ab, statcan_oil:atl, statcan_oil:bc, statcan_oil:ca, statcan_oil:mb, statcan_oil:nb, statcan_oil:nl, statcan_oil:ns, statcan_oil:nt, statcan_oil:on, statcan_oil:qc, statcan_oil:sk (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2016-01-01T00:00:00Z, latest 2026-08-01T00:00:00Z; 128 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -5245211000.0, highest 31025428500.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: count, m3 (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: CA for Canada and also for the Atlantic provinces' rows (filter on entity, not geo); CA-<province> otherwise. Type: text. values: CA, CA-AB, CA-BC, CA-MB, CA-NB, CA-NL, CA-NS, CA-NT, CA-ON, CA-QC, CA-SK, CA-YT (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: <area>: <item> as StatCan names them, not a pricing node. Type: text. for example Alberta: Closing inventory, storage, Alberta: Closing inventory, Alberta: Commercial consumption; 383 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: statcan:25-10-0063-01, statcan:25-10-0086-01 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www150.statcan.gc.ca/n1/tbl/csv/25100063-eng.zip, https://www150.statcan.gc.ca/n1/tbl/csv/25100086-eng.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T01:35:55Z, 2026-10-24T01:37:35Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The Last-Modified time of the StatCan zip the row came from. Type: utc time. values: 2026-09-29T12:30:43Z, 2026-10-23T12:30:28Z (read 2026-11-20). |
| `x_product` | The product: crude_oil or natural_gas | none | Type: text. values: crude_oil, natural_gas (read 2026-11-20). An empty cell: never empty. |
| `x_item` | The supply or disposition item, StatCan's name | none | Type: text. for example Closing inventory, storage, Closing inventory, Commercial consumption; 56 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Supply and disposition. |
| `x_parent` | The variable of the item this one is part of, never to be summed with it | none | Type: text. values: closing_inventory, crude_oil_production, equivalent_products_production, export_to_the_united_states, exports, imports, industrial_consumption, input_to_canadian_refineries, net_field_production_of_crude_oil, net_inventory_changes, non_upgraded_production_of_crude_bitumen, opening_inventory, total_deliveries_to_consumers, total_exports, total_imports (read 2026-11-20). An empty cell: The item is part of no other item in the table. |
| `x_area_total` | yes for Canada and the Atlantic provinces (areas that hold others) | none | Type: text. values: yes (read 2026-11-20). An empty cell: A single province or territory. |
| `x_table` | StatCan's table the row came from: 25-10-0063-01 (crude oil) or 25-10-0086-01 (natural gas) | none | Type: text. values: 25-10-0063-01, 25-10-0086-01 (read 2026-11-20). An empty cell: never empty. |
| `x_vector` | StatCan's vector identifier of the series | none | Type: text. for example v1000143842, v1038108347, v1038108349; 463 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: VECTOR. |
| `x_revised` | r where StatCan marks the figure revised; no row holds one in this run | none | Type: empty. no cell holds a value (read 2026-11-20). An empty cell: StatCan gives no revision mark (every row now). The source's name: SYMBOL. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `closing_inventory` | Crude oil: closing inventory, m3 | m3 | 1,091 |
| `closing_inventory_fields_and_plants` | Crude oil: closing inventory at fields and plants, m3 | m3 | 1,107 |
| `closing_inventory_refineries` | Crude oil: closing inventory at refineries, m3 | m3 | 746 |
| `closing_inventory_storage` | Natural gas: closing inventory in storage, m3 | m3 | 768 |
| `closing_inventory_transporters` | Crude oil: closing inventory held by transporters, m3 | m3 | 968 |
| `commercial_consumption` | Natural gas: commercial consumption, m3 | m3 | 1,280 |
| `commercial_consumption_customers` | Natural gas: commercial customers, count | count | 1,280 |
| `condensate` | Crude oil: condensate production, m3 (part of equivalent products) | m3 | 381 |
| `crude_bitumen_sent_for_further_processing` | Crude oil: crude bitumen sent for further processing, m3 (part of non-upgraded bitumen) | m3 | 254 |
| `crude_bitumen_used_as_an_input_in_refineries` | Crude oil: crude bitumen used as an input in refineries, m3 | m3 | 504 |
| `crude_oil_production` | Crude oil: crude oil production, m3 | m3 | 1,129 |
| `deliveries_to_natural_gas_processing_plants` | Natural gas: deliveries to natural gas processing plants, m3 | m3 | 512 |
| `deliveries_to_other_provinces` | Natural gas: deliveries to other provinces, m3 | m3 | 1,024 |
| `equivalent_products_production` | Crude oil: equivalent products production, m3 | m3 | 508 |
| `export_to_other_countries` | Crude oil: exports to other countries, m3 (part of exports) | m3 | 858 |
| `export_to_the_united_states` | Crude oil: exports to the United States, m3 (part of exports) | m3 | 944 |
| `export_to_the_united_states_by_other_modes_of_transport` | Crude oil: exports to the United States by other modes of transport, m3 | m3 | 895 |
| `export_to_the_united_states_by_pipelines` | Crude oil: exports to the United States by pipelines, m3 | m3 | 587 |
| `exports` | Crude oil: exports, m3 | m3 | 944 |
| `exports_to_other_countries` | Natural gas: exports to other countries, m3 (part of total exports) | m3 | 28 |
| `exports_to_the_united_states` | Natural gas: exports to the United States, m3 (part of total exports) | m3 | 1,024 |
| `gross_withdrawals` | Natural gas: gross withdrawals, m3 (StatCan's thousand m3 times 1,000) | m3 | 1,024 |
| `heavy_crude_oil` | Crude oil: heavy crude oil production, m3 (part of net field production) | m3 | 381 |
| `heavy_crude_oil_used_as_an_input_in_refineries` | Crude oil: heavy crude oil used as an input in refineries, m3 | m3 | 703 |
| `imports` | Crude oil: imports, m3 | m3 | 1,060 |
| `imports_from_other_countries` | Natural gas: imports from other countries, m3 (part of total imports) | m3 | 256 |
| `imports_from_the_united_states` | Natural gas: imports from the United States, m3 (part of total imports) | m3 | 897 |
| `imports_of_crude_oil_and_equivalent_products_by_other` | Crude oil: imports of crude oil and equivalent products by others, m3 (part of imports) | m3 | 429 |
| `imports_of_crude_oil_and_equivalent_products_by_refineries` | Crude oil: imports of crude oil and equivalent products by refineries, m3 (part of imports) | m3 | 1,030 |
| `in_situ_crude_bitumen_production` | Crude oil: in-situ crude bitumen production, m3 (part of non-upgraded bitumen) | m3 | 254 |
| `industrial_consumption` | Natural gas: industrial consumption, m3 | m3 | 1,280 |
| `industrial_consumption_customers` | Natural gas: industrial customers, count | count | 1,280 |
| `industrial_deliveries_from_distribution_pipelines` | Natural gas: industrial deliveries from distribution pipelines, m3 | m3 | 1,152 |
| `industrial_deliveries_from_distribution_pipelines_customers` | Natural gas: industrial customers served from distribution pipelines, count | count | 1,152 |
| `industrial_deliveries_from_transmission_pipelines` | Natural gas: industrial deliveries from transmission pipelines, m3 | m3 | 896 |
| `industrial_deliveries_from_transmission_pipelines_customers` | Natural gas: industrial customers served from transmission pipelines, count | count | 896 |
| `injections_to_storage` | Natural gas: injections to storage, m3 | m3 | 768 |
| `input_to_canadian_refineries` | Crude oil: input to Canadian refineries, m3 | m3 | 730 |
| `inventory_change_storage` | Natural gas: inventory change in storage, m3 | m3 | 768 |
| `light_and_medium_crude_oil` | Crude oil: light and medium crude oil production, m3 (part of net field production) | m3 | 1,129 |
| `light_and_medium_crude_oil_used_as_an_input_in_refineries` | Crude oil: light and medium crude oil used as an input in refineries, m3 | m3 | 714 |
| `marketable_production` | Natural gas: marketable production, m3 | m3 | 1,260 |
| `metering_differences_line_losses_and_adjustments` | Natural gas: metering differences, line losses and adjustments, m3 | m3 | 1,280 |
| `mined_crude_bitumen_production` | Crude oil: mined crude bitumen production, m3 (part of non-upgraded bitumen) | m3 | 254 |
| `net_field_production_of_crude_oil` | Crude oil: net field production of crude oil, m3 (part of crude oil production) | m3 | 1,129 |
| `net_inventory_changes` | Crude oil: net inventory changes, m3 | m3 | 1,401 |
| `non_upgraded_production_of_crude_bitumen` | Crude oil: non-upgraded production of crude bitumen, m3 (part of net field production) | m3 | 254 |
| `opening_inventory` | Crude oil: opening inventory, m3 | m3 | 1,091 |
| `opening_inventory_fields_and_plants` | Crude oil: opening inventory at fields and plants, m3 | m3 | 1,107 |
| `opening_inventory_refineries` | Crude oil: opening inventory at refineries, m3 | m3 | 746 |
| `opening_inventory_storage` | Natural gas: opening inventory in storage, m3 | m3 | 768 |
| `opening_inventory_transporters` | Crude oil: opening inventory held by transporters, m3 | m3 | 968 |
| `pentanes_plus` | Crude oil: pentanes plus production, m3 (part of equivalent products) | m3 | 381 |
| `pipeline_fuel` | Natural gas: pipeline fuel, m3 | m3 | 1,280 |
| `receipts_from_other_provinces` | Natural gas: receipts from other provinces, m3 | m3 | 1,024 |
| `residential_consumption` | Natural gas: residential consumption, m3 | m3 | 1,280 |
| `residential_consumption_customers` | Natural gas: residential customers, count | count | 1,280 |
| `storage_adjustments` | Natural gas: storage adjustments, m3 | m3 | 768 |
| `synthetic_crude_oil_production` | Crude oil: synthetic crude oil production, m3 (part of crude oil production) | m3 | 254 |
| `synthetic_crude_oil_used_as_an_input_in_refineries` | Crude oil: synthetic crude oil used as an input in refineries, m3 | m3 | 602 |
| `total_deliveries_to_consumers` | Natural gas: total deliveries to consumers, m3 | m3 | 1,280 |
| `total_deliveries_to_consumers_customers` | Natural gas: customers of total deliveries to consumers, count | count | 1,280 |
| `total_exports` | Natural gas: total exports, m3 | m3 | 1,024 |
| `total_imports` | Natural gas: total imports, m3 | m3 | 897 |
| `withdrawals_from_storage` | Natural gas: withdrawals from storage, m3 | m3 | 768 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/statcan_oil_gas_supply_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
