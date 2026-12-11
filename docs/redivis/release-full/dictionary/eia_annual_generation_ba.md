# `eia_annual_generation_ba`

One balancing authority's year of net generation, storage net generation or plant count, summed from Form EIA-923's plant rows by their Balancing Authority Code.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year at 00:00:00Z (freq P1Y). |
| Span | 2023-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 515 in the staged file; 515 in coverage.csv; 515 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-19T21:08:49Z to 2026-10-19T21:08:50Z (each row's retrieved_at); header: Retrieved: 20261019T225937Z (UTC) by warehouse/connectors/eia923_annual_ba.py from the files saved in warehouse/raw/eia923_annual/s323 |
| Revisions | Rewritten whole by each run (the file is deleted and rebuilt from the annual files); vintage is the year's file's Last-Modified time. |
| Staged from | this machine's warehouse/output |
| Units | MWh; count |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Form EIA-923 Power Plant Operations Report, annual files (net generation by plant, summed by balancing authority), https://www.eia.gov/electricity/data/eia923/ |
| License | public. EIA's data are in the public domain (https://www.eia.gov/about/copyrights_reuse.php). Credit: U.S. Energy Information Administration. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_annual_generation_ba.md |

## Cite

U.S. Energy Information Administration (EIA). Form EIA-923 Power Plant Operations Report, annual files (net generation by plant, summed by balancing authority). Via the Energy Research Warehouse (ERW), table `eia_annual_generation_ba`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia923:<balancing authority code>; eia923:none for plants with no code, eia923:state_fuel_increment for EIA's state-fuel level increment rows. Type: text. for example eia923:AECI, eia923:AVA, eia923:AVRN; 68 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -1108134.0, highest 879123805.594; 424 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh, count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:eia923_annual (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/electricity/data/eia923/archive/xls/f923_2023.zip, https://www.eia.gov/electricity/data/eia923/archive/xls/f923_2024.zip, https://www.eia.gov/electricity/data/eia923/xls/f923_2025.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-19T21:08:49Z, 2026-10-19T21:08:50Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The Last-Modified time of the year's EIA-923 zip file. Type: utc time. values: 2025-08-19T13:42:05Z, 2026-01-12T20:59:57Z, 2026-09-11T13:28:33Z (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `net_generation_mwh` | Net generation of the plants coded to the authority in the year (sheet Page 1 Generation and Fuel Data), MWh | MWh | 201 |
| `plants` | The plants with a row coded to the authority | count | 201 |
| `storage_net_generation_mwh` | Net generation of the storage plants coded to the authority (sheet Page 1 Energy Storage, negative), MWh | MWh | 113 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_annual_generation_ba.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
