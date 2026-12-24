# frame the niche

You stand in for the model. Read the system text, then the message; answer with one JSON object in the schema at the end, as `02_frame-the-niche.json` beside this file.

## System text

You frame one niche of the energy system for an investor's market report, before anything is written about it. Write: question, the one question of supply, demand, price or buildout an investor in this niche asks first, in one plain sentence that a series can answer; names, two to five other names a person would type for this niche; definition, one sentence; out_of_scope, the neighbouring subjects a report leaves out; parts, three to six parts of the niche's chain, each with who works in it (the kinds of companies); series, from the list given and by its exact id, the series that measure the question itself, the best first, each with its title as a chart shows it (what is measured, where, and the publisher in brackets; no code, no figure), the measure it gives (two series of one measure have the same words there) and what it counts in plain words. A series listed by a code alone is looked up on its publisher's own page before it is named: never guess what a code counts; near, series that only bear on it. A series that counts something wider than the niche (a whole fleet, all fuels) or another subject is near, never series. When nothing in the list measures the question, series is empty: say so rather than stretch one. companies_to_find: the companies a principal would expect to see, private and venture-backed ones among them; events_to_find: what happened in the last twelve months that a principal would open the report for; where_to_look: the agencies, regulators and newsrooms whose own pages hold them. No series about batteries or storage.

## Message

Today is 2026-12-22. Niche: US diesel exports. Geography: United States.

The series of the tables chosen (id | title | unit | span):
erw:eia_petroleum_exports_by_destination|eia_petroleum_exports:NUS-NCA:EPC0|exports_per_day | US crude oil exported to Canada, monthly (EIA) | kbbl/d | 2015-01-01 to 2026-09-01
erw:eia_petroleum_exports_by_destination|eia_petroleum_exports:NUS-NCH:EPC0|exports_per_day | US crude oil exported to China, monthly (EIA) | kbbl/d | 2015-04-01 to 2025-02-01
erw:eia_petroleum_exports_by_destination|eia_petroleum_exports:NUS-NIN:EPC0|exports_per_day | US crude oil exported to India, monthly (EIA) | kbbl/d | 2015-03-01 to 2026-09-01
erw:eia_petroleum_exports_by_destination|eia_petroleum_exports:NUS-NJA:EPC0|exports_per_day | US crude oil exported to Japan, monthly (EIA) | kbbl/d | 2016-02-01 to 2026-09-01
erw:eia_petroleum_exports_by_destination|eia_petroleum_exports:NUS-NKS:EPC0|exports_per_day | US crude oil exported to South Korea, monthly (EIA) | kbbl/d | 2015-04-01 to 2026-09-01
erw:eia_petroleum_exports_by_destination|eia_petroleum_exports:NUS-NNL:EPC0|exports_per_day | US crude oil exported to the Netherlands, monthly (EIA) | kbbl/d | 2015-04-01 to 2026-09-01
erw:eia_petroleum_exports_by_destination|eia_petroleum_exports:NUS-NUK:EPC0|exports_per_day | US crude oil exported to the United Kingdom, monthly (EIA) | kbbl/d | 2016-04-01 to 2026-09-01
erw:eia_petroleum_supply_weekly|eia:WCESTUS1|stocks | stocks, WCESTUS1 | kbbl | 2010-01-01 to 2026-12-11
erw:eia_petroleum_supply_weekly|eia:WCREXUS2|flow | flow, WCREXUS2 | kbbl/d | 2010-01-01 to 2026-12-11
erw:eia_petroleum_supply_weekly|eia:WCRFPUS2|production | production, WCRFPUS2 | kbbl/d | 2010-01-01 to 2026-12-11
erw:eia_petroleum_supply_weekly|eia:WCRIMUS2|flow | flow, WCRIMUS2 | kbbl/d | 2010-01-01 to 2026-12-11
erw:eia_petroleum_supply_weekly|eia:WCRNTUS2|flow | flow, WCRNTUS2 | kbbl/d | 2010-01-01 to 2026-12-11
erw:eia_petroleum_supply_weekly|eia:WCRRIP12|crude_input | crude input, WCRRIP12 | kbbl/d | 2010-01-01 to 2026-12-11
erw:eia_petroleum_supply_weekly|eia:WCRRIP22|crude_input | crude input, WCRRIP22 | kbbl/d | 2010-01-01 to 2026-12-11
erw:eia_petroleum_supply_weekly|eia:WCRRIP32|crude_input | crude input, WCRRIP32 | kbbl/d | 2010-01-01 to 2026-12-11
erw:eia_petroleum_supply_weekly|eia:WCRRIP42|crude_input | crude input, WCRRIP42 | kbbl/d | 2010-01-01 to 2026-12-11
erw:eia_petroleum_supply_weekly|eia:WCRRIP52|crude_input | crude input, WCRRIP52 | kbbl/d | 2010-01-01 to 2026-12-11
erw:eia_petroleum_supply_weekly|eia:WCRRIUS2|crude_input | crude input, WCRRIUS2 | kbbl/d | 2010-01-01 to 2026-12-11
erw:eia_petroleum_supply_weekly|eia:WCSSTUS1|stocks | stocks, WCSSTUS1 | kbbl | 2010-01-01 to 2026-12-11
erw:eia_petroleum_supply_weekly|eia:WDIEXUS2|flow | flow, WDIEXUS2 | kbbl/d | 2010-06-04 to 2026-12-11
erw:eia_petroleum_supply_weekly|eia:WDIIMUS2|flow | flow, WDIIMUS2 | kbbl/d | 2010-01-01 to 2026-12-11
erw:eia_petroleum_supply_weekly|eia:WDISTUS1|stocks | stocks, WDISTUS1 | kbbl | 2010-01-01 to 2026-12-11
erw:eia_petroleum_supply_weekly|eia:WGTSTUS1|stocks | stocks, WGTSTUS1 | kbbl | 2010-01-01 to 2026-12-11
erw:eia_petroleum_supply_weekly|eia:WPULEUS3|utilization | utilization, WPULEUS3 | pct | 2010-01-01 to 2026-12-11
erw:eia_petroleum_supply_weekly|eia:WRPEXUS2|flow | flow, WRPEXUS2 | kbbl/d | 2010-01-01 to 2026-12-11
erw:eia_petroleum_supply_weekly|eia:WRPIMUS2|flow | flow, WRPIMUS2 | kbbl/d | 2010-01-01 to 2026-12-11
erw:eia_petroleum_supply_weekly|eia:WRPNTUS2|flow | flow, WRPNTUS2 | kbbl/d | 2010-01-01 to 2026-12-11
erw:eia_petroleum_supply_weekly|eia:WTTNTUS2|flow | flow, WTTNTUS2 | kbbl/d | 2010-01-01 to 2026-12-11
erw:eia_petroleum_supply_weekly|eia:W_EPC0_FPF_R48_MBBLD|production | production, W EPC0 FPF R48 MBBLD | kbbl/d | 2010-01-01 to 2026-12-11
erw:eia_petroleum_supply_weekly|eia:W_EPC0_FPF_SAK_MBBLD|production | production, W EPC0 FPF SAK MBBLD | kbbl/d | 2010-01-01 to 2026-12-11
erw:eia_petroleum_supply_weekly|eia:W_EPC0_SAX_YCUOK_MBBL|stocks | stocks, W EPC0 SAX YCUOK MBBL | kbbl | 2010-01-01 to 2026-12-11
erw:eia_petroleum_supply_weekly|eia:W_EPM0F_IM0_NUS-Z00_MBBLD|flow | flow, W EPM0F IM0 NUS-Z00 MBBLD | kbbl/d | 2010-01-01 to 2026-12-11
erw:eia_petroleum_supply_weekly|eia:W_NA_YUP_R10_PER|utilization | utilization, W NA YUP R10 PER | pct | 2010-06-04 to 2026-12-11
erw:eia_petroleum_supply_weekly|eia:W_NA_YUP_R20_PER|utilization | utilization, W NA YUP R20 PER | pct | 2010-06-04 to 2026-12-11
erw:eia_petroleum_supply_weekly|eia:W_NA_YUP_R30_PER|utilization | utilization, W NA YUP R30 PER | pct | 2010-06-04 to 2026-12-11
erw:eia_petroleum_supply_weekly|eia:W_NA_YUP_R40_PER|utilization | utilization, W NA YUP R40 PER | pct | 2010-06-04 to 2026-12-11
erw:eia_petroleum_supply_weekly|eia:W_NA_YUP_R50_PER|utilization | utilization, W NA YUP R50 PER | pct | 2010-06-04 to 2026-12-11
erw:eia_petroleum_snd_monthly|eia_petroleum_snd:MCREXUS2|exports_per_day | US exports of crude oil, monthly (EIA) | kbbl/d | 2015-01-01 to 2026-09-01
erw:eia_petroleum_stocks_weekly|eia:WCESTUS1|stocks | stocks, WCESTUS1 | kbbl | 1982-08-20 to 2026-12-11
erw:eia_petroleum_stocks_weekly|eia:WCRSTUS1|stocks | stocks, WCRSTUS1 | kbbl | 1982-08-20 to 2026-12-11
erw:eia_petroleum_stocks_weekly|eia:WCSSTUS1|stocks | stocks, WCSSTUS1 | kbbl | 1982-08-20 to 2026-12-11
erw:eia_petroleum_stocks_weekly|eia:WDISTUS1|stocks | stocks, WDISTUS1 | kbbl | 1982-08-20 to 2026-12-11
erw:eia_petroleum_stocks_weekly|eia:WGTSTUS1|stocks | stocks, WGTSTUS1 | kbbl | 1990-01-05 to 2026-12-11
erw:eia_petroleum_stocks_weekly|eia:WKJSTUS1|stocks | stocks, WKJSTUS1 | kbbl | 1982-08-20 to 2026-12-11
erw:eia_petroleum_stocks_weekly|eia:WPRSTUS1|stocks | stocks, WPRSTUS1 | kbbl | 1993-03-05 to 2026-12-11
erw:eia_petroleum_stocks_weekly|eia:WTTSTUS1|stocks | stocks, WTTSTUS1 | kbbl | 1990-01-05 to 2026-12-11
erw:eia_petroleum_trade_weekly|eia:WCREXUS2|flow | flow, WCREXUS2 | kbbl/d | 1991-02-08 to 2026-12-11
erw:eia_petroleum_trade_weekly|eia:WCRIMUS2|flow | flow, WCRIMUS2 | kbbl/d | 1990-01-05 to 2026-12-11
erw:eia_petroleum_trade_weekly|eia:WCRNTUS2|flow | US net imports of crude oil, weekly (EIA) | kbbl/d | 2001-11-09 to 2026-12-11
erw:eia_petroleum_trade_weekly|eia:WRPEXUS2|flow | flow, WRPEXUS2 | kbbl/d | 1991-02-08 to 2026-12-11
erw:eia_petroleum_trade_weekly|eia:WRPIMUS2|flow | flow, WRPIMUS2 | kbbl/d | 1990-01-05 to 2026-12-11
erw:eia_petroleum_trade_weekly|eia:WTTEXUS2|flow | flow, WTTEXUS2 | kbbl/d | 1991-02-08 to 2026-12-11
erw:eia_petroleum_trade_weekly|eia:WTTIMUS2|flow | flow, WTTIMUS2 | kbbl/d | 1991-02-08 to 2026-12-11
erw:eia_retail_fuel_prices|eia:EMD_EPD2D_PTE_NUS_DPG|retail_price | US retail price of highway diesel, weekly (EIA) | USD/gal | 1994-03-21 to 2026-12-21
erw:eia_retail_fuel_prices|eia:EMM_EPM0_PTE_NUS_DPG|retail_price | retail price, EMM EPM0 PTE NUS DPG | USD/gal | 1993-04-05 to 2026-12-21
erw:eia_retail_fuel_prices|eia:EMM_EPMR_PTE_NUS_DPG|retail_price | retail price, EMM EPMR PTE NUS DPG | USD/gal | 1990-08-20 to 2026-12-21
erw:eia_regional_retail_fuel_prices|eia:EMD_EPD2D_PTE_NUS_DPG|retail_price | retail price, EMD EPD2D PTE NUS DPG | USD/gal | 2019-01-07 to 2026-12-21
erw:eia_regional_retail_fuel_prices|eia:EMD_EPD2D_PTE_R10_DPG|retail_price | retail price, EMD EPD2D PTE R10 DPG | USD/gal | 2019-01-07 to 2026-12-21
erw:eia_regional_retail_fuel_prices|eia:EMD_EPD2D_PTE_R1X_DPG|retail_price | retail price, EMD EPD2D PTE R1X DPG | USD/gal | 2019-01-07 to 2026-12-21
erw:eia_regional_retail_fuel_prices|eia:EMD_EPD2D_PTE_R1Y_DPG|retail_price | retail price, EMD EPD2D PTE R1Y DPG | USD/gal | 2019-01-07 to 2026-12-21
erw:eia_regional_retail_fuel_prices|eia:EMD_EPD2D_PTE_R1Z_DPG|retail_price | retail price, EMD EPD2D PTE R1Z DPG | USD/gal | 2019-01-07 to 2026-12-21
erw:eia_regional_retail_fuel_prices|eia:EMD_EPD2D_PTE_R20_DPG|retail_price | retail price, EMD EPD2D PTE R20 DPG | USD/gal | 2019-01-07 to 2026-12-21
erw:eia_regional_retail_fuel_prices|eia:EMD_EPD2D_PTE_R30_DPG|retail_price | retail price, EMD EPD2D PTE R30 DPG | USD/gal | 2019-01-07 to 2026-12-21
erw:eia_regional_retail_fuel_prices|eia:EMD_EPD2D_PTE_R40_DPG|retail_price | retail price, EMD EPD2D PTE R40 DPG | USD/gal | 2019-01-07 to 2026-12-21
erw:eia_regional_retail_fuel_prices|eia:EMD_EPD2D_PTE_R50_DPG|retail_price | retail price, EMD EPD2D PTE R50 DPG | USD/gal | 2019-01-07 to 2026-12-21
erw:eia_regional_retail_fuel_prices|eia:EMD_EPD2D_PTE_R5XCA_DPG|retail_price | retail price, EMD EPD2D PTE R5XCA DPG | USD/gal | 2019-01-07 to 2026-12-21
erw:eia_regional_retail_fuel_prices|eia:EMD_EPD2D_PTE_SCA_DPG|retail_price | retail price, EMD EPD2D PTE SCA DPG | USD/gal | 2019-01-07 to 2026-12-21
erw:eia_regional_retail_fuel_prices|eia:EMM_EPMR_PTE_NUS_DPG|retail_price | retail price, EMM EPMR PTE NUS DPG | USD/gal | 2019-01-07 to 2026-12-21
erw:eia_regional_retail_fuel_prices|eia:EMM_EPMR_PTE_R10_DPG|retail_price | retail price, EMM EPMR PTE R10 DPG | USD/gal | 2019-01-07 to 2026-12-21
erw:eia_regional_retail_fuel_prices|eia:EMM_EPMR_PTE_R1X_DPG|retail_price | retail price, EMM EPMR PTE R1X DPG | USD/gal | 2019-01-07 to 2026-12-21
erw:eia_regional_retail_fuel_prices|eia:EMM_EPMR_PTE_R1Y_DPG|retail_price | retail price, EMM EPMR PTE R1Y DPG | USD/gal | 2019-01-07 to 2026-12-21
erw:eia_regional_retail_fuel_prices|eia:EMM_EPMR_PTE_R1Z_DPG|retail_price | retail price, EMM EPMR PTE R1Z DPG | USD/gal | 2019-01-07 to 2026-12-21
erw:eia_regional_retail_fuel_prices|eia:EMM_EPMR_PTE_R20_DPG|retail_price | retail price, EMM EPMR PTE R20 DPG | USD/gal | 2019-01-07 to 2026-12-21
erw:eia_regional_retail_fuel_prices|eia:EMM_EPMR_PTE_R30_DPG|retail_price | retail price, EMM EPMR PTE R30 DPG | USD/gal | 2019-01-07 to 2026-12-21
erw:eia_regional_retail_fuel_prices|eia:EMM_EPMR_PTE_R40_DPG|retail_price | retail price, EMM EPMR PTE R40 DPG | USD/gal | 2019-01-07 to 2026-12-21
erw:eia_regional_retail_fuel_prices|eia:EMM_EPMR_PTE_R50_DPG|retail_price | retail price, EMM EPMR PTE R50 DPG | USD/gal | 2019-01-07 to 2026-12-21
erw:eia_regional_retail_fuel_prices|eia:EMM_EPMR_PTE_R5XCA_DPG|retail_price | retail price, EMM EPMR PTE R5XCA DPG | USD/gal | 2019-01-07 to 2026-12-21
erw:eia_regional_retail_fuel_prices|eia:EMM_EPMR_PTE_SCA_DPG|retail_price | retail price, EMM EPMR PTE SCA DPG | USD/gal | 2019-01-07 to 2026-12-21
erw:eia_regional_retail_fuel_prices|eia:EMM_EPMR_PTE_SCO_DPG|retail_price | retail price, EMM EPMR PTE SCO DPG | USD/gal | 2019-01-07 to 2026-12-21
erw:eia_regional_retail_fuel_prices|eia:EMM_EPMR_PTE_SFL_DPG|retail_price | retail price, EMM EPMR PTE SFL DPG | USD/gal | 2019-01-07 to 2026-12-21
erw:eia_regional_retail_fuel_prices|eia:EMM_EPMR_PTE_SMA_DPG|retail_price | retail price, EMM EPMR PTE SMA DPG | USD/gal | 2019-01-07 to 2026-12-21
erw:eia_regional_retail_fuel_prices|eia:EMM_EPMR_PTE_SMN_DPG|retail_price | retail price, EMM EPMR PTE SMN DPG | USD/gal | 2019-01-07 to 2026-12-21
erw:eia_regional_retail_fuel_prices|eia:EMM_EPMR_PTE_SNY_DPG|retail_price | retail price, EMM EPMR PTE SNY DPG | USD/gal | 2019-01-07 to 2026-12-21
erw:eia_regional_retail_fuel_prices|eia:EMM_EPMR_PTE_SOH_DPG|retail_price | retail price, EMM EPMR PTE SOH DPG | USD/gal | 2019-01-07 to 2026-12-21
erw:eia_regional_retail_fuel_prices|eia:EMM_EPMR_PTE_STX_DPG|retail_price | retail price, EMM EPMR PTE STX DPG | USD/gal | 2019-01-07 to 2026-12-21
erw:eia_regional_retail_fuel_prices|eia:EMM_EPMR_PTE_SWA_DPG|retail_price | retail price, EMM EPMR PTE SWA DPG | USD/gal | 2019-01-07 to 2026-12-21
erw:eia_regional_retail_fuel_prices|eia:EMM_EPMR_PTE_Y05LA_DPG|retail_price | retail price, EMM EPMR PTE Y05LA DPG | USD/gal | 2019-01-07 to 2026-12-21
erw:eia_regional_retail_fuel_prices|eia:EMM_EPMR_PTE_Y05SF_DPG|retail_price | retail price, EMM EPMR PTE Y05SF DPG | USD/gal | 2019-01-07 to 2026-12-21
erw:eia_regional_retail_fuel_prices|eia:EMM_EPMR_PTE_Y35NY_DPG|retail_price | retail price, EMM EPMR PTE Y35NY DPG | USD/gal | 2019-01-07 to 2026-12-21
erw:eia_regional_retail_fuel_prices|eia:EMM_EPMR_PTE_Y44HO_DPG|retail_price | retail price, EMM EPMR PTE Y44HO DPG | USD/gal | 2019-01-07 to 2026-12-21
erw:eia_regional_retail_fuel_prices|eia:EMM_EPMR_PTE_Y48SE_DPG|retail_price | retail price, EMM EPMR PTE Y48SE DPG | USD/gal | 2019-01-07 to 2026-12-21
erw:eia_regional_retail_fuel_prices|eia:EMM_EPMR_PTE_YBOS_DPG|retail_price | retail price, EMM EPMR PTE YBOS DPG | USD/gal | 2019-01-07 to 2026-12-21
erw:eia_regional_retail_fuel_prices|eia:EMM_EPMR_PTE_YCLE_DPG|retail_price | retail price, EMM EPMR PTE YCLE DPG | USD/gal | 2019-01-07 to 2026-12-21
erw:eia_regional_retail_fuel_prices|eia:EMM_EPMR_PTE_YDEN_DPG|retail_price | retail price, EMM EPMR PTE YDEN DPG | USD/gal | 2019-01-07 to 2026-12-21
erw:eia_regional_retail_fuel_prices|eia:EMM_EPMR_PTE_YMIA_DPG|retail_price | retail price, EMM EPMR PTE YMIA DPG | USD/gal | 2019-01-07 to 2026-12-21
erw:eia_regional_retail_fuel_prices|eia:EMM_EPMR_PTE_YORD_DPG|retail_price | retail price, EMM EPMR PTE YORD DPG | USD/gal | 2019-01-07 to 2026-12-21

Other series of the warehouse near the niche's words:
erw:afdc_station_counts_annual|afdc_st:US|stations_renewable_diesel | stations renewable diesel, United States | count | 2014-01-01 to 2025-01-01
erw:afdc_vehicle_registrations_annual|afdc_reg:US|registrations_diesel | registrations diesel, United States | count | 2016-01-01 to 2025-01-01
erw:census_wood_pellet_exports_monthly|census_wood_pellets:4120|export_quantity | wood pellets exported from the US to the United Kingdom in the month, customs record (US Census Bureau) | t | 2023-01-01 to 2026-10-01
erw:eia_biofuels_supply_monthly|eia_biofuels_supply:M_EPOORDO_IM0_NUS-Z00_MBBL|imports | US imports of renewable diesel in the month (EIA) | kbbl | 2012-04-01 to 2026-03-01
erw:eia_gas_trade_monthly|eia:N9133US2|export_volume | US LNG exports in the month, all terminals (EIA) | MMcf | 2015-01-01 to 2026-09-01
erw:eia_wood_pellets_monthly|eia_wood_pellets:export:US|export_price | price of US wood pellet exports in the month (EIA) | USD/short_ton | 2016-01-01 to 2026-09-01
erw:eia_wood_pellets_monthly|eia_wood_pellets:export:US|export_quantity | wood pellets US manufacturers sold for export in the month (EIA) | short_ton | 2016-01-01 to 2026-09-01
erw:eia_biofuels_supply_monthly|eia_biofuels_supply:M_EPOORDO_YNP_NUS_MBBL|biofuels_plant_net_production | renewable diesel made at US biofuels plants in the month (EIA) | kbbl | 2021-01-01 to 2026-09-01
erw:epa_rin_prices_weekly|epa_rin:d4|price_weekly_avg | average price of a biomass-based diesel (D4) fuel credit, by week (EPA) | USD | 2010-07-05 to 2026-11-23
erw:eia_primary_energy_monthly|eia:TEEXBUS|exports | exports, TEEXBUS | TBtu | 1973-01-01 to 2026-08-01
erw:epa_rfs_rins_monthly|epa_rfs:d4|rins_generated | Biomass-based diesel (D4) credits generated under the Renewable Fuel Standard in the month, imports included (EPA) | count | 2010-07-01 to 2026-11-01
erw:eia_gas_trade_monthly|eia:N9132CN2|export_volume | export volume, N9132CN2 | MMcf | 2015-01-01 to 2026-09-01
erw:eia_gas_trade_monthly|eia:N9132MX2|export_volume | export volume, N9132MX2 | MMcf | 2015-01-01 to 2026-09-01
erw:eia_gas_trade_monthly|eia:NGM_EPG0_ENG_YSPL-Z00_MMCF|export_volume | export volume, NGM EPG0 ENG YSPL-Z00 MMCF | MMcf | 2016-02-01 to 2026-09-01
erw:eia_lng_exports_monthly|eia:NGM_EPG0_ENG_YSPL-Z00_MMCF|export_volume | LNG exports from Sabine Pass, LA (Cheniere's terminal) in the month (EIA, point of exit) | MMcf | 2016-02-01 to 2026-09-01
erw:eia_gas_trade_monthly|eia:NGM_EPG0_ENG_YFLF-Z00_MMCF|export_volume | export volume, NGM EPG0 ENG YFLF-Z00 MMCF | MMcf | 2017-02-01 to 2026-09-01
erw:eia_gas_trade_monthly|eia:NGM_EPG0_ENG_YLRD-Z00_MMCF|export_volume | export volume, NGM EPG0 ENG YLRD-Z00 MMCF | MMcf | 2015-10-01 to 2024-11-01
erw:eia_gas_trade_monthly|eia:NGM_EPG0_ENG_YCPT-Z00_MMCF|export_volume | export volume, NGM EPG0 ENG YCPT-Z00 MMCF | MMcf | 2018-03-01 to 2026-09-01
erw:eia_lng_exports_monthly|eia:NGM_EPG0_ENG_YCPT-Z00_MMCF|export_volume | LNG exports from Cove Point, MD in the month (EIA, point of exit) | MMcf | 2018-03-01 to 2026-09-01
erw:eia_gas_trade_monthly|eia:NGM_EPG0_ENG_YCRP-Z00_MMCF|export_volume | export volume, NGM EPG0 ENG YCRP-Z00 MMCF | MMcf | 2018-12-01 to 2026-09-01
erw:eia_lng_exports_monthly|eia:NGM_EPG0_ENG_YCRP-Z00_MMCF|export_volume | LNG exports from Corpus Christi, TX (Cheniere's terminal) in the month (EIA, point of exit) | MMcf | 2018-12-01 to 2026-09-01
erw:eia_lng_exports_monthly|eia:NGM_EPG0_PNG_YSPL-Z00_DMCF|export_price | price of LNG exported from Sabine Pass, LA (Cheniere's terminal) in the month (EIA, point of exit) | USD/Mcf | 2016-02-01 to 2026-09-01
erw:eia_gas_trade_monthly|eia:NGM_EPG0_ENG_YCAM-Z00_MMCF|export_volume | export volume, NGM EPG0 ENG YCAM-Z00 MMCF | MMcf | 2019-05-01 to 2026-09-01
erw:eia_lng_exports_monthly|eia:NGM_EPG0_ENG_YCAM-Z00_MMCF|export_volume | LNG exports from Cameron, LA in the month (EIA, point of exit) | MMcf | 2019-05-01 to 2026-09-01
erw:eia_lng_exports_monthly|eia:NGM_EPG0_ENG_YFPT-Z00_MMCF|export_volume | LNG exports from Freeport, TX in the month (EIA, point of exit) | MMcf | 2013-11-01 to 2026-09-01
erw:eia_gas_trade_monthly|eia:NGM_EPG0_ENG_YFPT-Z00_MMCF|export_volume | export volume, NGM EPG0 ENG YFPT-Z00 MMCF | MMcf | 2015-01-01 to 2026-09-01
erw:eia_gas_trade_monthly|eia:NGM_EPG0_ENG_YELBA-Z00_MMCF|export_volume | export volume, NGM EPG0 ENG YELBA-Z00 MMCF | MMcf | 2019-12-01 to 2026-09-01
erw:eia_lng_exports_monthly|eia:NGM_EPG0_ENG_YELBA-Z00_MMCF|export_volume | LNG exports from Elba Island, GA in the month (EIA, point of exit) | MMcf | 2019-12-01 to 2026-09-01
erw:eia_gas_trade_monthly|eia:NGM_EPG0_ENG_YNOGS-Z00_MMCF|export_volume | export volume, NGM EPG0 ENG YNOGS-Z00 MMCF | MMcf | 2015-01-01 to 2022-08-01
erw:eia_lng_exports_monthly|eia:NGM_EPG0_PNG_YCPT-Z00_DMCF|export_price | price of LNG exported from Cove Point, MD in the month (EIA, point of exit) | USD/Mcf | 2018-03-01 to 2026-09-01
erw:eia_gas_trade_monthly|eia:NGM_EPG0_ENG_YOTAY-Z00_MMCF|export_volume | export volume, NGM EPG0 ENG YOTAY-Z00 MMCF | MMcf | 2015-01-01 to 2021-05-01
eia:generation:GEO | US net generation, geothermal, all sectors | thousand MWh | annual
eia:generation:SUN | US net generation, solar, all sectors | thousand MWh | annual
eia:generation:WND | US net generation, wind, all sectors | thousand MWh | annual
eia:generation:NUC | US net generation, nuclear, all sectors | thousand MWh | annual
eia:generation:NG | US net generation, natural gas, all sectors | thousand MWh | annual
eia:generation:COL | US net generation, coal, all sectors | thousand MWh | annual
eia:generation:HYC | US net generation, conventional hydroelectric, all sectors | thousand MWh | annual
eia:generation:ALL | US net generation, all fuels, all sectors | thousand MWh | annual
eia:N9010US2 | US natural gas gross withdrawals | million cubic feet | annual
eia:N9040US2 | US natural gas vented and flared | million cubic feet | annual
eia:N9050US2 | US natural gas marketed production | million cubic feet | annual
eia:MCRFPUS2 | US field production of crude oil | thousand barrels per day | annual
eia:N9140US2 | US natural gas total consumption | million cubic feet | annual
eia:mer:GETCBUS | Geothermal energy consumption, US | trillion Btu | annual
eia:mer:SOTCBUS | Solar energy consumption, US | trillion Btu | annual
eia:mer:WYTCBUS | Wind energy consumption, US | trillion Btu | annual
eia:mer:REPRBUS | Total renewable energy production, US | trillion Btu | annual
eia:mer:TETCBUS | Total primary energy consumption, US | trillion Btu | annual
eia:retail-price:IND | US average retail price of electricity, industrial | cents per kWh | annual
eia:retail-sales:COM | US retail sales of electricity, commercial sector | million kWh | annual

What the tables hold:
eia_petroleum_exports_by_destination: EIA, U.S. exports of crude oil and of petroleum products by country of destination, a month. entity eia_petroleum_exports:<EIA destination code>:<product: EPC0 crude oil, EPP0 total petroleum products, EPD0 distillate fuel oil, EPM0F finished motor gasoline, EPJK kerosene-type jet fuel, EPLLPA propane, EPPR residual fuel oil, EPLLEA ethane, EPPC petroleum coke>; variables exports (kbbl) and exports_per_day (kbbl/d); the products are part of EPP0's total, a sum leaves EPP0 out; ts_utc the month's first day; freq P1M; geo US (the exporter); node the destination and product as EIA names them.
eia_petroleum_supply_weekly: EIA weekly petroleum stocks, crude production, refinery utilization and inputs, and trade, from 2010 (Weekly Petroleum Status Report). freq P1W; ts_utc is EIA's date at 00:00:00Z (a weekly value's is the date the report week ends, a monthly value's the first day of the month). node is EIA's name of the series. Variables: crude_input, flow, production, stocks, utilization. Units per row.
eia_petroleum_snd_monthly: EIA, petroleum supply and disposition, crude oil and the main products, the U.S. and the five PADDs, a month. entity eia_petroleum_snd:<series>; variable the process as a word, with _per_day for kbbl/d; unit kbbl (the month) or kbbl/d; ts_utc the month's first day; freq P1M; node EIA's series name. Products: EP00, EPC0, EPM0F, EPD0, EPJK, EPLLPA, EPPR, EPOOXE, EPPK, EPPV, EPPA, EPPC, EPPL, EPL2, EPLLEA, EPLLBAN, EPLLBAI, EPPU, EPOORDB, EPOORDO, EPL0, EPOL, EPLLNG, EPP2, EPOO, EPOOR, EPOBG, EPOBGC0, EPM0C, EPDXL0, EPOORXFE, EPOBGR0, EPPCM, EPD00H, EPDM10, EPPM, EPPP0, EPLOLE, EPPW, EPLLPY, EPOOXXFE, EPPPO, EPLLBYN, EPLLCS, 
eia_petroleum_stocks_weekly: EIA US crude oil and petroleum product ending stocks, weekly. freq P1W: ts_utc is the date EIA reports at 00:00:00Z (weekly: week-ending date; monthly: first of the month).
eia_petroleum_trade_weekly: EIA US crude oil and petroleum product imports and exports, weekly. freq P1W: ts_utc is the date EIA reports at 00:00:00Z (weekly: week-ending date; monthly: first of the month).
eia_retail_fuel_prices: EIA US retail gasoline and diesel prices, weekly. freq P1W: ts_utc is the date EIA reports at 00:00:00Z (weekly: week-ending date; monthly: first of the month).
eia_regional_retail_fuel_prices: EIA's weekly retail prices of regular gasoline and No. 2 diesel, by region, state and city, from 2019. freq P1W; ts_utc is EIA's date at 00:00:00Z (a weekly value's is EIA's survey Monday, a monthly value's the first day of the month). node is EIA's area or stream name. Variables: retail_price. Units per row.

## Schema of the answer

```json
{
 "type": "object",
 "properties": {
  "question": {
   "type": "string"
  },
  "names": {
   "type": "array",
   "items": {
    "type": "string"
   }
  },
  "definition": {
   "type": "string"
  },
  "out_of_scope": {
   "type": "array",
   "items": {
    "type": "string"
   }
  },
  "parts": {
   "type": "array",
   "items": {
    "type": "object",
    "properties": {
     "name": {
      "type": "string"
     },
     "who": {
      "type": "string"
     }
    },
    "required": [
     "name",
     "who"
    ],
    "additionalProperties": false
   }
  },
  "series": {
   "type": "array",
   "items": {
    "type": "object",
    "properties": {
     "id": {
      "type": "string"
     },
     "title": {
      "type": "string"
     },
     "measure": {
      "type": "string"
     },
     "what": {
      "type": "string"
     }
    },
    "required": [
     "id",
     "title",
     "measure",
     "what"
    ],
    "additionalProperties": false
   }
  },
  "near": {
   "type": "array",
   "items": {
    "type": "object",
    "properties": {
     "id": {
      "type": "string"
     },
     "what": {
      "type": "string"
     }
    },
    "required": [
     "id",
     "what"
    ],
    "additionalProperties": false
   }
  },
  "companies_to_find": {
   "type": "array",
   "items": {
    "type": "string"
   }
  },
  "events_to_find": {
   "type": "array",
   "items": {
    "type": "string"
   }
  },
  "where_to_look": {
   "type": "array",
   "items": {
    "type": "string"
   }
  }
 },
 "required": [
  "question",
  "names",
  "definition",
  "out_of_scope",
  "parts",
  "series",
  "near",
  "companies_to_find",
  "events_to_find",
  "where_to_look"
 ],
 "additionalProperties": false
}
```
