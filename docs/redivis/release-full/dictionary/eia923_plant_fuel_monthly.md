# `eia923_plant_fuel_monthly`

One power plant's net generation or fuel consumed for one prime mover, fuel and (for nuclear) unit in one month, from Form EIA-923 Schedules 2 to 5, page 1.

| | |
|---|---|
| Shape | series (eia923 family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z; freq P1M. |
| Span | 2025-01-01T00:00:00Z to 2025-12-01T00:00:00Z (P1M) |
| Rows | 660,531 in the staged file; 660,531 in coverage.csv; 660,531 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T06:29:28Z to 2026-10-23T06:29:28Z (each row's retrieved_at); header: Retrieved: 20261023T063207Z (UTC) by warehouse/connectors/eia923_monthly.py |
| Revisions | A run reads the years given with --years and writes the table whole; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MWh; TBtu |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Form EIA-923, monthly generation and fuel consumption by plant, https://www.eia.gov/electricity/data/eia923/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Form EIA-923"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia923_monthly.md |

## Cite

U.S. Energy Information Administration (EIA). Form EIA-923, monthly generation and fuel consumption by plant. Via the Energy Research Warehouse (ERW), table `eia923_plant_fuel_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia923m:<plant id>:<prime mover>:<fuel type code>:<nuclear unit id, empty for none>. Type: text. for example eia923m:10003:ST:BIT:, eia923m:10003:ST:DFO:, eia923m:10003:ST:NG:; more than 5000 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2025-01-01T00:00:00Z, 2025-02-01T00:00:00Z, 2025-03-01T00:00:00Z, 2025-04-01T00:00:00Z, 2025-05-01T00:00:00Z, 2025-06-01T00:00:00Z, 2025-07-01T00:00:00Z, 2025-08-01T00:00:00Z, 2025-09-01T00:00:00Z, 2025-10-01T00:00:00Z, 2025-11-01T00:00:00Z, 2025-12-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -155750.0, highest 1923932.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh, TBtu (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<plant state> (US-PR for Puerto Rico); US for one entity with no state. Type: text. for example US, US-AK, US-AL; 53 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The plant's name, not a pricing node; empty for one entity EIA gives no name (36 rows). Type: text. for example 12 Applegate Solar LLC, 126 Grove Solar LLC, 1370 Shannon; more than 5000 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:eia923:monthly (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/electricity/data/eia923/xls/f923_2025.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T06:29:28Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_operator_id` | EIA's identifier of the plant's operator; a dot where EIA gives none | none | Type: text. for example ., 10000, 10004; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_operator_name` | The plant's operator as EIA names it | none | Type: text. for example 0HAM WHAM8 Solar, LLC, 1001 Ebenezer Church Solar, LLC, 1008 Matthews Solar, LLC; more than 5000 distinct values (read 2026-11-20). An empty cell: EIA gives none (one entity, 36 rows). |
| `x_nerc_region` | The NERC reliability region of the plant, as EIA gives it | none | Type: text. values: MRO, NPCC, RFC, SERC, TRE, WECC (read 2026-11-20). An empty cell: EIA gives none. |
| `x_ba_code` | The balancing authority (the grid operator of the area) of the plant, EIA's code | none | Type: text. for example AECI, AVA, AVRN; 65 distinct values (read 2026-11-20). An empty cell: EIA gives none. |
| `x_sector_name` | EIA's sector of the plant (Electric Utility, NAICS-22 Cogen and Non-Cogen, Commercial and Industrial NAICS Cogen and Non-Cogen) | none | Type: text. values: Commercial NAICS Cogen, Commercial NAICS Non-Cogen, Electric Utility, Industrial NAICS Cogen, Industrial NAICS Non-Cogen, NAICS-22 Cogen, NAICS-22 Non-Cogen (read 2026-11-20). An empty cell: never empty. |
| `x_chp` | Whether the plant is combined heat and power, Y or N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: never empty. |
| `x_mer_fuel_type` | EIA's MER fuel type (MER: EIA's Monthly Energy Review), a grouping of the reported fuels: COL coal, DFO distillate petroleum, GEO geothermal, HPS pumped storage hydro, HYC conventional hydro, MLG biogenic municipal solid waste and landfill gas, [...] | none | Type: text. values: COL, DFO, GEO, HPS, HYC, MLG, NG, NUC, OOG, ORW, OTH, PC, RFO, SUN, WND, WOC, WOO, WWW (read 2026-11-20). An empty cell: never empty. The source's name: MER Fuel Type Code. |
| `x_respondent_frequency` | The plant's respondent frequency: M monthly respondent, A annual respondent, AM as EIA gives it (not in EIA's layout) | none | Type: text. values: A, AM, M (read 2026-11-20). An empty cell: never empty. The source's name: Respondent Frequency. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `fuel_consumed` | Fuel consumed in all in the month, TBtu (EIA's Tot_MMBtu times 0.000001) | TBtu | 220,177 |
| `fuel_consumed_electric` | The part of the fuel consumed to make electricity, TBtu (EIA's Elec_MMBtu times 0.000001) | TBtu | 220,177 |
| `net_generation` | Net generation in the month, MWh (EIA's Netgen; below zero where EIA gives it so) | MWh | 220,177 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia923_plant_fuel_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
