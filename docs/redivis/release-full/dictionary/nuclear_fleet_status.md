# `nuclear_fleet_status`

One US reactor's, one grid's reactor fleet's or the whole US fleet's value of one measure (capacity, outages, available energy, uprates) for one year.

| | |
|---|---|
| Shape | series (erw_derived family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's first day at 00:00:00Z; freq P1Y; the newest year runs to the newest day held. |
| Span | 2007-01-01T00:00:00Z to 2026-01-01T00:00:00Z (P1Y) |
| Rows | 15,048 in the staged file; 15,048 in coverage.csv; 15,048 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-12-11T18:29:11Z to 2026-12-11T18:29:11Z (each row's retrieved_at); header: Retrieved: 20261211T182911Z (UTC), computed from the tables held; no request was made. |
| Revisions | Rewritten whole as one snapshot by each run of the builder from EIA's daily outage table and EIA-860M; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW; MWh; count; ratio |
| Publishers | EIA |
| Source | Energy Research Warehouse (ERW), derived, The U.S. reactor fleet by reactor and year, and by grid (docs/methods/nuclear_fleet_status.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/nuclear_fleet_status.md |
| License | public (works of the U.S. government; cite "U.S. Energy Information Administration"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/nuclear_fleet_status.md |

## Cite

Energy Research Warehouse (ERW), derived. The U.S. reactor fleet by reactor and year, and by grid (docs/methods/nuclear_fleet_status.md). Via the Energy Research Warehouse (ERW), table `nuclear_fleet_status`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: nuclear_fleet:<facility>:<generator> for a reactor, nuclear_fleet:grid:<BA> for a grid's fleet, nuclear_fleet:US. Type: text. for example nuclear_fleet:1060:1, nuclear_fleet:1590:1, nuclear_fleet:1715:1; 124 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2007-01-01T00:00:00Z, 2008-01-01T00:00:00Z, 2009-01-01T00:00:00Z, 2010-01-01T00:00:00Z, 2011-01-01T00:00:00Z, 2012-01-01T00:00:00Z, 2013-01-01T00:00:00Z, 2014-01-01T00:00:00Z, 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z, 2026-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -88.9, highest 804217344.384; 4533 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, MWh, count, ratio (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The reactor's name (plant, reactor number) from EIA's outage table, not a pricing node; empty on the grid and US rows. Type: text. for example Arkansas Nuclear One, reactor 1, Arkansas Nuclear One, reactor 2, Beaver Valley, reactor 1; 107 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:nuclear_fleet_status (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/nuclear_fleet_status.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-19T17:53:25Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_facility` | EIA's plant id of the reactor | none | Type: integer. lowest 46, highest 8907; 66 distinct values (read 2026-11-20). An empty cell: Empty on the grid and US rows. |
| `x_generator` | EIA's reactor (generator) id within the plant | none | Type: integer. values: 1, 2, 3, 4 (read 2026-11-20). An empty cell: Empty on the grid and US rows. |
| `x_ba` | The balancing authority of the reactor's plant in EIA-860M (none where EIA-860M lists no operating nuclear generator at the plant); on a grid row, the grid | none | Type: text. values: BPAT, CISO, CPLE, DUK, ERCO, FPL, ISNE, MISO, NYIS, PJM, SCEG, SOCO, SRP, SWPP, TVA, none (read 2026-11-20). An empty cell: Empty on the US rows. |
| `x_first` | The reactor's first day held (a day after 1 January 2007 is a restart) | none | Type: date. values: 2007-01-01, 2015-10-27, 2022-10-13, 2023-08-21 (read 2026-11-20). An empty cell: Empty on the grid and US rows. |
| `x_last` | The reactor's last day held (a day before the newest day is a retirement) | none | Type: date. values: 2012-12-31, 2014-11-30, 2016-09-30, 2018-08-31, 2019-04-30, 2019-08-31, 2020-03-31, 2020-10-31, 2021-03-31, 2026-11-19 (read 2026-11-20). An empty cell: Empty on the grid and US rows. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `available_mwh` | Capacity less outage, times 24, summed over the year's days (summed over reactors on a grid or US row) | MWh | 2,308 |
| `capacity_change_mw` | capacity_mw less the year before's: an uprate or a derate | MW | 1,861 |
| `capacity_mw` | The year's highest daily capacity (summed over the reactors on a grid or US row) | MW | 2,308 |
| `days_held` | Days of the year held | count | 1,982 |
| `full_outage_days` | Days in the year the reactor was 99 percent out or more | count | 1,973 |
| `long_outages` | Runs of 14 or more full-outage days in a row (refuelings and long outages) | count | 1,973 |
| `outage_share` | Outage MW-days over capacity MW-days in the year | ratio | 2,308 |
| `reactors` | Reactors counted in the grid's or the US fleet in the year | count | 335 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/nuclear_fleet_status.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
