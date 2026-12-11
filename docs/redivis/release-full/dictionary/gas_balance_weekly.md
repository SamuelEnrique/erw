# `gas_balance_weekly`

One EIA storage region's weekly working gas measure, or one monthly measure of the US natural gas balance.

| | |
|---|---|
| Shape | series (erw_derived family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the storage report's week (freq P1W) or the first day of the month (freq P1M), at 00:00:00Z. |
| Span | 2001-01-01T00:00:00Z to 2026-10-16T00:00:00Z (P1M;P1W) |
| Rows | 40,507 in the staged file; 40,507 in coverage.csv; 40,507 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-11-06T08:28:34Z to 2026-11-06T08:28:34Z (each row's retrieved_at); header: Retrieved: 20261106T082834Z (UTC), computed from the tables held; no request was made. |
| Revisions | Rewritten whole as one snapshot by each run of the builder from the EIA source tables; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MMcf; bcf; pct |
| Publishers | EIA |
| Source | Energy Research Warehouse (ERW), derived, The weekly gas storage balance and the monthly U.S. gas balance (docs/methods/gas_balance_weekly.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/gas_balance_weekly.md |
| License | public (works of the U.S. government; cite "U.S. Energy Information Administration"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/gas_balance_weekly.md |

## Cite

Energy Research Warehouse (ERW), derived. The weekly gas storage balance and the monthly U.S. gas balance (docs/methods/gas_balance_weekly.md). Via the Energy Research Warehouse (ERW), table `gas_balance_weekly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: gas_storage:<EIA region> for the weekly rows, gas_balance:US for the monthly rows. Type: text. values: gas_balance:US, gas_storage:east, gas_storage:lower48, gas_storage:midwest, gas_storage:mountain, gas_storage:nonsalt, gas_storage:pacific, gas_storage:salt, gas_storage:south_central (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2001-01-01T00:00:00Z, latest 2026-10-16T00:00:00Z; 1154 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -1047507.0, highest 3921586.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MMcf, bcf, pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Here: P1W for storage rows, P1M for balance rows. Type: text. values: P1M, P1W (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row, whatever the region. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:gas_balance_weekly (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/gas_balance_weekly.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-06T08:28:34Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_region` | EIA's storage region (east, midwest, south_central, mountain, pacific, salt, nonsalt, lower48), or US on the monthly balance rows | none | Type: text. values: US, east, lower48, midwest, mountain, nonsalt, pacific, salt, south_central (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `consumption` | US total natural gas consumption in the month | MMcf | 307 |
| `dry_production` | US dry natural gas production in the month | MMcf | 307 |
| `exports` | US natural gas exports in the month (pipeline to Canada and Mexico, and LNG) | MMcf | 139 |
| `five_year_avg_bcf` | The average working gas of the same ISO week in the five years before (written only when all five are held) | bcf | 4,912 |
| `five_year_max_bcf` | The highest working gas of the same ISO week in the five years before (written only when all five are held) | bcf | 4,912 |
| `five_year_min_bcf` | The lowest working gas of the same ISO week in the five years before (written only when all five are held) | bcf | 4,912 |
| `five_year_position_pct` | Working gas's place in the five-year range: 0 at the five-year low, 100 at the high | pct | 4,912 |
| `implied_balance` | Dry production plus imports less consumption less exports: what went to storage, the losses and EIA's balancing item (written only when all four are held) | MMcf | 139 |
| `imports` | US natural gas imports in the month (pipeline from Canada and Mexico, and LNG) | MMcf | 139 |
| `lng_exports` | US LNG exports in the month | MMcf | 139 |
| `lng_share_pct` | LNG exports as a percent of dry production | pct | 139 |
| `net_change_bcf` | Working gas less the week exactly 7 days before | bcf | 7,008 |
| `power_burn` | US natural gas consumed for electric power in the month | MMcf | 307 |
| `power_share_pct` | Power burn as a percent of consumption | pct | 307 |
| `vs_five_year_avg_bcf` | Working gas less the five-year average | bcf | 4,912 |
| `working_gas_bcf` | Working gas in underground storage in the region at the report's week | bcf | 7,016 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/gas_balance_weekly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
