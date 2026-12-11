# `stat_kz_kazakhstan_electricity_annual`

One year's value of one item of the electricity column of Kazakhstan's fuel and energy balance (output by plant class, trade, own use, losses, consumption by sector), from the Bureau of National Statistics.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's first day at 00:00:00Z; freq P1Y; 2022 to 2025. |
| Span | 2022-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 84 in the staged file; 84 in coverage.csv; 84 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-25T10:27:38Z to 2026-10-25T10:29:01Z (each row's retrieved_at); header: Retrieved: 20261025T103039Z (UTC) by warehouse/connectors/stat_kz_kazakhstan_electricity.py; the workbooks retrieved 2022 2026-10-25T10:28:52Z, 2023 2026-10-25T10:28:57Z, 2024 2026-10-25T10:27:38Z, 2025 2026-10-25T10:29:01Z |
| Revisions | Rewritten whole as one snapshot by each run from the yearly workbooks; vintage is each workbook's Last-Modified. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Bureau of National Statistics of Kazakhstan |
| Source | Bureau of National Statistics of Kazakhstan, Fuel and energy balance of the Republic of Kazakhstan, in physical terms (2022 to 2025), the electricity column, https://stat.gov.kz/en/industries/business-statistics/stat-energy/ |
| License | the Bureau's conditions for the use of official statistical information (https://stat.gov.kz/en/description/): free use with a reference to the source. Credit: Bureau of National Statistics of the Agency for Strategic Planning and Reforms of the Republic of Kazakhstan. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/stat_kz_kazakhstan_electricity_annual.md |

## Cite

Bureau of National Statistics of Kazakhstan. Fuel and energy balance of the Republic of Kazakhstan, in physical terms (2022 to 2025), the electricity column. Via the Energy Research Warehouse (ERW), table `stat_kz_kazakhstan_electricity_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: statkz:kz:<item>: a plant class, a balance item or a sector. Type: text. values: statkz:kz:agriculture, statkz:kz:biogas, statkz:kz:chpp_main, statkz:kz:chpp_secondary, statkz:kz:consumption, statkz:kz:exports, statkz:kz:households, statkz:kz:hydro, statkz:kz:imports, statkz:kz:industry, statkz:kz:losses, statkz:kz:other, statkz:kz:output, statkz:kz:own_use, statkz:kz:services, statkz:kz:solar, statkz:kz:statistical_difference, statkz:kz:tpp_main, statkz:kz:tpp_secondary, statkz:kz:transport, statkz:kz:wind (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -1208814.998, highest 123782240.2; 82 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: KZ on every row. Type: text. values: KZ (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The row's label in the balance, not a pricing node. Type: text. for example 3. Final energy consumption, Agriculture/forestry, Combined Heat and Power Plants (CHPP) (main activity); 35 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: stat_kz:fuel_energy_balance_physical (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://stat.gov.kz/api/iblock/element/205511/file/en/, https://stat.gov.kz/api/iblock/element/411633/file/en/, https://stat.gov.kz/api/iblock/element/411634/file/en/, https://stat.gov.kz/api/iblock/element/75937/file/en/ (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-25T10:27:38Z, 2026-10-25T10:28:52Z, 2026-10-25T10:28:57Z, 2026-10-25T10:29:01Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The year's workbook's Last-Modified (UTC). Type: utc time. values: 2023-08-01T11:06:34Z, 2024-08-01T13:42:57Z, 2025-08-01T04:35:25Z, 2026-08-03T06:42:05Z (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `consumption` | Final consumption, total or by sector | MWh | 28 |
| `exports` | Exports (written positive) | MWh | 4 |
| `generation` | Electricity output, total or by plant class | MWh | 36 |
| `imports` | Imports | MWh | 4 |
| `losses` | Losses | MWh | 4 |
| `own_use` | Own use | MWh | 4 |
| `statistical_difference` | Statistical difference | MWh | 4 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/stat_kz_kazakhstan_electricity_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
