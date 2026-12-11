# `sne_panama_electricity_annual`

One year's value of one Panama electricity measure (gross generation by plant type or system, net production, maximum demand, load factor), from the Secretaria Nacional de Energia's historical series.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's 1 January at 00:00:00Z; freq P1Y; 1970 to 2021. |
| Span | 1970-01-01T00:00:00Z to 2021-01-01T00:00:00Z (P1Y) |
| Rows | 569 in the staged file; 569 in coverage.csv; 569 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T10:11:29Z to 2026-10-24T10:11:29Z (each row's retrieved_at); header: Retrieved: 20261024T114845Z (UTC) by warehouse/connectors/sne_panama.py; the workbook retrieved 2026-10-24T10:11:29Z |
| Revisions | Merged by (entity, variable, ts_utc): each run's years replace the same keys and older ones are kept; vintage is the workbook's Last-Modified. |
| Staged from | this machine's warehouse/output |
| Units | MW; MWh; pct |
| Publishers | Secretaria Nacional de Energia, Panama |
| Source | Secretaria Nacional de Energia, Panama, Generacion Historica Electrica (Serie 1970-2021), cuadros GE-8 (gross generation by plant type), GE-10 (monthly gross generation) and GE-14 (net production, maximum demand, load factor), https://www.energia.gob.pa/datos-y-estadisticas/ |
| License | public with the source cited (the record's verdict, may be public). The Secretaria's Datos y Estadisticas page says it makes the information available and that its use must cite the source; every page's footer says all rights are reserved, for Samuel's ruling. Cite: Secretaria Nacional de Energia, Panama, Generacion Historica Electrica (Serie 1970-2021). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/sne_panama.md |

## Cite

Secretaria Nacional de Energia, Panama. Generacion Historica Electrica (Serie 1970-2021), cuadros GE-8 (gross generation by plant type), GE-10 (monthly gross generation) and GE-14 (net production, maximum demand, load factor). Via the Energy Research Warehouse (ERW), table `sne_panama_electricity_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: sne:PA on every row. Type: text. values: sne:PA (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1970-01-01T00:00:00Z, latest 2021-01-01T00:00:00Z; 52 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 13886520.0; 549 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, MWh, pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: PA on every row. Type: text. values: PA (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Panama on every row, not a pricing node. Type: text. values: Panama (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: sne:estadisticas_electricidad (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: http://www.energia.gob.pa/wp-content/uploads/2024/04/2-CEE-1970-2021-GE-Generaci%C3%B3n-El%C3%A9ctrica.xls (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T10:11:29Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's Last-Modified (UTC). Type: utc time. values: 2024-04-01T15:57:18Z (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `generation_gross_biogas` | Gross generation, biogas | MWh | 6 |
| `generation_gross_canal_authority` | Gross generation of the Panama Canal Authority's plants (from 2000) | MWh | 22 |
| `generation_gross_gas_turbine_light_diesel` | Gross generation, gas turbines on light diesel | MWh | 42 |
| `generation_gross_gas_turbine_marine_diesel` | Gross generation, gas turbines on marine diesel | MWh | 34 |
| `generation_gross_hydro` | Gross generation, hydro plants | MWh | 42 |
| `generation_gross_interconnected` | Gross generation of the national interconnected system | MWh | 42 |
| `generation_gross_internal_combustion` | Gross generation, internal combustion (bunker or diesel) | MWh | 42 |
| `generation_gross_isolated_systems` | Gross generation of the isolated systems (both a type and a part of the system) | MWh | 42 |
| `generation_gross_light_diesel_other` | Gross generation, the sheet's Sub-Total (Diesel Liviano) | MWh | 42 |
| `generation_gross_natural_gas` | Gross generation, natural gas (excluding the isolated systems' natural gas) | MWh | 4 |
| `generation_gross_solar` | Gross generation, solar | MWh | 8 |
| `generation_gross_steam_bunker` | Gross generation, steam plants (Vapor (Bunker); mostly coal from 2011, wholly coal from 2015) | MWh | 42 |
| `generation_gross_total` | Gross generation, total (Cuadro GE-8; the Canal Authority's plants from 2000) | MWh | 42 |
| `generation_gross_wind` | Gross generation, wind | MWh | 9 |
| `load_factor` | Load factor (Cuadro GE-14) | pct | 49 |
| `net_production` | Net production: net generation plus purchases from other companies (Cuadro GE-14) | MWh | 52 |
| `peak_demand` | Maximum demand (Cuadro GE-14; neither sheet says whose) | MW | 49 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/sne_panama_electricity_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
