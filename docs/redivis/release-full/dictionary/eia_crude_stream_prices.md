# `eia_crude_stream_prices`

One crude stream's or area's monthly average price, as one of four EIA measures (first purchase price, landed cost or F.O.B. cost of imports, refiners' acquisition cost).

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the month at 00:00:00Z (freq P1M); the header's words on a survey Monday do not concern this table. |
| Span | 2019-01-01T00:00:00Z to 2026-10-01T00:00:00Z (P1M) |
| Rows | 3,042 in the staged file; 3,042 in coverage.csv; 3,042 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-06T08:18:30Z to 2026-12-03T15:45:15Z (each row's retrieved_at); header: Retrieved: 20261204T152358Z (UTC) by warehouse/connectors/eia_board.py |
| Revisions | Rewritten whole by each run (the file is deleted and the history from January 2019 written again), so EIA's revisions are taken; the copy held was rebuilt from the ERW archive by restore_tables.py. vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261204T161524Z-github (2026-12-04T16:15:24Z) |
| Units | USD/bbl |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Domestic Crude Oil First Purchase Prices for Selected Crude Streams, https://www.eia.gov/dnav/pet/pet_pri_dfp2_k_m.htm; U.S. Energy Information Administration (EIA), F.O.B. Costs of Imported Crude Oil for Selected Crude Streams, https://www.eia.gov/dnav/pet/pet_pri_imc2_k_m.htm; U.S. Energy Information Administration (EIA), Landed Costs of Imported Crude for Selected Crude Streams, https://www.eia.gov/dnav/pet/pet_pri_land2_k_m.htm; U.S. Energy Information Administration (EIA), Refiner Acquisition Cost of Crude Oil, https://www.eia.gov/dnav/pet/pet_pri_rac2_dcu_nus_m.htm |
| License | public. U.S. government publications are in the public domain (EIA, Copyrights and Reuse); these are EIA's own surveys. Credit: U.S. Energy Information Administration. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_crude_stream_prices.md |

## Cite

U.S. Energy Information Administration (EIA). Domestic Crude Oil First Purchase Prices for Selected Crude Streams; F.O.B. Costs of Imported Crude Oil for Selected Crude Streams; Landed Costs of Imported Crude for Selected Crude Streams; Refiner Acquisition Cost of Crude Oil. Via the Energy Research Warehouse (ERW), table `eia_crude_stream_prices`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia:<EIA series id>. Type: text. for example eia:F003048623, eia:F003048633, eia:F003075773; 41 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2019-01-01T00:00:00Z, latest 2026-09-01T00:00:00Z; 93 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 9.34, highest 121.23; 2380 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD/bbl (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: The state for a domestic stream, US for the three U.S. refiner series; empty for an import stream and for a PADD. Type: text. values: US, US-AK, US-CA, US-LA, US-TX, US-WY (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The stream or area, from EIA's description. Type: text. for example Alaska North Slope, Algerian Saharan Blend, California Kern River; 38 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:petroleum/pri/dfp2:streams, eia:petroleum/pri/imc2, eia:petroleum/pri/land2, eia:petroleum/pri/rac2 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/petroleum/pri/dfp2/data/?frequency=monthly&data%5B0%5D=value&start=2019-01&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=0&length=5000, https://api.eia.gov/v2/petroleum/pri/imc2/data/?frequency=monthly&data%5B0%5D=value&start=2019-01&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=0&length=5000, https://api.eia.gov/v2/petroleum/pri/land2/data/?frequency=monthly&data%5B0%5D=value&start=2019-01&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=0&length=5000, https://api.eia.gov/v2/petroleum/pri/rac2/data/?frequency=monthly&data%5B0%5D=value&start=2019-01&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=0&length=5000 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-06T08:18:30Z, 2026-11-05T23:50:13Z, 2026-11-05T23:50:14Z, 2026-11-05T23:50:15Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `first_purchase_price` | Domestic crude stream's first purchase price, the month's average, USD a barrel | USD/bbl | 742 |
| `fob_cost` | F.O.B. cost of an imported crude stream (its cost at the loading port, before transport), the month's average, USD a barrel | USD/bbl | 148 |
| `landed_cost` | Landed cost of an imported crude stream (its cost delivered to the U.S.), the month's average, USD a barrel | USD/bbl | 475 |
| `refiner_acquisition_cost` | Refiners' acquisition cost of crude (composite, domestic or imported), for the U.S. or a PADD, USD a barrel | USD/bbl | 1,677 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_crude_stream_prices.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
