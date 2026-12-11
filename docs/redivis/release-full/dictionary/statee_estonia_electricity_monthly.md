# `statee_estonia_electricity_monthly`

One month's value of Estonia's electricity production (total, hydro, wind, solar), imports or exports, from Statistics Estonia's table KE21.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z; freq P1M; from 2005-01. |
| Span | 2005-01-01T00:00:00Z to 2026-08-01T00:00:00Z (P1M) |
| Rows | 1,344 in the staged file; 1,344 in coverage.csv; 1,344 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T05:03:06Z to 2026-10-24T05:03:06Z (each row's retrieved_at); header: Retrieved: 20261024T050510Z (UTC) by warehouse/connectors/statee_electricity.py; the query answered 2026-10-24T05:03:06Z; updated not given (the answer says 9999-12-31) |
| Revisions | Rewritten whole as one snapshot by each run from one JSON-stat query; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Statistics Estonia |
| Source | Statistics Estonia, Table KE21: Electricity production, imports, exports and sale (monthly), https://andmed.stat.ee/en/stat/majandus__energeetika__energia-tarbimine-ja-tootmine__luhiajastatistika/KE21 |
| License | public (CC BY-SA 4.0, https://www.stat.ee/en/statistics-estonia/about-us/strategy/principles-dissemination-official-statistics): a copy carries the same license. Source: Statistics Estonia. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/statee_estonia_electricity_monthly.md |

## Cite

Statistics Estonia. Table KE21: Electricity production, imports, exports and sale (monthly). Via the Energy Research Warehouse (ERW), table `statee_estonia_electricity_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: statee:ee on every row. Type: text. values: statee:ee (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2005-01-01T00:00:00Z, latest 2026-08-01T00:00:00Z; 260 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 200.0, highest 1375000.0; 818 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: EE on every row. Type: text. values: EE (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The indicator as Statistics Estonia writes it, not a pricing node. Type: text. values: Electricity production from hydro energy, GWh, Electricity production from solar energy, GWh, Electricity production from wind energy, GWh, Exports of electricity, GWh, Imports of electricity, GWh, Total electricity production, GWh (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: statee:KE21 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://andmed.stat.ee/api/v1/en/stat/majandus/energeetika/energia-tarbimine-ja-tootmine/luhiajastatistika/KE21.PX (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T05:03:06Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_code` | Statistics Estonia's code of the indicator (PROD_E, PROD_E_HYDR, PROD_E_WIND, PROD_E_SOLAR, IMPORTS, EXPORTS) | none | Type: text. values: EXPORTS, IMPORTS, PROD_E, PROD_E_HYDR, PROD_E_SOLAR, PROD_E_WIND (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `electricity_production_from_hydro_energy` | Electricity production from hydro energy | MWh | 260 |
| `electricity_production_from_solar_energy` | Electricity production from solar energy | MWh | 44 |
| `electricity_production_from_wind_energy` | Electricity production from wind energy | MWh | 260 |
| `exports_of_electricity` | Exports of electricity | MWh | 260 |
| `imports_of_electricity` | Imports of electricity | MWh | 260 |
| `total_electricity_production` | Total electricity production | MWh | 260 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/statee_estonia_electricity_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
