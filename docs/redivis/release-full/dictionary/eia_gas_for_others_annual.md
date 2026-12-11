# `eia_gas_for_others_annual`

One state's (or the nation's) yearly natural gas delivered for the account of others (customer choice and transportation gas) to one sector, as a volume or as a share of the sector's deliveries.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year at 00:00:00Z (freq P1Y). |
| Span | 1982-01-01T00:00:00Z to 2024-01-01T00:00:00Z (P1Y) |
| Rows | 9,245 in the staged file; 9,245 in coverage.csv; 9,245 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T09:01:59Z to 2026-10-24T09:02:05Z (each row's retrieved_at); header: Retrieved: 20261024T093008Z (UTC) by warehouse/connectors/eia_gas_for_others.py; 0 requests of 10 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MMcf; ratio |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Natural Gas Annual, natural gas delivered for the account of others (API v2), https://api.eia.gov/v2/natural-gas/cons/acct/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Natural Gas Annual"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_gas_for_others_annual.md |

## Cite

U.S. Energy Information Administration (EIA). Natural Gas Annual, natural gas delivered for the account of others (API v2). Via the Energy Research Warehouse (ERW), table `eia_gas_for_others_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_gas_for_others:<EIA series id>. Type: text. for example eia_gas_for_others:NA1502_NUS_2, eia_gas_for_others:NA1502_SAL_2, eia_gas_for_others:NA1502_SAZ_2; 269 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1982-01-01T00:00:00Z, latest 2024-01-01T00:00:00Z; 43 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 7415212.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MMcf, ratio (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>, or US for the nation. Type: text. for example US, US-AK, US-AL; 51 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's series description. Type: text. for example Alabama Natural Gas % of Total Commercial Delivered for the Account of Others (%), Alabama Natural Gas % of Total Industrial Delivered for the Account of Others (%), Alabama Natural Gas % of Total Residential Consumers Delivered for the Account of Others (%); 269 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:natural-gas/cons/acct (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/natural-gas/cons/acct/data/?api_key=REDACTED&frequency=annual&data%5B%5D=value&facets%5Bprocess%5D%5B%5D=VRT&facets%5Bprocess%5D%5B%5D=VF8&facets%5Bprocess%5D%5B%5D=VFT&facets%5Bprocess%5D%5B%5D=VF9&facets%5Bprocess%5D%5B%5D=VF6&facets%5Bprocess%5D%5B%5D=VFI&start=1982 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T09:01:59Z, 2026-10-24T09:02:05Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `commercial_for_others` | Commercial gas delivered for the account of others, million cubic feet | MMcf | 1,888 |
| `commercial_share` | Share of commercial deliveries made for the account of others, a ratio (EIA's percent over 100) | ratio | 1,753 |
| `industrial_for_others` | Industrial gas delivered for the account of others, million cubic feet | MMcf | 2,124 |
| `industrial_share` | Share of industrial deliveries made for the account of others, a ratio (EIA's percent over 100) | ratio | 1,767 |
| `residential_for_others` | Residential gas delivered for the account of others, million cubic feet | MMcf | 1,237 |
| `residential_share` | Share of residential deliveries made for the account of others, a ratio (EIA's percent over 100; whole percents) | ratio | 476 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_gas_for_others_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
