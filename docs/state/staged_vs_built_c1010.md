# Staged tables rebuilt from the archive, beside their writers' own output

Written 2026-12-29T09:22:51Z by `warehouse/redivis/staged_vs_built.py` (chain 1010, item LIB-13), on lab-desktop.

Release nothing, settle nothing: this is a list. No table was changed, and nothing here says which side is right.

The staged release's list (`docs/redivis/release-full/tables.csv`) names 73 tables staged from "a copy rebuilt from the ERW archive". For each, the archive's replay is set beside the file its connector or builder wrote, as whole rows (every column but `retrieved_at`), where this machine holds both.

**1 same, 0 differ, 72 not compared.**

## Same

| Table | Rows on each side | Replay as of run | Rows of the staged run's replay | Of them, not in the writer's file today |
|---|---|---|---|---|
| `carb_lcfs_credit_prices` | 1,160 | 20261228T193339Z-local |  |  |

## Not compared

67: this machine's file is itself a copy rebuilt from the archive; the writer's own file is on the machine that ran the writer.

| Table | Staged from |
|---|---|
| `caiso_area_load_hourly` | run 20261205T162727Z-github (2026-12-05T16:27:27Z) |
| `caiso_battery_storage` | run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| `caiso_curtailment_daily` | run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| `caiso_dam_cleared_energy` | run 20261205T162727Z-github (2026-12-05T16:27:27Z) |
| `caiso_fuel_supply` | run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| `caiso_interconnection_queue` | run 20261207T161138Z-github (2026-12-07T16:11:38Z) |
| `carbon_intensity_daily` | run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| `carbon_intensity_hourly` | run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| `carbon_intensity_monthly` | run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| `eia860m_operating_generators` | run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| `eia860m_planned_generators` | run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| `eia860m_retired_generators` | run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| `eia930_all_demand` | run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| `eia930_all_generation` | run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| `eia930_all_interchange` | run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| `eia930_all_storage` | run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| `eia930_daily_demand` | run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| `eia930_daily_interchange` | run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| `eia930_demand_growth` | run 20261203T165327Z-github (2026-12-03T16:53:27Z) |
| `eia930_generation_latest` | run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| `eia_basin_production_monthly` | run 20261205T162727Z-github (2026-12-05T16:27:27Z) |
| `eia_crude_first_purchase_prices` | run 20261204T161524Z-github (2026-12-04T16:15:24Z) |
| `eia_crude_imports_by_country` | run 20261210T065912Z-github (2026-12-10T06:59:12Z) |
| `eia_crude_stream_prices` | run 20261204T161524Z-github (2026-12-04T16:15:24Z) |
| `eia_fuel_spot_prices` | run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| `eia_gas_storage_weekly` | run 20261205T162727Z-github (2026-12-05T16:27:27Z) |
| `eia_gas_trade_monthly` | run 20261205T162727Z-github (2026-12-05T16:27:27Z) |
| `eia_lng_exports_monthly` | run 20261210T065912Z-github (2026-12-10T06:59:12Z) |
| `eia_padd_crude_pipeline_flows` | run 20261202T151003Z-github (2026-12-02T15:10:03Z) |
| `eia_petroleum_stocks_weekly` | run 20261210T065912Z-github (2026-12-10T06:59:12Z) |
| `eia_petroleum_supply_weekly` | run 20261205T162727Z-github (2026-12-05T16:27:27Z) |
| `eia_petroleum_trade_weekly` | run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| `eia_power_plant_fuel_costs` | run 20261125T160125Z-github (2026-11-25T16:01:25Z) |
| `eia_primary_energy_monthly` | run 20261125T160125Z-github (2026-11-25T16:01:25Z) |
| `eia_product_spot_prices` | run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| `eia_regional_retail_fuel_prices` | run 20261208T161423Z-github (2026-12-08T16:14:23Z) |
| `eia_retail_electricity_prices` | run 20261210T065912Z-github (2026-12-10T06:59:12Z) |
| `eia_retail_fuel_prices` | run 20261210T065912Z-github (2026-12-10T06:59:12Z) |
| `eia_retail_sales_monthly` | run 20261128T160737Z-github (2026-11-28T16:07:37Z) |
| `eia_sector_energy_consumption_monthly` | run 20261128T160737Z-github (2026-11-28T16:07:37Z) |
| `eia_state_generation_monthly` | run 20261128T160737Z-github (2026-11-28T16:07:37Z) |
| `ercot_as_prices` | run 20261030T153444Z-github (2026-10-30T15:34:44Z) |
| `ercot_as_prices_daily` | run 20261030T153444Z-github (2026-10-30T15:34:44Z) |
| `ercot_as_prices_monthly` | run 20261020T011604Z-github (2026-10-20T01:16:04Z) |
| `ercot_dam_cleared_energy` | run 20261205T162727Z-github (2026-12-05T16:27:27Z) |
| `ercot_dam_esr_awards` | run 20261121T153638Z-github (2026-11-21T15:36:38Z) |
| `ercot_hub_prices_daily` | run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| `ercot_interconnection_queue` | run 20261207T161138Z-github (2026-12-07T16:11:38Z) |
| `ercot_storage_dam_offers_daily` | run 20261121T153638Z-github (2026-11-21T15:36:38Z) |
| `ercot_wind_solar_hsl_daily` | run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| `ercot_wind_solar_hsl_hourly` | run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| `ercot_wind_solar_hsl_monthly` | run 20261130T162924Z-github (2026-11-30T16:29:24Z) |
| `ercot_wind_solar_output_hourly` | run 20261020T063359Z-github (2026-10-20T06:33:59Z) |
| `frb_treasury_yields` | run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| `grid_network_links` | run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| `grid_network_nodes` | run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| `lbnl_interconnection_queue` | run 20261004T023527Z-local (2026-10-04T02:35:27Z) |
| `spp_curtailment_daily` | run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| `spp_dam_cleared_energy` | run 20261205T162727Z-github (2026-12-05T16:27:27Z) |
| `spp_interconnection_queue` | run 20261207T161138Z-github (2026-12-07T16:11:38Z) |
| `state_generation_mix_monthly` | run 20261128T160737Z-github (2026-11-28T16:07:37Z) |
| `storage_buildout_monthly` | run 20261125T160125Z-github (2026-11-25T16:01:25Z) |
| `storage_capacity` | run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| `storage_daily_cycle` | run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| `weather_forecast_hourly` | run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| `weather_forecast_issued_hourly` | run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| `weather_obs_hourly` | run 20261211T161326Z-github (2026-12-11T16:13:26Z) |

1: the writer's file is here; the archive's lines on this machine are not the whole archive of this table (their replay gives 79,680 rows, and 20261014T121125Z-local recorded 227,520): the bucket holds every run's lines, so run it with --from-bucket.

| Table | Staged from |
|---|---|
| `caiso_as_prices` | run 20261211T161326Z-github (2026-12-11T16:13:26Z) |

1: the writer's file is here; the archive's lines on this machine are not the whole archive of this table (their replay gives 48 rows, and 20261226T021103Z-local recorded 10,016): the bucket holds every run's lines, so run it with --from-bucket.

| Table | Staged from |
|---|---|
| `cftc_cot_positions` | run 20261205T162727Z-github (2026-12-05T16:27:27Z) |

1: the writer's file is here and is larger than this run's limit (1,110 MB against 200 MB): run it alone with --max-mb.

| Table | Staged from |
|---|---|
| `eia930_all_emissions` | run 20261211T161326Z-github (2026-12-11T16:13:26Z) |

1: the writer's file is here; the archive's lines of this table are not on this machine (the bucket holds them).

| Table | Staged from |
|---|---|
| `energy_companies` | run 20261211T161326Z-github (2026-12-11T16:13:26Z) |

1: the writer's file is here; the archive's lines on this machine are not the whole archive of this table (their replay gives 174 rows, and 20261224T203155Z-local recorded 3,275): the bucket holds every run's lines, so run it with --from-bucket.

| Table | Staged from |
|---|---|
| `iso_curtailment_monthly` | run 20261202T151003Z-github (2026-12-02T15:10:03Z) |

## What it would take to compare the rest

A table is "not compared" where this machine holds no file its writer wrote. The writers of most of these tables run on GitHub's runner in the daily run, which archives the rows and keeps no file. To compare them, run this script on the machine that has just run the writers, after the archive step and before the files are dropped, with `--from-bucket` where the archive's lines are not on that machine. That is a builder's run, and this chain made none.
