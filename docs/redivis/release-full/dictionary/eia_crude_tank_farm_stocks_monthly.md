# `eia_crude_tank_farm_stocks_monthly`

One month's end crude oil stocks at tank farms and pipelines in the U.S. or one PADD, or ending stocks at Cushing, Oklahoma.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the month at 00:00:00Z (freq P1M); a month-end stock. |
| Span | 1981-01-01T00:00:00Z to 2026-07-01T00:00:00Z (P1M) |
| Rows | 3,553 in the staged file; 3,553 in coverage.csv; 3,553 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T05:21:28Z to 2026-10-24T05:21:28Z (each row's retrieved_at); header: Retrieved: 20261024T052216Z (UTC) by warehouse/connectors/eia_crude_tank_farm_stocks.py; 0 requests of 10 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | kbbl |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Petroleum Supply Monthly, crude oil stocks at tank farms and pipelines (API v2), https://api.eia.gov/v2/petroleum/stoc/cu/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Petroleum Supply Monthly"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_crude_tank_farm_stocks_monthly.md |

## Cite

U.S. Energy Information Administration (EIA). Petroleum Supply Monthly, crude oil stocks at tank farms and pipelines (API v2). Via the Energy Research Warehouse (ERW), table `eia_crude_tank_farm_stocks_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_crude_tank_farm_stocks:<EIA series id>. Type: text. values: eia_crude_tank_farm_stocks:MCRSFP11, eia_crude_tank_farm_stocks:MCRSFP21, eia_crude_tank_farm_stocks:MCRSFP31, eia_crude_tank_farm_stocks:MCRSFP41, eia_crude_tank_farm_stocks:MCRSFP51, eia_crude_tank_farm_stocks:MCRSFUS1, eia_crude_tank_farm_stocks:MCRST_YCUOK_1 (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1981-01-01T00:00:00Z, latest 2026-07-01T00:00:00Z; 547 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 533.0, highest 432034.0; 3426 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: kbbl (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-OK for Cushing, US otherwise (the PADDs included). Type: text. values: US, US-OK (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's series description. Type: text. values: Cushing, OK Ending Stocks of Crude Oil (Thousand Barrels), East Coast (PADD 1) Crude Oil Stocks at Tank Farms and Pipelines (Thousand Barrels), Gulf Coast (PADD 3) Crude Oil Stocks at Tank Farms and Pipelines (Thousand Barrels), Midwest (PADD 2) Crude Oil Stocks at Tank Farms and Pipelines (Thousand Barrels), Rocky Mountain (PADD 4) Crude Oil Stocks at Tank Farms and Pipelines (Thousand Barrels), U.S. Crude Oil Stocks at Tank Farms and Pipelines (Thousand Barrels), West Coast (PADD 5) Crude Oil Stocks at Tank Farms and Pipelines (Thousand Barrels) (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:petroleum/stoc/cu (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/petroleum/stoc/cu/data/?api_key=REDACTED&frequency=monthly&data%5B%5D=value&facets%5Bprocess%5D%5B%5D=STT&facets%5Bprocess%5D%5B%5D=SAE&start=1981-01 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T05:21:28Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `ending_stocks` | Cushing, Oklahoma ending stocks of crude oil at the month's end, thousand barrels | kbbl | 271 |
| `tank_farm_pipeline_stocks` | Crude oil stocks at tank farms and pipelines at the month's end, thousand barrels | kbbl | 3,282 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_crude_tank_farm_stocks_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
