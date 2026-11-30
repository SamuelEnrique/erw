# The ERW's storage on Redivis: every table's size in the draft, and what fills the quota (29 November 2026)

Session 11804 (chain 790), read from Redivis's own answers on 30 November 2026 at 00:46 UTC (each table's `numBytes` and `numRows` in the draft version). Nothing was uploaded, changed or released. For Samuel to send to Ben.

## In short

- The account's free storage is 10 GB. The two drafts hold 9.75 GB: 8.65 GB in the public dataset (`energy_research_warehouse`, 206 tables) and 1.10 GB in the private one (`energy_research_warehouse_internal`, 41 tables). Nothing has been released in either: both hold one unreleased draft.
- Half of it is the 10 largest tables: `noaa_station_weather_hourly` (0.79 GB), `ercot_all_hub_prices_history` (0.65 GB), `ercot_sced_esr_hourly` (0.61 GB), `ercot_dam_esr_awards` (0.60 GB), `ercot_zone_prices_history` (0.51 GB), `eia930_daily_interchange` (0.49 GB), `noaa_grid_weather_hourly` (0.40 GB), `ercot_rtm_node_prices` (0.37 GB), `ferc_eqr_contracts_history` (0.35 GB), `iso_zone_prices_history` (0.35 GB).
- 46 of the public dataset's tables are held for a license ('license needed' since 21 October 2026) and take 1.04 GB; they may not be released until a permission is recorded: `iso_zone_prices_history`, `iso_hub_prices_history`, `nyiso_zone_load_hourly`, `clean_energy_hourly`, `nyiso_as_prices`, `scarcity_hours_by_grid`, `iso_rtm_hub_prices`, `nyiso_rtm_zone_prices` are the largest.
- The warehouse holds 715 tables; the two drafts hold 247 (with the metadata tables). 399 tables licensed public are in no draft (the storage is full, or they were written since).
## What would make room, by the room it makes (a choice for a person; nothing was done)

1. The held tables out of the public draft: 1.04 GB.
2. The private dataset out of this account: 1.10 GB.
3. A paid tier, or the organization's storage (Stanford's `datapages.erw`, whose draft takes public tables only).

## Every table, largest first

| Table | Dataset | GB | Rows | Share of what is used | License |
|---|---|---:|---:|---:|---|
| `noaa_station_weather_hourly` | public | 0.7863 | 4,781,257 | 8.1% | public |
| `ercot_all_hub_prices_history` | public | 0.6453 | 3,131,856 | 6.6% | public |
| `ercot_sced_esr_hourly` | public | 0.6113 | 1,637,727 | 6.3% | public |
| `ercot_dam_esr_awards` | public | 0.6020 | 2,058,357 | 6.2% | public |
| `ercot_zone_prices_history` | public | 0.5126 | 2,501,568 | 5.3% | public |
| `eia930_daily_interchange` | public | 0.4891 | 963,184 | 5.0% | public |
| `noaa_grid_weather_hourly` | public | 0.3977 | 1,921,373 | 4.1% | public |
| `ercot_rtm_node_prices` | public | 0.3697 | 1,870,440 | 3.8% | public |
| `ferc_eqr_contracts_history` | private | 0.3492 | 571,115 | 3.6% | internal |
| `iso_zone_prices_history` | public | 0.3459 | 1,678,373 | 3.5% | license needed |
| `eia930_all_interchange` | public | 0.2608 | 548,616 | 2.7% | public |
| `carbon_intensity_hourly` | public | 0.2455 | 1,141,672 | 2.5% | public |
| `isone_zone_prices_history` | private | 0.2447 | 1,075,024 | 2.5% | internal |
| `iso_hub_prices_history` | public | 0.2223 | 727,619 | 2.3% | license needed |
| `eia_state_generation_monthly` | public | 0.1953 | 201,776 | 2.0% | public |
| `ercot_zone_load_hourly` | public | 0.1586 | 933,534 | 1.6% | public |
| `nyiso_zone_load_hourly` | public | 0.1418 | 760,529 | 1.5% | license needed |
| `eia930_all_generation` | public | 0.1381 | 189,000 | 1.4% | public |
| `caiso_fuel_supply_history` | public | 0.1319 | 782,808 | 1.4% | public |
| `noaa_isd_hourly` | public | 0.1295 | 412,435 | 1.3% | public |
| `eia930_event_hourly_interchange` | public | 0.1283 | 266,833 | 1.3% | public |
| `ercot_rtm_price_adders` | public | 0.1189 | 603,828 | 1.2% | public |
| `ferc_eqr_contracts` | private | 0.1139 | 186,873 | 1.2% | internal |
| `eia930_daily_total_interchange` | public | 0.1023 | 217,898 | 1.0% | public |
| `ercot_node_prices_hourly` | private | 0.1011 | 498,432 | 1.0% | internal |
| `eia_retail_sales_monthly` | public | 0.0990 | 229,691 | 1.0% | public |
| `caiso_wind_solar_forecast` | public | 0.0981 | 355,267 | 1.0% | public |
| `caiso_area_load_hourly` | public | 0.0937 | 273,396 | 1.0% | public |
| `clean_energy_hourly` | public | 0.0924 | 479,717 | 0.9% | license needed |
| `caiso_curtailment_intervals` | public | 0.0922 | 486,469 | 0.9% | public |
| `eia930_daily_demand` | public | 0.0873 | 194,051 | 0.9% | public |
| `ercot_hub_prices_daily` | public | 0.0738 | 349,416 | 0.8% | public |
| `ferc_eqr_contract_terms` | private | 0.0681 | 186,873 | 0.7% | internal |
| `ercot_as_prices` | public | 0.0659 | 339,332 | 0.7% | public |
| `caiso_battery_storage` | public | 0.0644 | 397,404 | 0.7% | public |
| `caiso_as_prices` | public | 0.0587 | 236,552 | 0.6% | public |
| `rrc_lease_production_monthly` | public | 0.0582 | 212,252 | 0.6% | public |
| `rrc_lease_production_monthly` | private | 0.0582 | 212,252 | 0.6% | public |
| `eia_product_spot_prices` | public | 0.0575 | 72,313 | 0.6% | public |
| `nyiso_as_prices` | public | 0.0527 | 293,376 | 0.5% | license needed |
| `eia_retail_electricity_prices` | public | 0.0500 | 114,946 | 0.5% | public |
| `nrc_reactor_status` | public | 0.0497 | 238,140 | 0.5% | public |
| `portwatch_chokepoint_transits` | private | 0.0449 | 121,086 | 0.5% | internal |
| `spp_as_quantities` | public | 0.0443 | 159,768 | 0.5% | public |
| `spp_as_prices` | public | 0.0440 | 159,432 | 0.5% | public |
| `scarcity_hours_by_grid` | public | 0.0425 | 201,579 | 0.4% | license needed |
| `eia930_all_storage` | public | 0.0403 | 77,664 | 0.4% | public |
| `equity_fundamentals_quarterly` | public | 0.0401 | 146,456 | 0.4% | public |
| `generation_mix_hourly_profile` | public | 0.0304 | 167,573 | 0.3% | public |
| `isone_zone_load_hourly` | private | 0.0300 | 144,495 | 0.3% | internal |
| `news_stories` | private | 0.0287 | 29,882 | 0.3% | internal |
| `eia930_all_demand` | public | 0.0279 | 35,520 | 0.3% | public |
| `ba_supply_monthly` | public | 0.0271 | 158,503 | 0.3% | public |
| `caiso_fuel_supply` | public | 0.0271 | 168,779 | 0.3% | public |
| `iso_rtm_hub_prices` | public | 0.0262 | 96,908 | 0.3% | license needed |
| `noaa_grid_weather_daily` | public | 0.0250 | 119,494 | 0.3% | public |
| `eia_petroleum_supply_weekly` | public | 0.0218 | 26,328 | 0.2% | public |
| `state_generation_mix_monthly` | public | 0.0193 | 108,520 | 0.2% | public |
| `nyiso_rtm_zone_prices` | public | 0.0177 | 92,972 | 0.2% | license needed |
| `energy_projects` | public | 0.0167 | 39,919 | 0.2% | license needed |
| `isone_rtm_zone_prices` | public | 0.0160 | 65,700 | 0.2% | license needed |
| `eia_primary_energy_monthly` | public | 0.0159 | 15,204 | 0.2% | public |
| `lbnl_interconnection_queue` | public | 0.0158 | 38,201 | 0.2% | public |
| `miso_as_prices` | private | 0.0157 | 54,936 | 0.2% | internal |
| `ercot_as_prices_daily` | public | 0.0147 | 70,695 | 0.2% | public |
| `isone_as_prices` | private | 0.0132 | 55,964 | 0.1% | internal |
| `eia860m_operating_generators` | public | 0.0122 | 28,780 | 0.1% | public |
| `eia_petroleum_stocks_weekly` | public | 0.0102 | 16,871 | 0.1% | public |
| `carbon_intensity_daily` | public | 0.0102 | 47,552 | 0.1% | public |
| `eia_crude_imports_by_country` | public | 0.0092 | 22,657 | 0.1% | public |
| `ercot_wind_solar_output_hourly` | public | 0.0090 | 52,608 | 0.1% | public |
| `iso_dam_hub_prices` | public | 0.0086 | 32,507 | 0.1% | license needed |
| `eia_fuel_spot_prices` | public | 0.0086 | 27,841 | 0.1% | public |
| `news_index` | public | 0.0085 | 20,852 | 0.1% | license needed |
| `eia_power_plant_fuel_costs` | public | 0.0082 | 13,306 | 0.1% | public |
| `eia_all_futures_prices` | private | 0.0074 | 21,240 | 0.1% | internal |
| `eia_petroleum_trade_weekly` | public | 0.0072 | 12,628 | 0.1% | public |
| `spp_curtailment_daily` | public | 0.0072 | 39,000 | 0.1% | public |
| `eia_regional_retail_fuel_prices` | public | 0.0071 | 16,479 | 0.1% | public |
| `eia_sector_energy_consumption_monthly` | public | 0.0068 | 9,016 | 0.1% | public |
| `event_window_daily` | public | 0.0058 | 29,953 | 0.1% | license needed |
| `caiso_outlook_demand` | public | 0.0056 | 33,927 | 0.1% | public |
| `ferc_eqr_buyer_names` | private | 0.0052 | 17,955 | 0.1% | internal |
| `spp_dam_cleared_energy` | public | 0.0049 | 16,706 | 0.1% | public |
| `ercot_peak_premium_monthly` | public | 0.0049 | 24,024 | 0.0% | public |
| `shoulder_hours_monthly` | public | 0.0047 | 27,489 | 0.0% | public |
| `caiso_curtailment_daily` | public | 0.0047 | 25,408 | 0.0% | public |
| `iso_trader_daily` | public | 0.0046 | 24,757 | 0.0% | license needed |
| `clean_energy_summary` | public | 0.0046 | 27,834 | 0.0% | license needed |
| `isone_dam_zone_prices` | public | 0.0046 | 20,313 | 0.0% | license needed |
| `iso_queue_statistics` | public | 0.0045 | 8,994 | 0.0% | license needed |
| `weather_obs_hourly` | public | 0.0045 | 22,876 | 0.0% | public |
| `grid_network_links` | public | 0.0044 | 26,568 | 0.0% | public |
| `nyiso_dam_zone_prices` | public | 0.0044 | 24,827 | 0.0% | license needed |
| `storage_owners_monthly` | public | 0.0044 | 19,180 | 0.0% | public |
| `ercot_storage_dam_offers_daily` | public | 0.0044 | 21,138 | 0.0% | public |
| `ercot_wind_solar_hsl_hourly` | public | 0.0043 | 22,437 | 0.0% | public |
| `isone_rtm_zone_prices_hourly` | public | 0.0043 | 18,369 | 0.0% | license needed |
| `nlr_jedi_multipliers` | public | 0.0041 | 5,562 | 0.0% | public |
| `eia930_demand_growth` | public | 0.0041 | 24,116 | 0.0% | public |
| `weather_forecast_hourly` | public | 0.0040 | 22,906 | 0.0% | public |
| `storage_buildout_monthly` | public | 0.0039 | 21,535 | 0.0% | public |
| `policy_actions` | public | 0.0039 | 2,147 | 0.0% | license needed |
| `attention_story_links` | public | 0.0038 | 8,120 | 0.0% | public |
| `caiso_reliability_daily` | public | 0.0038 | 20,888 | 0.0% | public |
| `cftc_cot_positions` | public | 0.0037 | 9,920 | 0.0% | public |
| `nuclear_fleet_status` | public | 0.0037 | 15,048 | 0.0% | public |
| `ercot_peak_premium_node_monthly` | public | 0.0037 | 17,472 | 0.0% | public |
| `caiso_dam_cleared_energy` | public | 0.0036 | 10,904 | 0.0% | public |
| `fred_daily_spot_prices` | public | 0.0036 | 24,321 | 0.0% | metadata |
| `interconnection_queue_summary` | public | 0.0035 | 17,246 | 0.0% | public |
| `ferc_eqr_party_totals` | private | 0.0032 | 12,290 | 0.0% | internal |
| `eia860m_retired_generators_all` | public | 0.0032 | 7,334 | 0.0% | public |
| `storage_daily_cycle` | public | 0.0031 | 15,423 | 0.0% | public |
| `battery_stack_monthly` | public | 0.0030 | 11,634 | 0.0% | public |
| `eia_gas_storage_weekly` | public | 0.0029 | 7,056 | 0.0% | public |
| `large_load_waits` | private | 0.0029 | 2,622 | 0.0% | internal |
| `news_scores_shadow` | private | 0.0027 | 4,748 | 0.0% | internal |
| `eia_retail_fuel_prices` | public | 0.0026 | 5,349 | 0.0% | public |
| `eia930_generation_latest` | public | 0.0022 | 3,076 | 0.0% | public |
| `nyiso_dam_cleared_energy` | public | 0.0021 | 10,753 | 0.0% | license needed |
| `merchant_revenue_monthly` | public | 0.0019 | 8,853 | 0.0% | license needed |
| `frb_treasury_yields` | public | 0.0018 | 5,928 | 0.0% | public |
| `eia_padd_crude_pipeline_flows` | public | 0.0017 | 4,566 | 0.0% | public |
| `policy_reads_evidence` | private | 0.0016 | 3,592 | 0.0% | internal |
| `weather_forecast_issued_hourly` | public | 0.0016 | 8,736 | 0.0% | public |
| `eia_lng_exports_monthly` | public | 0.0014 | 1,100 | 0.0% | public |
| `eia_basin_production_monthly` | public | 0.0013 | 1,680 | 0.0% | public |
| `cost_of_power_hourly_profile` | public | 0.0013 | 5,808 | 0.0% | license needed |
| `eia_crude_first_purchase_prices` | public | 0.0013 | 2,632 | 0.0% | public |
| `caiso_curtailment_profile` | public | 0.0012 | 6,240 | 0.0% | public |
| `price_board_peak_offpeak` | public | 0.0012 | 5,454 | 0.0% | license needed |
| `eia_crude_stream_prices` | public | 0.0012 | 3,013 | 0.0% | public |
| `texas_transmission_matrix` | private | 0.0012 | 855 | 0.0% | internal |
| `api_cost_ledger` | private | 0.0012 | 3,942 | 0.0% | internal |
| `large_load_statements` | private | 0.0012 | 798 | 0.0% | internal |
| `ercot_wind_solar_forecast` | public | 0.0011 | 6,286 | 0.0% | public |
| `battery_stack_review_monthly` | public | 0.0011 | 3,744 | 0.0% | license needed |
| `eia860m_planned_generators` | public | 0.0011 | 2,328 | 0.0% | public |
| `caiso_dam_alert_day_hub_prices` | public | 0.0010 | 3,024 | 0.0% | public |
| `miso_interconnection_queue` | public | 0.0010 | 3,881 | 0.0% | license needed |
| `carbon_intensity_monthly` | public | 0.0010 | 4,380 | 0.0% | public |
| `fred_treasury_yields` | public | 0.0010 | 5,832 | 0.0% | metadata |
| `cost_of_power_monthly` | public | 0.0009 | 4,428 | 0.0% | license needed |
| `event_study_estimates` | public | 0.0009 | 3,040 | 0.0% | license needed |
| `ercot_as_quantities` | public | 0.0009 | 4,800 | 0.0% | public |
| `eia_gas_trade_monthly` | public | 0.0009 | 1,999 | 0.0% | public |
| `spp_interconnection_queue` | public | 0.0008 | 3,081 | 0.0% | public |
| `price_years_by_window` | public | 0.0008 | 2,754 | 0.0% | public |
| `erw_headers` | public | 0.0008 | 2,987 | 0.0% | metadata |
| `ercot_peak_premium_annual` | public | 0.0008 | 4,032 | 0.0% | public |
| `friction_index_weekly` | public | 0.0007 | 4,167 | 0.0% | public |
| `price_board_latest` | public | 0.0007 | 3,100 | 0.0% | license needed |
| `storage_capacity` | public | 0.0007 | 1,658 | 0.0% | public |
| `price_board_spreads` | public | 0.0007 | 3,008 | 0.0% | license needed |
| `energy_companies` | public | 0.0007 | 562 | 0.0% | public |
| `caiso_interconnection_queue` | public | 0.0006 | 2,278 | 0.0% | public |
| `utility_large_load_rules` | public | 0.0006 | 100 | 0.0% | public |
| `caiso_grid_emergencies` | public | 0.0006 | 1,906 | 0.0% | public |
| `ercot_interconnection_queue` | public | 0.0006 | 1,736 | 0.0% | public |
| `nyiso_interconnection_queue` | public | 0.0006 | 1,814 | 0.0% | license needed |
| `iso_curtailment_monthly` | public | 0.0006 | 3,256 | 0.0% | public |
| `energy_deals` | public | 0.0006 | 590 | 0.0% | license needed |
| `isone_interconnection_queue` | public | 0.0006 | 1,751 | 0.0% | license needed |
| `policy_reads` | public | 0.0005 | 412 | 0.0% | license needed |
| `battery_stack_stress_daily` | public | 0.0005 | 1,890 | 0.0% | public |
| `flex_alert_effects` | public | 0.0005 | 2,973 | 0.0% | public |
| `isone_dam_cleared_energy` | private | 0.0005 | 1,944 | 0.0% | internal |
| `ercot_as_prices_monthly` | public | 0.0005 | 2,325 | 0.0% | public |
| `ferc_eqr_buyer_doubtful` | private | 0.0005 | 1,281 | 0.0% | internal |
| `ercot_storage_node_basis` | public | 0.0004 | 2,064 | 0.0% | public |
| `grid_stress_yearly` | public | 0.0004 | 2,394 | 0.0% | public |
| `census_metro_population` | public | 0.0004 | 1,650 | 0.0% | public |
| `ercot_storage_rt_monthly` | public | 0.0003 | 1,620 | 0.0% | public |
| `cost_of_power_carbon` | public | 0.0003 | 1,393 | 0.0% | license needed |
| `energy_deals_evidence` | private | 0.0003 | 660 | 0.0% | internal |
| `attention_index_weekly` | public | 0.0003 | 1,785 | 0.0% | public |
| `node_basis_summary` | public | 0.0003 | 1,344 | 0.0% | public |
| `fred_imf_commodity_prices` | private | 0.0003 | 2,075 | 0.0% | metadata |
| `carb_lcfs_credit_prices` | public | 0.0003 | 1,145 | 0.0% | public |
| `ercot_storage_dam_awards_monthly` | public | 0.0003 | 1,244 | 0.0% | public |
| `ercot_dam_cleared_energy` | public | 0.0003 | 1,104 | 0.0% | public |
| `erw_sources` | public | 0.0003 | 774 | 0.0% | metadata |
| `large_load_document_verdicts` | private | 0.0002 | 427 | 0.0% | internal |
| `datacenter_facilities` | public | 0.0002 | 458 | 0.0% | license needed |
| `deal_counterparties` | public | 0.0002 | 527 | 0.0% | public |
| `iso_all_capacity_prices` | private | 0.0002 | 814 | 0.0% | internal |
| `ferc_eqr_party_mw` | private | 0.0002 | 812 | 0.0% | internal |
| `eia930_demand_weather` | public | 0.0002 | 1,057 | 0.0% | public |
| `forecast_tool_parameters` | public | 0.0002 | 768 | 0.0% | public |
| `power_deals` | public | 0.0002 | 242 | 0.0% | metadata |
| `large_load_public` | public | 0.0002 | 341 | 0.0% | public |
| `large_load_public` | private | 0.0002 | 341 | 0.0% | public |
| `isone_ddg_undelivered_monthly` | private | 0.0002 | 840 | 0.0% | internal |
| `power_deals_evidence` | private | 0.0002 | 378 | 0.0% | metadata |
| `imf_commodity_prices` | public | 0.0002 | 752 | 0.0% | public |
| `ercot_storage_dam_offers_monthly` | public | 0.0002 | 819 | 0.0% | public |
| `flex_alert_model` | public | 0.0002 | 881 | 0.0% | public |
| `erw_headers` | private | 0.0002 | 609 | 0.0% | metadata |
| `predict_demand_forecasts` | public | 0.0002 | 696 | 0.0% | public |
| `utility_large_load_rule_changes` | public | 0.0001 | 94 | 0.0% | public |
| `ercot_grid_notices` | public | 0.0001 | 178 | 0.0% | public |
| `datacenter_projects` | public | 0.0001 | 195 | 0.0% | license needed |
| `hub_price_comparison` | public | 0.0001 | 575 | 0.0% | license needed |
| `utility_large_load_tariffs` | public | 0.0001 | 60 | 0.0% | public |
| `datacenter_tracker_rollups` | private | 0.0001 | 592 | 0.0% | internal |
| `eia860m_retired_generators` | public | 0.0001 | 265 | 0.0% | public |
| `erw_coverage` | public | 0.0001 | 715 | 0.0% | metadata |
| `large_load_rules_internal` | private | 0.0001 | 76 | 0.0% | internal |
| `datacenter_announced` | private | 0.0001 | 93 | 0.0% | internal |
| `datacenter_projects_evidence` | private | 0.0001 | 220 | 0.0% | internal |
| `datacenter_operator_sites` | public | 0.0001 | 264 | 0.0% | license needed |
| `equity_universe` | public | 0.0001 | 307 | 0.0% | public |
| `state_large_load_laws` | public | 0.0001 | 27 | 0.0% | public |
| `eia_annual_generation_ba` | public | 0.0001 | 515 | 0.0% | public |
| `grid_stress_days` | public | 0.0001 | 282 | 0.0% | license needed |
| `carb_auction_allowance_prices` | public | 0.0001 | 342 | 0.0% | public |
| `carb_auction_allowance_prices` | private | 0.0001 | 336 | 0.0% | public |
| `large_load_rule_reads` | public | 0.0001 | 87 | 0.0% | public |
| `large_load_connection_rules` | public | 0.0001 | 85 | 0.0% | public |
| `noaa_grid_weather_stations` | public | 0.0001 | 245 | 0.0% | public |
| `generation_mix_records` | public | 0.0001 | 306 | 0.0% | public |
| `ercot_wind_solar_hsl_daily` | public | 0.0001 | 372 | 0.0% | public |
| `price_board_stats` | public | 0.0001 | 297 | 0.0% | metadata |
| `large_load_rules` | public | 0.0001 | 44 | 0.0% | public |
| `eia_annual_crosscheck_ba` | public | 0.0001 | 144 | 0.0% | public |
| `pjm_rpm_capacity_prices` | private | 0.0001 | 234 | 0.0% | internal |
| `utility_large_load_queue_totals` | public | 0.0001 | 34 | 0.0% | public |
| `impact_tax_rules` | public | 0.0001 | 49 | 0.0% | license needed |
| `texas_delivery_charges` | private | 0.0001 | 73 | 0.0% | internal |
| `rggi_auction_allowance_prices` | private | 0.0001 | 304 | 0.0% | internal |
| `battery_sourced_ranges` | public | 0.0001 | 90 | 0.0% | public |
| `known_data_faults` | public | 0.0000 | 28 | 0.0% | public |
| `ai_power_regions` | public | 0.0000 | 187 | 0.0% | license needed |
| `predict_price_forecasts` | public | 0.0000 | 144 | 0.0% | public |
| `policy_action_tags` | public | 0.0000 | 38 | 0.0% | license needed |
| `ercot_storage_rt_offers_monthly` | public | 0.0000 | 175 | 0.0% | public |
| `nyiso_load_queue` | public | 0.0000 | 74 | 0.0% | license needed |
| `grid_network_nodes` | public | 0.0000 | 84 | 0.0% | public |
| `ferc_eqr_quarter_changes` | private | 0.0000 | 68 | 0.0% | internal |
| `ercot_wind_solar_hsl_monthly` | public | 0.0000 | 45 | 0.0% | public |
| `iso_rt_top_intervals` | public | 0.0000 | 50 | 0.0% | license needed |
| `ercot_large_load_status` | public | 0.0000 | 38 | 0.0% | public |
| `ercot_4cp_intervals` | public | 0.0000 | 28 | 0.0% | public |
| `iso_reserve_margin_reports` | public | 0.0000 | 5 | 0.0% | public |
| `price_board_carbon` | private | 0.0000 | 15 | 0.0% | internal |
| `datacenter_queue_positions` | public | 0.0000 | 3 | 0.0% | license needed |
