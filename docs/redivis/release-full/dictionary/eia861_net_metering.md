# `eia861_net_metering`

One utility's figure for its net-metered generators (capacity, customers or installations, energy sold back, or storage) by technology, in one state, balancing authority and customer sector, for one year, from Form EIA-861's net metering file.

| | |
|---|---|
| Shape | series (eia861 family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the data year's 1 January at 00:00:00Z (a year, not an instant); freq P1Y. |
| Span | 2015-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 507,206 in the staged file; 507,206 in coverage.csv; 507,206 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T16:56:34Z to 2026-10-21T17:49:02Z (each row's retrieved_at); header: Retrieved: 20261023T032005Z (UTC) by warehouse/connectors/eia861_meters_netmetering.py (the zips as saved by earlier runs) |
| Revisions | A run reads the years given with --years and writes the table whole; vintage is not filled. EIA's aggregates 88888 and 99999 left out; a '.' cell has no row. |
| Staged from | this machine's warehouse/output |
| Units | MW; MWh; count |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Form EIA-861 Annual Electric Power Industry Report, net metering, https://www.eia.gov/electricity/data/eia861/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Form EIA-861"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia861_meters_netmetering.md |

## Cite

U.S. Energy Information Administration (EIA). Form EIA-861 Annual Electric Power Industry Report, net metering. Via the Energy Research Warehouse (ERW), table `eia861_net_metering`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia861_nm:<utility number>:<state>:<balancing authority>; ends in a colon where EIA gives no balancing authority (every row of 2015 and 2016). Type: text. for example eia861_nm:10000:KS:, eia861_nm:10000:KS:SWPP, eia861_nm:10000:MO:; 2507 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 1377849.4; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, MWh, count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>, territories included. Type: text. for example US-AK, US-AL, US-AR; 56 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The utility's name, not a pricing node. Type: text. for example A & N Electric Coop, AES Indiana, ALLETE, Inc.; 1443 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:eia861:net_metering (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/electricity/data/eia861/archive/zip/f8612015.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612016.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612017.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612018.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612019.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612020.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612021.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612022.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612023.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612024.zip, https://www.eia.gov/electricity/data/eia861/zip/f8612025.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T16:56:34Z, 2026-10-21T17:48:28Z, 2026-10-21T17:48:31Z, 2026-10-21T17:48:34Z, 2026-10-21T17:48:37Z, 2026-10-21T17:48:40Z, 2026-10-21T17:48:44Z, 2026-10-21T17:48:48Z, 2026-10-21T17:48:52Z, 2026-10-21T17:48:57Z, 2026-10-21T17:49:02Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_utility_number` | EIA's utility identifier | none | Type: integer. lowest 59, highest 66867; 1336 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_state` | The state or territory, two-letter postal code | none | Type: text. for example AK, AL, AR; 56 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_ba_code` | The balancing authority (the grid operator of the area) code EIA gives for the row | none | Type: text. for example AEC, AECI, AMPL; 58 distinct values (read 2026-11-20). An empty cell: EIA gives no balancing authority (every row of 2015 and 2016). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `all_technologies_capacity_mw_commercial` | Net-metered capacity of all technologies, commercial sector, MW (from 2016) | MW | 10,209 |
| `all_technologies_capacity_mw_industrial` | Net-metered capacity of all technologies, industrial sector, MW (from 2016) | MW | 10,209 |
| `all_technologies_capacity_mw_residential` | Net-metered capacity of all technologies, residential sector, MW (from 2016) | MW | 10,209 |
| `all_technologies_capacity_mw_total` | Net-metered capacity of all technologies, all sectors, MW (from 2016) | MW | 10,209 |
| `all_technologies_capacity_mw_transportation` | Net-metered capacity of all technologies, transportation sector, MW (from 2016) | MW | 10,209 |
| `all_technologies_customers_commercial` | Net-metered customers of all technologies, commercial sector, count (2016 to 2020) | count | 5,606 |
| `all_technologies_customers_industrial` | Net-metered customers of all technologies, industrial sector, count (2016 to 2020) | count | 5,606 |
| `all_technologies_customers_residential` | Net-metered customers of all technologies, residential sector, count (2016 to 2020) | count | 5,606 |
| `all_technologies_customers_total` | Net-metered customers of all technologies, all sectors, count (2016 to 2020) | count | 5,606 |
| `all_technologies_customers_transportation` | Net-metered customers of all technologies, transportation sector, count (2016 to 2020) | count | 5,606 |
| `all_technologies_energy_sold_back_mwh_commercial` | Energy sold back by net-metered customers of all technologies, commercial sector, MWh (from 2016) | MWh | 10,209 |
| `all_technologies_energy_sold_back_mwh_industrial` | Energy sold back by net-metered customers of all technologies, industrial sector, MWh (from 2016) | MWh | 10,209 |
| `all_technologies_energy_sold_back_mwh_residential` | Energy sold back by net-metered customers of all technologies, residential sector, MWh (from 2016) | MWh | 10,209 |
| `all_technologies_energy_sold_back_mwh_total` | Energy sold back by net-metered customers of all technologies, all sectors, MWh (from 2016) | MWh | 10,209 |
| `all_technologies_energy_sold_back_mwh_transportation` | Energy sold back by net-metered customers of all technologies, transportation sector, MWh (from 2016) | MWh | 10,209 |
| `all_technologies_installations_commercial` | Net-metered installations of all technologies, commercial sector, count (from 2021) | count | 4,603 |
| `all_technologies_installations_industrial` | Net-metered installations of all technologies, industrial sector, count (from 2021) | count | 4,603 |
| `all_technologies_installations_residential` | Net-metered installations of all technologies, residential sector, count (from 2021) | count | 4,603 |
| `all_technologies_installations_total` | Net-metered installations of all technologies, all sectors, count (from 2021) | count | 4,603 |
| `all_technologies_installations_transportation` | Net-metered installations of all technologies, transportation sector, count (from 2021) | count | 4,603 |
| `battery_not_pv_paired_battery_capacity_mw_commercial` | Net-metered batteries not paired with solar photovoltaics, power capacity, commercial sector, MW (2023 to 2025) | MW | 225 |
| `battery_not_pv_paired_battery_capacity_mw_industrial` | Net-metered batteries not paired with solar photovoltaics, power capacity, industrial sector, MW (2023 to 2025) | MW | 189 |
| `battery_not_pv_paired_battery_capacity_mw_residential` | Net-metered batteries not paired with solar photovoltaics, power capacity, residential sector, MW (2023 to 2025) | MW | 246 |
| `battery_not_pv_paired_battery_capacity_mw_total` | Net-metered batteries not paired with solar photovoltaics, power capacity, all sectors, MW (2023 to 2025) | MW | 2,790 |
| `battery_not_pv_paired_battery_capacity_mw_transportation` | Net-metered batteries not paired with solar photovoltaics, power capacity, transportation sector, MW (2023 to 2025) | MW | 181 |
| `battery_not_pv_paired_energy_capacity_mwh_commercial` | Net-metered batteries not paired with solar photovoltaics, energy capacity, commercial sector, MWh (2023 to 2025) | MWh | 209 |
| `battery_not_pv_paired_energy_capacity_mwh_industrial` | Net-metered batteries not paired with solar photovoltaics, energy capacity, industrial sector, MWh (2023 to 2025) | MWh | 183 |
| `battery_not_pv_paired_energy_capacity_mwh_residential` | Net-metered batteries not paired with solar photovoltaics, energy capacity, residential sector, MWh (2023 to 2025) | MWh | 222 |
| `battery_not_pv_paired_energy_capacity_mwh_total` | Net-metered batteries not paired with solar photovoltaics, energy capacity, all sectors, MWh (2023 to 2025) | MWh | 2,790 |
| `battery_not_pv_paired_energy_capacity_mwh_transportation` | Net-metered batteries not paired with solar photovoltaics, energy capacity, transportation sector, MWh (2023 to 2025) | MWh | 179 |
| `battery_not_pv_paired_installations_commercial` | Net-metered batteries not paired with solar photovoltaics, installations, commercial sector, count (2023 to 2025) | count | 225 |
| `battery_not_pv_paired_installations_industrial` | Net-metered batteries not paired with solar photovoltaics, installations, industrial sector, count (2023 to 2025) | count | 188 |
| `battery_not_pv_paired_installations_residential` | Net-metered batteries not paired with solar photovoltaics, installations, residential sector, count (2023 to 2025) | count | 244 |
| `battery_not_pv_paired_installations_total` | Net-metered batteries not paired with solar photovoltaics, installations, all sectors, count (2023 to 2025) | count | 2,790 |
| `battery_not_pv_paired_installations_transportation` | Net-metered batteries not paired with solar photovoltaics, installations, transportation sector, count (2023 to 2025) | count | 179 |
| `battery_pv_paired_battery_capacity_mw_commercial` | Net-metered batteries paired with solar photovoltaics, power capacity, commercial sector, MW (2023 to 2025) | MW | 439 |
| `battery_pv_paired_battery_capacity_mw_industrial` | Net-metered batteries paired with solar photovoltaics, power capacity, industrial sector, MW (2023 to 2025) | MW | 252 |
| `battery_pv_paired_battery_capacity_mw_residential` | Net-metered batteries paired with solar photovoltaics, power capacity, residential sector, MW (2023 to 2025) | MW | 719 |
| `battery_pv_paired_battery_capacity_mw_total` | Net-metered batteries paired with solar photovoltaics, power capacity, all sectors, MW (2023 to 2025) | MW | 2,790 |
| `battery_pv_paired_battery_capacity_mw_transportation` | Net-metered batteries paired with solar photovoltaics, power capacity, transportation sector, MW (2023 to 2025) | MW | 207 |
| `battery_pv_paired_energy_capacity_mwh_commercial` | Net-metered batteries paired with solar photovoltaics, energy capacity, commercial sector, MWh (2023 to 2025) | MWh | 329 |
| `battery_pv_paired_energy_capacity_mwh_industrial` | Net-metered batteries paired with solar photovoltaics, energy capacity, industrial sector, MWh (2023 to 2025) | MWh | 230 |
| `battery_pv_paired_energy_capacity_mwh_residential` | Net-metered batteries paired with solar photovoltaics, energy capacity, residential sector, MWh (2023 to 2025) | MWh | 455 |
| `battery_pv_paired_energy_capacity_mwh_total` | Net-metered batteries paired with solar photovoltaics, energy capacity, all sectors, MWh (2023 to 2025) | MWh | 2,790 |
| `battery_pv_paired_energy_capacity_mwh_transportation` | Net-metered batteries paired with solar photovoltaics, energy capacity, transportation sector, MWh (2023 to 2025) | MWh | 199 |
| `battery_pv_paired_installations_commercial` | Net-metered batteries paired with solar photovoltaics, installations, commercial sector, count (2023 to 2025) | count | 435 |
| `battery_pv_paired_installations_industrial` | Net-metered batteries paired with solar photovoltaics, installations, industrial sector, count (2023 to 2025) | count | 252 |
| `battery_pv_paired_installations_residential` | Net-metered batteries paired with solar photovoltaics, installations, residential sector, count (2023 to 2025) | count | 718 |
| `battery_pv_paired_installations_total` | Net-metered batteries paired with solar photovoltaics, installations, all sectors, count (2023 to 2025) | count | 2,790 |
| `battery_pv_paired_installations_transportation` | Net-metered batteries paired with solar photovoltaics, installations, transportation sector, count (2023 to 2025) | count | 204 |
| `other_capacity_mw_commercial` | Net-metered capacity of other technologies, commercial sector, MW | MW | 3,300 |
| `other_capacity_mw_industrial` | Net-metered capacity of other technologies, industrial sector, MW | MW | 2,795 |
| `other_capacity_mw_residential` | Net-metered capacity of other technologies, residential sector, MW | MW | 3,233 |
| `other_capacity_mw_total` | Net-metered capacity of other technologies, all sectors, MW | MW | 11,264 |
| `other_capacity_mw_transportation` | Net-metered capacity of other technologies, transportation sector, MW | MW | 2,535 |
| `other_customers_commercial` | Net-metered customers with other technologies, commercial sector, count (2015 to 2020) | count | 2,307 |
| `other_customers_industrial` | Net-metered customers with other technologies, industrial sector, count (2015 to 2020) | count | 2,035 |
| `other_customers_residential` | Net-metered customers with other technologies, residential sector, count (2015 to 2020) | count | 2,251 |
| `other_customers_total` | Net-metered customers with other technologies, all sectors, count (2015 to 2020) | count | 6,661 |
| `other_customers_transportation` | Net-metered customers with other technologies, transportation sector, count (2015 to 2020) | count | 1,915 |
| `other_energy_sold_back_mwh_commercial` | Energy sold back by net-metered customers with other technologies, commercial sector, MWh | MWh | 2,576 |
| `other_energy_sold_back_mwh_industrial` | Energy sold back by net-metered customers with other technologies, industrial sector, MWh | MWh | 2,457 |
| `other_energy_sold_back_mwh_residential` | Energy sold back by net-metered customers with other technologies, residential sector, MWh | MWh | 2,667 |
| `other_energy_sold_back_mwh_total` | Energy sold back by net-metered customers with other technologies, all sectors, MWh | MWh | 11,264 |
| `other_energy_sold_back_mwh_transportation` | Energy sold back by net-metered customers with other technologies, transportation sector, MWh | MWh | 2,348 |
| `other_installations_commercial` | Net-metered installations of other technologies, commercial sector, count (from 2021) | count | 988 |
| `other_installations_industrial` | Net-metered installations of other technologies, industrial sector, count (from 2021) | count | 756 |
| `other_installations_residential` | Net-metered installations of other technologies, residential sector, count (from 2021) | count | 974 |
| `other_installations_total` | Net-metered installations of other technologies, all sectors, count (from 2021) | count | 4,603 |
| `other_installations_transportation` | Net-metered installations of other technologies, transportation sector, count (from 2021) | count | 616 |
| `photovoltaic_capacity_mw_commercial` | Net-metered solar photovoltaic capacity, commercial sector, MW | MW | 8,498 |
| `photovoltaic_capacity_mw_industrial` | Net-metered solar photovoltaic capacity, industrial sector, MW | MW | 4,297 |
| `photovoltaic_capacity_mw_residential` | Net-metered solar photovoltaic capacity, residential sector, MW | MW | 10,848 |
| `photovoltaic_capacity_mw_total` | Net-metered solar photovoltaic capacity, all sectors, MW | MW | 11,264 |
| `photovoltaic_capacity_mw_transportation` | Net-metered solar photovoltaic capacity, transportation sector, MW | MW | 3,148 |
| `photovoltaic_customers_commercial` | Net-metered solar photovoltaic customers, commercial sector, count (2015 to 2020) | count | 4,859 |
| `photovoltaic_customers_industrial` | Net-metered solar photovoltaic customers, industrial sector, count (2015 to 2020) | count | 2,682 |
| `photovoltaic_customers_residential` | Net-metered solar photovoltaic customers, residential sector, count (2015 to 2020) | count | 6,312 |
| `photovoltaic_customers_total` | Net-metered solar photovoltaic customers, all sectors, count (2015 to 2020) | count | 6,661 |
| `photovoltaic_customers_transportation` | Net-metered solar photovoltaic customers, transportation sector, count (2015 to 2020) | count | 2,173 |
| `photovoltaic_energy_sold_back_mwh_commercial` | Energy sold back by net-metered solar photovoltaic customers, commercial sector, MWh | MWh | 4,572 |
| `photovoltaic_energy_sold_back_mwh_industrial` | Energy sold back by net-metered solar photovoltaic customers, industrial sector, MWh | MWh | 2,944 |
| `photovoltaic_energy_sold_back_mwh_residential` | Energy sold back by net-metered solar photovoltaic customers, residential sector, MWh | MWh | 5,928 |
| `photovoltaic_energy_sold_back_mwh_total` | Energy sold back by net-metered solar photovoltaic customers, all sectors, MWh | MWh | 11,264 |
| `photovoltaic_energy_sold_back_mwh_transportation` | Energy sold back by net-metered solar photovoltaic customers, transportation sector, MWh | MWh | 2,599 |
| `photovoltaic_installations_commercial` | Net-metered solar photovoltaic installations, commercial sector, count (from 2021) | count | 3,638 |
| `photovoltaic_installations_industrial` | Net-metered solar photovoltaic installations, industrial sector, count (from 2021) | count | 1,590 |
| `photovoltaic_installations_residential` | Net-metered solar photovoltaic installations, residential sector, count (EIA's word from 2021 for the customers count) | count | 4,537 |
| `photovoltaic_installations_total` | Net-metered solar photovoltaic installations, all sectors, count (from 2021) | count | 4,603 |
| `photovoltaic_installations_transportation` | Net-metered solar photovoltaic installations, transportation sector, count (from 2021) | count | 949 |
| `photovoltaic_storage_capacity_mw_commercial` | Net-metered storage paired with solar photovoltaics, capacity, commercial sector, MW (2016 to 2022) | MW | 2,185 |
| `photovoltaic_storage_capacity_mw_industrial` | Net-metered storage paired with solar photovoltaics, capacity, industrial sector, MW (2016 to 2022) | MW | 2,058 |
| `photovoltaic_storage_capacity_mw_residential` | Net-metered storage paired with solar photovoltaics, capacity, residential sector, MW (2016 to 2022) | MW | 2,455 |
| `photovoltaic_storage_capacity_mw_total` | Net-metered storage paired with solar photovoltaics, capacity, all sectors, MW (2016 to 2022) | MW | 2,996 |
| `photovoltaic_storage_capacity_mw_transportation` | Net-metered storage paired with solar photovoltaics, capacity, transportation sector, MW (2016 to 2022) | MW | 2,017 |
| `photovoltaic_storage_customers_commercial` | Net-metered customers with storage paired with solar photovoltaics, commercial sector, count (2016 to 2020) | count | 1,844 |
| `photovoltaic_storage_customers_industrial` | Net-metered customers with storage paired with solar photovoltaics, industrial sector, count (2016 to 2020) | count | 1,784 |
| `photovoltaic_storage_customers_residential` | Net-metered customers with storage paired with solar photovoltaics, residential sector, count (2016 to 2020) | count | 1,991 |
| `photovoltaic_storage_customers_total` | Net-metered customers with storage paired with solar photovoltaics, all sectors, count (2016 to 2020) | count | 2,429 |
| `photovoltaic_storage_customers_transportation` | Net-metered customers with storage paired with solar photovoltaics, transportation sector, count (2016 to 2020) | count | 1,755 |
| `photovoltaic_storage_installations_commercial` | Net-metered installations of storage paired with solar photovoltaics, commercial sector, count (2021 to 2022) | count | 332 |
| `photovoltaic_storage_installations_industrial` | Net-metered installations of storage paired with solar photovoltaics, industrial sector, count (2021 to 2022) | count | 277 |
| `photovoltaic_storage_installations_residential` | Net-metered installations of storage paired with solar photovoltaics, residential sector, count (2021 to 2022) | count | 452 |
| `photovoltaic_storage_installations_total` | Net-metered installations of storage paired with solar photovoltaics, all sectors, count (2021 to 2022) | count | 567 |
| `photovoltaic_storage_installations_transportation` | Net-metered installations of storage paired with solar photovoltaics, transportation sector, count (2021 to 2022) | count | 262 |
| `photovoltaic_virtual_capacity_1_mw_and_over_mw_commercial` | Virtual net-metered solar photovoltaic capacity of systems of 1 MW and over, commercial sector, MW (2023 to 2025) | MW | 446 |
| `photovoltaic_virtual_capacity_1_mw_and_over_mw_industrial` | Virtual net-metered solar photovoltaic capacity of systems of 1 MW and over, industrial sector, MW (2023 to 2025) | MW | 368 |
| `photovoltaic_virtual_capacity_1_mw_and_over_mw_residential` | Virtual net-metered solar photovoltaic capacity of systems of 1 MW and over, residential sector, MW (2023 to 2025) | MW | 436 |
| `photovoltaic_virtual_capacity_1_mw_and_over_mw_total` | Virtual net-metered solar photovoltaic capacity of systems of 1 MW and over, all sectors, MW (2023 to 2025) | MW | 2,790 |
| `photovoltaic_virtual_capacity_1_mw_and_over_mw_transportation` | Virtual net-metered solar photovoltaic capacity of systems of 1 MW and over, transportation sector, MW (2023 to 2025) | MW | 351 |
| `photovoltaic_virtual_capacity_mw_commercial` | Solar photovoltaic capacity under virtual net metering, commercial sector, MW (2016 to 2022) | MW | 2,251 |
| `photovoltaic_virtual_capacity_mw_industrial` | Solar photovoltaic capacity under virtual net metering, industrial sector, MW (2016 to 2022) | MW | 2,034 |
| `photovoltaic_virtual_capacity_mw_residential` | Solar photovoltaic capacity under virtual net metering, residential sector, MW (2016 to 2022) | MW | 2,480 |
| `photovoltaic_virtual_capacity_mw_total` | Solar photovoltaic capacity under virtual net metering, all sectors, MW (2016 to 2022) | MW | 2,996 |
| `photovoltaic_virtual_capacity_mw_transportation` | Solar photovoltaic capacity under virtual net metering, transportation sector, MW (2016 to 2022) | MW | 2,000 |
| `photovoltaic_virtual_capacity_under_1_mw_mw_commercial` | Virtual net-metered solar photovoltaic capacity of systems under 1 MW, commercial sector, MW (2023 to 2025) | MW | 527 |
| `photovoltaic_virtual_capacity_under_1_mw_mw_industrial` | Virtual net-metered solar photovoltaic capacity of systems under 1 MW, industrial sector, MW (2023 to 2025) | MW | 387 |
| `photovoltaic_virtual_capacity_under_1_mw_mw_residential` | Virtual net-metered solar photovoltaic capacity of systems under 1 MW, residential sector, MW (2023 to 2025) | MW | 638 |
| `photovoltaic_virtual_capacity_under_1_mw_mw_total` | Virtual net-metered solar photovoltaic capacity of systems under 1 MW, all sectors, MW (2023 to 2025) | MW | 2,790 |
| `photovoltaic_virtual_capacity_under_1_mw_mw_transportation` | Virtual net-metered solar photovoltaic capacity of systems under 1 MW, transportation sector, MW (2023 to 2025) | MW | 362 |
| `photovoltaic_virtual_customers_1_mw_and_over_commercial` | Virtual net-metered solar photovoltaic customers, systems of 1 MW and over, commercial sector, count (2023 to 2025) | count | 444 |
| `photovoltaic_virtual_customers_1_mw_and_over_industrial` | Virtual net-metered solar photovoltaic customers, systems of 1 MW and over, industrial sector, count (2023 to 2025) | count | 367 |
| `photovoltaic_virtual_customers_1_mw_and_over_residential` | Virtual net-metered solar photovoltaic customers, systems of 1 MW and over, residential sector, count (2023 to 2025) | count | 435 |
| `photovoltaic_virtual_customers_1_mw_and_over_total` | Virtual net-metered solar photovoltaic customers, systems of 1 MW and over, all sectors, count (2023 to 2025) | count | 2,790 |
| `photovoltaic_virtual_customers_1_mw_and_over_transportation` | Virtual net-metered solar photovoltaic customers, systems of 1 MW and over, transportation sector, count (2023 to 2025) | count | 348 |
| `photovoltaic_virtual_customers_commercial` | Customers under virtual net metering of solar photovoltaics, commercial sector, count (2016 to 2022) | count | 2,248 |
| `photovoltaic_virtual_customers_industrial` | Customers under virtual net metering of solar photovoltaics, industrial sector, count (2016 to 2022) | count | 2,031 |
| `photovoltaic_virtual_customers_residential` | Customers under virtual net metering of solar photovoltaics, residential sector, count (2016 to 2022) | count | 2,479 |
| `photovoltaic_virtual_customers_total` | Customers under virtual net metering of solar photovoltaics, all sectors, count (2016 to 2022) | count | 2,996 |
| `photovoltaic_virtual_customers_transportation` | Customers under virtual net metering of solar photovoltaics, transportation sector, count (2016 to 2022) | count | 1,996 |
| `photovoltaic_virtual_customers_under_1_mw_commercial` | Virtual net-metered solar photovoltaic customers, systems under 1 MW, commercial sector, count (2023 to 2025) | count | 526 |
| `photovoltaic_virtual_customers_under_1_mw_industrial` | Virtual net-metered solar photovoltaic customers, systems under 1 MW, industrial sector, count (2023 to 2025) | count | 388 |
| `photovoltaic_virtual_customers_under_1_mw_residential` | Virtual net-metered solar photovoltaic customers, systems under 1 MW, residential sector, count (2023 to 2025) | count | 638 |
| `photovoltaic_virtual_customers_under_1_mw_total` | Virtual net-metered solar photovoltaic customers, systems under 1 MW, all sectors, count (2023 to 2025) | count | 2,790 |
| `photovoltaic_virtual_customers_under_1_mw_transportation` | Virtual net-metered solar photovoltaic customers, systems under 1 MW, transportation sector, count (2023 to 2025) | count | 362 |
| `total_capacity_mw_commercial` | Net-metered capacity of all technologies, commercial sector, MW (2015 only) | MW | 1,055 |
| `total_capacity_mw_industrial` | Net-metered capacity of all technologies, industrial sector, MW (2015 only) | MW | 1,055 |
| `total_capacity_mw_residential` | Net-metered capacity of all technologies, residential sector, MW (2015 only; all_technologies from 2016) | MW | 1,055 |
| `total_capacity_mw_total` | Net-metered capacity of all technologies, all sectors, MW (2015 only) | MW | 1,055 |
| `total_capacity_mw_transportation` | Net-metered capacity of all technologies, transportation sector, MW (2015 only) | MW | 1,055 |
| `total_customers_commercial` | Net-metered customers of all technologies, commercial sector, count (2015 only) | count | 1,055 |
| `total_customers_industrial` | Net-metered customers of all technologies, industrial sector, count (2015 only) | count | 1,055 |
| `total_customers_residential` | Net-metered customers of all technologies, residential sector, count (2015 only) | count | 1,055 |
| `total_customers_total` | Net-metered customers of all technologies, all sectors, count (2015 only) | count | 1,055 |
| `total_customers_transportation` | Net-metered customers of all technologies, transportation sector, count (2015 only) | count | 1,055 |
| `total_energy_sold_back_mwh_commercial` | Energy sold back by net-metered customers of all technologies, commercial sector, MWh (2015 only) | MWh | 1,055 |
| `total_energy_sold_back_mwh_industrial` | Energy sold back by net-metered customers of all technologies, industrial sector, MWh (2015 only) | MWh | 1,055 |
| `total_energy_sold_back_mwh_residential` | Energy sold back by net-metered customers of all technologies, residential sector, MWh (2015 only) | MWh | 1,055 |
| `total_energy_sold_back_mwh_total` | Energy sold back by net-metered customers of all technologies, all sectors, MWh (2015 only) | MWh | 1,055 |
| `total_energy_sold_back_mwh_transportation` | Energy sold back by net-metered customers of all technologies, transportation sector, MWh (2015 only) | MWh | 1,055 |
| `wind_capacity_mw_commercial` | Net-metered wind capacity, commercial sector, MW | MW | 4,501 |
| `wind_capacity_mw_industrial` | Net-metered wind capacity, industrial sector, MW | MW | 3,031 |
| `wind_capacity_mw_residential` | Net-metered wind capacity, residential sector, MW | MW | 6,235 |
| `wind_capacity_mw_total` | Net-metered wind capacity, all sectors, MW | MW | 11,264 |
| `wind_capacity_mw_transportation` | Net-metered wind capacity, transportation sector, MW | MW | 2,705 |
| `wind_customers_commercial` | Net-metered wind customers, commercial sector, count (2015 to 2020) | count | 2,979 |
| `wind_customers_industrial` | Net-metered wind customers, industrial sector, count (2015 to 2020) | count | 2,166 |
| `wind_customers_residential` | Net-metered wind customers, residential sector, count (2015 to 2020) | count | 3,981 |
| `wind_customers_total` | Net-metered wind customers, all sectors, count (2015 to 2020) | count | 6,661 |
| `wind_customers_transportation` | Net-metered wind customers, transportation sector, count (2015 to 2020) | count | 1,988 |
| `wind_energy_sold_back_mwh_commercial` | Energy sold back by net-metered wind customers, commercial sector, MWh | MWh | 3,080 |
| `wind_energy_sold_back_mwh_industrial` | Energy sold back by net-metered wind customers, industrial sector, MWh | MWh | 2,579 |
| `wind_energy_sold_back_mwh_residential` | Energy sold back by net-metered wind customers, residential sector, MWh | MWh | 3,757 |
| `wind_energy_sold_back_mwh_total` | Energy sold back by net-metered wind customers, all sectors, MWh | MWh | 11,264 |
| `wind_energy_sold_back_mwh_transportation` | Energy sold back by net-metered wind customers, transportation sector, MWh | MWh | 2,459 |
| `wind_installations_commercial` | Net-metered wind installations, commercial sector, count (from 2021) | count | 1,517 |
| `wind_installations_industrial` | Net-metered wind installations, industrial sector, count (from 2021) | count | 857 |
| `wind_installations_residential` | Net-metered wind installations, residential sector, count (from 2021) | count | 2,249 |
| `wind_installations_total` | Net-metered wind installations, all sectors, count (from 2021) | count | 4,603 |
| `wind_installations_transportation` | Net-metered wind installations, transportation sector, count (from 2021) | count | 712 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia861_net_metering.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
