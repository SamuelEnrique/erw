# `eia_gas_plant_processing_annual`

One year's natural gas plant processing figure (gas processed, extraction loss or liquids extracted) for the U.S., a state or one of EIA's processing areas.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year at 00:00:00Z (freq P1Y). |
| Span | 1967-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 5,829 in the staged file; 5,829 in coverage.csv; 5,829 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T05:25:04Z to 2026-10-24T05:25:08Z (each row's retrieved_at); header: Retrieved: 20261024T055418Z (UTC) by warehouse/connectors/eia_gas_plant_processing.py; 0 requests of 10 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MMcf; kbbl |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Natural Gas Annual, natural gas plant processing (API v2), https://api.eia.gov/v2/natural-gas/prod/pp/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Natural Gas Annual"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_gas_plant_processing_annual.md |

## Cite

U.S. Energy Information Administration (EIA). Natural Gas Annual, natural gas plant processing (API v2). Via the Energy Research Warehouse (ERW), table `eia_gas_plant_processing_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_gas_plant_processing:<EIA series id>. Type: text. for example eia_gas_plant_processing:N9060US2, eia_gas_plant_processing:NA1150_SAK_2, eia_gas_plant_processing:NA1150_SAL_2; 276 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1967-01-01T00:00:00Z, latest 2025-01-01T00:00:00Z; 59 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 27088079.0; 4563 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MMcf, kbbl (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US (the U.S., the federal offshore) or US-<state> (a state, its onshore or offshore part, or a pair's producing area). Type: text. for example US, US-AK, US-AL; 27 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's description. Type: text. for example Alabama Natural Gas Plant Liquids Production (Million Cubic Feet), Alabama Natural Gas Processed (Million Cubic Feet), Alabama Natural Gas Total Liquids Extracted (Thousand Barrels); 275 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:natural-gas/prod/pp (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/natural-gas/prod/pp/data/?api_key=REDACTED&frequency=annual&data%5B%5D=value&facets%5Bprocess%5D%5B%5D=YGP&facets%5Bprocess%5D%5B%5D=VG9&facets%5Bprocess%5D%5B%5D=YGT&start=1967 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T05:25:04Z, 2026-10-24T05:25:08Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `extraction_loss` | Volume lost from the gas as liquids are extracted (VG9), million cubic feet | MMcf | 2,030 |
| `gas_processed` | Natural gas processed at plants (YGP), million cubic feet | MMcf | 2,075 |
| `liquids_extracted` | Natural gas plant liquids extracted (YGT), thousand barrels | kbbl | 1,724 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_gas_plant_processing_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
