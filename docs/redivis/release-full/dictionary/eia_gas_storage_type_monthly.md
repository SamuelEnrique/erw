# `eia_gas_storage_type_monthly`

One month's U.S. underground natural gas storage figure for all fields, salt caverns or non-salt fields.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the month at 00:00:00Z (freq P1M); base and working gas are month-end stocks, the rest flows over the month. |
| Span | 1973-12-01T00:00:00Z to 2026-07-01T00:00:00Z (P1M) |
| Rows | 8,367 in the staged file; 8,367 in coverage.csv; 8,367 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T05:17:23Z to 2026-10-24T05:17:27Z (each row's retrieved_at); header: Retrieved: 20261024T051823Z (UTC) by warehouse/connectors/eia_gas_storage_type.py; 0 requests of 10 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MMcf |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Natural Gas Monthly, underground natural gas storage by storage type (API v2), https://api.eia.gov/v2/natural-gas/stor/type/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Natural Gas Monthly"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_gas_storage_type_monthly.md |

## Cite

U.S. Energy Information Administration (EIA). Natural Gas Monthly, underground natural gas storage by storage type (API v2). Via the Energy Research Warehouse (ERW), table `eia_gas_storage_type_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_gas_storage_type:<EIA series id>. Type: text. values: eia_gas_storage_type:N5010US2, eia_gas_storage_type:N5020US2, eia_gas_storage_type:N5030US2, eia_gas_storage_type:N5050US2, eia_gas_storage_type:N5060US2, eia_gas_storage_type:N5070US2, eia_gas_storage_type:N5400US2, eia_gas_storage_type:N5410US2, eia_gas_storage_type:N5420US2, eia_gas_storage_type:N5440US2, eia_gas_storage_type:N5450US2, eia_gas_storage_type:N5460US2, eia_gas_storage_type:N5500US2, eia_gas_storage_type:N5510US2, eia_gas_storage_type:N5520US2, eia_gas_storage_type:N5540US2, eia_gas_storage_type:N5550US2, eia_gas_storage_type:N5560US2 (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1973-12-01T00:00:00Z, latest 2026-07-01T00:00:00Z; 614 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -497260.0, highest 8432410.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MMcf (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's series description. Type: text. values: U.S. Natural Gas Underground Storage Withdrawals (MMcf), U.S. Natural Gas Non-Salt Underground Storage - Base Gas (MMcf), U.S. Natural Gas Non-Salt Underground Storage - Total (MMcf), U.S. Natural Gas Non-Salt Underground Storage - Working Gas (MMcf), U.S. Natural Gas Non-Salt Underground Storage Activity-Net (MMcf), U.S. Natural Gas Non-Salt Underground Storage Activity-Withdraw (MMcf), U.S. Natural Gas Non-Salt Underground Storage Injections (MMcf), U.S. Natural Gas Salt - Underground Storage - Base Gas (MMcf), U.S. Natural Gas Salt Underground Storage - Total (MMcf), U.S. Natural Gas Salt Underground Storage - Working Gas (MMcf), U.S. Natural Gas Salt Underground Storage Activity-Injects (MMcf), U.S. Natural Gas Salt Underground Storage Activity-Net (MMcf), U.S. Natural Gas Salt Underground Storage Activity-Withdraw (MMcf), U.S. Natural Gas Underground Storage Net Withdrawals (MMcf), U.S. Natural Gas Underground Storage Volume (MMcf), U.S. Total Natural Gas Injections into Underground Storage (MMcf), U.S. Total Natural Gas in Underground Storage (Base Gas) (MMcf), U.S. Total Natural Gas in Underground Storage (Working Gas) (MMcf) (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:natural-gas/stor/type (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/natural-gas/stor/type/data/?api_key=REDACTED&frequency=monthly&data%5B%5D=value&facets%5Bprocess%5D%5B%5D=SAB&facets%5Bprocess%5D%5B%5D=SAO&facets%5Bprocess%5D%5B%5D=SAT&facets%5Bprocess%5D%5B%5D=SAI&facets%5Bprocess%5D%5B%5D=SAW&facets%5Bprocess%5D%5B%5D=SAN&facets%5Bprocess%5D%5B%5D=SSB&facets%5Bprocess%5D%5B%5D=SSO&facets%5Bprocess%5D%5B%5D=SST&facets%5Bprocess%5D%5B%5D=SSI&facets%5Bprocess%5D%5B%5D=SSW&facets%5Bprocess%5D%5B%5D=SSN&facets%5Bprocess%5D%5B%5D=SNB&facets%5Bprocess%5D%5B%5D=SNO&facets%5Bprocess%5D%5B%5D=SNT&facets%5Bprocess%5D%5B%5D=SNI&facets%5Bprocess%5D%5B%5D=SNW&facets%5Bprocess%5D%5B%5D=SNN&start=1973-01 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T05:17:23Z, 2026-10-24T05:17:27Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `all_base_gas` | Base gas in all storage fields at the month's end, million cubic feet | MMcf | 614 |
| `all_injections` | Injections into all storage fields in the month, million cubic feet | MMcf | 611 |
| `all_net_withdrawals` | Net withdrawals from all storage fields in the month, million cubic feet | MMcf | 611 |
| `all_total` | Total gas in all storage fields, million cubic feet | MMcf | 614 |
| `all_withdrawals` | Withdrawals from all storage fields in the month, million cubic feet | MMcf | 611 |
| `all_working_gas` | Working gas in all storage fields at the month's end, million cubic feet | MMcf | 614 |
| `non_salt_base_gas` | Base gas in non-salt fields at the month's end, million cubic feet | MMcf | 391 |
| `non_salt_injections` | Injections into non-salt fields in the month, million cubic feet | MMcf | 391 |
| `non_salt_net_withdrawals` | Net withdrawals from non-salt fields in the month, million cubic feet | MMcf | 391 |
| `non_salt_total` | Total gas in non-salt fields, million cubic feet | MMcf | 391 |
| `non_salt_withdrawals` | Withdrawals from non-salt fields in the month, million cubic feet | MMcf | 391 |
| `non_salt_working_gas` | Working gas in non-salt fields at the month's end, million cubic feet | MMcf | 391 |
| `salt_base_gas` | Base gas in salt caverns at the month's end, million cubic feet | MMcf | 391 |
| `salt_injections` | Injections into salt caverns in the month, million cubic feet | MMcf | 391 |
| `salt_net_withdrawals` | Net withdrawals from salt caverns in the month, million cubic feet | MMcf | 391 |
| `salt_total` | Total gas in salt caverns, million cubic feet | MMcf | 391 |
| `salt_withdrawals` | Withdrawals from salt caverns in the month, million cubic feet | MMcf | 391 |
| `salt_working_gas` | Working gas in salt caverns at the month's end, million cubic feet | MMcf | 391 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_gas_storage_type_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
