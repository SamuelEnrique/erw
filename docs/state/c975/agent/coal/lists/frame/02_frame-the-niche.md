# frame the niche

You stand in for the model. Read the system text, then the message; answer with one JSON object in the schema at the end, as `02_frame-the-niche.json` beside this file.

## System text

You frame one niche of the energy system for an investor's market report, before anything is written about it. Write: question, the one question of supply, demand, price or buildout an investor in this niche asks first, in one plain sentence that a series can answer; names, two to five other names a person would type for this niche; definition, one sentence; out_of_scope, the neighbouring subjects a report leaves out; parts, three to six parts of the niche's chain, each with who works in it (the kinds of companies); series, from the list given and by its exact id, the series that measure the question itself, the best first, each with its title as a chart shows it (what is measured, where, and the publisher in brackets; no code, no figure), the measure it gives (two series of one measure have the same words there) and what it counts in plain words. A series listed by a code alone is looked up on its publisher's own page before it is named: never guess what a code counts; near, series that only bear on it. A series that counts something wider than the niche (a whole fleet, all fuels) or another subject is near, never series. When nothing in the list measures the question, series is empty: say so rather than stretch one. companies_to_find: the companies a principal would expect to see, private and venture-backed ones among them; events_to_find: what happened in the last twelve months that a principal would open the report for; where_to_look: the agencies, regulators and newsrooms whose own pages hold them. No series about batteries or storage.

## Message

Today is 2026-12-22. Niche: US coal power plants and the orders that keep them open. Geography: United States.

The series of the tables chosen (id | title | unit | span):
erw:eia_capacity_factors_monthly|eia_epa_cf:coal:all|capacity_factor | capacity factor, coal, all | ratio | 2023-01-01 to 2025-12-01
erw:eia_capacity_factors_monthly|eia_epa_cf:coal:all|time_adjusted_capacity | time adjusted capacity, coal, all | MW | 2023-01-01 to 2025-12-01
erw:eia_capacity_factors_monthly|eia_epa_cf:geothermal:all|capacity_factor | US geothermal capacity factor in the month (EIA) | ratio | 2023-01-01 to 2026-09-01
erw:eia_capacity_factors_monthly|eia_epa_cf:geothermal:all|time_adjusted_capacity | US geothermal capacity in operation in the month (EIA) | MW | 2023-01-01 to 2026-09-01
erw:eia_capacity_factors_monthly|eia_epa_cf:hydroelectric:all|capacity_factor | capacity factor, hydroelectric, all | ratio | 2023-01-01 to 2026-09-01
erw:eia_capacity_factors_monthly|eia_epa_cf:hydroelectric:all|time_adjusted_capacity | time adjusted capacity, hydroelectric, all | MW | 2023-01-01 to 2026-09-01
erw:eia_capacity_factors_monthly|eia_epa_cf:natural_gas:combined_cycle|capacity_factor | capacity factor, natural gas, combined cycle | ratio | 2023-01-01 to 2025-12-01
erw:eia_capacity_factors_monthly|eia_epa_cf:natural_gas:combined_cycle|time_adjusted_capacity | time adjusted capacity, natural gas, combined cycle | MW | 2023-01-01 to 2025-12-01
erw:eia_capacity_factors_monthly|eia_epa_cf:natural_gas:gas_turbine|capacity_factor | capacity factor, natural gas, gas turbine | ratio | 2023-01-01 to 2025-12-01
erw:eia_capacity_factors_monthly|eia_epa_cf:natural_gas:gas_turbine|time_adjusted_capacity | time adjusted capacity, natural gas, gas turbine | MW | 2023-01-01 to 2025-12-01
erw:eia_capacity_factors_monthly|eia_epa_cf:natural_gas:internal_combustion|capacity_factor | capacity factor, natural gas, internal combustion | ratio | 2023-01-01 to 2025-12-01
erw:eia_capacity_factors_monthly|eia_epa_cf:natural_gas:internal_combustion|time_adjusted_capacity | time adjusted capacity, natural gas, internal combustion | MW | 2023-01-01 to 2025-12-01
erw:eia_capacity_factors_monthly|eia_epa_cf:natural_gas:steam_turbine|capacity_factor | capacity factor, natural gas, steam turbine | ratio | 2023-01-01 to 2025-12-01
erw:eia_capacity_factors_monthly|eia_epa_cf:natural_gas:steam_turbine|time_adjusted_capacity | time adjusted capacity, natural gas, steam turbine | MW | 2023-01-01 to 2025-12-01
erw:eia_capacity_factors_monthly|eia_epa_cf:nuclear:all|capacity_factor | capacity factor, nuclear, all | ratio | 2023-01-01 to 2026-09-01
erw:eia_capacity_factors_monthly|eia_epa_cf:nuclear:all|time_adjusted_capacity | time adjusted capacity, nuclear, all | MW | 2023-01-01 to 2026-09-01
erw:eia_capacity_factors_monthly|eia_epa_cf:other_biomass:all|capacity_factor | capacity factor, other biomass, all | ratio | 2023-01-01 to 2026-09-01
erw:eia_capacity_factors_monthly|eia_epa_cf:other_biomass:all|time_adjusted_capacity | time adjusted capacity, other biomass, all | MW | 2023-01-01 to 2026-09-01
erw:eia_capacity_factors_monthly|eia_epa_cf:other_fossil_gas:all|capacity_factor | capacity factor, other fossil gas, all | ratio | 2023-01-01 to 2026-09-01
erw:eia_capacity_factors_monthly|eia_epa_cf:other_fossil_gas:all|time_adjusted_capacity | time adjusted capacity, other fossil gas, all | MW | 2023-01-01 to 2026-09-01
erw:eia_capacity_factors_monthly|eia_epa_cf:petroleum:gas_turbine|capacity_factor | capacity factor, petroleum, gas turbine | ratio | 2023-01-01 to 2025-12-01
erw:eia_capacity_factors_monthly|eia_epa_cf:petroleum:gas_turbine|time_adjusted_capacity | time adjusted capacity, petroleum, gas turbine | MW | 2023-01-01 to 2025-12-01
erw:eia_capacity_factors_monthly|eia_epa_cf:petroleum:internal_combustion|capacity_factor | capacity factor, petroleum, internal combustion | ratio | 2023-01-01 to 2025-12-01
erw:eia_capacity_factors_monthly|eia_epa_cf:petroleum:internal_combustion|time_adjusted_capacity | time adjusted capacity, petroleum, internal combustion | MW | 2023-01-01 to 2025-12-01
erw:eia_capacity_factors_monthly|eia_epa_cf:petroleum:steam_turbine|capacity_factor | capacity factor, petroleum, steam turbine | ratio | 2023-01-01 to 2025-12-01
erw:eia_capacity_factors_monthly|eia_epa_cf:petroleum:steam_turbine|time_adjusted_capacity | time adjusted capacity, petroleum, steam turbine | MW | 2023-01-01 to 2025-12-01
erw:eia_capacity_factors_monthly|eia_epa_cf:solar:photovoltaic|capacity_factor | capacity factor, solar, photovoltaic | ratio | 2023-01-01 to 2026-09-01
erw:eia_capacity_factors_monthly|eia_epa_cf:solar:photovoltaic|time_adjusted_capacity | time adjusted capacity, solar, photovoltaic | MW | 2023-01-01 to 2026-09-01
erw:eia_capacity_factors_monthly|eia_epa_cf:solar:thermal|capacity_factor | capacity factor, solar, thermal | ratio | 2023-01-01 to 2026-09-01
erw:eia_capacity_factors_monthly|eia_epa_cf:solar:thermal|time_adjusted_capacity | time adjusted capacity, solar, thermal | MW | 2023-01-01 to 2026-09-01
erw:eia_capacity_factors_monthly|eia_epa_cf:wind:all|capacity_factor | capacity factor, wind, all | ratio | 2023-01-01 to 2026-09-01
erw:eia_capacity_factors_monthly|eia_epa_cf:wind:all|time_adjusted_capacity | time adjusted capacity, wind, all | MW | 2023-01-01 to 2026-09-01
erw:eia_capacity_factors_monthly|eia_epa_cf:wood:all|capacity_factor | capacity factor, wood, all | ratio | 2023-01-01 to 2026-09-01
erw:eia_capacity_factors_monthly|eia_epa_cf:wood:all|time_adjusted_capacity | time adjusted capacity, wood, all | MW | 2023-01-01 to 2026-09-01
erw:eia_capacity_factors_annual|eia_epa_cf:coal:all|capacity_factor | capacity factor, coal, all | ratio | 2015-01-01 to 2025-01-01
erw:eia_capacity_factors_annual|eia_epa_cf:coal:all|time_adjusted_capacity | time adjusted capacity, coal, all | MW | 2015-01-01 to 2025-01-01
erw:eia_capacity_factors_annual|eia_epa_cf:geothermal:all|capacity_factor | capacity factor, geothermal, all | ratio | 2015-01-01 to 2025-01-01
erw:eia_capacity_factors_annual|eia_epa_cf:geothermal:all|time_adjusted_capacity | US geothermal capacity in operation (the year's monthly average, EIA) | MW | 2015-01-01 to 2025-01-01
erw:eia_capacity_factors_annual|eia_epa_cf:hydroelectric:all|capacity_factor | capacity factor, hydroelectric, all | ratio | 2015-01-01 to 2025-01-01
erw:eia_capacity_factors_annual|eia_epa_cf:hydroelectric:all|time_adjusted_capacity | time adjusted capacity, hydroelectric, all | MW | 2015-01-01 to 2025-01-01
erw:eia_capacity_factors_annual|eia_epa_cf:natural_gas:combined_cycle|capacity_factor | capacity factor, natural gas, combined cycle | ratio | 2015-01-01 to 2025-01-01
erw:eia_capacity_factors_annual|eia_epa_cf:natural_gas:combined_cycle|time_adjusted_capacity | time adjusted capacity, natural gas, combined cycle | MW | 2015-01-01 to 2025-01-01
erw:eia_capacity_factors_annual|eia_epa_cf:natural_gas:gas_turbine|capacity_factor | capacity factor, natural gas, gas turbine | ratio | 2015-01-01 to 2025-01-01
erw:eia_capacity_factors_annual|eia_epa_cf:natural_gas:gas_turbine|time_adjusted_capacity | time adjusted capacity, natural gas, gas turbine | MW | 2015-01-01 to 2025-01-01
erw:eia_capacity_factors_annual|eia_epa_cf:natural_gas:internal_combustion|capacity_factor | capacity factor, natural gas, internal combustion | ratio | 2015-01-01 to 2025-01-01
erw:eia_capacity_factors_annual|eia_epa_cf:natural_gas:internal_combustion|time_adjusted_capacity | time adjusted capacity, natural gas, internal combustion | MW | 2015-01-01 to 2025-01-01
erw:eia_capacity_factors_annual|eia_epa_cf:natural_gas:steam_turbine|capacity_factor | capacity factor, natural gas, steam turbine | ratio | 2015-01-01 to 2025-01-01
erw:eia_capacity_factors_annual|eia_epa_cf:natural_gas:steam_turbine|time_adjusted_capacity | time adjusted capacity, natural gas, steam turbine | MW | 2015-01-01 to 2025-01-01
erw:eia_capacity_factors_annual|eia_epa_cf:nuclear:all|capacity_factor | US nuclear capacity factor | ratio | 2015-01-01 to 2025-01-01
erw:eia_capacity_factors_annual|eia_epa_cf:nuclear:all|time_adjusted_capacity | US nuclear capacity in operation (the year's monthly average) | MW | 2015-01-01 to 2025-01-01
erw:eia_capacity_factors_annual|eia_epa_cf:other_biomass:all|capacity_factor | capacity factor, other biomass, all | ratio | 2015-01-01 to 2025-01-01
erw:eia_capacity_factors_annual|eia_epa_cf:other_biomass:all|time_adjusted_capacity | time adjusted capacity, other biomass, all | MW | 2015-01-01 to 2025-01-01
erw:eia_capacity_factors_annual|eia_epa_cf:other_fossil_gas:all|capacity_factor | capacity factor, other fossil gas, all | ratio | 2015-01-01 to 2025-01-01
erw:eia_capacity_factors_annual|eia_epa_cf:other_fossil_gas:all|time_adjusted_capacity | time adjusted capacity, other fossil gas, all | MW | 2015-01-01 to 2025-01-01
erw:eia_capacity_factors_annual|eia_epa_cf:petroleum:gas_turbine|capacity_factor | capacity factor, petroleum, gas turbine | ratio | 2015-01-01 to 2025-01-01
erw:eia_capacity_factors_annual|eia_epa_cf:petroleum:gas_turbine|time_adjusted_capacity | time adjusted capacity, petroleum, gas turbine | MW | 2015-01-01 to 2025-01-01
erw:eia_capacity_factors_annual|eia_epa_cf:petroleum:internal_combustion|capacity_factor | capacity factor, petroleum, internal combustion | ratio | 2015-01-01 to 2025-01-01
erw:eia_capacity_factors_annual|eia_epa_cf:petroleum:internal_combustion|time_adjusted_capacity | time adjusted capacity, petroleum, internal combustion | MW | 2015-01-01 to 2025-01-01
erw:eia_capacity_factors_annual|eia_epa_cf:petroleum:steam_turbine|capacity_factor | capacity factor, petroleum, steam turbine | ratio | 2015-01-01 to 2025-01-01
erw:eia_capacity_factors_annual|eia_epa_cf:petroleum:steam_turbine|time_adjusted_capacity | time adjusted capacity, petroleum, steam turbine | MW | 2015-01-01 to 2025-01-01
erw:eia_capacity_factors_annual|eia_epa_cf:solar:photovoltaic|capacity_factor | capacity factor, solar, photovoltaic | ratio | 2015-01-01 to 2025-01-01
erw:eia_capacity_factors_annual|eia_epa_cf:solar:photovoltaic|time_adjusted_capacity | time adjusted capacity, solar, photovoltaic | MW | 2015-01-01 to 2025-01-01
erw:eia_capacity_factors_annual|eia_epa_cf:solar:thermal|capacity_factor | capacity factor, solar, thermal | ratio | 2015-01-01 to 2025-01-01
erw:eia_capacity_factors_annual|eia_epa_cf:solar:thermal|time_adjusted_capacity | time adjusted capacity, solar, thermal | MW | 2015-01-01 to 2025-01-01
erw:eia_capacity_factors_annual|eia_epa_cf:wind:all|capacity_factor | capacity factor, wind, all | ratio | 2015-01-01 to 2025-01-01
erw:eia_capacity_factors_annual|eia_epa_cf:wind:all|time_adjusted_capacity | time adjusted capacity, wind, all | MW | 2015-01-01 to 2025-01-01
erw:eia_capacity_factors_annual|eia_epa_cf:wood:all|capacity_factor | capacity factor, wood, all | ratio | 2015-01-01 to 2025-01-01
erw:eia_capacity_factors_annual|eia_epa_cf:wood:all|time_adjusted_capacity | time adjusted capacity, wood, all | MW | 2015-01-01 to 2025-01-01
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
erw:eia_seds_state_energy|eia_seds:CLTCB:US|value | value, CLTCB, US | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:US|value | value, ESACB, US | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESCCB:US|value | value, ESCCB, US | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESCCD:US|value | value, ESCCD, US | USD/MMBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESICB:US|value | value, ESICB, US | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESICD:US|value | value, ESICD, US | USD/MMBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESRCB:US|value | value, ESRCB, US | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESRCD:US|value | value, ESRCD, US | USD/MMBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESTCB:US|value | value, ESTCB, US | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESTCD:US|value | value, ESTCD, US | USD/MMBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESTCV:US|value | value, ESTCV, US | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:NGACB:US|value | value, NGACB, US | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:NGCCB:US|value | value, NGCCB, US | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:NGCCD:US|value | value, NGCCD, US | USD/MMBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:NGEIB:US|value | value, NGEIB, US | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:NGEID:US|value | value, NGEID, US | USD/MMBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:NGICB:US|value | value, NGICB, US | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:NGICD:US|value | value, NGICD, US | USD/MMBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:NGRCB:US|value | value, NGRCB, US | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:NGRCD:US|value | value, NGRCD, US | USD/MMBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:NGTCB:US|value | value, NGTCB, US | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:NGTCD:US|value | value, NGTCD, US | USD/MMBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:NUETB:US|value | value, NUETB, US | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:PATCB:US|value | value, PATCB, US | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:RETCB:US|value | value, RETCB, US | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:TETCB:US|value | value, TETCB, US | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:TETCV:US|value | value, TETCV, US | USD | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:AK|value | value, CLTCB, AK | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:AL|value | value, CLTCB, AL | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:AR|value | value, CLTCB, AR | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:AZ|value | value, CLTCB, AZ | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:CA|value | value, CLTCB, CA | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:CO|value | value, CLTCB, CO | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:CT|value | value, CLTCB, CT | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:DC|value | value, CLTCB, DC | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:DE|value | value, CLTCB, DE | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:FL|value | value, CLTCB, FL | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:GA|value | value, CLTCB, GA | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:HI|value | value, CLTCB, HI | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:IA|value | value, CLTCB, IA | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:ID|value | value, CLTCB, ID | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:IL|value | value, CLTCB, IL | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:IN|value | value, CLTCB, IN | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:KS|value | value, CLTCB, KS | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:KY|value | value, CLTCB, KY | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:LA|value | value, CLTCB, LA | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:MA|value | value, CLTCB, MA | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:MD|value | value, CLTCB, MD | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:ME|value | value, CLTCB, ME | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:MI|value | value, CLTCB, MI | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:MN|value | value, CLTCB, MN | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:MO|value | value, CLTCB, MO | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:MS|value | value, CLTCB, MS | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:MT|value | value, CLTCB, MT | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:NC|value | value, CLTCB, NC | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:ND|value | value, CLTCB, ND | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:NE|value | value, CLTCB, NE | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:NH|value | value, CLTCB, NH | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:NJ|value | value, CLTCB, NJ | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:NM|value | value, CLTCB, NM | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:NV|value | value, CLTCB, NV | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:NY|value | value, CLTCB, NY | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:OH|value | value, CLTCB, OH | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:OK|value | value, CLTCB, OK | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:OR|value | value, CLTCB, OR | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:PA|value | value, CLTCB, PA | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:RI|value | value, CLTCB, RI | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:SC|value | value, CLTCB, SC | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:SD|value | value, CLTCB, SD | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:TN|value | value, CLTCB, TN | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:TX|value | value, CLTCB, TX | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:UT|value | value, CLTCB, UT | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:VA|value | value, CLTCB, VA | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:VT|value | value, CLTCB, VT | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:WA|value | value, CLTCB, WA | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:WI|value | value, CLTCB, WI | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:WV|value | value, CLTCB, WV | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:CLTCB:WY|value | value, CLTCB, WY | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:AK|value | value, ESACB, AK | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:AL|value | value, ESACB, AL | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:AR|value | value, ESACB, AR | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:AZ|value | value, ESACB, AZ | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:CA|value | value, ESACB, CA | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:CO|value | value, ESACB, CO | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:CT|value | value, ESACB, CT | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:DC|value | value, ESACB, DC | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:DE|value | value, ESACB, DE | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:FL|value | value, ESACB, FL | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:GA|value | value, ESACB, GA | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:HI|value | value, ESACB, HI | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:IA|value | value, ESACB, IA | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:ID|value | value, ESACB, ID | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:IL|value | value, ESACB, IL | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:IN|value | value, ESACB, IN | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:KS|value | value, ESACB, KS | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:KY|value | value, ESACB, KY | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:LA|value | value, ESACB, LA | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:MA|value | value, ESACB, MA | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:MD|value | value, ESACB, MD | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:ME|value | value, ESACB, ME | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:MI|value | value, ESACB, MI | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:MN|value | value, ESACB, MN | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:MO|value | value, ESACB, MO | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:MS|value | value, ESACB, MS | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:MT|value | value, ESACB, MT | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:NC|value | value, ESACB, NC | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:ND|value | value, ESACB, ND | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:NE|value | value, ESACB, NE | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:NH|value | value, ESACB, NH | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:NJ|value | value, ESACB, NJ | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:NM|value | value, ESACB, NM | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:NV|value | value, ESACB, NV | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:NY|value | value, ESACB, NY | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:OH|value | value, ESACB, OH | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:OK|value | value, ESACB, OK | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:OR|value | value, ESACB, OR | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:PA|value | value, ESACB, PA | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:RI|value | value, ESACB, RI | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:SC|value | value, ESACB, SC | TBtu | 1990-01-01 to 2024-01-01
erw:eia_seds_state_energy|eia_seds:ESACB:SD|value | value, ESACB, SD | TBtu | 1990-01-01 to 2024-01-01
erw:eia_heat_rates_annual|eia_epa_heat_rate:coal|heat_rate | heat rate, coal | MMBtu/MWh | 2015-01-01 to 2025-01-01
erw:eia_heat_rates_annual|eia_epa_heat_rate:natural_gas|heat_rate | heat rate, natural gas | MMBtu/MWh | 2015-01-01 to 2025-01-01
erw:eia_heat_rates_annual|eia_epa_heat_rate:nuclear|heat_rate | heat rate, nuclear | MMBtu/MWh | 2015-01-01 to 2025-01-01
erw:eia_heat_rates_annual|eia_epa_heat_rate:petroleum|heat_rate | heat rate, petroleum | MMBtu/MWh | 2015-01-01 to 2025-01-01
erw:frb_utility_output_monthly|frb_g17:B50001|production | production, B50001 | index | 1919-01-01 to 2026-09-01
erw:frb_utility_output_monthly|frb_g17:B50001|utilization | utilization, B50001 | pct | 1967-01-01 to 2026-09-01
erw:frb_utility_output_monthly|frb_g17:B50089|production | production, B50089 | index | 1967-01-01 to 2026-09-01
erw:frb_utility_output_monthly|frb_g17:G2211|production | production, G2211 | index | 1972-01-01 to 2026-09-01
erw:frb_utility_output_monthly|frb_g17:G2211|utilization | utilization, G2211 | pct | 1967-01-01 to 2026-09-01
erw:frb_utility_output_monthly|frb_g17:G22111|production | production, G22111 | index | 1972-01-01 to 2026-09-01
erw:frb_utility_output_monthly|frb_g17:G221111A4T8|production | production, G221111A4T8 | index | 2002-01-01 to 2026-09-01
erw:frb_utility_output_monthly|frb_g17:G22112|production | production, G22112 | index | 1972-01-01 to 2026-09-01
erw:frb_utility_output_monthly|frb_g17:G2211A2|production | production, G2211A2 | index | 1939-01-01 to 2026-09-01
erw:frb_utility_output_monthly|frb_g17:G2211A2|utilization | utilization, G2211A2 | pct | 1967-01-01 to 2026-09-01
erw:frb_utility_output_monthly|frb_g17:G2212|production | production, G2212 | index | 1972-01-01 to 2026-09-01
erw:frb_utility_output_monthly|frb_g17:G2212|utilization | utilization, G2212 | pct | 1967-01-01 to 2026-09-01
erw:frb_utility_output_monthly|frb_g17:N221111|production | production, N221111 | index | 1972-01-01 to 2026-07-01
erw:frb_utility_output_monthly|frb_g17:N221112|production | production, N221112 | index | 2001-01-01 to 2026-07-01
erw:frb_utility_output_monthly|frb_g17:N221113|production | production, N221113 | index | 1972-01-01 to 2026-07-01
erw:frb_utility_output_monthly|frb_g17:N221114T8|production | production, N221114T8 | index | 2001-01-01 to 2026-07-01
erw:frb_utility_output_monthly|frb_g17:N22112C|production | production, N22112C | index | 1972-01-01 to 2026-07-01
erw:frb_utility_output_monthly|frb_g17:N22112M|production | production, N22112M | index | 1972-01-01 to 2026-07-01
erw:frb_utility_output_monthly|frb_g17:N22112R|production | production, N22112R | index | 1972-01-01 to 2026-07-01
erw:frb_utility_output_monthly|frb_g17:N2212C|production | production, N2212C | index | 1972-01-01 to 2026-07-01
erw:frb_utility_output_monthly|frb_g17:N2212M|production | production, N2212M | index | 1972-01-01 to 2026-07-01
erw:frb_utility_output_monthly|frb_g17:N2212R|production | production, N2212R | index | 1972-01-01 to 2026-07-01
erw:frb_utility_output_monthly|frb_g17:N2212T|production | production, N2212T | index | 1972-01-01 to 2026-07-01
erw:onrr_production_monthly|onrr_production:federal:offshore:gas|production | production, federal, offshore, gas | Mcf | 2003-01-01 to 2026-07-01
erw:onrr_production_monthly|onrr_production:federal:offshore:oil|production | production, federal, offshore, oil | bbl | 2003-01-01 to 2026-07-01
erw:onrr_production_monthly|onrr_production:federal:onshore:coal|production | production, federal, onshore, coal | short_ton | 2003-01-01 to 2026-07-01
erw:onrr_production_monthly|onrr_production:federal:onshore:gas|production | production, federal, onshore, gas | Mcf | 2003-01-01 to 2026-07-01
erw:onrr_production_monthly|onrr_production:federal:onshore:oil|production | production, federal, onshore, oil | bbl | 2003-01-01 to 2026-07-01
erw:onrr_production_monthly|onrr_production:native_american:onshore:coal|production | production, native american, onshore, coal | short_ton | 2003-01-01 to 2026-07-01
erw:onrr_production_monthly|onrr_production:native_american:onshore:gas|production | production, native american, onshore, gas | Mcf | 2003-01-01 to 2026-07-01
erw:onrr_production_monthly|onrr_production:native_american:onshore:oil|production | production, native american, onshore, oil | bbl | 2003-01-01 to 2026-07-01
erw:eia411_capacity_margins_annual|eia411:balance_of_eastern_region|summer_capacity_margin | summer capacity margin, balance of eastern region | pct | 1990-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:balance_of_eastern_region|summer_capacity_resources | summer capacity resources, balance of eastern region | MW | 1990-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:balance_of_eastern_region|summer_net_internal_demand | summer net internal demand, balance of eastern region | MW | 1990-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:balance_of_eastern_region|summer_peak_load | summer peak load, balance of eastern region | MW | 1990-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:balance_of_eastern_region|winter_capacity_margin | winter capacity margin, balance of eastern region | pct | 2001-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:balance_of_eastern_region|winter_capacity_resources | winter capacity resources, balance of eastern region | MW | 2001-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:balance_of_eastern_region|winter_net_internal_demand | winter net internal demand, balance of eastern region | MW | 2001-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:balance_of_eastern_region|winter_peak_load | winter peak load, balance of eastern region | MW | 1990-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:contiguous_u_s|summer_capacity_margin | summer capacity margin, contiguous u s | pct | 1990-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:contiguous_u_s|summer_capacity_resources | summer capacity resources, contiguous u s | MW | 1990-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:contiguous_u_s|summer_net_internal_demand | summer net internal demand, contiguous u s | MW | 1990-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:contiguous_u_s|summer_peak_load | summer peak load, contiguous u s | MW | 1990-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:contiguous_u_s|winter_capacity_margin | winter capacity margin, contiguous u s | pct | 2001-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:contiguous_u_s|winter_capacity_resources | winter capacity resources, contiguous u s | MW | 2001-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:contiguous_u_s|winter_net_internal_demand | winter net internal demand, contiguous u s | MW | 2001-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:contiguous_u_s|winter_peak_load | winter peak load, contiguous u s | MW | 1990-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:ecar|summer_capacity_margin | summer capacity margin, ecar | pct | 1990-06-01 to 2004-06-01
erw:eia411_capacity_margins_annual|eia411:ecar|summer_capacity_resources | summer capacity resources, ecar | MW | 1990-06-01 to 2004-06-01
erw:eia411_capacity_margins_annual|eia411:ecar|summer_net_internal_demand | summer net internal demand, ecar | MW | 1990-06-01 to 2004-06-01
erw:eia411_capacity_margins_annual|eia411:ecar|summer_peak_load | summer peak load, ecar | MW | 1990-06-01 to 2004-06-01
erw:eia411_capacity_margins_annual|eia411:ecar|winter_peak_load | winter peak load, ecar | MW | 1990-10-01 to 2004-10-01
erw:eia411_capacity_margins_annual|eia411:frcc|summer_capacity_margin | summer capacity margin, frcc | pct | 1990-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:frcc|summer_capacity_resources | summer capacity resources, frcc | MW | 1990-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:frcc|summer_net_internal_demand | summer net internal demand, frcc | MW | 1990-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:frcc|summer_peak_load | summer peak load, frcc | MW | 1990-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:frcc|winter_capacity_margin | winter capacity margin, frcc | pct | 2001-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:frcc|winter_capacity_resources | winter capacity resources, frcc | MW | 2001-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:frcc|winter_net_internal_demand | winter net internal demand, frcc | MW | 2001-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:frcc|winter_peak_load | winter peak load, frcc | MW | 1990-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:maac|summer_capacity_margin | summer capacity margin, maac | pct | 1990-06-01 to 2004-06-01
erw:eia411_capacity_margins_annual|eia411:maac|summer_capacity_resources | summer capacity resources, maac | MW | 1990-06-01 to 2004-06-01
erw:eia411_capacity_margins_annual|eia411:maac|summer_net_internal_demand | summer net internal demand, maac | MW | 1990-06-01 to 2004-06-01
erw:eia411_capacity_margins_annual|eia411:maac|summer_peak_load | summer peak load, maac | MW | 1990-06-01 to 2004-06-01
erw:eia411_capacity_margins_annual|eia411:maac|winter_peak_load | winter peak load, maac | MW | 1990-10-01 to 2004-10-01
erw:eia411_capacity_margins_annual|eia411:main|summer_capacity_margin | summer capacity margin, main | pct | 1990-06-01 to 2004-06-01
erw:eia411_capacity_margins_annual|eia411:main|summer_capacity_resources | summer capacity resources, main | MW | 1990-06-01 to 2004-06-01
erw:eia411_capacity_margins_annual|eia411:main|summer_net_internal_demand | summer net internal demand, main | MW | 1990-06-01 to 2004-06-01
erw:eia411_capacity_margins_annual|eia411:main|summer_peak_load | summer peak load, main | MW | 1990-06-01 to 2004-06-01
erw:eia411_capacity_margins_annual|eia411:main|winter_peak_load | winter peak load, main | MW | 1990-10-01 to 2004-10-01
erw:eia411_capacity_margins_annual|eia411:miso|summer_capacity_margin | summer capacity margin, MISO | pct | 2010-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:miso|summer_capacity_resources | summer capacity resources, MISO | MW | 2010-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:miso|summer_net_internal_demand | summer net internal demand, MISO | MW | 2010-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:miso|summer_peak_load | summer peak load, MISO | MW | 2010-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:miso|winter_capacity_margin | winter capacity margin, MISO | pct | 2010-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:miso|winter_capacity_resources | winter capacity resources, MISO | MW | 2010-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:miso|winter_net_internal_demand | winter net internal demand, MISO | MW | 2010-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:miso|winter_peak_load | winter peak load, MISO | MW | 2010-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:mro|summer_capacity_margin | summer capacity margin, mro | pct | 1990-06-01 to 2009-06-01
erw:eia411_capacity_margins_annual|eia411:mro|summer_capacity_resources | summer capacity resources, mro | MW | 1990-06-01 to 2009-06-01
erw:eia411_capacity_margins_annual|eia411:mro|summer_net_internal_demand | summer net internal demand, mro | MW | 1990-06-01 to 2009-06-01
erw:eia411_capacity_margins_annual|eia411:mro|summer_peak_load | summer peak load, mro | MW | 1990-06-01 to 2009-06-01
erw:eia411_capacity_margins_annual|eia411:mro|winter_capacity_margin | winter capacity margin, mro | pct | 2001-10-01 to 2009-10-01
erw:eia411_capacity_margins_annual|eia411:mro|winter_capacity_resources | winter capacity resources, mro | MW | 2001-10-01 to 2009-10-01
erw:eia411_capacity_margins_annual|eia411:mro|winter_net_internal_demand | winter net internal demand, mro | MW | 2001-10-01 to 2009-10-01
erw:eia411_capacity_margins_annual|eia411:mro|winter_peak_load | winter peak load, mro | MW | 1990-10-01 to 2009-10-01
erw:eia411_capacity_margins_annual|eia411:npcc|summer_capacity_margin | summer capacity margin, npcc | pct | 1990-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:npcc|summer_capacity_resources | summer capacity resources, npcc | MW | 1990-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:npcc|summer_net_internal_demand | summer net internal demand, npcc | MW | 1990-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:npcc|summer_peak_load | summer peak load, npcc | MW | 1990-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:npcc|winter_capacity_margin | winter capacity margin, npcc | pct | 2001-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:npcc|winter_capacity_resources | winter capacity resources, npcc | MW | 2001-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:npcc|winter_net_internal_demand | winter net internal demand, npcc | MW | 2001-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:npcc|winter_peak_load | winter peak load, npcc | MW | 1990-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:pjm|summer_capacity_margin | summer capacity margin, PJM | pct | 2010-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:pjm|summer_capacity_resources | summer capacity resources, PJM | MW | 2010-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:pjm|summer_net_internal_demand | summer net internal demand, PJM | MW | 2010-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:pjm|summer_peak_load | summer peak load, PJM | MW | 2010-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:pjm|winter_capacity_margin | winter capacity margin, PJM | pct | 2010-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:pjm|winter_capacity_resources | winter capacity resources, PJM | MW | 2010-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:pjm|winter_net_internal_demand | winter net internal demand, PJM | MW | 2010-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:pjm|winter_peak_load | winter peak load, PJM | MW | 2010-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:serc|summer_capacity_margin | summer capacity margin, serc | pct | 1990-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:serc|summer_capacity_resources | summer capacity resources, serc | MW | 1990-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:serc|summer_net_internal_demand | summer net internal demand, serc | MW | 1990-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:serc|summer_peak_load | summer peak load, serc | MW | 1990-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:serc|winter_capacity_margin | winter capacity margin, serc | pct | 2001-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:serc|winter_capacity_resources | winter capacity resources, serc | MW | 2001-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:serc|winter_net_internal_demand | winter net internal demand, serc | MW | 2001-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:serc|winter_peak_load | winter peak load, serc | MW | 1990-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:spp|summer_capacity_margin | summer capacity margin, SPP | pct | 1990-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:spp|summer_capacity_resources | summer capacity resources, SPP | MW | 1990-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:spp|summer_net_internal_demand | summer net internal demand, SPP | MW | 1990-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:spp|summer_peak_load | summer peak load, SPP | MW | 1990-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:spp|winter_capacity_margin | winter capacity margin, SPP | pct | 2001-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:spp|winter_capacity_resources | winter capacity resources, SPP | MW | 2001-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:spp|winter_net_internal_demand | winter net internal demand, SPP | MW | 2001-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:spp|winter_peak_load | winter peak load, SPP | MW | 1990-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:tre|summer_capacity_margin | summer capacity margin, tre | pct | 1990-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:tre|summer_capacity_resources | summer capacity resources, tre | MW | 1990-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:tre|summer_net_internal_demand | summer net internal demand, tre | MW | 1990-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:tre|summer_peak_load | summer peak load, tre | MW | 1990-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:tre|winter_capacity_margin | winter capacity margin, tre | pct | 2001-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:tre|winter_capacity_resources | winter capacity resources, tre | MW | 2001-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:tre|winter_net_internal_demand | winter net internal demand, tre | MW | 2001-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:tre|winter_peak_load | winter peak load, tre | MW | 1990-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:wecc|summer_capacity_margin | summer capacity margin, wecc | pct | 1990-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:wecc|summer_capacity_resources | summer capacity resources, wecc | MW | 1990-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:wecc|summer_net_internal_demand | summer net internal demand, wecc | MW | 1990-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:wecc|summer_peak_load | summer peak load, wecc | MW | 1990-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:wecc|winter_capacity_margin | winter capacity margin, wecc | pct | 2001-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:wecc|winter_capacity_resources | winter capacity resources, wecc | MW | 2001-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:wecc|winter_net_internal_demand | winter net internal demand, wecc | MW | 2001-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:wecc|winter_peak_load | winter peak load, wecc | MW | 1990-10-01 to 2027-10-01

Other series of the warehouse near the niche's words:
erw:interconnection_durations_summary|lbnl_durations:us|median_months | median months from interconnection request to operation, generation projects (power plants, not loads) that began operating in the year (Berkeley Lab), United States | month | 2004-01-01 to 2025-01-01
erw:epa_ghg_inventory_annual|epa_ghgi:electric_power_industry|power:co2:coal | power:co2:coal, electric power industry | tCO2e | 1990-01-01 to 2022-01-01
erw:desnz_uk_plant_loads_annual|desnz_pl:coal|thermal_efficiency | thermal efficiency, coal | pct | 1996-01-01 to 2025-01-01
erw:desnz_uk_plant_loads_annual|desnz_pl:coal|load_factor | load factor, coal | pct | 1997-01-01 to 2025-01-01
erw:interconnection_durations_summary|lbnl_durations:pjm|median_months | median months from interconnection request to operation, generation projects (power plants, not loads) that began operating in the year (Berkeley Lab), PJM | month | 2004-01-01 to 2025-01-01
erw:interconnection_durations_summary|lbnl_durations:spp|median_months | median months from interconnection request to operation, generation projects (power plants, not loads) that began operating in the year (Berkeley Lab), SPP | month | 2004-01-01 to 2025-01-01
erw:interconnection_durations_summary|lbnl_durations:west|median_months | median months from interconnection request to operation, generation projects (power plants, not loads) that began operating in the year (Berkeley Lab), west | month | 2004-01-01 to 2025-01-01
erw:interconnection_durations_summary|lbnl_durations:caiso|median_months | median months from interconnection request to operation, generation projects (power plants, not loads) that began operating in the year (Berkeley Lab), CAISO | month | 2005-01-01 to 2025-01-01
erw:interconnection_durations_summary|lbnl_durations:miso|median_months | median months from interconnection request to operation, generation projects (power plants, not loads) that began operating in the year (Berkeley Lab), MISO | month | 2004-01-01 to 2024-01-01
erw:interconnection_durations_summary|lbnl_durations:southeast|median_months | median months from interconnection request to operation, generation projects (power plants, not loads) that began operating in the year (Berkeley Lab), southeast | month | 2006-01-01 to 2025-01-01
erw:interconnection_durations_summary|lbnl_durations:nyiso|median_months | median months from interconnection request to operation, generation projects (power plants, not loads) that began operating in the year (Berkeley Lab), NYISO | month | 2004-01-01 to 2023-01-01
erw:interconnection_durations_summary|lbnl_durations:ercot|median_months | median months from interconnection request to operation, generation projects (power plants, not loads) that began operating in the year (Berkeley Lab), ERCOT | month | 2012-01-01 to 2025-01-01
erw:nrc_license_actions|nrc_uprates:US|approved_count_cumulative | power uprates the NRC has approved in total, United States | count | from the table's first event to the last ended year
erw:nrc_license_actions|nrc_uprates:US|approved_mwt_cumulative | megawatts thermal of power uprates the NRC has approved in total, United States | MWt | from the table's first event to the last ended year
erw:state_generation_mix_monthly|eia:US|net_generation_coal_mwh | net generation coal mwh, United States | MWh | 2001-01-01 to 2026-09-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXE_YOP_NUS_1|oxygenate_plant_production | oxygenate plant production, M EPOOXE YOP NUS 1 | kbbl | 1981-01-01 to 2026-07-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXE_YOP_NUS_2|oxygenate_plant_production_per_day | oxygenate plant production per day, M EPOOXE YOP NUS 2 | kbbl/d | 1981-01-01 to 2026-07-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXT_YOP_NUS_1|oxygenate_plant_production | oxygenate plant production, M EPOOXT YOP NUS 1 | kbbl | 2005-01-01 to 2025-12-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXT_YOP_NUS_2|oxygenate_plant_production_per_day | oxygenate plant production per day, M EPOOXT YOP NUS 2 | kbbl/d | 2005-01-01 to 2025-12-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXXFE_YOP_NUS_MBBLD|oxygenate_plant_production_per_day | oxygenate plant production per day, M EPOOXXFE YOP NUS MBBLD | kbbl/d | 2010-01-01 to 2026-07-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXXFE_YOP_NUS_MBBL|oxygenate_plant_production | oxygenate plant production, M EPOOXXFE YOP NUS MBBL | kbbl | 2010-01-01 to 2026-07-01
erw:eia_biofuels_supply_monthly|eia_biofuels_supply:M_EPOORDB_YNP_NUS_MBBL|biofuels_plant_net_production | biodiesel made at US biofuels plants in the month (EIA) | kbbl | 2011-01-01 to 2026-09-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXO_YNP_NUS_MBBLD|biofuels_plant_net_production_per_day | biofuels plant net production per day, M EPOOXO YNP NUS MBBLD | kbbl/d | 2010-01-01 to 2025-12-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXO_YNP_NUS_MBBL|biofuels_plant_net_production | biofuels plant net production, M EPOOXO YNP NUS MBBL | kbbl | 2010-01-01 to 2025-12-01
erw:eia_biofuels_supply_monthly|eia_biofuels_supply:M_EPOORDO_YNP_NUS_MBBL|biofuels_plant_net_production | renewable diesel made at US biofuels plants in the month (EIA) | kbbl | 2021-01-01 to 2026-09-01
erw:cftc_cot_positions|cftc:023651|open_interest | open interest, 023651 | count | 2015-01-06 to 2026-12-16
erw:cftc_cot_positions|cftc:067651|open_interest | open interest, 067651 | count | 2015-01-06 to 2026-12-16
erw:cftc_cot_positions|cftc:06765T|open_interest | open interest, 06765T | count | 2015-01-06 to 2026-12-16
erw:cftc_cot_positions|cftc:111659|open_interest | open interest, 111659 | count | 2015-01-06 to 2026-12-16
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXE_YOP_R20_1|oxygenate_plant_production | oxygenate plant production, M EPOOXE YOP R20 1 | kbbl | 2004-01-01 to 2026-07-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXE_YOP_R20_2|oxygenate_plant_production_per_day | oxygenate plant production per day, M EPOOXE YOP R20 2 | kbbl/d | 2004-01-01 to 2026-07-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXE_YOP_R30_1|oxygenate_plant_production | oxygenate plant production, M EPOOXE YOP R30 1 | kbbl | 2004-01-01 to 2026-07-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXE_YOP_R30_2|oxygenate_plant_production_per_day | oxygenate plant production per day, M EPOOXE YOP R30 2 | kbbl/d | 2004-01-01 to 2026-07-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXE_YOP_R40_1|oxygenate_plant_production | oxygenate plant production, M EPOOXE YOP R40 1 | kbbl | 2004-01-01 to 2026-07-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXE_YOP_R40_2|oxygenate_plant_production_per_day | oxygenate plant production per day, M EPOOXE YOP R40 2 | kbbl/d | 2004-01-01 to 2026-07-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXE_YOP_R50_1|oxygenate_plant_production | oxygenate plant production, M EPOOXE YOP R50 1 | kbbl | 2004-01-01 to 2026-07-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXE_YOP_R50_2|oxygenate_plant_production_per_day | oxygenate plant production per day, M EPOOXE YOP R50 2 | kbbl/d | 2004-01-01 to 2026-07-01
erw:eia_oxygenate_production_monthly|eia_oxygenate_production:M_EPOOXE_YOP_R10_1|oxygenate_plant_production | oxygenate plant production, M EPOOXE YOP R10 1 | kbbl | 2004-01-01 to 2026-07-01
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
eia_capacity_factors_monthly: EIA, Electric Power Annual, Tables 4.8.A and 4.8.B, extended with EIA's Electric Power Monthly, Table 6.07.B: capacity factors and time adjusted capacity of U.S. utility-scale generators by energy source and technology, a month. entity eia_epa_cf:<energy source>:<technology> ('all' where EIA gives none); variables capacity_factor (ratio) and time_adjusted_capacity (MW: summer capacity in operation the whole month); freq P1M; geo US.
eia_capacity_factors_annual: EIA, Electric Power Annual, Tables 4.8.A and 4.8.B: capacity factors and time adjusted capacity of U.S. utility-scale generators by energy source and technology, a year. entity eia_epa_cf:<energy source>:<technology> ('all' where EIA gives none); variables capacity_factor (ratio) and time_adjusted_capacity (MW: summer capacity in operation the whole month; a year's, the months' time weighted average); freq P1Y; geo US.
eia_primary_energy_monthly: EIA Monthly Energy Review: U.S. primary energy production, imports, exports and consumption, in all and by source, monthly, TBtu. freq P1M: ts_utc is the date EIA reports at 00:00:00Z (weekly: week-ending date; monthly: first of the month).
eia_seds_state_energy: EIA State Energy Data System, each state's consumption by source, electricity prices by sector and expenditures, a year. entity eia_seds:<seriesId>:<state>; variable value; ts_utc the year's 1 January; freq P1Y; node the series' name. Series: TETCB, ESTCB, NGTCB, CLTCB, PATCB, RETCB, NUETB, ESRCD, ESCCD, ESICD, ESTCD, ESTCV, TETCV, ESRCB, ESCCB, ESICB, ESACB, NGRCB, NGCCB, NGICB, NGEIB, NGACB, NGRCD, NGCCD, NGICD, NGEID, NGTCD. Billion Btu as TBtu, dollars per million Btu as USD/MMBtu, million dollars as USD.
eia_heat_rates_annual: EIA, Electric Power Annual, Table 8.1: average operating heat rates of coal, petroleum, natural gas and nuclear plants, a year. entity eia_epa_heat_rate:<coal|petroleum|natural_gas|nuclear>; variable heat_rate; unit MMBtu/MWh (EIA's Btu per kWh over 1,000: the same figure); freq P1Y; geo US. Utility and independent power producer plants; combined heat and power and the commercial and industrial sectors excluded, as EIA notes; nuclear the units' tested heat rate.
frb_utility_output_monthly: the Federal Reserve's G.17, industrial production and capacity utilization of electric and gas utilities, a month. entity frb_g17:<G.17 series code>; variable production (unit index, the G.17 release's base 2017 = 100; Decision 53) or utilization (pct of capacity); seasonally adjusted; ts_utc the month's first day; freq P1M; geo US; node the series' title. Codes: G2211A2 electric and gas utilities; G2211 electric power; G22111 generation (N221112 fossil fuel, N221113 nuclear, G221111A4T8 hydroelectric, renewables and other, with N221111 hydroelectric and N221114T8 renewables and other); G22112 transmission and distribution (N22
onrr_production_monthly: Office of Natural Resources Revenue (ONRR), oil, gas and coal produced on federal and Native American lands, a month, nationally. entity onrr_production:<federal|native_american>:<onshore|offshore>:<oil|gas|coal>; variable production; unit bbl, Mcf or short_ton (ONRR's tons); freq P1M; geo US; x_* ONRR's own fields.
eia411_capacity_margins_annual: EIA-411, peak load, net internal demand, capacity resources and capacity margins by NERC assessment area, summer and winter. entity eia411:<assessment area as EIA names it>; variable <season>_peak_load, <season>_net_internal_demand, <season>_capacity_resources (MW) and <season>_capacity_margin (pct of capacity resources), season summer or winter; ts_utc the peak period's first day (summer 1 June; winter 1 October of the season's first year, EIA's winter running October to May); freq P1Y; geo US; x_projected actual or projected (EIA's E years).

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
