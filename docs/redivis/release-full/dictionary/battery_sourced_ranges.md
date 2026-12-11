# `battery_sourced_ranges`

One published low, mid or high case of one utility-scale battery cost or finance assumption, for one source, technology and year (NLR's 2025 ATB).

| | |
|---|---|
| Shape | series (battery family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year the value is for (freq P1Y); vintage is the workbook's date. |
| Span | 2025-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 90 in the staged file; 90 in coverage.csv; 90 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-19T06:12:19Z to 2026-10-19T06:12:19Z (each row's retrieved_at); header: Retrieved: 20261019T124018Z (UTC) by warehouse/connectors/battery_sourced_ranges.py (the workbook kept at 2026-10-19T06:12:19Z) |
| Revisions | A snapshot, replaced whole by each run; vintage is the workbook's date (27 August 2026). |
| Staged from | this machine's warehouse/output |
| Units | USD/kW; USD/kW-year; USD/kWh; ratio; year |
| Publishers | National Laboratory of the Rockies (NLR, formerly NREL) |
| Source | National Laboratory of the Rockies (NLR, formerly NREL), 2025 Electricity Annual Technology Baseline (ATB), workbook 2025_v1_Workbook_08-27-2026.xlsx, https://atb.nlr.gov/electricity/2025/data |
| License | public. NLR's data terms (https://www.nlr.gov/disclaimer, read 2026-10-07) and the ATB's disclaimer agreement (https://atb.nlr.gov/electricity/2025/disclaimer, read 2026-10-19): use and copy without fee, the notice kept, DOE/NLR credited, as is ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/battery_sourced_ranges.md |

## Cite

National Laboratory of the Rockies (NLR, formerly NREL). 2025 Electricity Annual Technology Baseline (ATB), workbook 2025_v1_Workbook_08-27-2026.xlsx. Via the Energy Research Warehouse (ERW), table `battery_sourced_ranges`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: <source>:<technology>:<case>, for example nlr_atb_2025:utility_battery_10h:advanced. Type: text. values: nlr_atb_2025:utility_battery:advanced, nlr_atb_2025:utility_battery:conservative, nlr_atb_2025:utility_battery:moderate, nlr_atb_2025:utility_battery_10h:advanced, nlr_atb_2025:utility_battery_10h:conservative, nlr_atb_2025:utility_battery_10h:moderate, nlr_atb_2025:utility_battery_2h:advanced, nlr_atb_2025:utility_battery_2h:conservative, nlr_atb_2025:utility_battery_2h:moderate, nlr_atb_2025:utility_battery_4h:advanced, nlr_atb_2025:utility_battery_4h:conservative, nlr_atb_2025:utility_battery_4h:moderate, nlr_atb_2025:utility_battery_6h:advanced, nlr_atb_2025:utility_battery_6h:conservative, nlr_atb_2025:utility_battery_6h:moderate, nlr_atb_2025:utility_battery_8h:advanced, nlr_atb_2025:utility_battery_8h:conservative, nlr_atb_2025:utility_battery_8h:moderate (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.065, highest 2891.047166; 56 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD/kW, USD/kW-year, USD/kWh, ratio, year (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: nlr:atb-2025-v1 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://data.openei.org/files/8759/2025_v1_Workbook_08-27-2026.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-19T06:12:19Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's date. Type: utc time. values: 2026-08-27T00:00:00Z (read 2026-11-20). |
| `x_case` | The case on the cost scale: low, mid or high | none | Type: text. values: high, low, mid (read 2026-11-20). An empty cell: never empty. |
| `x_published_case` | The ATB's own case: Advanced (low), Moderate (mid), Conservative (high) | none | Type: text. values: Advanced, Conservative, Moderate (read 2026-11-20). An empty cell: never empty. |
| `x_duration_h` | The battery's duration in hours | hour | Unit: hour. Type: integer. values: 10, 2, 4, 6, 8 (read 2026-11-20). An empty cell: The assumption has no duration. |
| `x_document` | The document the value stands in | none | Type: text. values: National Laboratory of the Rockies (NLR), 2025 Electricity Annual Technology Baseline (ATB), workbook 2025_v1_Workbook_08-27-2026.xlsx, sheet Utility-Scale Battery - R&D (battery costs from Cole, Ramasamy and Olmez Turan, Cost Projections for Utility-Scale Battery Storage: 2025 Update, NREL/TP-6A40-93281) (read 2026-11-20). An empty cell: never empty. |
| `x_page` | Where the value stands in the document: the sheet, row and column | none | Type: text. for example sheet Utility-Scale Battery - R&D, row 104, column 2025, sheet Utility-Scale Battery - R&D, row 105, column 2025, sheet Utility-Scale Battery - R&D, row 106, column 2025; 88 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_dollar_year` | The dollar year of a value in dollars (2023) | none | Type: integer. values: 2023 (read 2026-11-20). An empty cell: The value is not in dollars. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `capex` | Capital expenditure per kW (the ATB's CAPEX ($/kW)) | USD/kW | 15 |
| `energy_capital_cost` | Battery energy capital cost per kWh (the ATB's Battery Energy Capital Cost ($/kWh)) | USD/kWh | 3 |
| `fixed_om` | Fixed operation and maintenance expenses per kW a year (the ATB's Fixed O&M ($/kW-yr)) | USD/kW-year | 15 |
| `grid_connection_cost` | Grid connection costs per kW (the ATB's GCC ($/kW)) | USD/kW | 15 |
| `interest_rate_nominal` | Nominal interest rate, a ratio (the ATB's Interest Rate Nominal) | ratio | 3 |
| `overnight_capital_cost` | Overnight capital cost per kW (the ATB's Overnight Capital Cost ($/kW)) | USD/kW | 15 |
| `power_capital_cost` | Battery power capital cost per kW (the ATB's Battery Power Capital Cost ($/kW)) | USD/kW | 3 |
| `return_on_equity_nominal` | Nominal rate of return on equity, a ratio (the ATB's Rate of Return on Equity Nominal) | ratio | 3 |
| `round_trip_efficiency` | Round-trip efficiency, a ratio (energy out over energy in) | ratio | 15 |
| `technical_life` | Technical life, years | year | 3 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/battery_sourced_ranges.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
