# `desnz_uk_plant_loads_annual`

One of the major power producers' load, load factor or efficiency figures for the UK, one of its areas or one plant type in one year, 1996 to 2025 (DUKES table 5.10).

| | |
|---|---|
| Shape | series (desnz family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of DESNZ's year at 00:00:00Z; the maximum load's year runs to March of the next (DESNZ's note 3); freq P1Y. |
| Span | 1996-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 425 in the staged file; 425 in coverage.csv; 425 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-25T19:27:58Z to 2026-10-25T19:27:58Z (each row's retrieved_at); header: Retrieved: 20261025T193019Z (UTC) by warehouse/connectors/desnz_dukes_plant_loads.py; the workbook retrieved 2026-10-25T19:27:58Z; last modified 2026-07-29T17:20:11Z |
| Revisions | Rewritten whole by each run (a snapshot of the DUKES edition read, here 2026); vintage is the workbook's last-modified time. |
| Staged from | this machine's warehouse/output |
| Units | MW; pct |
| Publishers | UK Department for Energy Security and Net Zero (DESNZ) |
| Source | UK Department for Energy Security and Net Zero (DESNZ), Digest of UK Energy Statistics (DUKES) 2026, table 5.10, Plant loads, demand and efficiency, https://www.gov.uk/government/statistics/electricity-chapter-5-digest-of-united-kingdom-energy-statistics-dukes |
| License | Open Government Licence v3.0. Credit: Department for Energy Security and Net Zero. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/desnz_uk_plant_loads_annual.md |

## Cite

UK Department for Energy Security and Net Zero (DESNZ). Digest of UK Energy Statistics (DUKES) 2026, table 5.10, Plant loads, demand and efficiency. Via the Energy Research Warehouse (ERW), table `desnz_uk_plant_loads_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: desnz_pl:<area or plant type>. Type: text. values: desnz_pl:all_plant, desnz_pl:ccgt, desnz_pl:coal, desnz_pl:conventional_thermal, desnz_pl:england_wales, desnz_pl:great_britain, desnz_pl:northern_ireland, desnz_pl:nuclear, desnz_pl:pumped_storage, desnz_pl:scotland, desnz_pl:uk (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1996-01-01T00:00:00Z, latest 2025-01-01T00:00:00Z; 30 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 61717.0; 403 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: GB (the UK, Great Britain, England and Wales and the plant types), GB-SCT or GB-NIR. Type: text. values: GB, GB-NIR, GB-SCT (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The sheet's row, prefixed with its part (5.10.A, B or C), not a pricing node. Type: text. values: 5.10.B: All plant, 5.10.B: Combined cycle gas turbine stations, 5.10.B: Conventional thermal and other stations, 5.10.B: Nuclear stations, 5.10.B: Pumped storage hydro, 5.10.B: System load factor, 5.10.B: of which coal-fired stations, 5.10.C: Coal fired stations, 5.10.C: Combined cycle gas turbine stations, 5.10.C: Nuclear stations, Maximum demand as a percentage of major power producers' capacity UK, Simultaneous maximum load met, MW England and Wales, Simultaneous maximum load met, MW Great Britain, Simultaneous maximum load met, MW Northern Ireland, Simultaneous maximum load met, MW Scotland, Simultaneous maximum load met, MW Total (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: desnz:dukes_5_10_plant_loads (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://assets.publishing.service.gov.uk/media/6a6a364b0ddb7e4831c629f2/DUKES_5.10.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-25T19:27:58Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's last-modified time. Type: utc time. values: 2026-07-29T17:20:11Z (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `load_factor` | Plant load factor of a plant type (5.10.B), pct | pct | 179 |
| `max_demand_share_of_capacity` | Maximum demand as a percentage of the major power producers' capacity (5.10.A), pct | pct | 30 |
| `max_load` | The simultaneous maximum load met by the transmission network, net of demand met by embedded generation (table 5.10.A), MW | MW | 96 |
| `system_load_factor` | Average electricity available as a percentage of maximum demand (5.10.B), pct | pct | 30 |
| `thermal_efficiency` | Electricity generated as a percentage of the fuel used, gross calorific value (5.10.C), pct | pct | 90 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/desnz_uk_plant_loads_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
