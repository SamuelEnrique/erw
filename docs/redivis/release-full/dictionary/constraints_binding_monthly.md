# `constraints_binding_monthly`

One constraint (with its contingency) in one month, from constraints_binding_hourly; derived.

| | |
|---|---|
| Shape | series ( family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00 UTC. |
| Span | 2014-03-01T00:00:00Z to 2026-12-01T00:00:00Z (P1M) |
| Rows | 228,248 in the staged file; 227,232 in coverage.csv; 228,248 in the Redivis draft |
| Checked | draft = file; file 228,248 rows against coverage 227,232 (coverage's run 2026-11-30T05:46:03Z, to 2026-11-01T00:00:00Z; the file's run 2026-12-11T04:01:47Z, to 2026-12-01T00:00:00Z): the file is from a later run on this machine, not yet recorded in coverage on main |
| Read from the source | 2026-12-11T04:01:47Z to 2026-12-11T04:01:47Z (each row's retrieved_at); header: Retrieved: 20261211T040147Z (UTC) by warehouse/derived/congestion_page.py |
| Revisions | Rebuilt from constraints_binding_hourly at each run and merged by (entity, variable, ts_utc), so a month recomputed replaces the one held. vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | USD/MWh; count |
| Publishers | CAISO; SPP |
| Source | Energy Research Warehouse (ERW), derived, Binding constraints by month: hours bound and shadow prices, from SPP's and CAISO's day-ahead binding constraints, https://github.com/SamuelEnrique/erw/blob/main/docs/methods/grid_congestion.md |
| License | public. A derived table inherits the most restrictive license of its inputs (Decision 23): SPP (with citation; a commercial publication needs SPP's written authorization), CAISO (credit the California ISO). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/grid_congestion.md |

## Cite

CAISO; SPP. Via the Energy Research Warehouse (ERW), table `constraints_binding_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Type: text. for example caiso:18023_PAHRUMP _230_18904_BOB SS _230_BR_1 _1/Base Case, caiso:18023_PAHRUMP _230_18910_INOVATIN_230_BR_1 _1/Base Case, caiso:18076_LTHRPWLS_138_18999_VEAJAF _138_BR_1 _1/Base Case; more than 5000 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2015-01-01T00:00:00Z, latest 2026-11-01T00:00:00Z; 143 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -2507.47256, highest 9446.50604; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD/MWh, count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-AR,US-IA,US-KS,US-LA,US-MN,US-MO,US-MT,US-NE,US-NM,US-ND,US-OK,US-SD,US-TX,US-WY, US-CA,US-NV (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: text. values: caiso_dam, spp_dam (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:constraints_binding_monthly (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/grid_congestion.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-20T12:13:22Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `x_constraint` | The constraint's name alone, as the operator prints it | none | Type: text. for example 021BA_LN@TULSA_NO<CON1097>, 1001_LN@COULTER<28374>, 10028A_LN@NESCTY<11922>; more than 5000 distinct values (read 2026-11-20). |
| `x_contingency` | The contingency under which it bound, as the operator prints it; empty where the operator printed none | none | Type: text. for example 100, 1003, 10042; 2316 distinct values (read 2026-11-20). An empty cell: the operator's file prints no contingency. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `hours_bound` | Hours the constraint bound in the month's day-ahead market, count | count | 57,062 |
| `shadow_price_abs_max` | Highest size (absolute value) of the shadow price in the month, USD/MWh | USD/MWh | 57,062 |
| `shadow_price_abs_mean` | Mean size (absolute value) of the shadow price over the hours it bound, USD/MWh | USD/MWh | 57,062 |
| `shadow_price_mean` | Mean shadow price over the hours it bound, sign as printed, USD/MWh | USD/MWh | 57,062 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/constraints_binding_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
