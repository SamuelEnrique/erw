# `eia_crude_first_purchase_prices`

One crude stream's or state's monthly average first purchase price (the price paid at the lease, as crude is first bought) as EIA reports it.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the month at 00:00:00Z (freq P1M). |
| Span | 1977-07-01T00:00:00Z to 2026-09-01T00:00:00Z (P1M) |
| Rows | 2,637 in the staged file; 2,637 in coverage.csv; 2,637 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-09-29T00:59:33Z to 2026-12-03T15:05:42Z (each row's retrieved_at); header: Retrieved: 20261204T145506Z (UTC) by warehouse/connectors/eia_series.py via the EIA API v2 |
| Revisions | Each run asks for the full history and merges it on (entity, variable, ts_utc), keeping EIA's newest value; a row EIA stops giving is kept from an earlier run. vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261204T161524Z-github (2026-12-04T16:15:24Z) |
| Units | USD/bbl |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Domestic Crude Oil First Purchase Prices (by stream; by area), https://www.eia.gov/dnav/pet/pet_pri_dfp2_k_m.htm |
| License | public (EIA: may be public; docs/licenses.md). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_crude_first_purchase_prices.md |

## Cite

U.S. Energy Information Administration (EIA). Domestic Crude Oil First Purchase Prices (by stream; by area). Via the Energy Research Warehouse (ERW), table `eia_crude_first_purchase_prices`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia:<EIA series id> (F003075793 Mars Blend; F002038__3 North Dakota; F003048__3 Texas; F003022__3 Louisiana; F003035__3 New Mexico). Type: text. values: eia:F002038__3, eia:F003022__3, eia:F003035__3, eia:F003048__3, eia:F003075793 (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1977-07-01T00:00:00Z, latest 2026-08-01T00:00:00Z; 590 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 7.95, highest 133.74; 2188 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD/bbl (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row, the state series included. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: EIA's series names are in the header's Series line. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:petroleum/pri/dfp1, eia:petroleum/pri/dfp2 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/petroleum/pri/dfp1/data/?api_key=REDACTED&frequency=monthly&data%5B0%5D=value&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=0&length=5000&facets%5Bseries%5D%5B%5D=F002038__3&facets%5Bseries%5D%5B%5D=F003048__3&facets%5Bseries%5D%5B%5D=F003022__3&facets%5Bseries%5D%5B%5D=F003035__3, https://api.eia.gov/v2/petroleum/pri/dfp2/data/?api_key=REDACTED&frequency=monthly&data%5B0%5D=value&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=0&length=5000&facets%5Bseries%5D%5B%5D=F003075793 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-16T14:04:29Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `first_purchase_price` | Crude oil first purchase price, the month's average, US dollars a barrel | USD/bbl | 2,637 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_crude_first_purchase_prices.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
