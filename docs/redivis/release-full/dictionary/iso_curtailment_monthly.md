# `iso_curtailment_monthly`

One month's wind or solar curtailment figure (in all, or by reason) or wind and solar output, or one part of the month's curtailment share, for CAISO or SPP.

| | |
|---|---|
| Shape | series (iso family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first of the month at 00:00:00Z; the month is the daily tables' local operating days. A month is written only when every day of it is present; the month in progress is never written. |
| Span | 2014-03-01T00:00:00Z to 2026-11-01T00:00:00Z (P1M) |
| Rows | 3,275 in the staged file; 3,275 in coverage.csv; 3,275 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-09-29T01:09:38Z to 2026-12-02T13:47:25Z (each row's retrieved_at); header: Retrieved: 20261202T134724Z (UTC) by warehouse/derived/iso_curtailment_monthly.py |
| Revisions | Merged by (entity, variable, ts_utc); each run writes the months it can complete and the merge writer keeps the earlier months. vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261202T151003Z-github (2026-12-02T15:10:03Z) |
| Units | MWh; count; pct |
| Publishers | CAISO; ERCOT; SPP |
| Source | Energy Research Warehouse (ERW), derived, Curtailment by ISO, monthly (docs/methods/curtailment.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/curtailment.md |
| License | public. A derived table inherits the most restrictive license of its inputs (Decision 23). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/curtailment.md |

## Cite

Energy Research Warehouse (ERW), derived. Curtailment by ISO, monthly (docs/methods/curtailment.md). Via the Energy Research Warehouse (ERW), table `iso_curtailment_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: caiso:ISO (CAISO's whole system) or spp:SPP (SPP's balancing authority area). Type: text. values: caiso:ISO, spp:SPP (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2014-03-01T00:00:00Z, latest 2026-10-01T00:00:00Z; 152 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 12293967.0; 2148 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh, count, pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-CA on CAISO's rows; empty on SPP's rows. Type: text. values: US-CA (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:iso_curtailment_monthly (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/curtailment.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-17T03:42:00Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `curtailed_solar_economic_mwh` | SPP: solar 'curtailed for energy' (economic dispatch), MWh | MWh | 152 |
| `curtailed_solar_local_mwh` | CAISO: solar curtailed for local congestion (CAISO's reason Local), MWh | MWh | 59 |
| `curtailed_solar_manual_mwh` | SPP: solar curtailed by manual operator instruction, MWh | MWh | 152 |
| `curtailed_solar_mwh` | Solar energy curtailed in the month, the exact sum of the daily values, MWh | MWh | 302 |
| `curtailed_solar_redispatch_mwh` | SPP: solar curtailed by redispatch (congestion), MWh | MWh | 152 |
| `curtailed_solar_system_mwh` | CAISO: solar curtailed for system-wide oversupply (CAISO's reason System), MWh | MWh | 59 |
| `curtailed_wind_economic_mwh` | SPP: wind 'curtailed for energy' (economic dispatch), MWh | MWh | 152 |
| `curtailed_wind_local_mwh` | CAISO: wind curtailed for local congestion (CAISO's reason Local), MWh | MWh | 59 |
| `curtailed_wind_manual_mwh` | SPP: wind curtailed by manual operator instruction, MWh | MWh | 152 |
| `curtailed_wind_mwh` | Wind energy curtailed in the month, the exact sum of the daily values, MWh | MWh | 302 |
| `curtailed_wind_redispatch_mwh` | SPP: wind curtailed by redispatch (congestion), MWh | MWh | 152 |
| `curtailed_wind_system_mwh` | CAISO: wind curtailed for system-wide oversupply (CAISO's reason System), MWh | MWh | 59 |
| `share_curtailed_mwh` | The curtailed MWh of the share, cut to the days both are held | MWh | 249 |
| `share_curtailed_pct` | Curtailed MWh over curtailed plus wind and solar output MWh, over the days both are held, percent (CAISO's output its own; SPP's EIA-930's hourly net generation) | pct | 249 |
| `share_hours_held` | The hours of the month both curtailment and output are held | count | 249 |
| `share_hours_in_month` | The hours of the month | count | 249 |
| `share_output_mwh` | The wind and solar output MWh of the share, over the same days | MWh | 249 |
| `solar_generation_mwh` | CAISO: its solar output in the month, curtailment not included, MWh | MWh | 139 |
| `wind_generation_mwh` | CAISO: its wind output in the month, curtailment not included, MWh | MWh | 139 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/iso_curtailment_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
