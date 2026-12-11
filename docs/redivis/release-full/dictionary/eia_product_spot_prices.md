# `eia_product_spot_prices`

One trading day's spot price of one refined product at one trading hub (gasoline, RBOB, ultra-low sulfur diesel, CARB diesel, jet fuel, heating oil, propane), as EIA reports it.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is EIA's trading date at 00:00:00Z (freq P1D), a date; trading days only. |
| Span | 1986-06-02T00:00:00Z to 2026-12-08T00:00:00Z (P1D) |
| Rows | 72,394 in the staged file; 72,394 in coverage.csv; 72,394 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-09-29T01:00:21Z to 2026-12-10T05:44:40Z (each row's retrieved_at); header: Retrieved: 20261211T145221Z (UTC) by warehouse/connectors/eia_series.py via the EIA API v2 |
| Revisions | Each run asks for the full history and merges it on (entity, variable, ts_utc), keeping EIA's newest value; a row EIA stops giving is kept. The copy held was rebuilt from the ERW archive by restore_tables.py. vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| Units | USD/gal |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Spot Prices for Crude Oil and Petroleum Products, https://www.eia.gov/dnav/pet/pet_pri_spt_s1_d.htm |
| License | public (EIA: may be public; docs/licenses.md). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_product_spot_prices.md |

## Cite

U.S. Energy Information Administration (EIA). Spot Prices for Crude Oil and Petroleum Products, daily. Via the Energy Research Warehouse (ERW), table `eia_product_spot_prices`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia:<EIA series id>. Type: text. values: eia:EER_EPD2DC_PF4_Y05LA_DPG, eia:EER_EPD2DXL0_PF4_RGC_DPG, eia:EER_EPD2DXL0_PF4_Y35NY_DPG, eia:EER_EPD2F_PF4_Y35NY_DPG, eia:EER_EPJK_PF4_RGC_DPG, eia:EER_EPLLPA_PF4_Y44MB_DPG, eia:EER_EPMRR_PF4_Y05LA_DPG, eia:EER_EPMRU_PF4_RGC_DPG, eia:EER_EPMRU_PF4_Y35NY_DPG (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1986-06-02T00:00:00Z, latest 2026-11-11T00:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.203, highest 5.526; 4354 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD/gal (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1D (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: EIA's series names are in the header's Series line. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:petroleum/pri/spt (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/petroleum/pri/spt/data/?api_key=REDACTED&frequency=daily&data%5B0%5D=value&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=0&length=5000&facets%5Bseries%5D%5B%5D=EER_EPMRU_PF4_Y35NY_DPG&facets%5Bseries%5D%5B%5D=EER_EPMRU_PF4_RGC_DPG&facets%5Bseries%5D%5B%5D=EER_EPMRR_PF4_Y05LA_DPG&facets%5Bseries%5D%5B%5D=EER_EPD2DXL0_PF4_Y35NY_DPG&facets%5Bseries%5D%5B%5D=EER_EPD2DXL0_PF4_RGC_DPG&facets%5Bseries%5D%5B%5D=EER_EPD2DC_PF4_Y05LA_DPG&facets%5Bseries%5D%5B%5D=EER_EPJK_PF4_RGC_DPG&facets%5Bseries%5D%5B%5D=EER_EPD2F_PF4_Y35NY_DPG&facets%5Bseries%5D%5B%5D=EER_EPLLPA_PF4_Y44MB_DPG, https://api.eia.gov/v2/petroleum/pri/spt/data/?api_key=REDACTED&frequency=daily&data%5B0%5D=value&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=10000&length=5000&facets%5Bseries%5D%5B%5D=EER_EPMRU_PF4_Y35NY_DPG&facets%5Bseries%5D%5B%5D=EER_EPMRU_PF4_RGC_DPG&facets%5Bseries%5D%5B%5D=EER_EPMRR_PF4_Y05LA_DPG&facets%5Bseries%5D%5B%5D=EER_EPD2DXL0_PF4_Y35NY_DPG&facets%5Bseries%5D%5B%5D=EER_EPD2DXL0_PF4_RGC_DPG&facets%5Bseries%5D%5B%5D=EER_EPD2DC_PF4_Y05LA_DPG&facets%5Bseries%5D%5B%5D=EER_EPJK_PF4_RGC_DPG&facets%5Bseries%5D%5B%5D=EER_EPD2F_PF4_Y35NY_DPG&facets%5Bseries%5D%5B%5D=EER_EPLLPA_PF4_Y44MB_DPG, https://api.eia.gov/v2/petroleum/pri/spt/data/?api_key=REDACTED&frequency=daily&data%5B0%5D=value&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=15000&length=5000&facets%5Bseries%5D%5B%5D=EER_EPMRU_PF4_Y35NY_DPG&facets%5Bseries%5D%5B%5D=EER_EPMRU_PF4_RGC_DPG&facets%5Bseries%5D%5B%5D=EER_EPMRR_PF4_Y05LA_DPG&facets%5Bseries%5D%5B%5D=EER_EPD2DXL0_PF4_Y35NY_DPG&facets%5Bseries%5D%5B%5D=EER_EPD2DXL0_PF4_RGC_DPG&facets%5Bseries%5D%5B%5D=EER_EPD2DC_PF4_Y05LA_DPG&facets%5Bseries%5D%5B%5D=EER_EPJK_PF4_RGC_DPG&facets%5 [...] |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-09-29T01:00:21Z, 2026-09-29T01:00:25Z, 2026-09-29T01:00:29Z, 2026-09-29T01:00:33Z, 2026-09-29T01:00:35Z, 2026-09-29T01:00:38Z, 2026-09-29T01:00:41Z, 2026-09-29T01:00:46Z, 2026-09-29T01:00:49Z, 2026-09-29T01:00:51Z, 2026-09-29T01:00:53Z, 2026-09-29T01:00:55Z, 2026-09-29T01:00:58Z, 2026-09-29T01:01:00Z, 2026-09-29T01:01:02Z, 2026-09-30T19:23:40Z, 2026-10-08T14:29:10Z, 2026-10-19T15:06:10Z, 2026-10-22T14:39:32Z, 2026-10-29T14:38:34Z, 2026-11-05T23:11:50Z, 2026-11-12T21:48:57Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `spot_price` | The product's spot price that day at the hub the series names, USD a gallon | USD/gal | 72,394 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_product_spot_prices.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
