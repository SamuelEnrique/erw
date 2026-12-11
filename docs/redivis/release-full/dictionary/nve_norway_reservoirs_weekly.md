# `nve_norway_reservoirs_weekly`

One Norwegian area's (the country, a price area or a water region) hydropower reservoir filling, stored energy or capacity in one week, from NVE's reservoir statistics.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the date NVE gives the week (its last day) at 00:00:00Z: a stock at that date; freq P1W. |
| Span | 1995-01-08T00:00:00Z to 2026-10-18T00:00:00Z (P1W) |
| Rows | 44,793 in the staged file; 44,793 in coverage.csv; 44,793 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T17:57:48Z to 2026-10-24T17:57:48Z (each row's retrieved_at); header: Retrieved: 20261024T182250Z (UTC) by warehouse/connectors/nve_norway_reservoirs.py; the answer retrieved 2026-10-24T17:57:48Z |
| Revisions | Rewritten whole as one snapshot by each run from NVE's one answer; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MWh; pct |
| Publishers | Norwegian Water Resources and Energy Directorate (NVE) |
| Source | Norwegian Water Resources and Energy Directorate (NVE), Reservoir statistics (magasinstatistikk): filling share, stored energy and capacity a week, https://api.nve.no/doc/magasinstatistikk/ |
| License | public. NVE's API documentation: the data are licensed under the Norwegian Licence for Open Government Data (NLOD), compatible with CC BY 3.0 Norway. Credit: Norwegian Water Resources and Energy Directorate (NVE). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/nve_norway_reservoirs_weekly.md |

## Cite

Norwegian Water Resources and Energy Directorate (NVE). Reservoir statistics (magasinstatistikk): filling share, stored energy and capacity a week. Via the Energy Research Warehouse (ERW), table `nve_norway_reservoirs_weekly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: nve:no:<area>: no (the country), no1 to no5 (price areas), region_1 to region_3 (water regions). Type: text. values: nve:no:no, nve:no:no1, nve:no:no2, nve:no:no3, nve:no:no4, nve:no:no5, nve:no:region_1, nve:no:region_2, nve:no:region_3 (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1995-01-08T00:00:00Z, latest 2026-10-18T00:00:00Z; 1659 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 5.165346, highest 87437580.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh, pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1W (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: NO on every row, whatever the area. Type: text. values: NO (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: NVE's area type and number with the ISO week, not a pricing node. Type: text. for example EL 1, 1995-W01, EL 1, 1995-W02, EL 1, 1995-W03; more than 5000 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: nve:magasinstatistikk (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://biapi.nve.no/magasinstatistikk/api/Magasinstatistikk/HentOffentligData (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T17:57:48Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_iso_week` | The ISO week (YYYY-Www) | none | Type: text. for example 1995-W01, 1995-W02, 1995-W03; 1659 distinct values (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `capacity` | Reservoir capacity in energy (from TWh) | MWh | 14,931 |
| `filling_share` | Reservoir filling, percent of capacity, at the week's date | pct | 14,931 |
| `stored_energy` | Energy stored in the reservoirs at the week's date (from TWh) | MWh | 14,931 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/nve_norway_reservoirs_weekly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
