# `statcan_energy_balance_annual`

One area's value of one supply or demand line for one fuel in one year, from Statistics Canada's energy balance, table 25-10-0029-01, converted from terajoules to MWh.

| | |
|---|---|
| Shape | series (statcan family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's 1 January at 00:00:00Z (a year, not an instant); freq P1Y. |
| Span | 1995-01-01T00:00:00Z to 2024-01-01T00:00:00Z (P1Y) |
| Rows | 128,420 in the staged file; 128,420 in coverage.csv; 128,420 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T09:09:49Z to 2026-10-24T09:09:49Z (each row's retrieved_at); header: Retrieved: 20261024T093033Z (UTC) by warehouse/connectors/statcan_energy_balance.py; the file retrieved 2026-10-24T09:09:49Z |
| Revisions | A snapshot; each run writes the whole table again; vintage is the zip's Last-Modified time (the release the figures come from). |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Statistics Canada |
| Source | Statistics Canada, Table 25-10-0029-01, Supply and demand of primary and secondary energy in terajoules, annual, https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=2510002901 |
| License | public (the Statistics Canada Open Licence; see license_verdicts.csv). Source: Statistics Canada, Table 25-10-0029-01. This does not constitute an endorsement by Statistics Canada of this product. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/statcan_energy_balance_annual.md |

## Cite

Statistics Canada. Table 25-10-0029-01, Supply and demand of primary and secondary energy in terajoules, annual. Via the Energy Research Warehouse (ERW), table `statcan_energy_balance_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: statcan_eb:<area>:<fuel>, the area ca, a province's or territory's postal code, atl (the Atlantic provinces) or ter (the three territories together). Type: text. for example statcan_eb:ab:aviation_gasoline, statcan_eb:ab:aviation_turbo_fuel, statcan_eb:ab:coke; 354 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1995-01-01T00:00:00Z, latest 2024-01-01T00:00:00Z; 30 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -2000892777.778, highest 6851210277.778; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: CA or CA-<province>; empty for the Atlantic provinces (atl) and the three territories together (ter), which no single code names. Type: text. values: CA, CA-AB, CA-BC, CA-MB, CA-NB, CA-NL, CA-NS, CA-NT, CA-NU, CA-ON, CA-PE, CA-QC, CA-SK, CA-YT (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: <area>: <fuel>: <line> as StatCan names them, not a pricing node. Type: text. for example Alberta: Aviation gasoline: All other manufacturing, Alberta: Aviation gasoline: Availability, Alberta: Aviation gasoline: Canadian airlines; more than 5000 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: statcan:25-10-0029-01 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www150.statcan.gc.ca/n1/tbl/csv/25100029-eng.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T09:09:49Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The Last-Modified time of StatCan's zip. Type: utc time. values: 2025-11-13T13:30:17Z (read 2026-11-20). |
| `x_fuel` | The fuel, StatCan's name (28 fuels, totals among them) | none | Type: text. for example Aviation gasoline, Aviation turbo fuel, Canadian bituminous; 28 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Fuel type. |
| `x_line` | The supply and demand line, StatCan's name (the variable is its slug) | none | Type: text. for example Agriculture, fishing, hunting and trapping, All other manufacturing, Aluminum and non-ferrous metal manufacturing; 46 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Supply and demand characteristics. |
| `x_vector` | StatCan's vector identifier of the series | none | Type: text. for example v1038098890, v1038098891, v1038098894; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: VECTOR. |
| `x_terminated` | t where StatCan has ended the series | none | Type: text. values: t (read 2026-11-20). An empty cell: The series is not ended. The source's name: TERMINATED. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `agriculture_fishing_hunting_and_trapping` | Agriculture, fishing, hunting and trapping use, MWh | MWh | 3,947 |
| `all_other_manufacturing` | All other manufacturing use, MWh | MWh | 2,759 |
| `aluminum_and_non_ferrous_metal_manufacturing` | Aluminum and non-ferrous metal manufacturing use, MWh | MWh | 697 |
| `availability` | Availability, MWh (StatCan's line) | MWh | 7,398 |
| `canadian_airlines` | Canadian airlines use, MWh | MWh | 1,475 |
| `canadian_marine` | Canadian marine use, MWh | MWh | 1,670 |
| `cement_manufacturing` | Cement manufacturing use, MWh | MWh | 777 |
| `chemicals_manufacturing` | Chemicals manufacturing use, MWh | MWh | 1,620 |
| `commercial_and_other_institutional` | Commercial and other institutional use, MWh | MWh | 5,340 |
| `construction` | Construction use, MWh | MWh | 3,199 |
| `energy_use_final_demand` | Energy use, final demand, MWh | MWh | 6,556 |
| `exports` | Exports, MWh (subtracted in the balance) | MWh | 3,509 |
| `foreign_airlines` | Foreign airlines use, MWh | MWh | 794 |
| `foreign_marine` | Foreign marine use, MWh | MWh | 997 |
| `forestry_logging_and_support_activities` | Forestry, logging and support activities use, MWh | MWh | 2,132 |
| `imports` | Imports, MWh | MWh | 3,888 |
| `inter_product_transfers` | Inter-product transfers, MWh (signed and added) | MWh | 2,904 |
| `inter_regional_transfers` | Inter-regional transfers, MWh (signed and added) | MWh | 4,289 |
| `iron_and_steel_manufacturing` | Iron and steel manufacturing use, MWh | MWh | 936 |
| `net_supply` | Net supply, MWh (StatCan's line) | MWh | 8,313 |
| `non_energy_use` | Non-energy use, MWh | MWh | 1,817 |
| `other_adjustments` | Other adjustments, MWh (signed and added) | MWh | 3,331 |
| `pipelines` | Pipelines use, MWh | MWh | 1,631 |
| `producer_consumption` | Producer consumption, MWh | MWh | 3,077 |
| `production` | Production of the fuel in the year, MWh | MWh | 4,178 |
| `public_administration` | Public administration use, MWh | MWh | 4,795 |
| `pulp_and_paper_manufacturing` | Pulp and paper manufacturing use, MWh | MWh | 1,661 |
| `railways` | Railways use, MWh | MWh | 1,417 |
| `refined_petroleum_products_manufacturing` | Refined petroleum products manufacturing use, MWh | MWh | 447 |
| `residential` | Residential use, MWh | MWh | 3,356 |
| `retail_pump_sales` | Retail pump sales, MWh | MWh | 2,126 |
| `road_transport_and_urban_transit` | Road transport and urban transit use, MWh | MWh | 2,946 |
| `statistical_difference` | Statistical difference, MWh (not part of final demand) | MWh | 4,680 |
| `stock_change_utilities_and_industry` | Stock change, utilities and industry, MWh | MWh | 32 |
| `stock_variation` | Stock variation, MWh (positive for a build; subtracted in the balance) | MWh | 3,580 |
| `total_airlines` | Total airlines use, MWh | MWh | 1,755 |
| `total_industrial` | Total industrial use, MWh | MWh | 5,528 |
| `total_manufacturing` | Total manufacturing use, MWh | MWh | 3,372 |
| `total_marine` | Total marine use, MWh | MWh | 1,887 |
| `total_mining_and_oil_and_gas_extraction` | Total mining and oil and gas extraction use, MWh | MWh | 4,113 |
| `total_transportation` | Total transportation use, MWh | MWh | 4,194 |
| `transformed_to_coke_and_manufactured_gases` | Transformed to coke and manufactured gases, MWh (subtracted) | MWh | 178 |
| `transformed_to_electricity_by_industry` | Transformed to electricity by industry, MWh (subtracted) | MWh | 1,001 |
| `transformed_to_electricity_by_utilities` | Transformed to electricity by utilities, MWh (subtracted) | MWh | 1,306 |
| `transformed_to_refined_petroleum_products` | Transformed to refined petroleum products, MWh (subtracted) | MWh | 987 |
| `transformed_to_steam_generation` | Transformed to steam generation, MWh (subtracted) | MWh | 1,825 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/statcan_energy_balance_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
