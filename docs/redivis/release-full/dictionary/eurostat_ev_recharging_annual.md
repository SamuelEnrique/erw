# `eurostat_ev_recharging_annual`

One European country's count or power output of electric vehicle recharging infrastructure of one kind in one year.

| | |
|---|---|
| Shape | series (eurostat family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's 1 January at 00:00:00Z, a label for the calendar year (freq P1Y). |
| Span | 2019-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 465 in the staged file; 465 in coverage.csv; 465 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-26T03:30:12Z to 2026-10-26T03:30:12Z (each row's retrieved_at); header: Retrieved: 20261026T033228Z (UTC) by warehouse/connectors/eurostat_ev_recharging.py; the file retrieved 2026-10-26T03:30:12Z |
| Revisions | Merged by key (entity, variable, ts_utc): a revised figure replaces the old; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW; count |
| Publishers | Eurostat (Statistical Office of the European Union) |
| Source | Eurostat (Statistical Office of the European Union), Electric vehicle recharging pools, stations and points and their power output (road_if_rchev), https://ec.europa.eu/eurostat/databrowser/view/road_if_rchev/default/table |
| License | public with acknowledgement (Eurostat's copyright notice, https://ec.europa.eu/eurostat/web/main/help/copyright-notice). Cite: Eurostat, road_if_rchev. Eurostat bears no responsibility for this reshaping (kW written as MW). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eurostat_ev_recharging_annual.md |

## Cite

Eurostat (Statistical Office of the European Union). Electric vehicle recharging pools, stations and points and their power output (road_if_rchev). Via the Energy Research Warehouse (ERW), table `eurostat_ev_recharging_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eurostat_ev_recharging:<geo>. Type: text. for example eurostat_ev_recharging:AT, eurostat_ev_recharging:BE, eurostat_ev_recharging:BG; 33 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 209513.0; 411 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: ISO alpha-2 country code (Eurostat's EL written GR), not ISO 3166-2. Type: text. for example AT, BE, BG; 33 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: <geo> <the infrastructure's name>, <number or power output>, not a pricing node. Type: text. for example AT Recharging point, number, AT Recharging pool, power output, AT Recharging station, number; 119 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eurostat:road_if_rchev (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/road_if_rchev?format=SDMX-CSV&compressed=false (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-26T03:30:12Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `x_geo_code` | Eurostat's geo code of the country | none | Type: text. for example AT, BE, BG; 33 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_tra_infr` | Eurostat's TRA_INFR code: RCHRG_PNT recharging point, RCHRG_STN station, RCHRG_POOL pool, RCHRG_POOL_HVY heavy-duty pool | none | Type: text. values: RCHRG_PNT, RCHRG_POOL, RCHRG_POOL_HVY, RCHRG_STN (read 2026-11-20). An empty cell: never empty. |
| `x_unit` | Eurostat's unit code of the figure: NR a number, KW power output | none | Type: text. values: KW, NR (read 2026-11-20). An empty cell: never empty. |
| `x_flag` | Eurostat's flag of the observation: b break in time series; i value imputed by Eurostat or other receiving agencies | none | Type: text. values: b, i (read 2026-11-20). An empty cell: No flag on the observation. |
| `x_conf_status` | Eurostat's confidentiality status of the observation | none | Type: empty. no cell holds a value (read 2026-11-20). An empty cell: Not filled: no cell holds a value. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `heavy_duty_pools` | Recharging pools for heavy-duty vehicles | count | 27 |
| `heavy_duty_pools_power` | Power output of the heavy-duty recharging pools, MW (Eurostat's kW divided by 1,000) | MW | 29 |
| `recharging_points` | Recharging points for electric vehicles | count | 157 |
| `recharging_pools` | Recharging pools | count | 81 |
| `recharging_pools_power` | Power output of the recharging pools, MW (Eurostat's kW divided by 1,000) | MW | 80 |
| `recharging_stations` | Recharging stations | count | 91 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eurostat_ev_recharging_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
