# `cec_total_system_generation_annual`

One year's California in-state generation, or imports from the Northwest or Southwest, from one fuel, or the total system power by fuel, from the California Energy Commission.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year at 00:00:00Z; freq P1Y; 2009 to 2025. |
| Span | 2009-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 795 in the staged file; 795 in coverage.csv; 795 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T21:44:27Z to 2026-10-23T21:44:27Z (each row's retrieved_at); header: Retrieved: 20261023T230010Z (UTC) by warehouse/connectors/cec_total_system.py; the workbook retrieved 2026-10-23T21:44:27Z |
| Revisions | Rewritten whole as one snapshot by each run from the Commission's workbook; vintage is the workbook's Last-Modified. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | California Energy Commission (CEC) |
| Source | California Energy Commission (CEC), Total System Electric Generation (Energy Almanac), the workbook of all years with totals, https://www.energy.ca.gov/media/7311 |
| License | may be public, noncommercial with credit (the Commission's Conditions of Use: its materials are free for public use crediting the Commission; commercial or profit-making use is prohibited; see license_verdicts.csv). Cite the California Energy Commission. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/cec_total_system_generation_annual.md |

## Cite

California Energy Commission (CEC). Total System Electric Generation (Energy Almanac), the workbook of all years with totals. Via the Energy Research Warehouse (ERW), table `cec_total_system_generation_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: cec_tsp:<california, northwest, southwest or total>:<fuel>. Type: text. for example cec_tsp:california:biomass, cec_tsp:california:coal, cec_tsp:california:geothermal; 47 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2009-01-01T00:00:00Z, 2010-01-01T00:00:00Z, 2011-01-01T00:00:00Z, 2012-01-01T00:00:00Z, 2013-01-01T00:00:00Z, 2014-01-01T00:00:00Z, 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 132157000.0; 655 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-CA on every row, imports included. Type: text. values: US-CA (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The region and fuel as the workbook names them, not a pricing node. Type: text. for example California: Biomass, California: Coal, California: Geothermal; 47 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: cec:total_system_electric_generation (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.energy.ca.gov/sites/default/files/2026-10/Total_System_Electric_Generation_2009-2025_with_totals_ada.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T21:44:27Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's Last-Modified (UTC). Type: utc time. values: 2026-10-07T22:24:36Z (read 2026-11-20). |
| `x_region` | The region of the block: california (in-state), northwest or southwest (imports), total (total system power) | none | Type: text. values: california, northwest, southwest, total (read 2026-11-20). An empty cell: never empty. |
| `x_fuel` | The fuel as a slug; in the total block oil is combined with other (oil_other) and unspecified imports are unspecified | none | Type: text. values: biomass, coal, geothermal, large_hydro, natural_gas, nuclear, oil, oil_other, other, small_hydro, solar, unspecified, unspecified_imports, wind (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `imports` | The Commission's estimate of the energy delivered to California from the region, by the generator's fuel (unspecified: source not traced) | MWh | 404 |
| `in_state_generation` | California's in-state generation from the fuel in the year | MWh | 204 |
| `total_system_power` | California's total system power from the fuel: in-state generation plus imports | MWh | 187 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/cec_total_system_generation_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
