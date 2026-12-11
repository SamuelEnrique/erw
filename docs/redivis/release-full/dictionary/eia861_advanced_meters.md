# `eia861_advanced_meters`

One utility's count of meters of one kind (or energy served through them, or customers with a meter service) in one state, balancing authority and customer sector, for one year, from Form EIA-861's advanced meters file.

| | |
|---|---|
| Shape | series (eia861 family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the data year's 1 January at 00:00:00Z (a year, not an instant); freq P1Y. |
| Span | 2015-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 497,838 in the staged file; 497,838 in coverage.csv; 497,838 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T16:56:34Z to 2026-10-21T17:49:02Z (each row's retrieved_at); header: Retrieved: 20261023T032005Z (UTC) by warehouse/connectors/eia861_meters_netmetering.py (the zips as saved by earlier runs) |
| Revisions | A run reads the years given with --years and writes the table whole; vintage is not filled. EIA's aggregates 88888 and 99999 left out; a '.' cell has no row. |
| Staged from | this machine's warehouse/output |
| Units | MWh; count |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Form EIA-861 Annual Electric Power Industry Report, advanced meters, https://www.eia.gov/electricity/data/eia861/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Form EIA-861"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia861_meters_netmetering.md |

## Cite

U.S. Energy Information Administration (EIA). Form EIA-861 Annual Electric Power Industry Report, advanced meters. Via the Energy Research Warehouse (ERW), table `eia861_advanced_meters`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia861_am:<utility number>:<state>:<balancing authority>; ends in a colon where EIA gives no balancing authority. Type: text. for example eia861_am:10000:KS:SWPP, eia861_am:10000:MO:SWPP, eia861_am:10005:KS:SWPP; 3332 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -1.0, highest 123111742.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh, count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>, territories included. Type: text. for example US-AK, US-AL, US-AR; 56 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The utility's name, not a pricing node. Type: text. for example 4 Rivers Electric Cooperative, Inc., 4-County Electric Power Assn, A & N Electric Coop; 3110 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:eia861:advanced_meters (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/electricity/data/eia861/archive/zip/f8612015.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612016.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612017.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612018.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612019.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612020.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612021.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612022.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612023.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612024.zip, https://www.eia.gov/electricity/data/eia861/zip/f8612025.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T16:56:34Z, 2026-10-21T17:48:28Z, 2026-10-21T17:48:31Z, 2026-10-21T17:48:34Z, 2026-10-21T17:48:37Z, 2026-10-21T17:48:40Z, 2026-10-21T17:48:44Z, 2026-10-21T17:48:48Z, 2026-10-21T17:48:52Z, 2026-10-21T17:48:57Z, 2026-10-21T17:49:02Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_utility_number` | EIA's utility identifier | none | Type: integer. lowest 34, highest 66101; 2932 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_state` | The state or territory, two-letter postal code | none | Type: text. for example AK, AL, AR; 56 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_ba_code` | The balancing authority (the grid operator of the area) code EIA gives for the row | none | Type: text. for example AEC, AECI, AMPL; 61 distinct values (read 2026-11-20). An empty cell: EIA gives no balancing authority. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `customers_with_daily_digital_access_commercial` | Customers with daily digital access (EIA's heading), commercial sector, count | count | 8,744 |
| `customers_with_daily_digital_access_industrial` | Customers with daily digital access (EIA's heading), industrial sector, count | count | 7,960 |
| `customers_with_daily_digital_access_residential` | Customers with daily digital access (EIA's heading), residential sector, count | count | 8,972 |
| `customers_with_daily_digital_access_total` | Customers with daily digital access (EIA's heading), all sectors, count | count | 10,015 |
| `customers_with_daily_digital_access_transportation` | Customers with daily digital access (EIA's heading), transportation sector, count | count | 4,496 |
| `customers_with_direct_load_control_commercial` | Customers with direct load control (EIA's heading), commercial sector, count | count | 5,520 |
| `customers_with_direct_load_control_industrial` | Customers with direct load control (EIA's heading), industrial sector, count | count | 5,119 |
| `customers_with_direct_load_control_residential` | Customers with direct load control (EIA's heading), residential sector, count | count | 6,110 |
| `customers_with_direct_load_control_total` | Customers with direct load control (EIA's heading), all sectors, count | count | 7,111 |
| `customers_with_direct_load_control_transportation` | Customers with direct load control (EIA's heading), transportation sector, count | count | 3,893 |
| `energy_served_ami_mwh_commercial` | Energy served through AMI meters, commercial sector, MWh | MWh | 16,235 |
| `energy_served_ami_mwh_industrial` | Energy served through AMI meters, industrial sector, MWh | MWh | 13,707 |
| `energy_served_ami_mwh_residential` | Energy served through AMI meters, residential sector, MWh | MWh | 16,689 |
| `energy_served_ami_mwh_total` | Energy served through AMI meters, all sectors, MWh | MWh | 17,959 |
| `energy_served_ami_mwh_transportation` | Energy served through AMI meters, transportation sector, MWh | MWh | 5,109 |
| `number_ami_advanced_metering_infrastructure_commercial` | AMI (advanced metering infrastructure) meters, commercial sector, count | count | 16,840 |
| `number_ami_advanced_metering_infrastructure_industrial` | AMI (advanced metering infrastructure) meters, industrial sector, count | count | 14,211 |
| `number_ami_advanced_metering_infrastructure_residential` | AMI (advanced metering infrastructure) meters, residential sector, count | count | 17,301 |
| `number_ami_advanced_metering_infrastructure_total` | AMI (advanced metering infrastructure) meters, all sectors, count | count | 18,885 |
| `number_ami_advanced_metering_infrastructure_transportation` | AMI (advanced metering infrastructure) meters, transportation sector, count | count | 5,440 |
| `number_amr_automated_meter_reading_commercial` | AMR (automated meter reading) meters, commercial sector, count | count | 17,482 |
| `number_amr_automated_meter_reading_industrial` | AMR (automated meter reading) meters, industrial sector, count | count | 13,910 |
| `number_amr_automated_meter_reading_residential` | AMR (automated meter reading) meters, residential sector, count | count | 18,017 |
| `number_amr_automated_meter_reading_total` | AMR (automated meter reading) meters, all sectors, count | count | 20,913 |
| `number_amr_automated_meter_reading_transportation` | AMR (automated meter reading) meters, transportation sector, count | count | 5,679 |
| `number_home_area_network_commercial` | AMI meters with a home area network (HAN) gateway enabled, commercial sector, count (EIA's Number Home Area Network) | count | 4,714 |
| `number_home_area_network_industrial` | AMI meters with a home area network (HAN) gateway enabled, industrial sector, count (EIA's Number Home Area Network) | count | 4,556 |
| `number_home_area_network_residential` | AMI meters with a home area network (HAN) gateway enabled, residential sector, count (EIA's Number Home Area Network) | count | 4,850 |
| `number_home_area_network_total` | AMI meters with a home area network (HAN) gateway enabled, all sectors, count (EIA's Number Home Area Network) | count | 5,767 |
| `number_home_area_network_transportation` | EIA's Number Home Area Network, transportation sector, count | count | 4,135 |
| `number_non_amr_ami_meters_commercial` | Meters that are neither AMR nor AMI, commercial sector, count (2015 to 2019) | count | 6,371 |
| `number_non_amr_ami_meters_industrial` | Meters that are neither AMR nor AMI, industrial sector, count (2015 to 2019) | count | 5,428 |
| `number_non_amr_ami_meters_residential` | Meters that are neither AMR nor AMI, residential sector, count (2015 to 2019) | count | 6,127 |
| `number_non_amr_ami_meters_total` | Meters that are neither AMR nor AMI, all sectors, count (2015 to 2019) | count | 7,092 |
| `number_non_amr_ami_meters_transportation` | Meters that are neither AMR nor AMI, transportation sector, count (2015 to 2019) | count | 2,702 |
| `number_standard_non_amr_ami_meters_commercial` | Standard meters, neither AMR nor AMI, commercial sector, count (EIA's heading from 2020) | count | 4,476 |
| `number_standard_non_amr_ami_meters_industrial` | Standard meters, neither AMR nor AMI, industrial sector, count (EIA's heading from 2020) | count | 3,981 |
| `number_standard_non_amr_ami_meters_residential` | Standard meters, neither AMR nor AMI, residential sector, count (EIA's heading from 2020) | count | 4,393 |
| `number_standard_non_amr_ami_meters_total` | Standard meters, neither AMR nor AMI, all sectors, count (EIA's heading from 2020) | count | 5,151 |
| `number_standard_non_amr_ami_meters_transportation` | Standard meters, neither AMR nor AMI, transportation sector, count (EIA's heading from 2020) | count | 2,418 |
| `total_numbers_of_meters_commercial` | All meters, commercial sector, count | count | 28,362 |
| `total_numbers_of_meters_industrial` | All meters, industrial sector, count | count | 27,795 |
| `total_numbers_of_meters_residential` | All meters, residential sector, count | count | 28,404 |
| `total_numbers_of_meters_total` | All meters, all sectors, count | count | 28,435 |
| `total_numbers_of_meters_transportation` | All meters, transportation sector, count | count | 26,364 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia861_advanced_meters.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
