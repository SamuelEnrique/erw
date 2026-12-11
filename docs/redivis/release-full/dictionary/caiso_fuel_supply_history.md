# `caiso_fuel_supply_history`

CAISO's supply from one fuel source (or imports) over one hour, from Today's Outlook history files, June 2018 to May 2025.

| | |
|---|---|
| Shape | series (caiso family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the start of the hour in UTC; days are Pacific days. The value is the mean of the hour's twelve 5-minute values; a day short of any 5-minute interval is not written. |
| Span | 2018-06-01T07:00:00Z to 2025-06-01T06:00:00Z (PT1H) |
| Rows | 782,808 in the staged file; 782,808 in coverage.csv; 782,808 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-06T09:17:10Z to 2026-10-06T09:22:05Z (each row's retrieved_at); header: Retrieved: 20261006T091710Z (UTC) by warehouse/connectors/caiso_fuel_supply_history.py |
| Revisions | Written once by one run (6 October 2026), merged by (entity, variable, ts_utc); no schedule asks the files again. caiso_fuel_supply holds 2025-06-01 on. vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW |
| Publishers | CAISO |
| Source | California ISO (CAISO), Today's Outlook: supply by fuel source (fuelsource.csv history), June 2018 to May 2025, https://www.caiso.com/todays-outlook/supply |
| License | public (CAISO public system data; cite "California ISO, Today's Outlook"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/caiso_fuel_supply_history.md |

## Cite

California ISO (CAISO). Today's Outlook: supply by fuel source (fuelsource.csv history), June 2018 to May 2025. Via the Energy Research Warehouse (ERW), table `caiso_fuel_supply_history`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: caiso:ISO in every row: CAISO's whole system. Type: text. values: caiso:ISO (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2018-06-01T07:00:00Z, latest 2025-06-01T06:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -35159.6667, highest 36178.6667; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-CA (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: caiso:todays_outlook_fuelsource_history (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://www.caiso.com/outlook/history/20180601/fuelsource.csv, https://www.caiso.com/outlook/history/20180602/fuelsource.csv, https://www.caiso.com/outlook/history/20180603/fuelsource.csv; 2509 distinct values (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-10-06T09:17:10Z, latest 2026-10-06T09:22:05Z; 296 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `batteries_mw` | Supply from batteries (CAISO's column Batteries), the hour's mean MW, positive discharging | MW | 60,216 |
| `biogas_mw` | Supply from biogas (CAISO's column Biogas), the hour's mean MW | MW | 60,216 |
| `biomass_mw` | Supply from biomass (CAISO's column Biomass), the hour's mean MW | MW | 60,216 |
| `coal_mw` | Supply from coal (CAISO's column Coal), the hour's mean MW | MW | 60,216 |
| `geothermal_mw` | Supply from geothermal plants (CAISO's column Geothermal), the hour's mean MW | MW | 60,216 |
| `imports_mw` | Imports (CAISO's column Imports), the hour's mean MW | MW | 60,216 |
| `large_hydro_mw` | Supply from large hydro (CAISO's column Large Hydro), the hour's mean MW | MW | 60,216 |
| `natural_gas_mw` | Supply from natural gas (CAISO's column Natural Gas), the hour's mean MW | MW | 60,216 |
| `nuclear_mw` | Supply from nuclear (CAISO's column Nuclear), the hour's mean MW | MW | 60,216 |
| `other_mw` | Supply from other sources (CAISO's column Other), the hour's mean MW | MW | 60,216 |
| `small_hydro_mw` | Supply from small hydro (CAISO's column Small hydro), the hour's mean MW | MW | 60,216 |
| `solar_mw` | Supply from solar (CAISO's column Solar), the hour's mean MW (also its MWh) | MW | 60,216 |
| `wind_mw` | Supply from wind (CAISO's column Wind), the hour's mean MW | MW | 60,216 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/caiso_fuel_supply_history.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
