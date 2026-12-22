# frame the niche

You stand in for the model. Read the system text, then the message; answer with one JSON object in the schema at the end, as `02_frame-the-niche.json` beside this file.

## System text

You frame one niche of the energy system for an investor's market report, before anything is written about it. Write: question, the one question of supply, demand, price or buildout an investor in this niche asks first, in one plain sentence that a series can answer; names, two to five other names a person would type for this niche; definition, one sentence; out_of_scope, the neighbouring subjects a report leaves out; parts, three to six parts of the niche's chain, each with who works in it (the kinds of companies); series, from the list given and by its exact id, the series that measure the question itself, the best first, each with its title as a chart shows it (what is measured, where, and the publisher in brackets; no code, no figure), the measure it gives (two series of one measure have the same words there) and what it counts in plain words. A series listed by a code alone is looked up on its publisher's own page before it is named: never guess what a code counts; near, series that only bear on it. A series that counts something wider than the niche (a whole fleet, all fuels) or another subject is near, never series. When nothing in the list measures the question, series is empty: say so rather than stretch one. companies_to_find: the companies a principal would expect to see, private and venture-backed ones among them; events_to_find: what happened in the last twelve months that a principal would open the report for; where_to_look: the agencies, regulators and newsrooms whose own pages hold them. No series about batteries or storage.

## Message

Today is 2026-12-21. Niche: US crude oil exports. Geography: United States.

The series of the tables chosen (id | title | unit | span):
erw:eia_petroleum_trade_weekly|eia:WCREXUS2|flow | flow, WCREXUS2 | kbbl/d | 1991-02-08 to 2026-12-11
erw:eia_petroleum_trade_weekly|eia:WCRIMUS2|flow | flow, WCRIMUS2 | kbbl/d | 1990-01-05 to 2026-12-11
erw:eia_petroleum_trade_weekly|eia:WCRNTUS2|flow | flow, WCRNTUS2 | kbbl/d | 2001-11-09 to 2026-12-11
erw:eia_petroleum_trade_weekly|eia:WRPEXUS2|flow | flow, WRPEXUS2 | kbbl/d | 1991-02-08 to 2026-12-11
erw:eia_petroleum_trade_weekly|eia:WRPIMUS2|flow | flow, WRPIMUS2 | kbbl/d | 1990-01-05 to 2026-12-11
erw:eia_petroleum_trade_weekly|eia:WTTEXUS2|flow | flow, WTTEXUS2 | kbbl/d | 1991-02-08 to 2026-12-11
erw:eia_petroleum_trade_weekly|eia:WTTIMUS2|flow | flow, WTTIMUS2 | kbbl/d | 1991-02-08 to 2026-12-11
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
erw:eia_padd_crude_pipeline_flows|eia:MCRMPP1P21|pipeline_receipts | pipeline receipts, MCRMPP1P21 | kbbl | 1986-01-01 to 2026-09-01
erw:eia_padd_crude_pipeline_flows|eia:MCRMPP2P11|pipeline_receipts | pipeline receipts, MCRMPP2P11 | kbbl | 1986-01-01 to 2026-09-01
erw:eia_padd_crude_pipeline_flows|eia:MCRMPP2P31|pipeline_receipts | pipeline receipts, MCRMPP2P31 | kbbl | 1986-01-01 to 2026-09-01
erw:eia_padd_crude_pipeline_flows|eia:MCRMPP2P41|pipeline_receipts | pipeline receipts, MCRMPP2P41 | kbbl | 1986-01-01 to 2026-09-01
erw:eia_padd_crude_pipeline_flows|eia:MCRMPP3P11|pipeline_receipts | pipeline receipts, MCRMPP3P11 | kbbl | 1986-01-01 to 2024-06-01
erw:eia_padd_crude_pipeline_flows|eia:MCRMPP3P21|pipeline_receipts | pipeline receipts, MCRMPP3P21 | kbbl | 1986-01-01 to 2026-09-01
erw:eia_padd_crude_pipeline_flows|eia:MCRMPP3P41|pipeline_receipts | pipeline receipts, MCRMPP3P41 | kbbl | 1986-01-01 to 2026-09-01
erw:eia_padd_crude_pipeline_flows|eia:MCRMPP3P51|pipeline_receipts | pipeline receipts, MCRMPP3P51 | kbbl | 1986-01-01 to 2002-12-01
erw:eia_padd_crude_pipeline_flows|eia:MCRMPP4P21|pipeline_receipts | pipeline receipts, MCRMPP4P21 | kbbl | 1986-01-01 to 2026-09-01
erw:eia_padd_crude_pipeline_flows|eia:MCRMP_R10-R30_1|pipeline_receipts | pipeline receipts, MCRMP R10-R30 1 | kbbl | 2004-01-01 to 2024-06-01
erw:eia_padd_crude_pipeline_flows|eia:MCRMP_R40-R30_1|pipeline_receipts | pipeline receipts, MCRMP R40-R30 1 | kbbl | 2004-01-01 to 2026-09-01
erw:eia_crude_stream_prices|eia:F003048623|first_purchase_price | first purchase price, F003048623 | USD/bbl | 2019-01-01 to 2026-09-01
erw:eia_crude_stream_prices|eia:F003048633|first_purchase_price | first purchase price, F003048633 | USD/bbl | 2019-01-01 to 2026-09-01
erw:eia_crude_stream_prices|eia:F003075773|first_purchase_price | first purchase price, F003075773 | USD/bbl | 2019-01-01 to 2026-09-01
erw:eia_crude_stream_prices|eia:F003075783|first_purchase_price | first purchase price, F003075783 | USD/bbl | 2019-01-01 to 2026-09-01
erw:eia_crude_stream_prices|eia:F003075793|first_purchase_price | first purchase price, F003075793 | USD/bbl | 2019-01-01 to 2026-09-01
erw:eia_crude_stream_prices|eia:F004056693|first_purchase_price | first purchase price, F004056693 | USD/bbl | 2019-01-01 to 2026-09-01
erw:eia_crude_stream_prices|eia:F005006133|first_purchase_price | first purchase price, F005006133 | USD/bbl | 2019-01-01 to 2020-03-01
erw:eia_crude_stream_prices|eia:F005006143|first_purchase_price | first purchase price, F005006143 | USD/bbl | 2019-01-01 to 2025-09-01
erw:eia_crude_stream_prices|eia:F005071__3|first_purchase_price | first purchase price, F005071  3 | USD/bbl | 2019-01-01 to 2026-09-01
erw:eia_crude_stream_prices|eia:I19263000004|fob_cost | fob cost, I19263000004 | USD/bbl | 2019-02-01 to 2026-09-01
erw:eia_crude_stream_prices|eia:I19263000008|landed_cost | landed cost, I19263000008 | USD/bbl | 2019-01-01 to 2026-09-01
erw:eia_crude_stream_prices|eia:I25499000008|landed_cost | landed cost, I25499000008 | USD/bbl | 2019-01-01 to 2024-06-01
erw:eia_crude_stream_prices|eia:I36100000008|landed_cost | landed cost, I36100000008 | USD/bbl | 2019-01-01 to 2021-12-01
erw:eia_crude_stream_prices|eia:I61339000008|landed_cost | landed cost, I61339000008 | USD/bbl | 2023-04-01 to 2026-09-01
erw:eia_crude_stream_prices|eia:ICA2440008|landed_cost | landed cost, ICA2440008 | USD/bbl | 2019-01-01 to 2026-09-01
erw:eia_crude_stream_prices|eia:IEC0500008|landed_cost | landed cost, IEC0500008 | USD/bbl | 2019-01-01 to 2026-08-01
erw:eia_crude_stream_prices|eia:IMX2810004|fob_cost | fob cost, IMX2810004 | USD/bbl | 2019-01-01 to 2025-11-01
erw:eia_crude_stream_prices|eia:IMX2810008|landed_cost | landed cost, IMX2810008 | USD/bbl | 2019-01-01 to 2026-07-01
erw:eia_crude_stream_prices|eia:ISA4990008|landed_cost | landed cost, ISA4990008 | USD/bbl | 2019-01-01 to 2026-08-01
erw:eia_crude_stream_prices|eia:ISA6990008|landed_cost | landed cost, ISA6990008 | USD/bbl | 2019-01-01 to 2021-01-01
erw:eia_crude_stream_prices|eia:R0000____3|refiner_acquisition_cost | refiner acquisition cost, R0000    3 | USD/bbl | 2019-01-01 to 2026-10-01
erw:eia_crude_stream_prices|eia:R0010____3|refiner_acquisition_cost | refiner acquisition cost, R0010    3 | USD/bbl | 2019-01-01 to 2026-09-01
erw:eia_crude_stream_prices|eia:R0020____3|refiner_acquisition_cost | refiner acquisition cost, R0020    3 | USD/bbl | 2019-01-01 to 2026-09-01
erw:eia_crude_stream_prices|eia:R0030____3|refiner_acquisition_cost | refiner acquisition cost, R0030    3 | USD/bbl | 2019-01-01 to 2026-09-01
erw:eia_crude_stream_prices|eia:R0040____3|refiner_acquisition_cost | refiner acquisition cost, R0040    3 | USD/bbl | 2019-01-01 to 2026-09-01
erw:eia_crude_stream_prices|eia:R0050____3|refiner_acquisition_cost | refiner acquisition cost, R0050    3 | USD/bbl | 2019-01-01 to 2026-09-01
erw:eia_crude_stream_prices|eia:R0100____3|refiner_acquisition_cost | refiner acquisition cost, R0100    3 | USD/bbl | 2019-01-01 to 2026-09-01
erw:eia_crude_stream_prices|eia:R0200____3|refiner_acquisition_cost | refiner acquisition cost, R0200    3 | USD/bbl | 2019-01-01 to 2026-09-01
erw:eia_crude_stream_prices|eia:R0300____3|refiner_acquisition_cost | refiner acquisition cost, R0300    3 | USD/bbl | 2019-01-01 to 2026-09-01
erw:eia_crude_stream_prices|eia:R0400____3|refiner_acquisition_cost | refiner acquisition cost, R0400    3 | USD/bbl | 2019-01-01 to 2026-09-01
erw:eia_crude_stream_prices|eia:R0500____3|refiner_acquisition_cost | refiner acquisition cost, R0500    3 | USD/bbl | 2019-01-01 to 2026-09-01
erw:eia_crude_stream_prices|eia:R0600____3|refiner_acquisition_cost | refiner acquisition cost, R0600    3 | USD/bbl | 2019-01-01 to 2026-09-01
erw:eia_crude_stream_prices|eia:R0700____3|refiner_acquisition_cost | refiner acquisition cost, R0700    3 | USD/bbl | 2019-01-01 to 2026-09-01
erw:eia_crude_stream_prices|eia:R0800____3|refiner_acquisition_cost | refiner acquisition cost, R0800    3 | USD/bbl | 2019-01-01 to 2026-09-01
erw:eia_crude_stream_prices|eia:R0900____3|refiner_acquisition_cost | refiner acquisition cost, R0900    3 | USD/bbl | 2019-01-01 to 2026-09-01
erw:eia_crude_stream_prices|eia:R1000____3|refiner_acquisition_cost | refiner acquisition cost, R1000    3 | USD/bbl | 2019-01-01 to 2026-09-01
erw:eia_crude_stream_prices|eia:R1200____3|refiner_acquisition_cost | refiner acquisition cost, R1200    3 | USD/bbl | 2019-01-01 to 2026-10-01
erw:eia_crude_stream_prices|eia:R1300____3|refiner_acquisition_cost | refiner acquisition cost, R1300    3 | USD/bbl | 2019-01-01 to 2026-10-01
erw:eia_basin_production_monthly|eia:COPRAP|crude_production | crude production, COPRAP | kbbl/d | 2015-01-01 to 2026-09-01
erw:eia_basin_production_monthly|eia:COPRBK|crude_production | crude production, COPRBK | kbbl/d | 2015-01-01 to 2026-09-01
erw:eia_basin_production_monthly|eia:COPREF|crude_production | crude production, COPREF | kbbl/d | 2015-01-01 to 2026-09-01
erw:eia_basin_production_monthly|eia:COPRHA|crude_production | crude production, COPRHA | kbbl/d | 2015-01-01 to 2026-09-01
erw:eia_basin_production_monthly|eia:COPRPM|crude_production | crude production, COPRPM | kbbl/d | 2015-01-01 to 2026-09-01
erw:eia_basin_production_monthly|eia:COPRR48|crude_production | crude production, COPRR48 | kbbl/d | 2015-01-01 to 2026-09-01
erw:eia_basin_production_monthly|eia:NGMPAP|gas_marketed_production | gas marketed production, NGMPAP | bcf/d | 2015-01-01 to 2026-09-01
erw:eia_basin_production_monthly|eia:NGMPBK|gas_marketed_production | gas marketed production, NGMPBK | bcf/d | 2015-01-01 to 2026-09-01
erw:eia_basin_production_monthly|eia:NGMPEF|gas_marketed_production | gas marketed production, NGMPEF | bcf/d | 2015-01-01 to 2026-09-01
erw:eia_basin_production_monthly|eia:NGMPHA|gas_marketed_production | gas marketed production, NGMPHA | bcf/d | 2015-01-01 to 2026-09-01
erw:eia_basin_production_monthly|eia:NGMPPM|gas_marketed_production | gas marketed production, NGMPPM | bcf/d | 2015-01-01 to 2026-09-01
erw:eia_basin_production_monthly|eia:NGMPR48|gas_marketed_production | gas marketed production, NGMPR48 | bcf/d | 2015-01-01 to 2026-09-01
erw:eia_petroleum_stocks_weekly|eia:WCESTUS1|stocks | stocks, WCESTUS1 | kbbl | 1982-08-20 to 2026-12-11
erw:eia_petroleum_stocks_weekly|eia:WCRSTUS1|stocks | stocks, WCRSTUS1 | kbbl | 1982-08-20 to 2026-12-11
erw:eia_petroleum_stocks_weekly|eia:WCSSTUS1|stocks | stocks, WCSSTUS1 | kbbl | 1982-08-20 to 2026-12-11
erw:eia_petroleum_stocks_weekly|eia:WDISTUS1|stocks | stocks, WDISTUS1 | kbbl | 1982-08-20 to 2026-12-11
erw:eia_petroleum_stocks_weekly|eia:WGTSTUS1|stocks | stocks, WGTSTUS1 | kbbl | 1990-01-05 to 2026-12-11
erw:eia_petroleum_stocks_weekly|eia:WKJSTUS1|stocks | stocks, WKJSTUS1 | kbbl | 1982-08-20 to 2026-12-11
erw:eia_petroleum_stocks_weekly|eia:WPRSTUS1|stocks | stocks, WPRSTUS1 | kbbl | 1993-03-05 to 2026-12-11
erw:eia_petroleum_stocks_weekly|eia:WTTSTUS1|stocks | stocks, WTTSTUS1 | kbbl | 1990-01-05 to 2026-12-11
erw:eia_crude_tank_farm_stocks_monthly|eia_crude_tank_farm_stocks:MCRSFP11|tank_farm_pipeline_stocks | tank farm pipeline stocks, MCRSFP11 | kbbl | 1981-01-01 to 2026-07-01
erw:eia_crude_tank_farm_stocks_monthly|eia_crude_tank_farm_stocks:MCRSFP21|tank_farm_pipeline_stocks | tank farm pipeline stocks, MCRSFP21 | kbbl | 1981-01-01 to 2026-07-01
erw:eia_crude_tank_farm_stocks_monthly|eia_crude_tank_farm_stocks:MCRSFP31|tank_farm_pipeline_stocks | tank farm pipeline stocks, MCRSFP31 | kbbl | 1981-01-01 to 2026-07-01
erw:eia_crude_tank_farm_stocks_monthly|eia_crude_tank_farm_stocks:MCRSFP41|tank_farm_pipeline_stocks | tank farm pipeline stocks, MCRSFP41 | kbbl | 1981-01-01 to 2026-07-01
erw:eia_crude_tank_farm_stocks_monthly|eia_crude_tank_farm_stocks:MCRSFP51|tank_farm_pipeline_stocks | tank farm pipeline stocks, MCRSFP51 | kbbl | 1981-01-01 to 2026-07-01
erw:eia_crude_tank_farm_stocks_monthly|eia_crude_tank_farm_stocks:MCRSFUS1|tank_farm_pipeline_stocks | tank farm pipeline stocks, MCRSFUS1 | kbbl | 1981-01-01 to 2026-07-01
erw:eia_crude_tank_farm_stocks_monthly|eia_crude_tank_farm_stocks:MCRST_YCUOK_1|ending_stocks | ending stocks, MCRST YCUOK 1 | kbbl | 2004-01-01 to 2026-07-01
erw:eia_primary_energy_monthly|eia:BMPRBUS|production | production, BMPRBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:BMTCBUS|consumption | consumption, BMTCBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:CLPRBUS|production | production, CLPRBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:CLTCBUS|consumption | consumption, CLTCBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:FFPRBUS|production | production, FFPRBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:FFTCBUS|consumption | consumption, FFTCBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:GETCBUS|consumption_production | consumption production, GETCBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:HVTCBUS|consumption_production | consumption production, HVTCBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:NGPRBUS|production | production, NGPRBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:NLPRBUS|production | production, NLPRBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:NNTCBUS|consumption | consumption, NNTCBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:NUETBUS|consumption_production | consumption production, NUETBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:PAPRBUS|production | production, PAPRBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:PMTCBUS|consumption | consumption, PMTCBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:REPRBUS|production | production, REPRBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:RETCBUS|consumption | consumption, RETCBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:SOTCBUS|consumption_production | consumption production, SOTCBUS | TBtu | 1984-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:TEAJBUS|stock_change_and_other | stock change and other, TEAJBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:TEEXBUS|exports | exports, TEEXBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:TEIMBUS|imports | imports, TEIMBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:TENIBUS|net_imports | net imports, TENIBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:TEPRBUS|production | production, TEPRBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:TETCBUS|consumption | consumption, TETCBUS | TBtu | 1973-01-01 to 2026-08-01
erw:eia_primary_energy_monthly|eia:WYTCBUS|consumption_production | consumption production, WYTCBUS | TBtu | 1983-01-01 to 2026-08-01

Other series of the warehouse near the niche's words:
erw:wb_commodity_prices_monthly|wb_pink:crude_oil_average|price | price, crude oil average | USD/bbl | 1960-01-01 to 2026-09-01
erw:wb_commodity_prices_monthly|wb_pink:crude_oil_brent|price | price, crude oil brent | USD/bbl | 1960-01-01 to 2026-09-01
erw:wb_commodity_prices_monthly|wb_pink:crude_oil_dubai|price | price, crude oil dubai | USD/bbl | 1960-01-01 to 2026-09-01
erw:wb_commodity_prices_monthly|wb_pink:crude_oil_wti|price | price, crude oil wti | USD/bbl | 1982-01-01 to 2026-09-01
erw:bcrp_peru_hydrocarbons_monthly|bcrp_pe:crude_oil|production | production, crude oil | kbbl | 2000-01-01 to 2026-08-01
erw:state_generation_mix_monthly|eia:US|net_generation_oil_and_other_mwh | net generation oil and other mwh, United States | MWh | 2001-01-01 to 2026-09-01
erw:eia_crude_quality_monthly|eia_crude_quality:MCRS1US2|sulfur_content | sulfur content, MCRS1US2 | pct | 1985-01-01 to 2026-07-01
erw:eia_gas_trade_monthly|eia:N9133US2|export_volume | US LNG exports in the month, all terminals (EIA) | MMcf | 2015-01-01 to 2026-09-01
erw:eia_wood_pellets_monthly|eia_wood_pellets:export:US|export_price | price of US wood pellet exports in the month (EIA) | USD/short_ton | 2016-01-01 to 2026-05-01
erw:eia_crude_first_purchase_prices|eia:F002038__3|first_purchase_price | first purchase price, F002038  3 | USD/bbl | 1977-07-01 to 2026-09-01
erw:eia_crude_first_purchase_prices|eia:F003022__3|first_purchase_price | first purchase price, F003022  3 | USD/bbl | 1977-07-01 to 2026-09-01
erw:eia_crude_first_purchase_prices|eia:F003035__3|first_purchase_price | first purchase price, F003035  3 | USD/bbl | 1977-07-01 to 2026-09-01
erw:eia_crude_first_purchase_prices|eia:F003048__3|first_purchase_price | first purchase price, F003048  3 | USD/bbl | 1977-07-01 to 2026-09-01
erw:eia_crude_quality_monthly|eia_crude_quality:MCRAP2A2|api_gravity | api gravity, MCRAP2A2 | degAPI | 1985-01-01 to 2026-07-01
erw:eia_crude_quality_monthly|eia_crude_quality:MCRAP2B2|api_gravity | api gravity, MCRAP2B2 | degAPI | 1985-01-01 to 2026-07-01
erw:eia_crude_quality_monthly|eia_crude_quality:MCRAP2C2|api_gravity | api gravity, MCRAP2C2 | degAPI | 1985-01-01 to 2026-07-01
erw:eia_crude_quality_monthly|eia_crude_quality:MCRAP3A2|api_gravity | api gravity, MCRAP3A2 | degAPI | 1985-01-01 to 2026-07-01
erw:eia_crude_quality_monthly|eia_crude_quality:MCRAP3B2|api_gravity | api gravity, MCRAP3B2 | degAPI | 1985-01-01 to 2026-07-01
erw:eia_crude_quality_monthly|eia_crude_quality:MCRAP3C2|api_gravity | api gravity, MCRAP3C2 | degAPI | 1985-01-01 to 2026-07-01
erw:eia_crude_quality_monthly|eia_crude_quality:MCRAP3D2|api_gravity | api gravity, MCRAP3D2 | degAPI | 1985-01-01 to 2026-07-01
erw:eia_crude_quality_monthly|eia_crude_quality:MCRAP3E2|api_gravity | api gravity, MCRAP3E2 | degAPI | 1985-01-01 to 2026-07-01
erw:eia_crude_quality_monthly|eia_crude_quality:MCRAPAP2|api_gravity | api gravity, MCRAPAP2 | degAPI | 1985-01-01 to 2026-07-01
erw:eia_crude_quality_monthly|eia_crude_quality:MCRAPEC2|api_gravity | api gravity, MCRAPEC2 | degAPI | 1985-01-01 to 2026-07-01
erw:eia_crude_quality_monthly|eia_crude_quality:MCRAPP12|api_gravity | api gravity, MCRAPP12 | degAPI | 1985-01-01 to 2026-07-01
erw:eia_crude_quality_monthly|eia_crude_quality:MCRAPP22|api_gravity | api gravity, MCRAPP22 | degAPI | 1985-01-01 to 2026-07-01
erw:eia_crude_quality_monthly|eia_crude_quality:MCRAPP32|api_gravity | api gravity, MCRAPP32 | degAPI | 1985-01-01 to 2026-07-01
erw:eia_crude_quality_monthly|eia_crude_quality:MCRAPP42|api_gravity | api gravity, MCRAPP42 | degAPI | 1985-01-01 to 2026-07-01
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
eia_petroleum_trade_weekly: EIA US crude oil and petroleum product imports and exports, weekly. freq P1W: ts_utc is the date EIA reports at 00:00:00Z (weekly: week-ending date; monthly: first of the month).
eia_petroleum_supply_weekly: EIA weekly petroleum stocks, crude production, refinery utilization and inputs, and trade, from 2010 (Weekly Petroleum Status Report). freq P1W; ts_utc is EIA's date at 00:00:00Z (a weekly value's is the date the report week ends, a monthly value's the first day of the month). node is EIA's name of the series. Variables: crude_input, flow, production, stocks, utilization. Units per row.
eia_padd_crude_pipeline_flows: EIA crude oil movements by pipeline between PAD districts, monthly. freq P1M: ts_utc is the date EIA reports at 00:00:00Z (weekly: week-ending date; monthly: first of the month).
eia_crude_stream_prices: EIA's monthly crude oil prices by stream and area: first purchase prices, landed and F.O.B. costs of imports, refiners' acquisition cost, from 2019. freq P1M; ts_utc is EIA's date at 00:00:00Z (a weekly value's is EIA's survey Monday, a monthly value's the first day of the month). node is EIA's area or stream name. Variables: first_purchase_price, fob_cost, landed_cost, refiner_acquisition_cost. Units per row.
eia_basin_production_monthly: EIA monthly crude oil and marketed natural gas production by producing region, history only, from 2015 (Short-Term Energy Outlook). freq P1M; ts_utc is EIA's date at 00:00:00Z (a weekly value's is the date the report week ends, a monthly value's the first day of the month). node is EIA's name of the series. Variables: crude_production, gas_marketed_production. Units per row.
eia_petroleum_stocks_weekly: EIA US crude oil and petroleum product ending stocks, weekly. freq P1W: ts_utc is the date EIA reports at 00:00:00Z (weekly: week-ending date; monthly: first of the month).
eia_crude_tank_farm_stocks_monthly: EIA, crude oil stocks at tank farms and pipelines, the U.S., the PADDs and Cushing, a month. entity eia_crude_tank_farm_stocks:<series>; variable tank_farm_pipeline_stocks or ending_stocks (kbbl, month-end); ts_utc the month's first day; freq P1M; geo US, or US-OK for Cushing. Cushing is part of PADD 2 and the PADDs parts of the U.S.: a sum takes one level.
eia_primary_energy_monthly: EIA Monthly Energy Review: U.S. primary energy production, imports, exports and consumption, in all and by source, monthly, TBtu. freq P1M: ts_utc is the date EIA reports at 00:00:00Z (weekly: week-ending date; monthly: first of the month).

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
