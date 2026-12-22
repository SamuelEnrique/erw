# frame the niche

You stand in for the model. Read the system text, then the message; answer with one JSON object in the schema at the end, as `02_frame-the-niche.json` beside this file.

## System text

You frame one niche of the energy system for an investor's market report, before anything is written about it. Write: question, the one question of supply, demand, price or buildout an investor in this niche asks first, in one plain sentence that a series can answer; names, two to five other names a person would type for this niche; definition, one sentence; out_of_scope, the neighbouring subjects a report leaves out; parts, three to six parts of the niche's chain, each with who works in it (the kinds of companies); series, from the list given and by its exact id, the series that measure the question itself, the best first, each with its title as a chart shows it (what is measured, where, and the publisher in brackets; no code, no figure), the measure it gives (two series of one measure have the same words there) and what it counts in plain words. A series listed by a code alone is looked up on its publisher's own page before it is named: never guess what a code counts; near, series that only bear on it. A series that counts something wider than the niche (a whole fleet, all fuels) or another subject is near, never series. When nothing in the list measures the question, series is empty: say so rather than stretch one. companies_to_find: the companies a principal would expect to see, private and venture-backed ones among them; events_to_find: what happened in the last twelve months that a principal would open the report for; where_to_look: the agencies, regulators and newsrooms whose own pages hold them. No series about batteries or storage.

## Message

Today is 2026-12-21. Niche: Renewable diesel and biodiesel made in the US. Geography: United States.

The series of the tables chosen (id | title | unit | span):
erw:epa_rfs_rins_monthly|epa_rfs:d3|batch_volume | batch volume, d3 | gal | 2012-04-01 to 2026-09-01
erw:epa_rfs_rins_monthly|epa_rfs:d3|rins_generated | cellulosic biofuel (D3) RINs generated in the month, United States (EPA) | count | 2012-04-01 to 2026-09-01
erw:epa_rfs_rins_monthly|epa_rfs:d4|batch_volume | batch volume, d4 | gal | 2010-07-01 to 2026-09-01
erw:epa_rfs_rins_monthly|epa_rfs:d4|rins_generated | rins generated, d4 | count | 2010-07-01 to 2026-09-01
erw:epa_rfs_rins_monthly|epa_rfs:d5|batch_volume | batch volume, d5 | gal | 2010-07-01 to 2026-09-01
erw:epa_rfs_rins_monthly|epa_rfs:d5|rins_generated | rins generated, d5 | count | 2010-07-01 to 2026-09-01
erw:epa_rfs_rins_monthly|epa_rfs:d6|batch_volume | batch volume, d6 | gal | 2010-07-01 to 2026-09-01
erw:epa_rfs_rins_monthly|epa_rfs:d6|rins_generated | rins generated, d6 | count | 2010-07-01 to 2026-09-01
erw:epa_rfs_rins_monthly|epa_rfs:d7|batch_volume | batch volume, d7 | gal | 2012-11-01 to 2026-01-01
erw:epa_rfs_rins_monthly|epa_rfs:d7|rins_generated | rins generated, d7 | count | 2012-11-01 to 2026-01-01
erw:epa_rfs_fuel_annual|epa_rfs:d3:190|batch_volume | batch volume, d3, 190 | gal | 2014-01-01 to 2025-01-01
erw:epa_rfs_fuel_annual|epa_rfs:d3:190|rins_generated | rins generated, d3, 190 | count | 2014-01-01 to 2025-01-01
erw:epa_rfs_fuel_annual|epa_rfs:d3:200|batch_volume | batch volume, d3, 200 | gal | 2014-01-01 to 2024-01-01
erw:epa_rfs_fuel_annual|epa_rfs:d3:200|rins_generated | rins generated, d3, 200 | count | 2014-01-01 to 2024-01-01
erw:epa_rfs_fuel_annual|epa_rfs:d3:60|batch_volume | batch volume, d3, 60 | gal | 2012-01-01 to 2026-01-01
erw:epa_rfs_fuel_annual|epa_rfs:d3:60|rins_generated | rins generated, d3, 60 | count | 2012-01-01 to 2026-01-01
erw:epa_rfs_fuel_annual|epa_rfs:d4:141|batch_volume | batch volume, d4, 141 | gal | 2016-01-01 to 2026-01-01
erw:epa_rfs_fuel_annual|epa_rfs:d4:141|rins_generated | rins generated, d4, 141 | count | 2016-01-01 to 2026-01-01
erw:epa_rfs_fuel_annual|epa_rfs:d4:20|batch_volume | batch volume, d4, 20 | gal | 2010-01-01 to 2026-01-01
erw:epa_rfs_fuel_annual|epa_rfs:d4:20|rins_generated | rins generated, d4, 20 | count | 2010-01-01 to 2026-01-01
erw:epa_rfs_fuel_annual|epa_rfs:d4:40|batch_volume | batch volume, d4, 40 | gal | 2010-01-01 to 2026-01-01
erw:epa_rfs_fuel_annual|epa_rfs:d4:40|rins_generated | rins generated, d4, 40 | count | 2010-01-01 to 2026-01-01
erw:epa_rfs_fuel_annual|epa_rfs:d4:41|batch_volume | batch volume, d4, 41 | gal | 2010-01-01 to 2025-01-01
erw:epa_rfs_fuel_annual|epa_rfs:d4:41|rins_generated | rins generated, d4, 41 | count | 2010-01-01 to 2025-01-01
erw:epa_rfs_fuel_annual|epa_rfs:d5:10|batch_volume | batch volume, d5, 10 | gal | 2010-01-01 to 2026-01-01
erw:epa_rfs_fuel_annual|epa_rfs:d5:10|rins_generated | rins generated, d5, 10 | count | 2010-01-01 to 2026-01-01
erw:epa_rfs_fuel_annual|epa_rfs:d5:130|batch_volume | batch volume, d5, 130 | gal | 2013-01-01 to 2026-01-01
erw:epa_rfs_fuel_annual|epa_rfs:d5:130|rins_generated | rins generated, d5, 130 | count | 2013-01-01 to 2026-01-01
erw:epa_rfs_fuel_annual|epa_rfs:d5:132|batch_volume | batch volume, d5, 132 | gal | 2019-01-01 to 2026-01-01
erw:epa_rfs_fuel_annual|epa_rfs:d5:132|rins_generated | rins generated, d5, 132 | count | 2019-01-01 to 2026-01-01
erw:epa_rfs_fuel_annual|epa_rfs:d5:150|batch_volume | batch volume, d5, 150 | gal | 2010-01-01 to 2026-01-01
erw:epa_rfs_fuel_annual|epa_rfs:d5:150|rins_generated | rins generated, d5, 150 | count | 2010-01-01 to 2026-01-01
erw:epa_rfs_fuel_annual|epa_rfs:d5:160|batch_volume | batch volume, d5, 160 | gal | 2018-01-01 to 2026-01-01
erw:epa_rfs_fuel_annual|epa_rfs:d5:160|rins_generated | rins generated, d5, 160 | count | 2018-01-01 to 2026-01-01
erw:epa_rfs_fuel_annual|epa_rfs:d5:190|batch_volume | batch volume, d5, 190 | gal | 2014-01-01 to 2025-01-01
erw:epa_rfs_fuel_annual|epa_rfs:d5:190|rins_generated | rins generated, d5, 190 | count | 2014-01-01 to 2025-01-01
erw:epa_rfs_fuel_annual|epa_rfs:d5:40|batch_volume | batch volume, d5, 40 | gal | 2010-01-01 to 2026-01-01
erw:epa_rfs_fuel_annual|epa_rfs:d5:40|rins_generated | rins generated, d5, 40 | count | 2010-01-01 to 2026-01-01
erw:epa_rfs_fuel_annual|epa_rfs:d6:10|batch_volume | batch volume, d6, 10 | gal | 2010-01-01 to 2026-01-01
erw:epa_rfs_fuel_annual|epa_rfs:d6:10|rins_generated | rins generated, d6, 10 | count | 2010-01-01 to 2026-01-01
erw:epa_rfs_fuel_annual|epa_rfs:d6:20|batch_volume | batch volume, d6, 20 | gal | 2010-01-01 to 2025-01-01
erw:epa_rfs_fuel_annual|epa_rfs:d6:20|rins_generated | rins generated, d6, 20 | count | 2010-01-01 to 2025-01-01
erw:epa_rfs_fuel_annual|epa_rfs:d6:40|batch_volume | batch volume, d6, 40 | gal | 2013-01-01 to 2024-01-01
erw:epa_rfs_fuel_annual|epa_rfs:d6:40|rins_generated | rins generated, d6, 40 | count | 2013-01-01 to 2024-01-01
erw:epa_rfs_fuel_annual|epa_rfs:d7:100|batch_volume | batch volume, d7, 100 | gal | 2014-01-01 to 2026-01-01
erw:epa_rfs_fuel_annual|epa_rfs:d7:100|rins_generated | rins generated, d7, 100 | count | 2014-01-01 to 2026-01-01
erw:carb_lcfs_credit_prices|carb:lcfs_credit|credit_price_type1_weekly_avg | credit price type1 weekly avg, lcfs credit | USD/tCO2 | 2019-10-21 to 2026-12-07
erw:carb_lcfs_credit_prices|carb:lcfs_credit|credit_price_weekly_avg | California's Low Carbon Fuel Standard credit price, the week's volume-weighted average of credit transfers (CARB) | USD/tCO2 | 2019-01-07 to 2026-12-07
erw:carb_lcfs_credit_prices|carb:lcfs_credit|credit_volume | credit volume, lcfs credit | tCO2 | 2019-10-21 to 2026-12-07
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXE_YOP_NUS_1|oxygenate_plant_production | oxygenate plant production, M EPOOXE YOP NUS 1 | kbbl | 1981-01-01 to 2026-07-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXE_YOP_NUS_2|oxygenate_plant_production_per_day | oxygenate plant production per day, M EPOOXE YOP NUS 2 | kbbl/d | 1981-01-01 to 2026-07-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXE_YOP_R10_1|oxygenate_plant_production | oxygenate plant production, M EPOOXE YOP R10 1 | kbbl | 2004-01-01 to 2026-07-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXE_YOP_R10_2|oxygenate_plant_production_per_day | oxygenate plant production per day, M EPOOXE YOP R10 2 | kbbl/d | 2004-01-01 to 2026-07-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXE_YOP_R20_1|oxygenate_plant_production | oxygenate plant production, M EPOOXE YOP R20 1 | kbbl | 2004-01-01 to 2026-07-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXE_YOP_R20_2|oxygenate_plant_production_per_day | oxygenate plant production per day, M EPOOXE YOP R20 2 | kbbl/d | 2004-01-01 to 2026-07-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXE_YOP_R30_1|oxygenate_plant_production | oxygenate plant production, M EPOOXE YOP R30 1 | kbbl | 2004-01-01 to 2026-07-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXE_YOP_R30_2|oxygenate_plant_production_per_day | oxygenate plant production per day, M EPOOXE YOP R30 2 | kbbl/d | 2004-01-01 to 2026-07-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXE_YOP_R40_1|oxygenate_plant_production | oxygenate plant production, M EPOOXE YOP R40 1 | kbbl | 2004-01-01 to 2026-07-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXE_YOP_R40_2|oxygenate_plant_production_per_day | oxygenate plant production per day, M EPOOXE YOP R40 2 | kbbl/d | 2004-01-01 to 2026-07-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXE_YOP_R50_1|oxygenate_plant_production | oxygenate plant production, M EPOOXE YOP R50 1 | kbbl | 2004-01-01 to 2026-07-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXE_YOP_R50_2|oxygenate_plant_production_per_day | oxygenate plant production per day, M EPOOXE YOP R50 2 | kbbl/d | 2004-01-01 to 2026-07-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXO_YNP_NUS_MBBL|biofuels_plant_net_production | biofuels plant net production, M EPOOXO YNP NUS MBBL | kbbl | 2010-01-01 to 2025-12-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXO_YNP_NUS_MBBLD|biofuels_plant_net_production_per_day | biofuels plant net production per day, M EPOOXO YNP NUS MBBLD | kbbl/d | 2010-01-01 to 2025-12-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXO_YNP_R20_MBBL|biofuels_plant_net_production | biofuels plant net production, M EPOOXO YNP R20 MBBL | kbbl | 2016-05-01 to 2017-10-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXO_YNP_R20_MBBLD|biofuels_plant_net_production_per_day | biofuels plant net production per day, M EPOOXO YNP R20 MBBLD | kbbl/d | 2016-05-01 to 2017-10-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXO_YNP_R30_MBBL|biofuels_plant_net_production | biofuels plant net production, M EPOOXO YNP R30 MBBL | kbbl | 2010-01-01 to 2025-12-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXO_YNP_R30_MBBLD|biofuels_plant_net_production_per_day | biofuels plant net production per day, M EPOOXO YNP R30 MBBLD | kbbl/d | 2010-01-01 to 2025-12-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXT_YOP_NUS_1|oxygenate_plant_production | oxygenate plant production, M EPOOXT YOP NUS 1 | kbbl | 2005-01-01 to 2025-12-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXT_YOP_NUS_2|oxygenate_plant_production_per_day | oxygenate plant production per day, M EPOOXT YOP NUS 2 | kbbl/d | 2005-01-01 to 2025-12-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXT_YOP_R10_1|oxygenate_plant_production | oxygenate plant production, M EPOOXT YOP R10 1 | kbbl | 2005-01-01 to 2006-04-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXT_YOP_R10_2|oxygenate_plant_production_per_day | oxygenate plant production per day, M EPOOXT YOP R10 2 | kbbl/d | 2005-01-01 to 2006-04-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXT_YOP_R30_1|oxygenate_plant_production | oxygenate plant production, M EPOOXT YOP R30 1 | kbbl | 2005-01-01 to 2025-12-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXT_YOP_R30_2|oxygenate_plant_production_per_day | oxygenate plant production per day, M EPOOXT YOP R30 2 | kbbl/d | 2005-01-01 to 2025-12-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXXFE_YOP_NUS_MBBL|oxygenate_plant_production | oxygenate plant production, M EPOOXXFE YOP NUS MBBL | kbbl | 2010-01-01 to 2026-07-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXXFE_YOP_NUS_MBBLD|oxygenate_plant_production_per_day | oxygenate plant production per day, M EPOOXXFE YOP NUS MBBLD | kbbl/d | 2010-01-01 to 2026-07-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXXFE_YOP_R20_MBBL|oxygenate_plant_production | oxygenate plant production, M EPOOXXFE YOP R20 MBBL | kbbl | 2016-05-01 to 2017-10-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXXFE_YOP_R20_MBBLD|oxygenate_plant_production_per_day | oxygenate plant production per day, M EPOOXXFE YOP R20 MBBLD | kbbl/d | 2016-05-01 to 2017-10-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXXFE_YOP_R30_MBBL|oxygenate_plant_production | oxygenate plant production, M EPOOXXFE YOP R30 MBBL | kbbl | 2010-01-01 to 2026-07-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXXFE_YOP_R30_MBBLD|oxygenate_plant_production_per_day | oxygenate plant production per day, M EPOOXXFE YOP R30 MBBLD | kbbl/d | 2010-01-01 to 2026-07-01
erw:eia_petroleum_stocks_weekly|eia:WCESTUS1|stocks | stocks, WCESTUS1 | kbbl | 1982-08-20 to 2026-12-11
erw:eia_petroleum_stocks_weekly|eia:WCRSTUS1|stocks | stocks, WCRSTUS1 | kbbl | 1982-08-20 to 2026-12-11
erw:eia_petroleum_stocks_weekly|eia:WCSSTUS1|stocks | stocks, WCSSTUS1 | kbbl | 1982-08-20 to 2026-12-11
erw:eia_petroleum_stocks_weekly|eia:WDISTUS1|stocks | stocks, WDISTUS1 | kbbl | 1982-08-20 to 2026-12-11
erw:eia_petroleum_stocks_weekly|eia:WGTSTUS1|stocks | stocks, WGTSTUS1 | kbbl | 1990-01-05 to 2026-12-11
erw:eia_petroleum_stocks_weekly|eia:WKJSTUS1|stocks | stocks, WKJSTUS1 | kbbl | 1982-08-20 to 2026-12-11
erw:eia_petroleum_stocks_weekly|eia:WPRSTUS1|stocks | stocks, WPRSTUS1 | kbbl | 1993-03-05 to 2026-12-11
erw:eia_petroleum_stocks_weekly|eia:WTTSTUS1|stocks | stocks, WTTSTUS1 | kbbl | 1990-01-05 to 2026-12-11
erw:eia_petroleum_supply_weekly|eia:WCESTUS1|stocks | stocks, WCESTUS1 | kbbl | 2010-01-01 to 2026-11-27
erw:eia_petroleum_supply_weekly|eia:WCREXUS2|flow | flow, WCREXUS2 | kbbl/d | 2010-01-01 to 2026-11-27
erw:eia_petroleum_supply_weekly|eia:WCRFPUS2|production | production, WCRFPUS2 | kbbl/d | 2010-01-01 to 2026-11-27
erw:eia_petroleum_supply_weekly|eia:WCRIMUS2|flow | flow, WCRIMUS2 | kbbl/d | 2010-01-01 to 2026-11-27
erw:eia_petroleum_supply_weekly|eia:WCRNTUS2|flow | flow, WCRNTUS2 | kbbl/d | 2010-01-01 to 2026-11-27
erw:eia_petroleum_supply_weekly|eia:WCRRIP12|crude_input | crude input, WCRRIP12 | kbbl/d | 2010-01-01 to 2026-11-27
erw:eia_petroleum_supply_weekly|eia:WCRRIP22|crude_input | crude input, WCRRIP22 | kbbl/d | 2010-01-01 to 2026-11-27
erw:eia_petroleum_supply_weekly|eia:WCRRIP32|crude_input | crude input, WCRRIP32 | kbbl/d | 2010-01-01 to 2026-11-27
erw:eia_petroleum_supply_weekly|eia:WCRRIP42|crude_input | crude input, WCRRIP42 | kbbl/d | 2010-01-01 to 2026-11-27
erw:eia_petroleum_supply_weekly|eia:WCRRIP52|crude_input | crude input, WCRRIP52 | kbbl/d | 2010-01-01 to 2026-11-27
erw:eia_petroleum_supply_weekly|eia:WCRRIUS2|crude_input | crude input, WCRRIUS2 | kbbl/d | 2010-01-01 to 2026-11-27
erw:eia_petroleum_supply_weekly|eia:WCSSTUS1|stocks | stocks, WCSSTUS1 | kbbl | 2010-01-01 to 2026-11-27
erw:eia_petroleum_supply_weekly|eia:WDIEXUS2|flow | flow, WDIEXUS2 | kbbl/d | 2010-06-04 to 2026-11-27
erw:eia_petroleum_supply_weekly|eia:WDIIMUS2|flow | flow, WDIIMUS2 | kbbl/d | 2010-01-01 to 2026-11-27
erw:eia_petroleum_supply_weekly|eia:WDISTUS1|stocks | stocks, WDISTUS1 | kbbl | 2010-01-01 to 2026-11-27
erw:eia_petroleum_supply_weekly|eia:WGTSTUS1|stocks | stocks, WGTSTUS1 | kbbl | 2010-01-01 to 2026-11-27
erw:eia_petroleum_supply_weekly|eia:WPULEUS3|utilization | utilization, WPULEUS3 | pct | 2010-01-01 to 2026-11-27
erw:eia_petroleum_supply_weekly|eia:WRPEXUS2|flow | flow, WRPEXUS2 | kbbl/d | 2010-01-01 to 2026-11-27
erw:eia_petroleum_supply_weekly|eia:WRPIMUS2|flow | flow, WRPIMUS2 | kbbl/d | 2010-01-01 to 2026-11-27
erw:eia_petroleum_supply_weekly|eia:WRPNTUS2|flow | flow, WRPNTUS2 | kbbl/d | 2010-01-01 to 2026-11-27
erw:eia_petroleum_supply_weekly|eia:WTTNTUS2|flow | flow, WTTNTUS2 | kbbl/d | 2010-01-01 to 2026-11-27
erw:eia_petroleum_supply_weekly|eia:W_EPC0_FPF_R48_MBBLD|production | production, W EPC0 FPF R48 MBBLD | kbbl/d | 2010-01-01 to 2026-11-27
erw:eia_petroleum_supply_weekly|eia:W_EPC0_FPF_SAK_MBBLD|production | production, W EPC0 FPF SAK MBBLD | kbbl/d | 2010-01-01 to 2026-11-27
erw:eia_petroleum_supply_weekly|eia:W_EPC0_SAX_YCUOK_MBBL|stocks | stocks, W EPC0 SAX YCUOK MBBL | kbbl | 2010-01-01 to 2026-11-27
erw:eia_petroleum_supply_weekly|eia:W_EPM0F_IM0_NUS-Z00_MBBLD|flow | flow, W EPM0F IM0 NUS-Z00 MBBLD | kbbl/d | 2010-01-01 to 2026-11-27
erw:eia_petroleum_supply_weekly|eia:W_NA_YUP_R10_PER|utilization | utilization, W NA YUP R10 PER | pct | 2010-06-04 to 2026-11-27
erw:eia_petroleum_supply_weekly|eia:W_NA_YUP_R20_PER|utilization | utilization, W NA YUP R20 PER | pct | 2010-06-04 to 2026-11-27
erw:eia_petroleum_supply_weekly|eia:W_NA_YUP_R30_PER|utilization | utilization, W NA YUP R30 PER | pct | 2010-06-04 to 2026-11-27
erw:eia_petroleum_supply_weekly|eia:W_NA_YUP_R40_PER|utilization | utilization, W NA YUP R40 PER | pct | 2010-06-04 to 2026-11-27
erw:eia_petroleum_supply_weekly|eia:W_NA_YUP_R50_PER|utilization | utilization, W NA YUP R50 PER | pct | 2010-06-04 to 2026-11-27
erw:eia_retail_fuel_prices|eia:EMD_EPD2D_PTE_NUS_DPG|retail_price | retail price, EMD EPD2D PTE NUS DPG | USD/gal | 1994-03-21 to 2026-12-14
erw:eia_retail_fuel_prices|eia:EMM_EPM0_PTE_NUS_DPG|retail_price | retail price, EMM EPM0 PTE NUS DPG | USD/gal | 1993-04-05 to 2026-12-14
erw:eia_retail_fuel_prices|eia:EMM_EPMR_PTE_NUS_DPG|retail_price | retail price, EMM EPMR PTE NUS DPG | USD/gal | 1990-08-20 to 2026-12-14
erw:eia_petroleum_trade_weekly|eia:WCREXUS2|flow | flow, WCREXUS2 | kbbl/d | 1991-02-08 to 2026-12-11
erw:eia_petroleum_trade_weekly|eia:WCRIMUS2|flow | flow, WCRIMUS2 | kbbl/d | 1990-01-05 to 2026-12-11
erw:eia_petroleum_trade_weekly|eia:WCRNTUS2|flow | flow, WCRNTUS2 | kbbl/d | 2001-11-09 to 2026-12-11
erw:eia_petroleum_trade_weekly|eia:WRPEXUS2|flow | flow, WRPEXUS2 | kbbl/d | 1991-02-08 to 2026-12-11
erw:eia_petroleum_trade_weekly|eia:WRPIMUS2|flow | flow, WRPIMUS2 | kbbl/d | 1990-01-05 to 2026-12-11
erw:eia_petroleum_trade_weekly|eia:WTTEXUS2|flow | flow, WTTEXUS2 | kbbl/d | 1991-02-08 to 2026-12-11
erw:eia_petroleum_trade_weekly|eia:WTTIMUS2|flow | flow, WTTIMUS2 | kbbl/d | 1991-02-08 to 2026-12-11

Other series of the warehouse near the niche's words:
erw:afdc_station_counts_annual|afdc_st:US|stations_renewable_diesel | stations renewable diesel, United States | count | 2014-01-01 to 2025-01-01
erw:afdc_station_counts_annual|afdc_st:AK|stations_renewable_diesel | stations renewable diesel, AK | count | 2014-01-01 to 2025-01-01
erw:afdc_station_counts_annual|afdc_st:AL|stations_renewable_diesel | stations renewable diesel, AL | count | 2014-01-01 to 2025-01-01
erw:afdc_station_counts_annual|afdc_st:AR|stations_renewable_diesel | stations renewable diesel, AR | count | 2014-01-01 to 2025-01-01
erw:afdc_station_counts_annual|afdc_st:AZ|stations_renewable_diesel | stations renewable diesel, AZ | count | 2014-01-01 to 2025-01-01
erw:afdc_station_counts_annual|afdc_st:CA|stations_renewable_diesel | stations renewable diesel, CA | count | 2014-01-01 to 2025-01-01
erw:afdc_station_counts_annual|afdc_st:CO|stations_renewable_diesel | stations renewable diesel, CO | count | 2014-01-01 to 2025-01-01
erw:afdc_station_counts_annual|afdc_st:CT|stations_renewable_diesel | stations renewable diesel, CT | count | 2014-01-01 to 2025-01-01
erw:afdc_station_counts_annual|afdc_st:DC|stations_renewable_diesel | stations renewable diesel, DC | count | 2014-01-01 to 2025-01-01
erw:afdc_station_counts_annual|afdc_st:DE|stations_renewable_diesel | stations renewable diesel, DE | count | 2014-01-01 to 2025-01-01
erw:afdc_station_counts_annual|afdc_st:FL|stations_renewable_diesel | stations renewable diesel, FL | count | 2014-01-01 to 2025-01-01
erw:afdc_station_counts_annual|afdc_st:GA|stations_renewable_diesel | stations renewable diesel, GA | count | 2014-01-01 to 2025-01-01
erw:afdc_station_counts_annual|afdc_st:HI|stations_renewable_diesel | stations renewable diesel, HI | count | 2014-01-01 to 2025-01-01
erw:afdc_station_counts_annual|afdc_st:IA|stations_renewable_diesel | stations renewable diesel, IA | count | 2014-01-01 to 2025-01-01
erw:afdc_station_counts_annual|afdc_st:ID|stations_renewable_diesel | stations renewable diesel, ID | count | 2014-01-01 to 2025-01-01
erw:afdc_station_counts_annual|afdc_st:IL|stations_renewable_diesel | stations renewable diesel, IL | count | 2014-01-01 to 2025-01-01
erw:afdc_station_counts_annual|afdc_st:IN|stations_renewable_diesel | stations renewable diesel, IN | count | 2014-01-01 to 2025-01-01
erw:afdc_station_counts_annual|afdc_st:KS|stations_renewable_diesel | stations renewable diesel, KS | count | 2014-01-01 to 2025-01-01
erw:afdc_station_counts_annual|afdc_st:KY|stations_renewable_diesel | stations renewable diesel, KY | count | 2014-01-01 to 2025-01-01
erw:afdc_station_counts_annual|afdc_st:LA|stations_renewable_diesel | stations renewable diesel, LA | count | 2014-01-01 to 2025-01-01
erw:afdc_station_counts_annual|afdc_st:MA|stations_renewable_diesel | stations renewable diesel, MA | count | 2014-01-01 to 2025-01-01
erw:afdc_station_counts_annual|afdc_st:MD|stations_renewable_diesel | stations renewable diesel, MD | count | 2014-01-01 to 2025-01-01
erw:afdc_station_counts_annual|afdc_st:ME|stations_renewable_diesel | stations renewable diesel, ME | count | 2014-01-01 to 2025-01-01
erw:afdc_station_counts_annual|afdc_st:MI|stations_renewable_diesel | stations renewable diesel, MI | count | 2014-01-01 to 2025-01-01
erw:afdc_station_counts_annual|afdc_st:MN|stations_renewable_diesel | stations renewable diesel, MN | count | 2014-01-01 to 2025-01-01
erw:afdc_station_counts_annual|afdc_st:MO|stations_renewable_diesel | stations renewable diesel, MO | count | 2014-01-01 to 2025-01-01
erw:afdc_station_counts_annual|afdc_st:MS|stations_renewable_diesel | stations renewable diesel, MS | count | 2014-01-01 to 2025-01-01
erw:afdc_station_counts_annual|afdc_st:MT|stations_renewable_diesel | stations renewable diesel, MT | count | 2014-01-01 to 2025-01-01
erw:afdc_station_counts_annual|afdc_st:NC|stations_renewable_diesel | stations renewable diesel, NC | count | 2014-01-01 to 2025-01-01
erw:afdc_station_counts_annual|afdc_st:ND|stations_renewable_diesel | stations renewable diesel, ND | count | 2014-01-01 to 2025-01-01
erw:afdc_station_counts_annual|afdc_st:NE|stations_renewable_diesel | stations renewable diesel, NE | count | 2014-01-01 to 2025-01-01
erw:afdc_station_counts_annual|afdc_st:NH|stations_renewable_diesel | stations renewable diesel, NH | count | 2014-01-01 to 2025-01-01
erw:afdc_station_counts_annual|afdc_st:NJ|stations_renewable_diesel | stations renewable diesel, NJ | count | 2014-01-01 to 2025-01-01
erw:afdc_station_counts_annual|afdc_st:NM|stations_renewable_diesel | stations renewable diesel, NM | count | 2014-01-01 to 2025-01-01
erw:afdc_station_counts_annual|afdc_st:NV|stations_renewable_diesel | stations renewable diesel, NV | count | 2014-01-01 to 2025-01-01
erw:afdc_station_counts_annual|afdc_st:NY|stations_renewable_diesel | stations renewable diesel, NY | count | 2014-01-01 to 2025-01-01
erw:afdc_station_counts_annual|afdc_st:OH|stations_renewable_diesel | stations renewable diesel, OH | count | 2014-01-01 to 2025-01-01
erw:afdc_station_counts_annual|afdc_st:OK|stations_renewable_diesel | stations renewable diesel, OK | count | 2014-01-01 to 2025-01-01
erw:afdc_station_counts_annual|afdc_st:OR|stations_renewable_diesel | stations renewable diesel, OR | count | 2014-01-01 to 2025-01-01
erw:afdc_station_counts_annual|afdc_st:PA|stations_renewable_diesel | stations renewable diesel, PA | count | 2014-01-01 to 2025-01-01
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
epa_rfs_rins_monthly: U.S. EPA, Renewable Fuel Standard, RIN generation and renewable fuel volume production by month, by D code, 2010-07 to 2026-09. entity epa_rfs:d<code>; variables rins_generated (unit count) and batch_volume (unit gal, the renewable fuel's volume, Decision 59); ts_utc the month's first day (EPA's RIN_YEAR and Production Month); freq P1M; geo US; node the D code's name as EPA's fuel type file gives it (D3 Cellulosic Biofuel; D4 Biomass-Based Diesel; D5 Advanced Biofuel; D6 Renewable Fuel; D7 Cellulosic Diesel).
epa_rfs_fuel_annual: U.S. EPA, Renewable Fuel Standard, RIN generation and renewable fuel volume production by fuel type, a RIN year by D code and fuel category, 2010 to 2026. entity epa_rfs:d<code>:<EPA's fuel category code>; variables rins_generated (count) and batch_volume (gal, Decision 59); ts_utc the RIN year's first day; freq P1Y; geo US; node and x_fuel_category the fuel category as EPA names it; x_d_code_name the D code's name.
carb_lcfs_credit_prices: California's Low Carbon Fuel Standard credit price, weekly from 2019, as the Air Resources Board publishes it. credit_price_weekly_avg and credit_price_type1_weekly_avg: CARB's volume-weighted average price of the week's non-zero credit transfers (all, and Type 1), USD per credit, one credit being one metric ton of CO2 equivalent; credit_volume: the credits transferred. A week is Monday to Sunday; ts_utc is its Monday at 00:00:00Z; freq P1W.
eia_oxygenate_production_monthly: EIA, oxygenate plant production (fuel ethanol, MTBE and other oxygenates), the U.S. and the PADDs, a month. entity eia_oxygenate_production:<series>; variable oxygenate_plant_production or biofuels_plant_net_production (kbbl), each with _per_day (kbbl/d); ts_utc the month's first day; freq P1M; node EIA's series name (the product and area). The PADDs are parts of the U.S.: a sum takes one level.
eia_petroleum_stocks_weekly: EIA US crude oil and petroleum product ending stocks, weekly. freq P1W: ts_utc is the date EIA reports at 00:00:00Z (weekly: week-ending date; monthly: first of the month).
eia_petroleum_supply_weekly: EIA weekly petroleum stocks, crude production, refinery utilization and inputs, and trade, from 2010 (Weekly Petroleum Status Report). freq P1W; ts_utc is EIA's date at 00:00:00Z (a weekly value's is the date the report week ends, a monthly value's the first day of the month). node is EIA's name of the series. Variables: crude_input, flow, production, stocks, utilization. Units per row.
eia_retail_fuel_prices: EIA US retail gasoline and diesel prices, weekly. freq P1W: ts_utc is the date EIA reports at 00:00:00Z (weekly: week-ending date; monthly: first of the month).
eia_petroleum_trade_weekly: EIA US crude oil and petroleum product imports and exports, weekly. freq P1W: ts_utc is the date EIA reports at 00:00:00Z (weekly: week-ending date; monthly: first of the month).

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
