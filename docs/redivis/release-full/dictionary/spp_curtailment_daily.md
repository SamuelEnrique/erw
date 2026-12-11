# `spp_curtailment_daily`

The wind or solar energy SPP reports curtailed for one reason (or in all) in one balancing authority area on one day.

| | |
|---|---|
| Shape | series (spp family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the Central (America/Chicago) date of the 5-minute intervals' starts, at 00:00:00Z. |
| Span | 2014-03-01T00:00:00Z to 2026-12-10T00:00:00Z (P1D) |
| Rows | 39,192 in the staged file; 39,192 in coverage.csv; 39,192 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-09-27T08:42:33Z to 2026-12-11T15:00:55Z (each row's retrieved_at); header: Retrieved: 20261211T150035Z (UTC) by warehouse/connectors/curtailment.py |
| Revisions | Merged by (entity, variable, ts_utc) into the table held; the daily run re-reads the 10 days before today, so SPP's changes to those days replace the old rows. vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| Units | MWh |
| Publishers | SPP |
| Source | Southwest Power Pool (SPP), VER Curtailments (5-minute, by BAA), https://portal.spp.org/pages/ver-curtailments |
| License | public (SPP: may be public; docs/licenses.md). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/spp_curtailment_daily.md |

## Cite

Southwest Power Pool (SPP). VER Curtailments (5-minute, by BAA). Via the Energy Research Warehouse (ERW), table `spp_curtailment_daily`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: The balancing authority area: spp:SPP, or spp:SWPW (SPP's western area, in the files since SPP's western expansion); older files with no area column are SPP's. Type: text. values: spp:SPP, spp:SWPW (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2014-03-01T00:00:00Z, latest 2026-11-15T00:00:00Z; 4642 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 225848.743; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1D (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: spp:ver_curtailments (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://portal.spp.org/file-browser-api/download/ver-curtailments?path=/2014/2014.zip, https://portal.spp.org/file-browser-api/download/ver-curtailments?path=/2015/2015.zip, https://portal.spp.org/file-browser-api/download/ver-curtailments?path=/2016/2016.zip; 695 distinct values (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-09-27T08:42:33Z, latest 2026-11-16T14:50:06Z; 32 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `curtailed_solar_economic_mwh` | Solar energy SPP reports 'curtailed for energy' (economic dispatch) in the day, MWh | MWh | 4,899 |
| `curtailed_solar_manual_mwh` | Solar energy curtailed by manual operator instruction in the day, MWh | MWh | 4,899 |
| `curtailed_solar_mwh` | Solar energy curtailed in the day, the sum of redispatch, manual and economic, MWh | MWh | 4,899 |
| `curtailed_solar_redispatch_mwh` | Solar energy curtailed by redispatch (congestion) in the day, MWh (5-minute MW x 5/60, summed) | MWh | 4,899 |
| `curtailed_wind_economic_mwh` | Wind energy SPP reports 'curtailed for energy' (economic dispatch) in the day, MWh | MWh | 4,899 |
| `curtailed_wind_manual_mwh` | Wind energy curtailed by manual operator instruction in the day, MWh | MWh | 4,899 |
| `curtailed_wind_mwh` | Wind energy curtailed in the day, the sum of redispatch, manual and economic, MWh | MWh | 4,899 |
| `curtailed_wind_redispatch_mwh` | Wind energy curtailed by redispatch (congestion) in the day, MWh (5-minute MW x 5/60, summed) | MWh | 4,899 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/spp_curtailment_daily.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
