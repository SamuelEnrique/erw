# `statat_austria_electricity_monthly`

One month's value of Austria's net electricity production by source or of its monthly balance, from Statistics Austria's monthly electricity statistics.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z; freq P1M; from 2023-01. |
| Span | 2023-01-01T00:00:00Z to 2026-07-01T00:00:00Z (P1M) |
| Rows | 793 in the staged file; 793 in coverage.csv; 793 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-26T03:04:45Z to 2026-10-26T03:05:01Z (each row's retrieved_at); header: Retrieved: 20261026T030737Z (UTC) by warehouse/connectors/statat_electricity_monthly.py; the files retrieved 2023 2026-10-26T03:04:45Z, 2024 2026-10-26T03:04:51Z, 2025 2026-10-26T03:04:56Z, 2026 2026-10-26T03:05:01Z |
| Revisions | Rewritten whole as one snapshot by each run from the yearly files; vintage is each file's Last-Modified. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Statistics Austria (Statistik Austria) |
| Source | Statistics Austria (Statistik Austria), Monthly electricity statistics (MEle2023 to MEle2026), https://www.statistik.at/en/statistics/energy-and-environment/energy/energy-balances |
| License | Statistics Austria's general terms, section 10: reproduction and distribution with the source cited and edits stated. Credit: STATISTIK AUSTRIA; edited by the ERW (GWh written as MWh, reshaped). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/statat_austria_electricity_monthly.md |

## Cite

Statistics Austria (Statistik Austria). Monthly electricity statistics (MEle2023 to MEle2026). Via the Energy Research Warehouse (ERW), table `statat_austria_electricity_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: statat_mele:at or statat_mele:at:<source>. Type: text. values: statat_mele:at, statat_mele:at:coal, statat_mele:at:combustible_renewables, statat_mele:at:conventional_thermal, statat_mele:at:hydro, statat_mele:at:mixed_hydro, statat_mele:at:natural_gas, statat_mele:at:oil, statat_mele:at:other_combustible_fuels_non_renewable, statat_mele:at:pure_hydro, statat_mele:at:solar, statat_mele:at:wind (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2023-01-01T00:00:00Z, latest 2026-07-01T00:00:00Z; 43 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 30300.0, highest 7240000.0; 785 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: AT on every row. Type: text. values: AT (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The year and the row, not a pricing node. Type: text. for example 2023 Conventional thermal, 2023 Hydro, 2023 Total consumption (calculated); 74 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: statat:monthly_electricity_statistics (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.statistik.at/fileadmin/pages/99/MEle2023.ods, https://www.statistik.at/fileadmin/pages/99/MEle2024.ods, https://www.statistik.at/fileadmin/pages/99/MEle2025.ods, https://www.statistik.at/fileadmin/pages/99/MEle2026.ods (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-26T03:04:45Z, 2026-10-26T03:04:51Z, 2026-10-26T03:04:56Z, 2026-10-26T03:05:01Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The year's file's Last-Modified (UTC). Type: utc time. values: 2024-10-31T08:01:55Z, 2025-04-02T07:00:09Z, 2026-04-28T09:40:09Z, 2026-09-23T07:09:28Z (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `consumption` | Consumption | MWh | 43 |
| `exports` | Exports | MWh | 43 |
| `exports_to_eu` | Exports to the EU | MWh | 43 |
| `imports` | Imports | MWh | 43 |
| `imports_from_eu` | Imports from the EU | MWh | 43 |
| `losses` | Losses | MWh | 43 |
| `net_production` | Net electricity production, total or by source | MWh | 492 |
| `pumped_storage_use` | Electricity used by pumped storage | MWh | 43 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/statat_austria_electricity_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
