# `eia_power_costs_annual`

One year's figure from EIA's Electric Power Annual chapter 8 (tables 8.1 to 8.4) for the U.S. (a heat rate, a line of investor-owned utilities' revenue and expenses, or a plant type's operating expense).

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year at 00:00:00Z (freq P1Y). |
| Span | 2015-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 550 in the staged file; 550 in coverage.csv; 550 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T06:55:42Z to 2026-10-23T06:55:43Z (each row's retrieved_at); header: Retrieved: 20261023T065738Z (UTC) by warehouse/connectors/eia_epa_costs.py |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MMBtu/MWh; USD; USD/MWh |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Electric Power Annual, chapter 8 (heat rates, revenue and expenses), https://www.eia.gov/electricity/annual/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Electric Power Annual"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_power_costs_annual.md |

## Cite

U.S. Energy Information Administration (EIA). Electric Power Annual, chapter 8 (heat rates, revenue and expenses). Via the Energy Research Warehouse (ERW), table `eia_power_costs_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_epa:heat_rate:<source>, eia_epa:tested_heat_rate:<prime mover>:<source>, eia_epa:iou_finance:<line path>, or eia_epa:iou_plant_expense:<plant type>. Type: text. for example eia_epa:heat_rate:coal, eia_epa:heat_rate:natural_gas, eia_epa:heat_rate:nuclear; 39 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 1.77, highest 412440000000.0; 525 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MMBtu/MWh, USD, USD/MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's row name. Type: text. for example Administrative and General, Coal, average operating heat rate, Combined Cycle, Natural Gas, average tested heat rate; 48 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:electric_power_annual:chapter8 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/electricity/annual/xls/epa_08_01.xlsx, https://www.eia.gov/electricity/annual/xls/epa_08_02.xlsx, https://www.eia.gov/electricity/annual/xls/epa_08_03.xlsx, https://www.eia.gov/electricity/annual/xls/epa_08_04.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T06:55:42Z, 2026-10-23T06:55:43Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `amount` | A line of investor-owned utilities' revenue and expenses, USD (table 8.3, EIA's million dollars times 1,000,000); the lines are a hierarchy | USD | 231 |
| `fuel_expense` | A plant type's fuel expense, USD per MWh (table 8.4) | USD/MWh | 33 |
| `heat_rate` | Average operating heat rate of the source's plants (fuel burned per unit of electricity), MMBtu per MWh (table 8.1) | MMBtu/MWh | 44 |
| `maintenance_expense` | A plant type's maintenance expense, USD per MWh (table 8.4) | USD/MWh | 44 |
| `operation_expense` | A plant type's operation expense, USD per MWh (table 8.4, EIA's mills per kWh, the same number) | USD/MWh | 44 |
| `tested_heat_rate` | Average tested heat rate by prime mover and energy source, MMBtu per MWh (table 8.2) | MMBtu/MWh | 110 |
| `total_expense` | A plant type's total operating expense, USD per MWh (table 8.4) | USD/MWh | 44 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_power_costs_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
