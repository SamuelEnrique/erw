# `censtatd_hk_electricity`

One month's value of Hong Kong's electricity consumption by type of user (or exports to the Mainland), or one quarter's value of its generation, imports, exports, own use and losses, from the Census and Statistics Department.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the period's first day at 00:00:00Z; freq P1M (table 915-91201) or P3M (table 915-91203). |
| Span | 1979-01-01T00:00:00Z to 2026-08-01T00:00:00Z (P1M;P3M) |
| Rows | 3,699 in the staged file; 3,699 in coverage.csv; 3,699 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T06:44:04Z to 2026-10-24T06:44:05Z (each row's retrieved_at); header: Retrieved: 20261024T065035Z (UTC) by warehouse/connectors/censtatd_hk_electricity.py; the tables retrieved 915-91201 2026-10-24T06:44:05Z; 915-91203 2026-10-24T06:44:04Z |
| Revisions | Merged by (entity, variable, ts_utc): each run's periods replace the same periods and older ones are kept; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Census and Statistics Department, Hong Kong (C&SD) |
| Source | Census and Statistics Department, Hong Kong (C&SD), Hong Kong Energy Statistics, tables 915-91201 (monthly consumption of electricity by type of user) and 915-91203 (electricity production, imports, exports and consumption), https://data.gov.hk/en-data/dataset/hk-censtatd-tablechart-915-91201 |
| License | public, DATA.GOV.HK's terms of use (commercial and non-commercial use free of charge, with the source identified and attributed). Cite: Census and Statistics Department, Hong Kong Energy Statistics (DATA.GOV.HK). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/censtatd_hk_electricity.md |

## Cite

Census and Statistics Department, Hong Kong (C&SD). Hong Kong Energy Statistics, tables 915-91201 (monthly consumption of electricity by type of user) and 915-91203 (electricity production, imports, exports and consumption). Via the Energy Research Warehouse (ERW), table `censtatd_hk_electricity`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: censtatd:915-91201 (monthly consumption table) or censtatd:915-91203 (quarterly supply table), the C&SD table, not a place. Type: text. values: censtatd:915-91201, censtatd:915-91203 (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1979-01-01T00:00:00Z, latest 2026-08-01T00:00:00Z; 572 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 14362222.222222222; 2630 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Here: P1M for table 915-91201, P3M for table 915-91203. Type: text. values: P1M, P3M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: HK on every row. Type: text. values: HK (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Hong Kong on every row, not a pricing node. Type: text. values: Hong Kong (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: censtatd:hong_kong_energy_statistics (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.censtatd.gov.hk/api/get.php?id=915-91201&lang=en&full_series=1, https://www.censtatd.gov.hk/api/get.php?id=915-91203&lang=en&full_series=1 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T06:44:04Z, 2026-10-24T06:44:05Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `consumption_commercial` | Electricity consumption by commercial users | MWh | 572 |
| `consumption_domestic` | Electricity consumption by domestic users | MWh | 572 |
| `consumption_industrial` | Electricity consumption by industrial users | MWh | 572 |
| `consumption_street_lighting` | Electricity consumption by street lighting | MWh | 572 |
| `consumption_total` | Electricity consumption, all users (C&SD's terajoules converted) | MWh | 572 |
| `exports_mainland` | Electricity exported to the Chinese Mainland | MWh | 623 |
| `imports_mainland` | Electricity imported from the Chinese Mainland | MWh | 54 |
| `industry_own_use_and_losses` | The power companies' own use and losses | MWh | 54 |
| `local_consumption` | Local consumption (excluding the power companies' own use, losses and exports to the Mainland) | MWh | 54 |
| `local_generation` | Local electricity generation | MWh | 54 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/censtatd_hk_electricity.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
