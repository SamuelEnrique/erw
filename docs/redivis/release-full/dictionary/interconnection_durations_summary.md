# `interconnection_durations_summary`

One grid's (or the whole US's) measure of how long the interconnection requests that began operating in one year took from request to operation, from Berkeley Lab and GridTracker's Queued Up, 2026 edition (through 2025).

| | |
|---|---|
| Shape | series (interconnection family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year the projects began operating (a year, not an instant); freq P1Y. |
| Span | 1999-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 1,365 in the staged file; 1,365 in coverage.csv; 1,365 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-02T09:16:25Z to 2026-10-02T09:16:25Z (each row's retrieved_at); header: Retrieved: 20261022T094656Z (UTC), computed from the tables held; no request was made. |
| Revisions | Rebuilt whole from lbnl_interconnection_queue by each run of the builder; one edition; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW; count; month |
| Publishers | Berkeley Lab |
| Source | Energy Research Warehouse (ERW), derived, Interconnection request to operation, completed projects, from Berkeley Lab's Queued Up file (docs/methods/interconnection_durations.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/interconnection_durations.md |
| License | CC BY 4.0 (Berkeley Lab: "The Queued Up data file is licensed CC BY 4.0"; attribute it to Lawrence Berkeley National Laboratory and GridTracker). The durations are the ERW's arithmetic on it. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/interconnection_durations.md |

## Cite

Energy Research Warehouse (ERW), derived. Interconnection request to operation, completed projects, from Berkeley Lab's Queued Up file (docs/methods/interconnection_durations.md). Via the Energy Research Warehouse (ERW), table `interconnection_durations_summary`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: lbnl_durations:<grid>: the seven ISOs' codes as held, west, southeast, or us for every counted project. Type: text. values: lbnl_durations:caiso, lbnl_durations:ercot, lbnl_durations:miso, lbnl_durations:nyiso, lbnl_durations:pjm, lbnl_durations:southeast, lbnl_durations:spp, lbnl_durations:us, lbnl_durations:west (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1999-01-01T00:00:00Z, latest 2025-01-01T00:00:00Z; 27 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 1.0, highest 33634.54; 879 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, count, month (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Always US, also for a single grid's rows. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Berkeley Lab's region name (CAISO, West, Southeast and the others) or US, not a pricing node. Type: text. values: CAISO, ERCOT, MISO, NYISO, PJM, SPP, Southeast, US, West (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:interconnection_durations (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://eta-publications.lbl.gov/sites/default/files/2026-05/lbnl_ix_queue_data_file_thru2025.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-02T09:16:25Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `median_months` | The median time from request to operation of the year's projects, months of 30.4375 days | month | 195 |
| `median_months_5y` | The median time from request to operation over the five years ending in the row's year, months | month | 195 |
| `mw` | The capacity of the projects that began operating in the year, MW | MW | 195 |
| `p25_months` | The 25th percentile of the year's projects' time from request to operation, months | month | 195 |
| `p75_months` | The 75th percentile of the year's projects' time from request to operation, months | month | 195 |
| `projects` | The number of projects that began operating in the year | count | 195 |
| `projects_5y` | The number of projects that began operating in the five years ending in the row's year | count | 195 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/interconnection_durations_summary.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
