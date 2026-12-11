# `eia_lng_exports_monthly`

One LNG export terminal's monthly export volume or export price, as EIA reports it.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the month at 00:00:00Z (freq P1M). |
| Span | 2013-11-01T00:00:00Z to 2026-09-01T00:00:00Z (P1M) |
| Rows | 1,117 in the staged file; 1,117 in coverage.csv; 1,117 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-09-29T00:59:51Z to 2026-12-03T15:08:28Z (each row's retrieved_at); header: Retrieved: 20261210T054300Z (UTC) by warehouse/connectors/eia_series.py via the EIA API v2 |
| Revisions | Each run asks for the full history and merges it on (entity, variable, ts_utc), keeping EIA's newest value; a row EIA stops giving is kept. The copy held was rebuilt from the ERW archive by restore_tables.py. vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261210T065912Z-github (2026-12-10T06:59:12Z) |
| Units | MMcf; USD/Mcf |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), U.S. Natural Gas Exports and Re-Exports by Point of Exit (LNG), https://www.eia.gov/dnav/ng/ng_move_poe2_a_EPG0_ENG_Mmcf_m.htm |
| License | public (EIA: may be public; docs/licenses.md). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_lng_exports_monthly.md |

## Cite

U.S. Energy Information Administration (EIA). U.S. Natural Gas Exports and Re-Exports by Point of Exit (LNG). Via the Energy Research Warehouse (ERW), table `eia_lng_exports_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia:<EIA series id>: NGM_EPG0_ENG_Y<terminal>-Z00_MMCF for a volume, NGM_EPG0_PNG_Y<terminal>-Z00_DMCF for a price. Type: text. values: eia:NGM_EPG0_ENG_YCAM-Z00_MMCF, eia:NGM_EPG0_ENG_YCCPL-Z00_MMCF, eia:NGM_EPG0_ENG_YCPT-Z00_MMCF, eia:NGM_EPG0_ENG_YCRP-Z00_MMCF, eia:NGM_EPG0_ENG_YELBA-Z00_MMCF, eia:NGM_EPG0_ENG_YFPT-Z00_MMCF, eia:NGM_EPG0_ENG_YGPT-Z00_MMCF, eia:NGM_EPG0_ENG_YPLAQ-Z00_MMCF, eia:NGM_EPG0_ENG_YSPL-Z00_MMCF, eia:NGM_EPG0_PNG_YCAM-Z00_DMCF, eia:NGM_EPG0_PNG_YCCPL-Z00_DMCF, eia:NGM_EPG0_PNG_YCPT-Z00_DMCF, eia:NGM_EPG0_PNG_YCRP-Z00_DMCF, eia:NGM_EPG0_PNG_YELBA-Z00_DMCF, eia:NGM_EPG0_PNG_YFPT-Z00_DMCF, eia:NGM_EPG0_PNG_YPLAQ-Z00_DMCF, eia:NGM_EPG0_PNG_YSPL-Z00_DMCF (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2013-11-01T00:00:00Z, latest 2026-08-01T00:00:00Z; 133 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 2.49, highest 141519.0; 995 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MMcf, USD/Mcf (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: EIA's series names are in the header's Series line. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:natural-gas/move/poe2 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/natural-gas/move/poe2/data/?api_key=REDACTED&frequency=monthly&data%5B0%5D=value&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=0&length=5000&facets%5Bseries%5D%5B%5D=NGM_EPG0_ENG_YSPL-Z00_MMCF&facets%5Bseries%5D%5B%5D=NGM_EPG0_ENG_YCRP-Z00_MMCF&facets%5Bseries%5D%5B%5D=NGM_EPG0_ENG_YCAM-Z00_MMCF&facets%5Bseries%5D%5B%5D=NGM_EPG0_ENG_YFPT-Z00_MMCF&facets%5Bseries%5D%5B%5D=NGM_EPG0_ENG_YCCPL-Z00_MMCF&facets%5Bseries%5D%5B%5D=NGM_EPG0_ENG_YPLAQ-Z00_MMCF&facets%5Bseries%5D%5B%5D=NGM_EPG0_ENG_YCPT-Z00_MMCF&facets%5Bseries%5D%5B%5D=NGM_EPG0_ENG_YELBA-Z00_MMCF&facets%5Bseries%5D%5B%5D=NGM_EPG0_ENG_YGPT-Z00_MMCF&facets%5Bseries%5D%5B%5D=NGM_EPG0_PNG_YSPL-Z00_DMCF&facets%5Bseries%5D%5B%5D=NGM_EPG0_PNG_YCRP-Z00_DMCF&facets%5Bseries%5D%5B%5D=NGM_EPG0_PNG_YCAM-Z00_DMCF&facets%5Bseries%5D%5B%5D=NGM_EPG0_PNG_YFPT-Z00_DMCF&facets%5Bseries%5D%5B%5D=NGM_EPG0_PNG_YCCPL-Z00_DMCF&facets%5Bseries%5D%5B%5D=NGM_EPG0_PNG_YPLAQ-Z00_DMCF&facets%5Bseries%5D%5B%5D=NGM_EPG0_PNG_YCPT-Z00_DMCF&facets%5Bseries%5D%5B%5D=NGM_EPG0_PNG_YELBA-Z00_DMCF&facets%5Bseries%5D%5B%5D=NGM_EPG0_PNG_YGPT-Z00_DMCF (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-09-29T00:59:51Z, 2026-09-30T19:21:32Z, 2026-10-30T14:44:36Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `export_price` | Price of the terminal's LNG exports, USD per thousand cubic feet | USD/Mcf | 463 |
| `export_volume` | LNG exported from the terminal in the month, million cubic feet | MMcf | 654 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_lng_exports_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
