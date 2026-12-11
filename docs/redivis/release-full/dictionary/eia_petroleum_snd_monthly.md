# `eia_petroleum_snd_monthly`

One month's supply or disposition figure (production, inputs, trade, stocks, product supplied) of crude oil or one petroleum product in the U.S. or a PADD, from EIA's Petroleum Supply Monthly.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the month at 00:00:00Z (freq P1M); a stock is at the month's end. |
| Span | 2015-01-01T00:00:00Z to 2026-07-01T00:00:00Z (P1M) |
| Rows | 523,835 in the staged file; 523,835 in coverage.csv; 523,835 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-22T02:33:32Z to 2026-10-22T02:33:32Z (each row's retrieved_at); header: Retrieved: 20261022T023332Z (UTC) by warehouse/connectors/eia_petroleum_snd.py; 0 requests of 14 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | kbbl; kbbl/d |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Petroleum Supply Monthly, supply and disposition (API v2), https://www.eia.gov/petroleum/supply/monthly/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Petroleum Supply Monthly"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_petroleum_snd_monthly.md |

## Cite

U.S. Energy Information Administration (EIA). Petroleum Supply Monthly, supply and disposition (API v2). Via the Energy Research Warehouse (ERW), table `eia_petroleum_snd_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_petroleum_snd:<EIA series id>; EP00 the total holds the other products. Type: text. for example eia_petroleum_snd:MAPEXP11, eia_petroleum_snd:MAPEXP12, eia_petroleum_snd:MAPEXP21; 4459 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2015-01-01T00:00:00Z, latest 2026-07-01T00:00:00Z; 139 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -104876.0, highest 2113726.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: kbbl, kbbl/d (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row, the PADDs included. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's series name. Type: text. for example East Coast (PADD 1) Asphalt and Road Oil Stock Change (Thousand Barrels per Day), East Coast (PADD 1) Asphalt and Road Oil Stock Change (Thousand Barrels), East Coast (PADD 1) Aviation Gasoline Stock Change (Thousand Barrels per Day); 4455 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:petroleum/sum/snd (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/petroleum/sum/snd/data/?api_key=REDACTED&frequency=monthly&data%5B%5D=value&facets%5Bproduct%5D%5B%5D=EP00&facets%5Bproduct%5D%5B%5D=EPC0&facets%5Bproduct%5D%5B%5D=EPM0F&facets%5Bproduct%5D%5B%5D=EPD0&facets%5Bproduct%5D%5B%5D=EPJK&facets%5Bproduct%5D%5B%5D=EPLLPA&facets%5Bproduct%5D%5B%5D=EPPR&facets%5Bproduct%5D%5B%5D=EPOOXE&start=2015-01, https://api.eia.gov/v2/petroleum/sum/snd/data/?api_key=REDACTED&frequency=monthly&data%5B%5D=value&facets%5Bproduct%5D%5B%5D=EPL0&facets%5Bproduct%5D%5B%5D=EPOL&facets%5Bproduct%5D%5B%5D=EPLLNG&facets%5Bproduct%5D%5B%5D=EPP2&facets%5Bproduct%5D%5B%5D=EPOO&facets%5Bproduct%5D%5B%5D=EPOOR&facets%5Bproduct%5D%5B%5D=EPOBG&facets%5Bproduct%5D%5B%5D=EPOBGC0&facets%5Bproduct%5D%5B%5D=EPM0C&facets%5Bproduct%5D%5B%5D=EPDXL0&start=2015-01, https://api.eia.gov/v2/petroleum/sum/snd/data/?api_key=REDACTED&frequency=monthly&data%5B%5D=value&facets%5Bproduct%5D%5B%5D=EPOORXFE&facets%5Bproduct%5D%5B%5D=EPOBGR0&facets%5Bproduct%5D%5B%5D=EPPCM&facets%5Bproduct%5D%5B%5D=EPD00H&facets%5Bproduct%5D%5B%5D=EPDM10&facets%5Bproduct%5D%5B%5D=EPPM&facets%5Bproduct%5D%5B%5D=EPPP0&facets%5Bproduct%5D%5B%5D=EPLOLE&facets%5Bproduct%5D%5B%5D=EPPW&facets%5Bproduct%5D%5B%5D=EPLLPY&facets%5Bproduct%5D%5B%5D=EPOOXXFE&facets%5Bproduct%5D%5B%5D=EPPPO&facets%5Bproduct%5D%5B%5D=EPLLBYN&facets%5Bproduct%5D%5B%5D=EPLLCS&facets%5Bproduct%5D%5B%5D=EPOORO&facets%5Bproduct%5D%5B%5D=EPM0R&facets%5Bproduct%5D%5B%5D=EPPRY&start=2015-01, https://api.eia.gov/v2/petroleum/sum/snd/data/?api_key=REDACTED&frequency=monthly&data%5B%5D=value&facets%5Bproduct%5D%5B%5D=EPPK&facets%5Bproduct%5D%5B%5D=EPPV&facets%5Bproduct%5D%5B%5D=EPPA&facets%5Bproduct%5D%5B%5D=EPPC&facets%5Bproduct%5D%5B%5D=EPPL&facets%5Bproduct%5D%5B%5D=EPL2&facets%5Bproduct%5D%5B%5D=EPLLEA&facets%5Bproduct%5D%5B%5D=EPLLBAN&facets%5Bproduct%5D%5B%5D=EPLLBAI&facets%5Bproduct%5D%5B%5D=EPPU&facets%5Bproduct%5D%5B%5D=EPOORDB&facets%5Bproduct%5D%5B%5D=EPOORDO&start=2015-01, h [...] |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-22T02:33:32Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `ending_stocks` | Ending stocks (SAE) at the month's end, thousand barrels | kbbl | 40,018 |
| `exports` | Exports (EEX) in the month, thousand barrels | kbbl | 27,415 |
| `exports_per_day` | Exports (EEX), thousand barrels a day | kbbl/d | 27,416 |
| `field_production` | Field production (FPF) in the month, thousand barrels | kbbl | 7,670 |
| `field_production_per_day` | Field production (FPF), thousand barrels a day | kbbl/d | 7,670 |
| `imports` | Imports (IM0) in the month, thousand barrels | kbbl | 27,007 |
| `imports_per_day` | Imports (IM0), thousand barrels a day | kbbl/d | 27,007 |
| `net_receipts` | Net receipts from other PADDs (VNR) in the month, thousand barrels | kbbl | 24,049 |
| `net_receipts_per_day` | Net receipts from other PADDs (VNR), thousand barrels a day | kbbl/d | 24,049 |
| `product_supplied` | Product supplied, EIA's measure of consumption (VPP), in the month, thousand barrels | kbbl | 41,005 |
| `product_supplied_per_day` | Product supplied (VPP), thousand barrels a day | kbbl/d | 41,283 |
| `refinery_net_input` | Refinery net input (YIR) in the month, thousand barrels | kbbl | 16,364 |
| `refinery_net_input_per_day` | Refinery net input (YIR), thousand barrels a day | kbbl/d | 16,372 |
| `refinery_net_production` | Refinery net production (YPR) in the month, thousand barrels | kbbl | 29,297 |
| `refinery_net_production_per_day` | Refinery net production (YPR), thousand barrels a day | kbbl/d | 29,297 |
| `renewable_plant_production` | Renewable plant net production (YNP) in the month, thousand barrels | kbbl | 11,738 |
| `renewable_plant_production_per_day` | Renewable plant net production (YNP), thousand barrels a day | kbbl/d | 11,738 |
| `stock_change` | Stock change (SCG) in the month, thousand barrels | kbbl | 40,054 |
| `stock_change_per_day` | Stock change (SCG), thousand barrels a day | kbbl/d | 40,054 |
| `supply_adjustment` | EIA's supply adjustment (VUA) in the month, thousand barrels | kbbl | 14,310 |
| `supply_adjustment_per_day` | EIA's supply adjustment (VUA), thousand barrels a day | kbbl/d | 14,310 |
| `transfers_to_crude_supply` | Transfers to crude oil supply (TVP) in the month, thousand barrels | kbbl | 2,856 |
| `transfers_to_crude_supply_per_day` | Transfers to crude oil supply (TVP), thousand barrels a day | kbbl/d | 2,856 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_petroleum_snd_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
