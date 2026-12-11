# `eia861_distributed_generation`

One utility's figure for the distributed generators on its system that are not net metered (their number, or capacity by technology and customer sector) in one state and balancing authority, for one year, from Form EIA-861.

| | |
|---|---|
| Shape | series (eia861 family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the data year's 1 January at 00:00:00Z (a year, not an instant); freq P1Y. |
| Span | 2016-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 179,161 in the staged file; 179,161 in coverage.csv; 179,161 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T16:56:34Z to 2026-10-21T17:48:57Z (each row's retrieved_at); header: Retrieved: 20261023T053132Z (UTC) by warehouse/connectors/eia861_distributed_generation.py (the zips as saved by earlier runs) |
| Revisions | A run reads the years given with --years (2016 on) and writes the table whole; vintage is not filled. EIA's aggregates 88888 and 99999 (its State Adjustment rows) left out; a '.' cell has no row. |
| Staged from | this machine's warehouse/output |
| Units | MW; MWh; count |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Form EIA-861 Annual Electric Power Industry Report, distributed generation not net metered, https://www.eia.gov/electricity/data/eia861/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Form EIA-861"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia861_distribution.md |

## Cite

U.S. Energy Information Administration (EIA). Form EIA-861 Annual Electric Power Industry Report, distributed generation not net metered. Via the Energy Research Warehouse (ERW), table `eia861_distributed_generation`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia861_dg:<utility number>:<state>:<balancing authority>; ends in a colon where EIA gives no balancing authority. Type: text. for example eia861_dg:10000:KS:SWPP, eia861_dg:10000:MO:SWPP, eia861_dg:10005:KS:SWPP; 750 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 173575.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, MWh, count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>, territories included. Type: text. for example US-AK, US-AL, US-AR; 53 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The utility's name, not a pricing node. Type: text. for example 4-County Electric Power Assn, A & N Electric Coop, AEP Texas Central Company; 741 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:eia861:distributed_generation (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/electricity/data/eia861/archive/zip/f8612016.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612017.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612018.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612019.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612020.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612021.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612022.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612023.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612024.zip, https://www.eia.gov/electricity/data/eia861/zip/f8612025.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T16:56:34Z, 2026-10-21T17:48:28Z, 2026-10-21T17:48:31Z, 2026-10-21T17:48:34Z, 2026-10-21T17:48:37Z, 2026-10-21T17:48:40Z, 2026-10-21T17:48:44Z, 2026-10-21T17:48:48Z, 2026-10-21T17:48:52Z, 2026-10-21T17:48:57Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_utility_number` | EIA's utility identifier | none | Type: integer. lowest 34, highest 66866; 705 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_state` | The state or territory, two-letter postal code | none | Type: text. for example AK, AL, AR; 53 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_ba_code` | The balancing authority (the grid operator of the area) code EIA gives for the row | none | Type: text. for example AEC, AECI, AMPL; 49 distinct values (read 2026-11-20). An empty cell: EIA gives no balancing authority. |
| `x_capacity_type` | Whether the utility gives the capacity in alternating (AC) or direct (DC) current | none | Type: text. values: AC, DC (read 2026-11-20). An empty cell: EIA's Type cell is empty. The source's name: Type. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `battery_capacity_commercial` | Battery capacity (EIA's Storage to 2022, Battery from 2023), commercial sector, MW | MW | 1,766 |
| `battery_capacity_direct_connected` | Battery capacity (EIA's Storage to 2022, Battery from 2023), EIA's Direct Connected sector (installations not at a customer's site: in front of the meter or connected directly to a distribution system), MW | MW | 1,595 |
| `battery_capacity_industrial` | Battery capacity (EIA's Storage to 2022, Battery from 2023), industrial sector, MW | MW | 1,584 |
| `battery_capacity_residential` | Battery capacity (EIA's Storage to 2022, Battery from 2023), residential sector, MW | MW | 1,757 |
| `battery_capacity_total` | Battery capacity (EIA's Storage to 2022, Battery from 2023), all sectors, MW | MW | 4,480 |
| `battery_capacity_transportation` | Battery capacity (EIA's Storage to 2022, Battery from 2023), transportation sector, MW | MW | 1,545 |
| `battery_energy_commercial` | Battery energy capacity, commercial sector, MWh (2023 on) | MWh | 104 |
| `battery_energy_direct_connected` | Battery energy capacity, EIA's Direct Connected sector (installations not at a customer's site: in front of the meter or connected directly to a distribution system), MWh (2023 on) | MWh | 65 |
| `battery_energy_industrial` | Battery energy capacity, industrial sector, MWh (2023 on) | MWh | 58 |
| `battery_energy_residential` | Battery energy capacity, residential sector, MWh (2023 on) | MWh | 118 |
| `battery_energy_total` | Battery energy capacity, all sectors, MWh (2023 on) | MWh | 1,145 |
| `battery_energy_transportation` | Battery energy capacity, transportation sector, MWh (2023 on) | MWh | 52 |
| `capacity_backup_only` | Capacity used for back-up only, MW | MW | 3,141 |
| `capacity_utility_owned` | Capacity the utility owns, MW | MW | 3,436 |
| `combustion_turbine_capacity_commercial` | Combustion turbine capacity, commercial sector, MW | MW | 2,021 |
| `combustion_turbine_capacity_direct_connected` | Combustion turbine capacity, EIA's Direct Connected sector (installations not at a customer's site: in front of the meter or connected directly to a distribution system), MW | MW | 1,860 |
| `combustion_turbine_capacity_industrial` | Combustion turbine capacity, industrial sector, MW | MW | 1,895 |
| `combustion_turbine_capacity_residential` | Combustion turbine capacity, residential sector, MW | MW | 1,885 |
| `combustion_turbine_capacity_total` | Combustion turbine capacity, all sectors, MW | MW | 4,752 |
| `combustion_turbine_capacity_transportation` | Combustion turbine capacity, transportation sector, MW | MW | 1,838 |
| `fuel_cell_capacity_commercial` | Fuel cell capacity, commercial sector, MW | MW | 1,940 |
| `fuel_cell_capacity_direct_connected` | Fuel cell capacity, EIA's Direct Connected sector (installations not at a customer's site: in front of the meter or connected directly to a distribution system), MW | MW | 1,845 |
| `fuel_cell_capacity_industrial` | Fuel cell capacity, industrial sector, MW | MW | 1,849 |
| `fuel_cell_capacity_residential` | Fuel cell capacity, residential sector, MW | MW | 1,861 |
| `fuel_cell_capacity_total` | Fuel cell capacity, all sectors, MW | MW | 4,752 |
| `fuel_cell_capacity_transportation` | Fuel cell capacity, transportation sector, MW | MW | 1,838 |
| `hydro_capacity_commercial` | Hydroelectric capacity, commercial sector, MW | MW | 2,128 |
| `hydro_capacity_direct_connected` | Hydroelectric capacity, EIA's Direct Connected sector (installations not at a customer's site: in front of the meter or connected directly to a distribution system), MW | MW | 2,085 |
| `hydro_capacity_industrial` | Hydroelectric capacity, industrial sector, MW | MW | 1,881 |
| `hydro_capacity_residential` | Hydroelectric capacity, residential sector, MW | MW | 1,897 |
| `hydro_capacity_total` | Hydroelectric capacity, all sectors, MW | MW | 4,754 |
| `hydro_capacity_transportation` | Hydroelectric capacity, transportation sector, MW | MW | 1,840 |
| `internal_combustion_capacity_commercial` | Internal combustion engine capacity, commercial sector, MW | MW | 2,740 |
| `internal_combustion_capacity_direct_connected` | Internal combustion engine capacity, EIA's Direct Connected sector (installations not at a customer's site: in front of the meter or connected directly to a distribution system), MW | MW | 2,040 |
| `internal_combustion_capacity_industrial` | Internal combustion engine capacity, industrial sector, MW | MW | 2,138 |
| `internal_combustion_capacity_residential` | Internal combustion engine capacity, residential sector, MW | MW | 2,034 |
| `internal_combustion_capacity_total` | Internal combustion engine capacity, all sectors, MW | MW | 4,753 |
| `internal_combustion_capacity_transportation` | Internal combustion engine capacity, transportation sector, MW | MW | 1,856 |
| `number_of_generators` | Distributed generators not net metered, count | count | 4,873 |
| `other_capacity_commercial` | Other technologies' capacity, commercial sector, MW | MW | 2,059 |
| `other_capacity_direct_connected` | Other technologies' capacity, EIA's Direct Connected sector (installations not at a customer's site: in front of the meter or connected directly to a distribution system), MW | MW | 1,871 |
| `other_capacity_industrial` | Other technologies' capacity, industrial sector, MW | MW | 1,938 |
| `other_capacity_residential` | Other technologies' capacity, residential sector, MW | MW | 1,918 |
| `other_capacity_total` | Other technologies' capacity, all sectors, MW | MW | 4,761 |
| `other_capacity_transportation` | Other technologies' capacity, transportation sector, MW | MW | 1,849 |
| `pv_capacity_commercial` | Solar photovoltaic capacity, commercial sector, MW | MW | 3,346 |
| `pv_capacity_direct_connected` | Solar photovoltaic capacity, EIA's Direct Connected sector (installations not at a customer's site: in front of the meter or connected directly to a distribution system), MW | MW | 2,333 |
| `pv_capacity_industrial` | Solar photovoltaic capacity, industrial sector, MW | MW | 2,208 |
| `pv_capacity_residential` | Solar photovoltaic capacity, residential sector, MW | MW | 3,095 |
| `pv_capacity_total` | Solar photovoltaic capacity, all sectors, MW | MW | 4,883 |
| `pv_capacity_transportation` | Solar photovoltaic capacity, transportation sector, MW | MW | 1,880 |
| `steam_capacity_commercial` | Steam capacity, commercial sector, MW | MW | 1,921 |
| `steam_capacity_direct_connected` | Steam capacity, EIA's Direct Connected sector (installations not at a customer's site: in front of the meter or connected directly to a distribution system), MW | MW | 1,880 |
| `steam_capacity_industrial` | Steam capacity, industrial sector, MW | MW | 1,864 |
| `steam_capacity_residential` | Steam capacity, residential sector, MW | MW | 1,861 |
| `steam_capacity_total` | Steam capacity, all sectors, MW | MW | 4,752 |
| `steam_capacity_transportation` | Steam capacity, transportation sector, MW | MW | 1,838 |
| `total_capacity` | Total capacity of the distributed generators not net metered, MW | MW | 4,872 |
| `total_capacity_commercial` | All technologies' capacity, commercial sector, MW | MW | 4,861 |
| `total_capacity_direct_connected` | All technologies' capacity, EIA's Direct Connected sector (installations not at a customer's site: in front of the meter or connected directly to a distribution system), MW | MW | 4,769 |
| `total_capacity_industrial` | All technologies' capacity, industrial sector, MW | MW | 4,772 |
| `total_capacity_residential` | All technologies' capacity, residential sector, MW | MW | 4,864 |
| `total_capacity_total` | All technologies' capacity, all sectors, MW | MW | 4,884 |
| `total_capacity_transportation` | All technologies' capacity, transportation sector, MW | MW | 4,769 |
| `wind_capacity_commercial` | Wind capacity, commercial sector, MW | MW | 2,262 |
| `wind_capacity_direct_connected` | Wind capacity, EIA's Direct Connected sector (installations not at a customer's site: in front of the meter or connected directly to a distribution system), MW | MW | 1,928 |
| `wind_capacity_industrial` | Wind capacity, industrial sector, MW | MW | 1,937 |
| `wind_capacity_residential` | Wind capacity, residential sector, MW | MW | 2,172 |
| `wind_capacity_total` | Wind capacity, all sectors, MW | MW | 4,759 |
| `wind_capacity_transportation` | Wind capacity, transportation sector, MW | MW | 1,854 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia861_distributed_generation.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
