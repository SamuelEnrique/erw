# `epra_kenya_electricity_annual`

One fiscal year's value of one Kenyan generation capacity (by grid kind and technology) or electricity consumption (by customer category) measure, from EPRA's Energy and Petroleum Statistics Reports.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the fiscal year's 1 July at 00:00:00Z; freq P1Y; capacity as at 30 June. |
| Span | 2023-07-01T00:00:00Z to 2025-07-01T00:00:00Z (P1Y) |
| Rows | 129 in the staged file; 129 in coverage.csv; 129 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T07:11:19Z to 2026-10-24T07:12:08Z (each row's retrieved_at); header: Retrieved: 20261024T073947Z (UTC) by warehouse/connectors/epra_kenya_electricity.py; the reports retrieved 2026-10-24T07:12:08Z; 2026-10-24T07:12:01Z; 2026-10-24T07:11:19Z |
| Revisions | Merged by (entity, variable, ts_utc): each run's rows replace the same keys and older ones are kept; vintage is the report's Last-Modified. |
| Staged from | this machine's warehouse/output |
| Units | MW; MWh |
| Publishers | Energy and Petroleum Regulatory Authority, Kenya (EPRA) |
| Source | Energy and Petroleum Regulatory Authority, Kenya (EPRA), Energy and Petroleum Statistics Report (fiscal years 2023/24 to 2025/26), table 2.1 (installed, effective and captive capacity) and table 2.2 (consumption by customer category), https://www.epra.go.ke/index.php/statistics-0 |
| License | public. Each report: material "may be freely used, shared, copied, reproduced, printed and/or stored, provided that appropriate acknowledgment is given of EPRA as the source and copyright holder". Cite: EPRA. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/epra_kenya_electricity_annual.md |

## Cite

Energy and Petroleum Regulatory Authority, Kenya (EPRA). Energy and Petroleum Statistics Report (fiscal years 2023/24 to 2025/26), table 2.1 (installed, effective and captive capacity) and table 2.2 (consumption by customer category). Via the Energy Research Warehouse (ERW), table `epra_kenya_electricity_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: epra:KE on every row. Type: text. values: epra:KE (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2023-07-01T00:00:00Z, 2024-07-01T00:00:00Z, 2025-07-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.1, highest 12444710.0; 84 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: KE on every row. Type: text. values: KE (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Kenya on every row, not a pricing node. Type: text. values: Kenya (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: epra:energy_petroleum_statistics_report (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.epra.go.ke/sites/default/files/2024-10/EPRA%20Energy%20and%20Petroleum%20Statistics%20Report%20FY%202023-2024_2.pdf, https://www.epra.go.ke/sites/default/files/2025-09/Statistics-Report-June-2025-Web.pdf, https://www.epra.go.ke/sites/default/files/2026-09/Energy%20%26%20Petroleum%20Statistics%20Report%202026.pdf (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T07:11:19Z, 2026-10-24T07:12:01Z, 2026-10-24T07:12:08Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The report PDF's Last-Modified (UTC). Type: utc time. values: 2024-10-17T13:42:23Z, 2025-09-29T18:41:35Z, 2026-09-28T10:44:25Z (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `capacity_captive_bioenergy` | Captive capacity, bioenergy | MW | 3 |
| `capacity_captive_geothermal` | Captive capacity, geothermal | MW | 3 |
| `capacity_captive_hydro` | Captive capacity, hydro | MW | 3 |
| `capacity_captive_solar` | Captive capacity, solar | MW | 3 |
| `capacity_captive_thermal` | Captive capacity, thermal | MW | 3 |
| `capacity_captive_total` | Captive capacity, total | MW | 3 |
| `capacity_captive_waste_heat_recovery` | Captive capacity, waste heat recovery | MW | 3 |
| `capacity_interconnected_effective_bioenergy` | Effective capacity on the interconnected grid, bioenergy | MW | 3 |
| `capacity_interconnected_effective_geothermal` | Effective capacity on the interconnected grid, geothermal | MW | 3 |
| `capacity_interconnected_effective_hydro` | Effective capacity on the interconnected grid, hydro | MW | 3 |
| `capacity_interconnected_effective_imports` | Effective capacity on the interconnected grid, imports | MW | 3 |
| `capacity_interconnected_effective_solar` | Effective capacity on the interconnected grid, solar | MW | 3 |
| `capacity_interconnected_effective_thermal` | Effective capacity on the interconnected grid, thermal | MW | 3 |
| `capacity_interconnected_effective_total` | Effective capacity on the interconnected grid, total | MW | 3 |
| `capacity_interconnected_effective_wind` | Effective capacity on the interconnected grid, wind | MW | 3 |
| `capacity_interconnected_installed_bioenergy` | Installed capacity on the interconnected grid, bioenergy, as at 30 June | MW | 3 |
| `capacity_interconnected_installed_geothermal` | Installed capacity on the interconnected grid, geothermal | MW | 3 |
| `capacity_interconnected_installed_hydro` | Installed capacity on the interconnected grid, hydro | MW | 3 |
| `capacity_interconnected_installed_imports` | Installed capacity on the interconnected grid, imports | MW | 3 |
| `capacity_interconnected_installed_solar` | Installed capacity on the interconnected grid, solar | MW | 3 |
| `capacity_interconnected_installed_thermal` | Installed capacity on the interconnected grid, thermal | MW | 3 |
| `capacity_interconnected_installed_total` | Installed capacity on the interconnected grid, total | MW | 3 |
| `capacity_interconnected_installed_wind` | Installed capacity on the interconnected grid, wind | MW | 3 |
| `capacity_offgrid_hydro` | Off-grid capacity, hydro | MW | 3 |
| `capacity_offgrid_solar` | Off-grid capacity, solar | MW | 3 |
| `capacity_offgrid_thermal` | Off-grid capacity, thermal | MW | 3 |
| `capacity_offgrid_total` | Off-grid capacity, total | MW | 3 |
| `capacity_offgrid_wind` | Off-grid capacity, wind | MW | 3 |
| `capacity_total_installed_bioenergy` | Total installed capacity, bioenergy | MW | 3 |
| `capacity_total_installed_geothermal` | Total installed capacity, geothermal | MW | 3 |
| `capacity_total_installed_hydro` | Total installed capacity, hydro | MW | 3 |
| `capacity_total_installed_imports` | Total installed capacity, imports | MW | 3 |
| `capacity_total_installed_solar` | Total installed capacity, solar | MW | 3 |
| `capacity_total_installed_thermal` | Total installed capacity, thermal | MW | 3 |
| `capacity_total_installed_total` | Total installed capacity, all technologies | MW | 3 |
| `capacity_total_installed_waste_heat_recovery` | Total installed capacity, waste heat recovery | MW | 3 |
| `capacity_total_installed_wind` | Total installed capacity, wind | MW | 3 |
| `consumption_domestic` | Electricity consumption by domestic customers in the fiscal year | MWh | 3 |
| `consumption_e_mobility` | Electricity consumption by e-mobility in the fiscal year | MWh | 3 |
| `consumption_industrial` | Electricity consumption by industrial customers in the fiscal year | MWh | 3 |
| `consumption_small_commercial` | Electricity consumption by small commercial customers in the fiscal year | MWh | 3 |
| `consumption_street_lighting` | Electricity consumption by street lighting in the fiscal year | MWh | 3 |
| `consumption_total` | Electricity consumption, all categories, in the fiscal year | MWh | 3 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/epra_kenya_electricity_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
