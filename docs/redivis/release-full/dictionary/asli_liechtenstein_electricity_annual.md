# `asli_liechtenstein_electricity_annual`

One year's value of Liechtenstein's electricity production, imports, exports or consumption, from the statistics office's Energie table 5.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's first day at 00:00:00Z; freq P1Y; from 1985. |
| Span | 1985-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 164 in the staged file; 164 in coverage.csv; 164 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-25T06:49:03Z to 2026-10-25T06:49:03Z (each row's retrieved_at); header: Retrieved: 20261025T065201Z (UTC) by warehouse/connectors/asli_liechtenstein_electricity.py; the workbook retrieved 2026-10-25T06:49:03Z |
| Revisions | Rewritten whole as one snapshot by each run from the saved workbook; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Amt fuer Statistik Liechtenstein |
| Source | Amt fuer Statistik Liechtenstein, Energie 2025, Tabelle 5: Stromproduktion und -verbrauch seit 1985, https://www.statistikportal.li/statistikportal/publications/551-energie/2025/01/1/551.2025.01.1_02_energie-2025-tabellen.xlsx |
| License | public, CC BY 4.0 (the workbook's Nutzungsbedingungen). Cite: Amt fuer Statistik Liechtenstein, Energie 2025, Tabelle 5: Stromproduktion und -verbrauch seit 1985 (CC BY 4.0). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/asli_liechtenstein_electricity_annual.md |

## Cite

Amt fuer Statistik Liechtenstein. Energie 2025, Tabelle 5: Stromproduktion und -verbrauch seit 1985. Via the Energy Research Warehouse (ERW), table `asli_liechtenstein_electricity_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: asli:li:<item>: production, imports, exports, consumption. Type: text. values: asli:li:consumption, asli:li:exports, asli:li:imports, asli:li:production (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1985-01-01T00:00:00Z, latest 2025-01-01T00:00:00Z; 41 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 417594.639; 137 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: LI on every row. Type: text. values: LI (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The table's column in German, not a pricing node. Type: text. values: Export, Import, Produktion im Inland, Verbrauch im Inland (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: asli_li:energie_2025_tabelle5 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.statistikportal.li/statistikportal/publications/551-energie/2025/01/1/551.2025.01.1_02_energie-2025-tabellen.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-25T06:49:03Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_pv_method` | How photovoltaic production is counted: old (to 2021) or new (from 2022); the Office changed its method in 2023 | none | Type: text. values: new, old (read 2026-11-20). An empty cell: never empty. |
| `x_old_method_value` | On 2022's rows only, the figure by the old photovoltaic method | MWh | Unit: MWh. Type: number. values: 0.0, 100496.177, 308825.0, 409321.177 (read 2026-11-20). An empty cell: Empty on every year but 2022. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `consumption` | Electricity consumed in Liechtenstein in the year | MWh | 41 |
| `exports` | Electricity exported in the year | MWh | 41 |
| `generation` | Electricity produced in Liechtenstein in the year | MWh | 41 |
| `imports` | Electricity imported in the year | MWh | 41 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/asli_liechtenstein_electricity_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
