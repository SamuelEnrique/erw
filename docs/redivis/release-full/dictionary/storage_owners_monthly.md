# `storage_owners_monthly`

One company's (EIA-860M Entity) or one grid's value of one measure of the battery fleet in one grid, at one EIA-860M inventory month.

| | |
|---|---|
| Shape | series (storage family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the inventory month's first day at 00:00:00Z (freq P1M). |
| Span | 2026-08-01T00:00:00Z to 2026-10-01T00:00:00Z (P1M) |
| Rows | 28,866 in the staged file; 28,866 in coverage.csv; 28,866 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-04T04:46:37Z to 2026-12-04T18:31:03Z (each row's retrieved_at); header: Retrieved: 20261204T183102Z (UTC) by warehouse/derived/storage_owners.py |
| Revisions | Merged by key (entity, variable, ts_utc): each inventory month's rows are kept beside the earlier months'. vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW; MWh; MWh/MW; count; pct |
| Publishers | EIA |
| Source | Energy Research Warehouse (ERW), derived, Battery storage by reporting company and grid (docs/methods/storage_owners.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/storage_owners.md |
| License | public. A derived table inherits the most restrictive license of its inputs (Decision 23). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/storage_owners.md |

## Cite

Energy Research Warehouse (ERW), derived. Battery storage by reporting company and grid (docs/methods/storage_owners.md). Via the Energy Research Warehouse (ERW), table `storage_owners_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia860:utility:<EIA Entity ID> for a company; iso:<grid>, us:outside_isos or us:total for a grid's own totals. Type: text. for example eia860:utility:10000, eia860:utility:10071, eia860:utility:1015; 967 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2026-08-01T00:00:00Z, 2026-09-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 154272.4; 1619 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, MWh, MWh/MW, count, pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:storage_owners (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/storage_owners.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-04T04:46:37Z, 2026-11-03T17:31:50Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `x_grid` | The grid of the measure: caiso, ercot, isone, miso, nyiso, pjm, spp, outside_isos or us (every unit) | none | Type: text. values: caiso, ercot, isone, miso, nyiso, outside_isos, pjm, spp, us (read 2026-11-20). An empty cell: never empty. |
| `x_metric` | The measure, the part of the variable after <grid>_ | none | Type: text. values: operating_hours, operating_mw, operating_mwh, operating_rank, operating_share_pct, operating_units, owners_operating, owners_planned, planned_mw, planned_units, top10_share_pct, top5_share_pct (read 2026-11-20). An empty cell: never empty. |
| `x_owner` | The company's name as EIA-860M writes its Entity Name | none | Type: text. for example 0HAM WHAM8 Solar, LLC, 147 Williamsville Solar 1, LLC, 160TIH WHAM8 Solar, LLC; 960 distinct values (read 2026-11-20). An empty cell: Empty on a grid's own rows (not a company). The source's name: Entity Name. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `caiso_operating_hours` | CAISO: operating MWh over the MW of the same units (average duration) | MWh/MW | 534 |
| `caiso_operating_mw` | CAISO: operating battery capacity, nameplate MW (a company: its own; a grid row: the grid total) | MW | 536 |
| `caiso_operating_mwh` | CAISO: operating battery energy capacity, of the units that report it | MWh | 536 |
| `caiso_operating_rank` | CAISO: the company's position by operating MW in the grid (1 the largest) | count | 533 |
| `caiso_operating_share_pct` | CAISO: the company's share of the grid's operating MW, percent | pct | 533 |
| `caiso_operating_units` | CAISO: operating battery units | count | 536 |
| `caiso_owners_operating` | CAISO: companies with operating battery units (grid row) | count | 3 |
| `caiso_owners_planned` | CAISO: companies with planned battery units (grid row) | count | 3 |
| `caiso_planned_mw` | CAISO: planned battery capacity, nameplate MW | MW | 212 |
| `caiso_planned_units` | CAISO: planned battery units | count | 212 |
| `caiso_top10_share_pct` | CAISO: share of the grid's operating MW held by its 10 largest companies, percent (grid row) | pct | 3 |
| `caiso_top5_share_pct` | CAISO: share of the grid's operating MW held by its 5 largest companies, percent (grid row) | pct | 3 |
| `ercot_operating_hours` | ERCOT: operating MWh over the MW of the same units (average duration) | MWh/MW | 491 |
| `ercot_operating_mw` | ERCOT: operating battery capacity, nameplate MW (a company: its own; a grid row: the grid total) | MW | 491 |
| `ercot_operating_mwh` | ERCOT: operating battery energy capacity, of the units that report it | MWh | 491 |
| `ercot_operating_rank` | ERCOT: the company's position by operating MW in the grid (1 the largest) | count | 488 |
| `ercot_operating_share_pct` | ERCOT: the company's share of the grid's operating MW, percent | pct | 488 |
| `ercot_operating_units` | ERCOT: operating battery units | count | 491 |
| `ercot_owners_operating` | ERCOT: companies with operating battery units (grid row) | count | 3 |
| `ercot_owners_planned` | ERCOT: companies with planned battery units (grid row) | count | 3 |
| `ercot_planned_mw` | ERCOT: planned battery capacity, nameplate MW | MW | 301 |
| `ercot_planned_units` | ERCOT: planned battery units | count | 301 |
| `ercot_top10_share_pct` | ERCOT: share of the grid's operating MW held by its 10 largest companies, percent (grid row) | pct | 3 |
| `ercot_top5_share_pct` | ERCOT: share of the grid's operating MW held by its 5 largest companies, percent (grid row) | pct | 3 |
| `isone_operating_hours` | ISO-NE: operating MWh over the MW of the same units (average duration) | MWh/MW | 300 |
| `isone_operating_mw` | ISO-NE: operating battery capacity, nameplate MW (a company: its own; a grid row: the grid total) | MW | 300 |
| `isone_operating_mwh` | ISO-NE: operating battery energy capacity, of the units that report it | MWh | 300 |
| `isone_operating_rank` | ISO-NE: the company's position by operating MW in the grid (1 the largest) | count | 297 |
| `isone_operating_share_pct` | ISO-NE: the company's share of the grid's operating MW, percent | pct | 297 |
| `isone_operating_units` | ISO-NE: operating battery units | count | 300 |
| `isone_owners_operating` | ISO-NE: companies with operating battery units (grid row) | count | 3 |
| `isone_owners_planned` | ISO-NE: companies with planned battery units (grid row) | count | 3 |
| `isone_planned_mw` | ISO-NE: planned battery capacity, nameplate MW | MW | 63 |
| `isone_planned_units` | ISO-NE: planned battery units | count | 63 |
| `isone_top10_share_pct` | ISO-NE: share of the grid's operating MW held by its 10 largest companies, percent (grid row) | pct | 3 |
| `isone_top5_share_pct` | ISO-NE: share of the grid's operating MW held by its 5 largest companies, percent (grid row) | pct | 3 |
| `miso_operating_hours` | MISO: operating MWh over the MW of the same units (average duration) | MWh/MW | 75 |
| `miso_operating_mw` | MISO: operating battery capacity, nameplate MW (a company: its own; a grid row: the grid total) | MW | 75 |
| `miso_operating_mwh` | MISO: operating battery energy capacity, of the units that report it | MWh | 75 |
| `miso_operating_rank` | MISO: the company's position by operating MW in the grid (1 the largest) | count | 72 |
| `miso_operating_share_pct` | MISO: the company's share of the grid's operating MW, percent | pct | 72 |
| `miso_operating_units` | MISO: operating battery units | count | 75 |
| `miso_owners_operating` | MISO: companies with operating battery units (grid row) | count | 3 |
| `miso_owners_planned` | MISO: companies with planned battery units (grid row) | count | 3 |
| `miso_planned_mw` | MISO: planned battery capacity, nameplate MW | MW | 60 |
| `miso_planned_units` | MISO: planned battery units | count | 60 |
| `miso_top10_share_pct` | MISO: share of the grid's operating MW held by its 10 largest companies, percent (grid row) | pct | 3 |
| `miso_top5_share_pct` | MISO: share of the grid's operating MW held by its 5 largest companies, percent (grid row) | pct | 3 |
| `nyiso_operating_hours` | NYISO: operating MWh over the MW of the same units (average duration) | MWh/MW | 102 |
| `nyiso_operating_mw` | NYISO: operating battery capacity, nameplate MW (a company: its own; a grid row: the grid total) | MW | 102 |
| `nyiso_operating_mwh` | NYISO: operating battery energy capacity, of the units that report it | MWh | 102 |
| `nyiso_operating_rank` | NYISO: the company's position by operating MW in the grid (1 the largest) | count | 99 |
| `nyiso_operating_share_pct` | NYISO: the company's share of the grid's operating MW, percent | pct | 99 |
| `nyiso_operating_units` | NYISO: operating battery units | count | 102 |
| `nyiso_owners_operating` | NYISO: companies with operating battery units (grid row) | count | 3 |
| `nyiso_owners_planned` | NYISO: companies with planned battery units (grid row) | count | 3 |
| `nyiso_planned_mw` | NYISO: planned battery capacity, nameplate MW | MW | 29 |
| `nyiso_planned_units` | NYISO: planned battery units | count | 29 |
| `nyiso_top10_share_pct` | NYISO: share of the grid's operating MW held by its 10 largest companies, percent (grid row) | pct | 3 |
| `nyiso_top5_share_pct` | NYISO: share of the grid's operating MW held by its 5 largest companies, percent (grid row) | pct | 3 |
| `outside_isos_operating_hours` | outside the seven ISOs: operating MWh over the MW of the same units (average duration) | MWh/MW | 469 |
| `outside_isos_operating_mw` | outside the seven ISOs: operating battery capacity, nameplate MW (a company: its own; a grid row: the grid total) | MW | 469 |
| `outside_isos_operating_mwh` | outside the seven ISOs: operating battery energy capacity, of the units that report it | MWh | 469 |
| `outside_isos_operating_rank` | outside the seven ISOs: the company's position by operating MW in the grid (1 the largest) | count | 466 |
| `outside_isos_operating_share_pct` | outside the seven ISOs: the company's share of the grid's operating MW, percent | pct | 466 |
| `outside_isos_operating_units` | outside the seven ISOs: operating battery units | count | 469 |
| `outside_isos_owners_operating` | outside the seven ISOs: companies with operating battery units (grid row) | count | 3 |
| `outside_isos_owners_planned` | outside the seven ISOs: companies with planned battery units (grid row) | count | 3 |
| `outside_isos_planned_mw` | outside the seven ISOs: planned battery capacity, nameplate MW | MW | 285 |
| `outside_isos_planned_units` | outside the seven ISOs: planned battery units | count | 285 |
| `outside_isos_top10_share_pct` | outside the seven ISOs: share of the grid's operating MW held by its 10 largest companies, percent (grid row) | pct | 3 |
| `outside_isos_top5_share_pct` | outside the seven ISOs: share of the grid's operating MW held by its 5 largest companies, percent (grid row) | pct | 3 |
| `pjm_operating_hours` | PJM: operating MWh over the MW of the same units (average duration) | MWh/MW | 113 |
| `pjm_operating_mw` | PJM: operating battery capacity, nameplate MW (a company: its own; a grid row: the grid total) | MW | 113 |
| `pjm_operating_mwh` | PJM: operating battery energy capacity, of the units that report it | MWh | 113 |
| `pjm_operating_rank` | PJM: the company's position by operating MW in the grid (1 the largest) | count | 110 |
| `pjm_operating_share_pct` | PJM: the company's share of the grid's operating MW, percent | pct | 110 |
| `pjm_operating_units` | PJM: operating battery units | count | 113 |
| `pjm_owners_operating` | PJM: companies with operating battery units (grid row) | count | 3 |
| `pjm_owners_planned` | PJM: companies with planned battery units (grid row) | count | 3 |
| `pjm_planned_mw` | PJM: planned battery capacity, nameplate MW | MW | 64 |
| `pjm_planned_units` | PJM: planned battery units | count | 64 |
| `pjm_top10_share_pct` | PJM: share of the grid's operating MW held by its 10 largest companies, percent (grid row) | pct | 3 |
| `pjm_top5_share_pct` | PJM: share of the grid's operating MW held by its 5 largest companies, percent (grid row) | pct | 3 |
| `spp_operating_hours` | SPP: operating MWh over the MW of the same units (average duration) | MWh/MW | 45 |
| `spp_operating_mw` | SPP: operating battery capacity, nameplate MW (a company: its own; a grid row: the grid total) | MW | 45 |
| `spp_operating_mwh` | SPP: operating battery energy capacity, of the units that report it | MWh | 45 |
| `spp_operating_rank` | SPP: the company's position by operating MW in the grid (1 the largest) | count | 42 |
| `spp_operating_share_pct` | SPP: the company's share of the grid's operating MW, percent | pct | 42 |
| `spp_operating_units` | SPP: operating battery units | count | 45 |
| `spp_owners_operating` | SPP: companies with operating battery units (grid row) | count | 3 |
| `spp_owners_planned` | SPP: companies with planned battery units (grid row) | count | 3 |
| `spp_planned_mw` | SPP: planned battery capacity, nameplate MW | MW | 46 |
| `spp_planned_units` | SPP: planned battery units | count | 46 |
| `spp_top10_share_pct` | SPP: share of the grid's operating MW held by its 10 largest companies, percent (grid row) | pct | 3 |
| `spp_top5_share_pct` | SPP: share of the grid's operating MW held by its 5 largest companies, percent (grid row) | pct | 3 |
| `us_operating_hours` | the whole US: operating MWh over the MW of the same units (average duration) | MWh/MW | 1,989 |
| `us_operating_mw` | the whole US: operating battery capacity, nameplate MW (a company: its own; a grid row: the grid total) | MW | 1,991 |
| `us_operating_mwh` | the whole US: operating battery energy capacity, of the units that report it | MWh | 1,991 |
| `us_operating_rank` | the whole US: the company's position by operating MW in the grid (1 the largest) | count | 1,988 |
| `us_operating_share_pct` | the whole US: the company's share of the grid's operating MW, percent | pct | 1,988 |
| `us_operating_units` | the whole US: operating battery units | count | 1,991 |
| `us_owners_operating` | the whole US: companies with operating battery units (grid row) | count | 3 |
| `us_owners_planned` | the whole US: companies with planned battery units (grid row) | count | 3 |
| `us_planned_mw` | the whole US: planned battery capacity, nameplate MW | MW | 982 |
| `us_planned_units` | the whole US: planned battery units | count | 982 |
| `us_top10_share_pct` | the whole US: share of the grid's operating MW held by its 10 largest companies, percent (grid row) | pct | 3 |
| `us_top5_share_pct` | the whole US: share of the grid's operating MW held by its 5 largest companies, percent (grid row) | pct | 3 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/storage_owners_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
