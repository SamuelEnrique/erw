# `spp_as_quantities`

The MW of one operating reserve product cleared in SPP's day-ahead market for one hour, for one of the regions the file's BAA column names.

| | |
|---|---|
| Shape | series (spp family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the start of the hour in UTC (the file's GMTIntervalEnd less one hour); operating days are Central (America/Chicago) days. |
| Span | 2024-09-01T05:00:00Z to 2026-10-05T04:00:00Z (PT1H) |
| Rows | 159,768 in the staged file; 159,768 in coverage.csv; 159,768 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-04T11:32:49Z to 2026-10-04T11:50:47Z (each row's retrieved_at); header: Retrieved: 20261004T113434Z (UTC) by warehouse/connectors/spp_as_quantities.py |
| Revisions | Merged by (entity, variable, ts_utc); each run reads every day from 1 September 2024 again, from the raw files where a day's file is saved (a saved file is never asked again). A (region, product, day) is written only when every hour of the day is there. vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW |
| Publishers | SPP |
| Source | Southwest Power Pool (SPP), Day-Ahead Market Clearing (operating reserve cleared, by hour), https://portal.spp.org/pages/market-clearing |
| License | public, with citation. SPP's terms (https://www.spp.org/terms-conditions/): "Permission is implicitly granted to copy and distribute (via computer network or printed form) in whole or in part (with appropriate citation) EXCEPT when such materials will be used, in whole or in part, within a commercial publication". A commercial use needs SPP's written authorization. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/spp_as_quantities.md |

## Cite

Southwest Power Pool (SPP). Day-Ahead Market Clearing (operating reserve cleared, by hour). Via the Energy Research Warehouse (ERW), table `spp_as_quantities`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: spp:SPP (every file) or spp:SWPW (files from 2026-04-01), the file's BAA column; SPP's file does not spell out SWPW, which EIA's 930 reference tables name the Southwest Power Pool West Balancing Authority Area, active from 1 April 2026 (EIA930_Reference_Tables.xlsx sheet BAs, saved under warehouse/raw/eia930_reference, read 2026-11-20). Type: text. values: spp:SPP, spp:SWPW (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2024-09-01T05:00:00Z, latest 2026-10-05T04:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: integer. lowest 0, highest 4970; 3008 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: The same list of fourteen states in every row (SPP's footprint), whatever the region. Type: text. values: US-AR,US-IA,US-KS,US-LA,US-MN,US-MO,US-MT,US-NE,US-NM,US-ND,US-OK,US-SD,US-TX,US-WY (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: spp_dam in every row: SPP's day-ahead market. Type: text. values: spp_dam (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The region as the file's BAA column names it, SPP or SWPW. Type: text. values: SPP, SWPW (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: spp:DA-MC (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://portal.spp.org/file-browser-api/download/market-clearing?path=/2024/2024.zip, https://portal.spp.org/file-browser-api/download/market-clearing?path=/2025/01/DA-MC-202501010100.csv, https://portal.spp.org/file-browser-api/download/market-clearing?path=/2025/01/DA-MC-202501020100.csv; 643 distinct values (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-10-04T11:32:49Z, latest 2026-10-04T11:50:47Z; 642 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `quantity_mw_dam_rampdn` | MW of the ramp capability product RampDN (SPP's column RampDN) cleared in the day-ahead market for the hour | MW | 22,824 |
| `quantity_mw_dam_rampup` | MW of the ramp capability product RampUP (SPP's column RampUP) cleared in the day-ahead market for the hour | MW | 22,824 |
| `quantity_mw_dam_regdn` | MW of Regulation Down (SPP's column RegDN) cleared in the day-ahead market for the hour | MW | 22,824 |
| `quantity_mw_dam_regup` | MW of Regulation Up (SPP's column RegUP) cleared in the day-ahead market for the hour | MW | 22,824 |
| `quantity_mw_dam_spin` | MW of Spinning Reserve (SPP's column Spin) cleared in the day-ahead market for the hour | MW | 22,824 |
| `quantity_mw_dam_supp` | MW of Supplemental Reserve (SPP's column Supp) cleared in the day-ahead market for the hour | MW | 22,824 |
| `quantity_mw_dam_uncup` | MW of the uncertainty product UncUP (SPP's column UncUP) cleared in the day-ahead market for the hour | MW | 22,824 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/spp_as_quantities.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
