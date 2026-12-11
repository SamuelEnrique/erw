# `spp_dam_cleared_energy`

The demand cleared in SPP's day-ahead market for one hour and one balancing authority area.

| | |
|---|---|
| Shape | series (spp family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the hour's start in UTC. |
| Span | 2025-09-01T05:00:00Z to 2026-12-06T05:00:00Z (PT1H) |
| Rows | 17,042 in the staged file; 17,042 in coverage.csv; 17,042 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-04T11:40:59Z to 2026-12-05T15:30:19Z (each row's retrieved_at); header: Retrieved: 20261205T153002Z (UTC) by warehouse/connectors/spp_dam_cleared.py |
| Revisions | Merged by (entity, variable, ts_utc); an hour read again replaces the one held, and the table keeps days SPP's window no longer covers. vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261205T162727Z-github (2026-12-05T16:27:27Z) |
| Units | MW |
| Publishers | SPP |
| Source | Southwest Power Pool (SPP), Marketplace portal, Market Clearing, day-ahead files (DA-MC), cleared demand, https://portal.spp.org/pages/market-clearing |
| License | public, with citation. SPP's terms: "Permission is implicitly granted to copy and distribute ... in whole or in part (with appropriate citation) EXCEPT when such materials will be used, in whole or in part, within a commercial publication" (https://www.spp.org/terms-conditions/, read 6 October 2026). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/spp_dam_cleared_energy.md |

## Cite

Southwest Power Pool (SPP). Marketplace portal, Market Clearing, day-ahead files (DA-MC), cleared demand. Via the Energy Research Warehouse (ERW), table `spp_dam_cleared_energy`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: spp:SPP, or spp:SWPW from 1 April 2026 when the file names two areas; before it one row an hour, written as spp:SPP. SPP's file does not spell out SWPW, which EIA's 930 reference tables name the Southwest Power Pool West Balancing Authority Area, active from 1 April 2026 (EIA930_Reference_Tables.xlsx sheet BAs, saved under warehouse/raw/eia930_reference, read 2026-11-20). Type: text. values: spp:SPP, spp:SWPW (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2025-09-01T05:00:00Z, latest 2026-11-18T05:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 1934.3, highest 61332.1; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: The same list of fourteen states in every row (SPP's footprint), whatever the area. Type: text. values: US-AR,US-IA,US-KS,US-LA,US-MN,US-MO,US-MT,US-NE,US-NM,US-ND,US-OK,US-SD,US-TX,US-WY (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: spp_dam in every row: SPP's day-ahead market. Type: text. values: spp_dam (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Total Demand in every row: SPP's column read, not a place. Type: text. values: Total Demand (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: spp:DA-MC:cleared (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://portal.spp.org/file-browser-api/download/market-clearing?path=/2025/09/DA-MC-202509010100.csv, https://portal.spp.org/file-browser-api/download/market-clearing?path=/2025/09/DA-MC-202509020100.csv, https://portal.spp.org/file-browser-api/download/market-clearing?path=/2025/09/DA-MC-202509030100.csv; 443 distinct values (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-10-04T11:40:59Z, latest 2026-11-17T08:40:15Z; 442 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `dam_cleared_energy` | SPP's column Total Demand for the hour and the balancing authority area, MW over the hour (Market Clearing, DA-MC files) | MW | 17,042 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/spp_dam_cleared_energy.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
