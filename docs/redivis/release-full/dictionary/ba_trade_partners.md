# `ba_trade_partners`

One balancing authority's exchange with one trading partner in one Eastern year, or the authority's share of demand met by net imports in that year.

| | |
|---|---|
| Shape | series (ba family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the Eastern year at 00:00:00Z. |
| Span | 2018-01-01T00:00:00Z to 2026-01-01T00:00:00Z (P1Y) |
| Rows | 5,989 in the staged file; 5,987 in coverage.csv; 5,989 in the Redivis draft |
| Checked | draft = file; file 5,989 rows against coverage 5,987 (coverage's run 2026-12-05T19:39:49Z, to 2026-01-01T00:00:00Z; the file's run 2026-12-11T19:08:07Z, to 2026-01-01T00:00:00Z): the file is from a later run on this machine, not yet recorded in coverage on main |
| Read from the source | n/a to n/a (each row's retrieved_at); header: Retrieved: 20261211T190807Z (UTC) by warehouse/derived/interchange_pairs.py |
| Revisions | Rewritten whole by each run of the builder; no vintage column. |
| Staged from | this machine's warehouse/output |
| Units | MWh; pct |
| Publishers | EIA |
| Source | Energy Research Warehouse (ERW), derived, Who trades with whom: interchange by pair of balancing authorities and of regions, partners, events (docs/methods/interchange_pairs.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/interchange_pairs.md |
| License | public (derived by the ERW from U.S. Energy Information Administration data, Form EIA-930). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/interchange_pairs.md |

## Cite

Energy Research Warehouse (ERW), derived. Who trades with whom: interchange by pair of balancing authorities and of regions, partners, events (docs/methods/interchange_pairs.md). Via the Energy Research Warehouse (ERW), table `ba_trade_partners`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia930:<BA>-<partner> for a partner row, from the authority's side; eia930:<BA> for the share of demand. Type: text. for example eia930:AEC, eia930:AEC-MISO, eia930:AEC-SOCO; 406 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z, 2026-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -427197192.0, highest 445474028.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh, pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:interchange_pairs (read 2026-11-20). |
| `x_ba` | The balancing authority whose report the row is read from, EIA-930 code | none | Type: text. for example AEC, AECI, AVA; 70 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_partner` | The trading partner, EIA-930 code | none | Type: text. for example AEC, AECI, AESO; 78 distinct values (read 2026-11-20). An empty cell: Empty on the authority's share-of-demand rows. |
| `x_rank_gross` | The partner's rank among the authority's partners in the year by gross exchange (1 the largest) | rank | Unit: rank. Type: integer. values: 1, 10, 11, 12, 13, 14, 15, 16, 17, 18, 2, 3, 4, 5, 6, 7, 8, 9 (read 2026-11-20). An empty cell: Empty on the share-of-demand rows. |
| `x_rank_net` | The partner's rank among the authority's partners in the year by net exchange, by size whichever direction (1 the largest) | rank | Unit: rank. Type: integer. values: 1, 10, 11, 12, 13, 14, 15, 16, 17, 18, 2, 3, 4, 5, 6, 7, 8, 9 (read 2026-11-20). An empty cell: Empty on the share-of-demand rows. |
| `x_hours` | The hours the authority reported in the year | hour count | Unit: hour count. Type: integer. lowest 24, highest 8784; 231 distinct values (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `exchange_gross_mwh` | The sum of the absolute hourly flows with the partner, by the authority's own report | MWh | 2,751 |
| `net_import_mwh` | The same flows signed: positive when the authority received power | MWh | 2,751 |
| `net_import_share_of_demand_pct` | Total interchange with the sign turned, over demand in the hours both are held, percent (below zero a net exporter) | pct | 487 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ba_trade_partners.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
