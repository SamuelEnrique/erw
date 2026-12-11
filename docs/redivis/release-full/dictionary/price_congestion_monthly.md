# `price_congestion_monthly`

One hub or load zone in one month, the means of its day-ahead price parts; derived from price_congestion_hourly.

| | |
|---|---|
| Shape | series ( family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00 UTC. |
| Span | 2014-03-01T00:00:00Z to 2026-12-01T00:00:00Z (P1M) |
| Rows | 3,857 in the staged file; 3,796 in coverage.csv; 3,857 in the Redivis draft |
| Checked | draft = file; file 3,857 rows against coverage 3,796 (coverage's run 2026-11-30T05:46:03Z, to 2026-11-01T00:00:00Z; the file's run 2026-12-11T04:01:47Z, to 2026-12-01T00:00:00Z): the file is from a later run on this machine, not yet recorded in coverage on main |
| Read from the source | 2026-12-11T04:01:47Z to 2026-12-11T04:01:47Z (each row's retrieved_at); header: Retrieved: 20261211T040147Z (UTC) by warehouse/derived/congestion_page.py |
| Revisions | Rebuilt from price_congestion_hourly at each run and merged by (entity, variable, ts_utc), so a month recomputed replaces the one held. vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | USD/MWh; count; pct |
| Publishers | CAISO; SPP |
| Source | Energy Research Warehouse (ERW), derived, The parts of the day-ahead price at hubs and zones by month, and the share that was congestion, from SPP's and CAISO's published price parts, https://github.com/SamuelEnrique/erw/blob/main/docs/methods/grid_congestion.md |
| License | public. A derived table inherits the most restrictive license of its inputs (Decision 23): SPP (with citation; a commercial publication needs SPP's written authorization), CAISO (credit the California ISO). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/grid_congestion.md |

## Cite

CAISO; SPP. Via the Energy Research Warehouse (ERW), table `price_congestion_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Type: text. values: caiso:DLAP_PGAE-APND, caiso:DLAP_SCE-APND, caiso:DLAP_SDGE-APND, caiso:DLAP_VEA-APND, caiso:TH_NP15_GEN-APND, caiso:TH_SP15_GEN-APND, caiso:TH_ZP26_GEN-APND, spp:SPPNORTH_HUB, spp:SPPSOUTH_HUB (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2023-08-01T00:00:00Z, latest 2026-11-01T00:00:00Z; 40 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -177.8992, highest 744.0; 1389 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD/MWh, count, pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-AR,US-IA,US-KS,US-LA,US-MN,US-MO,US-MT,US-NE,US-NM,US-ND,US-OK,US-SD,US-TX,US-WY, US-CA,US-NV (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: text. values: caiso_dam, spp_dam (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Type: text. values: DLAP_PGAE-APND, DLAP_SCE-APND, DLAP_SDGE-APND, DLAP_VEA-APND, SPPNORTH_HUB, SPPSOUTH_HUB, TH_NP15_GEN-APND, TH_SP15_GEN-APND, TH_ZP26_GEN-APND (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:price_congestion_monthly (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/grid_congestion.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-20T12:13:22Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `congestion_mean` | Mean congestion part, USD/MWh | USD/MWh | 595 |
| `congestion_share_pct` | The mean congestion part as a share of the mean LMP, pct | pct | 595 |
| `energy_mean` | Mean energy part, USD/MWh | USD/MWh | 595 |
| `ghg_mean` | Mean greenhouse gas part (CAISO), USD/MWh | USD/MWh | 287 |
| `hours_held` | Hours of the month held, count | count | 595 |
| `lmp_mean` | Mean day-ahead LMP over the hours held, USD/MWh | USD/MWh | 595 |
| `loss_mean` | Mean loss part, USD/MWh | USD/MWh | 595 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/price_congestion_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
