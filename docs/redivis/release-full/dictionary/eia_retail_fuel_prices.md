# `eia_retail_fuel_prices`

One week's U.S. retail price of gasoline (regular or all grades) or No. 2 diesel, from EIA's Gasoline and Diesel Fuel Update.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the week date EIA reports at 00:00:00Z (freq P1W). |
| Span | 1990-08-20T00:00:00Z to 2026-12-07T00:00:00Z (P1W) |
| Rows | 5,355 in the staged file; 5,355 in coverage.csv; 5,355 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-09-29T01:02:32Z to 2026-12-08T14:56:00Z (each row's retrieved_at); header: Retrieved: 20261210T054300Z (UTC) by warehouse/connectors/eia_series.py via the EIA API v2 |
| Revisions | Each run asks for the full history and merges it on (entity, variable, ts_utc), keeping EIA's newest value; a row EIA stops giving is kept. The copy held was rebuilt from the ERW archive by restore_tables.py. vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261210T065912Z-github (2026-12-10T06:59:12Z) |
| Units | USD/gal |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Gasoline and Diesel Fuel Update (retail prices), https://www.eia.gov/dnav/pet/pet_pri_gnd_dcus_nus_w.htm |
| License | public (EIA: may be public; docs/licenses.md). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_retail_fuel_prices.md |

## Cite

U.S. Energy Information Administration (EIA). Gasoline and Diesel Fuel Update (retail prices). Via the Energy Research Warehouse (ERW), table `eia_retail_fuel_prices`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia:<EIA series id> (EMM_EPMR_PTE_NUS_DPG regular gasoline, EMM_EPM0_PTE_NUS_DPG all grades, EMD_EPD2D_PTE_NUS_DPG No. 2 diesel). Type: text. values: eia:EMD_EPD2D_PTE_NUS_DPG, eia:EMM_EPM0_PTE_NUS_DPG, eia:EMM_EPMR_PTE_NUS_DPG (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1990-08-20T00:00:00Z, latest 2026-11-09T00:00:00Z; 1885 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.907, highest 6.529; 2569 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD/gal (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1W (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: EIA's series names are in the header's Series line. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:petroleum/pri/gnd (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/petroleum/pri/gnd/data/?api_key=REDACTED&frequency=weekly&data%5B0%5D=value&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=0&length=5000&facets%5Bseries%5D%5B%5D=EMM_EPMR_PTE_NUS_DPG&facets%5Bseries%5D%5B%5D=EMM_EPM0_PTE_NUS_DPG&facets%5Bseries%5D%5B%5D=EMD_EPD2D_PTE_NUS_DPG, https://api.eia.gov/v2/petroleum/pri/gnd/data/?api_key=REDACTED&frequency=weekly&data%5B0%5D=value&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=5000&length=5000&facets%5Bseries%5D%5B%5D=EMM_EPMR_PTE_NUS_DPG&facets%5Bseries%5D%5B%5D=EMM_EPM0_PTE_NUS_DPG&facets%5Bseries%5D%5B%5D=EMD_EPD2D_PTE_NUS_DPG (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-09-29T01:02:32Z, 2026-09-29T01:02:34Z, 2026-09-30T19:24:53Z, 2026-10-06T14:24:32Z, 2026-10-15T15:10:10Z, 2026-10-22T14:42:39Z, 2026-10-27T14:42:33Z, 2026-11-05T23:12:43Z, 2026-11-12T21:49:53Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `retail_price` | U.S. weekly retail price of the fuel the series names, USD a gallon | USD/gal | 5,355 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_retail_fuel_prices.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
