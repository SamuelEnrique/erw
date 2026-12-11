# `statsmu_mauritius_electricity_annual`

One year's value of one Mauritius electricity measure (generation by source, renewable share, sales, capacity, peak demand), from Statistics Mauritius' Energy and Water Statistics.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's 1 January at 00:00:00Z; freq P1Y; 2017 to 2025 (Tables 7 and 8: 2022 to 2025). |
| Span | 2017-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 79 in the staged file; 79 in coverage.csv; 79 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T10:33:20Z to 2026-10-24T10:33:57Z (each row's retrieved_at); header: Retrieved: 20261024T114857Z (UTC) by warehouse/connectors/statsmu_mauritius.py; the workbooks retrieved 2026-10-24T10:33:57Z, 2026-10-24T10:33:20Z |
| Revisions | Merged by (entity, variable, ts_utc): each run's years replace the same keys and older ones are kept; vintage is the edition's workbook's Last-Modified. |
| Staged from | this machine's warehouse/output |
| Units | MW; MWh; pct |
| Publishers | Statistics Mauritius |
| Source | Statistics Mauritius, Economic and Social Indicators, Energy and Water Statistics (2023 and 2025 editions), Tables 1, 7 and 8, https://statsmauritius.govmu.org/Pages/Statistics/ESI/Energy_Water/Energy_Water_Yr25.aspx |
| License | public with acknowledgement (the record's verdict, may be public). The Government of Mauritius's copyright notice (https://statsmauritius.govmu.org/Pages/CopyrightNotice.aspx) lets State material be downloaded and reproduced accurately without specific permission, with the source (including the URL) and copyright status acknowledged; any other use needs the Government Information Service's approval, for Samuel's ruling. Source: Statistics Mauritius, statsmauritius.govmu.org, (c) Government of Mauritius. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/statsmu_mauritius_electricity_annual.md |

## Cite

Statistics Mauritius. Economic and Social Indicators, Energy and Water Statistics (2023 and 2025 editions), Tables 1, 7 and 8. Via the Energy Research Warehouse (ERW), table `statsmu_mauritius_electricity_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: statsmu:MU (the Republic of Mauritius) on every row. Type: text. values: statsmu:MU (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 7.6, highest 3551556.36; 79 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, MWh, pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: MU on every row. Type: text. values: MU (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Mauritius on every row, not a pricing node. Type: text. values: Mauritius (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: statsmu:energy_water_statistics (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://statsmauritius.govmu.org/Documents/Statistics/ESI/2024/EI1791/Energy_Water_Yr23_070624.xlsx, https://statsmauritius.govmu.org/Documents/Statistics/ESI/2026/EI1929/ESI_Energy_Yr25_050626.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T10:33:20Z, 2026-10-24T10:33:57Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The edition's workbook's Last-Modified (UTC). Type: utc time. values: 2024-06-07T07:40:46Z, 2026-06-05T04:58:07Z (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `capacity_effective` | Effective capacity (Table 7; not defined by the source) | MW | 4 |
| `capacity_installed` | Installed capacity, including plants not exporting to the CEB (Table 7) | MW | 4 |
| `electricity_sold` | The CEB's electricity sales (Table 1) | MWh | 9 |
| `generation_bagasse` | Generation from bagasse (and fuelwood in the 2025 edition) (Table 8) | MWh | 4 |
| `generation_coal` | Generation from coal (Table 8) | MWh | 4 |
| `generation_fuel_oil_diesel` | Generation from fuel oil and diesel (Table 8) | MWh | 4 |
| `generation_gas_turbine_kerosene` | Generation from gas turbines on kerosene (Table 8) | MWh | 4 |
| `generation_hydro` | Generation from hydro (Table 8) | MWh | 4 |
| `generation_landfill_gas` | Generation from landfill gas (Table 8) | MWh | 4 |
| `generation_photovoltaic` | Generation from photovoltaics (Table 8) | MWh | 4 |
| `generation_renewable` | Generation from renewables (Table 8) | MWh | 4 |
| `generation_total` | Electricity generation, every producer's, own use included (Table 1) | MWh | 9 |
| `generation_wind` | Generation from wind (Table 8) | MWh | 4 |
| `peak_demand_mauritius` | Peak demand, island of Mauritius (Table 7) | MW | 4 |
| `peak_demand_rodrigues` | Peak demand, Rodrigues (Table 7) | MW | 4 |
| `renewable_share` | Share of generation from renewables (Table 1) | pct | 9 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/statsmu_mauritius_electricity_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
