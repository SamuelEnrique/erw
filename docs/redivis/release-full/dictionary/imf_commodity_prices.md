# `imf_commodity_prices`

One commodity's average price for one month, from the IMF's Primary Commodity Price System.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the month at 00:00:00Z; freq P1M; monthly averages, not daily prices. |
| Span | 2019-01-01T00:00:00Z to 2026-10-01T00:00:00Z (P1M) |
| Rows | 752 in the staged file; 752 in coverage.csv; 752 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-11-14T10:45:40Z to 2026-11-14T10:45:40Z (each row's retrieved_at); header: Retrieved: 20261114T104540Z (UTC) by warehouse/connectors/imf_pcps.py |
| Revisions | Rewritten whole by each run (the whole history from 2019 is read each run, so revisions are picked up); vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | USD/MMBtu; USD/lb; USD/t |
| Publishers | IMF |
| Source | International Monetary Fund (IMF), Primary Commodity Price System (PCPS), monthly prices, https://www.imf.org/en/Research/commodity-prices |
| License | public with attribution, on the IMF's Copyright and Usage terms (read 13 of license_reads.csv, 12 October 2026; a commercial reuse needs written permission, and the page prohibits bulk download by automated technology without explicit permission). Cite: International Monetary Fund, Primary Commodity Price System. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/imf_commodity_prices.md |

## Cite

International Monetary Fund (IMF). Primary Commodity Price System (PCPS), monthly prices. Via the Energy Research Warehouse (ERW), table `imf_commodity_prices`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: imf:PCPS:<IMF commodity code>. Type: text. values: imf:PCPS:PCOALAU, imf:PCPS:PCOBA, imf:PCPS:PCOPP, imf:PCPS:PLITH, imf:PCPS:PNGASEU, imf:PCPS:PNGASJP, imf:PCPS:PNICK, imf:PCPS:PURAN (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2019-01-01T00:00:00Z, latest 2026-10-01T00:00:00Z; 94 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 1.46261232, highest 490008.1789809524; 752 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD/MMBtu, USD/lb, USD/t (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The commodity in words, not a pricing node. Type: text. values: Coal, Australia, Cobalt, Copper, LNG, Asia, Lithium, Natural gas, EU, Nickel, Uranium (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: imf:pcps (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.imf.org/external/sdmx/3.0/data/dataflow/IMF.RES/PCPS/+/G001.PURAN+PLITH+PCOBA+PNICK+PCOPP+PCOALAU+PNGASEU+PNGASJP.USD.M?c[TIME_PERIOD]=ge:2019-01 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-14T10:45:40Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `price` | The IMF's average price of the commodity in the month, in US dollars per the row's unit (a metric ton; uranium a pound; gas and LNG an MMBtu) | USD/MMBtu | 188 |
| `price` | The IMF's average price of the commodity in the month, in US dollars per the row's unit (a metric ton; uranium a pound; gas and LNG an MMBtu) | USD/lb | 94 |
| `price` | The IMF's average price of the commodity in the month, in US dollars per the row's unit (a metric ton; uranium a pound; gas and LNG an MMBtu) | USD/t | 470 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/imf_commodity_prices.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
