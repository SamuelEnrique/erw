# `statsbots_botswana_electricity_monthly`

One month's Botswana local generation, imports or distribution, or one quarter's generation or imports by source, from Statistics Botswana's Electricity Stats Brief.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's 1st (freq P1M) or the quarter's first day (freq P3M) at 00:00:00Z. |
| Span | 2016-01-01T00:00:00Z to 2026-06-01T00:00:00Z (P1M;P3M) |
| Rows | 383 in the staged file; 383 in coverage.csv; 383 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T10:49:35Z to 2026-10-24T10:49:35Z (each row's retrieved_at); header: Retrieved: 20261024T111816Z (UTC) by warehouse/connectors/statsbots_botswana.py; the brief retrieved 2026-10-24T10:49:35Z |
| Revisions | Merged by (entity, variable, ts_utc): each run's periods replace the same keys and older ones are kept; vintage is the brief's Last-Modified. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Statistics Botswana |
| Source | Statistics Botswana, Electricity Generation and Distribution Stats Brief (tables 2, 3, 7, 10 and 11), https://www.statsbots.org.bw/ |
| License | public with acknowledgement (session 2425's verdict). Statistics Botswana's terms of use: users "may utilise the information as they wish, provided that they acknowledge Statistics Botswana as the source of the basic data"; this table is the ERW's own processing of it. Cite: Statistics Botswana, Electricity Generation and Distribution Stats Brief. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/statsbots_botswana_electricity_monthly.md |

## Cite

Statistics Botswana. Electricity Generation and Distribution Stats Brief (tables 2, 3, 7, 10 and 11). Via the Energy Research Warehouse (ERW), table `statsbots_botswana_electricity_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: statsbots_bw:BW on every row. Type: text. values: statsbots_bw:BW (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2016-01-01T00:00:00Z, latest 2026-06-01T00:00:00Z; 126 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 3136.5, highest 894024.9; 383 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Here: P1M for generation, imports and distribution; P3M for the brief's one quarter by source. Type: text. values: P1M, P3M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: BW on every row. Type: text. values: BW (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Botswana on every row, not a pricing node. Type: text. values: Botswana (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: statsbots:electricity_stats_brief (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.statsbots.org.bw/sites/default/files/Electricity%20Generation%20and%20Distribution%20Stats%20Brief%2C%20Second%20Quarter%202026.pdf (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T10:49:35Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The brief PDF's Last-Modified (UTC). Type: utc time. values: 2026-09-29T07:03:14Z (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `distribution` | Electricity distributed in the month | MWh | 125 |
| `generation` | Electricity generated locally in the month | MWh | 126 |
| `generation_coal` | Generation from coal in the quarter | MWh | 1 |
| `generation_diesel` | Generation from diesel in the quarter | MWh | 1 |
| `generation_solar` | Generation from solar in the quarter | MWh | 1 |
| `imports` | Electricity imported in the month | MWh | 126 |
| `imports_cross_border` | Cross-border imports in the quarter | MWh | 1 |
| `imports_eskom` | Imports from Eskom in the quarter | MWh | 1 |
| `imports_sapp_markets` | Imports from the SAPP markets in the quarter | MWh | 1 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/statsbots_botswana_electricity_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
