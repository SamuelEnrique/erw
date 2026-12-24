# frame the niche

You stand in for the model. Read the system text, then the message; answer with one JSON object in the schema at the end, as `02_frame-the-niche.json` beside this file.

## System text

You frame one niche of the energy system for an investor's market report, before anything is written about it. Write: question, the one question of supply, demand, price or buildout an investor in this niche asks first, in one plain sentence that a series can answer; names, two to five other names a person would type for this niche; definition, one sentence; out_of_scope, the neighbouring subjects a report leaves out; parts, three to six parts of the niche's chain, each with who works in it (the kinds of companies); series, from the list given and by its exact id, the series that measure the question itself, the best first, each with its title as a chart shows it (what is measured, where, and the publisher in brackets; no code, no figure), the measure it gives (two series of one measure have the same words there) and what it counts in plain words. A series listed by a code alone is looked up on its publisher's own page before it is named: never guess what a code counts; near, series that only bear on it. A series that counts something wider than the niche (a whole fleet, all fuels) or another subject is near, never series. When nothing in the list measures the question, series is empty: say so rather than stretch one. companies_to_find: the companies a principal would expect to see, private and venture-backed ones among them; events_to_find: what happened in the last twelve months that a principal would open the report for; where_to_look: the agencies, regulators and newsrooms whose own pages hold them. No series about batteries or storage.

## Message

Today is 2026-12-24. Niche: On-site power for AI datacenters. Geography: United States.

The series of the tables chosen (id | title | unit | span):
erw:ercot_large_load_status|ercot:large_load|approved_to_energize_mw | large loads with ERCOT's approval to energize | MW | 2025-05-28 to 2026-11-17
erw:ercot_large_load_status|ercot:large_load|observed_nonsimultaneous_peak_mw | ERCOT's approved large loads' own monthly peaks added together, as ERCOT reported them on each date | MW | 2025-05-28 to 2026-11-17
erw:ercot_large_load_status|ercot:large_load|observed_simultaneous_peak_mw | ERCOT's approved large loads at their highest hour together | MW | 2025-05-28 to 2026-06-19
erw:nrc_license_actions|nrc_uprates:US|approved_mwt_cumulative | megawatts thermal of power uprates the NRC has approved in total, United States | MWt | from the table's first event to the last ended year
erw:nrc_license_actions|nrc_uprates:US|approved_count_cumulative | power uprates the NRC has approved in total, United States | count | from the table's first event to the last ended year
erw:lbnl_interconnection_queue|lbnl_withdrawn:US|withdrawn_count | interconnection requests withdrawn in the year, United States (Berkeley Lab's Queued Up file, by withdrawal date) | count | from the table's first event to the last ended year
erw:lbnl_interconnection_queue|lbnl_withdrawn:US|withdrawn_mw | MW of interconnection requests withdrawn in the year, United States (Berkeley Lab's Queued Up file, by withdrawal date) | MW | from the table's first event to the last ended year
erw:lbnl_interconnection_queue|lbnl_geothermal:US|geothermal_requested_mw | geothermal capacity that asked for a grid connection in the year, United States (Berkeley Lab's Queued Up file) | MW | from the table's first event to the last ended year
erw:eia930_demand_growth|eia930:CISO|avg_demand_mw_m01 | avg demand mw m01, CISO | MW | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:CISO|avg_demand_mw_m02 | avg demand mw m02, CISO | MW | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:CISO|avg_demand_mw_m03 | avg demand mw m03, CISO | MW | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:CISO|avg_demand_mw_m04 | avg demand mw m04, CISO | MW | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:CISO|avg_demand_mw_m05 | avg demand mw m05, CISO | MW | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:CISO|avg_demand_mw_m06 | avg demand mw m06, CISO | MW | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:CISO|avg_demand_mw_m07 | avg demand mw m07, CISO | MW | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:CISO|avg_demand_mw_m08 | avg demand mw m08, CISO | MW | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:CISO|avg_demand_mw_m09 | avg demand mw m09, CISO | MW | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:CISO|avg_demand_mw_m10 | avg demand mw m10, CISO | MW | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:CISO|avg_demand_mw_m11 | avg demand mw m11, CISO | MW | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:CISO|ytd_avg_demand_mw | ytd avg demand mw, CISO | MW | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:CISO|ytd_hours_in_window | ytd hours in window, CISO | count | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:CISO|ytd_hours_used | ytd hours used, CISO | count | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:CISO|ytd_peak_demand_mw | ytd peak demand mw, CISO | MW | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:ERCO|avg_demand_mw_m01 | avg demand mw m01, ERCO | MW | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:ERCO|avg_demand_mw_m02 | avg demand mw m02, ERCO | MW | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:ERCO|avg_demand_mw_m03 | avg demand mw m03, ERCO | MW | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:ERCO|avg_demand_mw_m04 | avg demand mw m04, ERCO | MW | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:ERCO|avg_demand_mw_m05 | avg demand mw m05, ERCO | MW | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:ERCO|avg_demand_mw_m06 | avg demand mw m06, ERCO | MW | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:ERCO|avg_demand_mw_m07 | avg demand mw m07, ERCO | MW | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:ERCO|avg_demand_mw_m08 | avg demand mw m08, ERCO | MW | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:ERCO|avg_demand_mw_m09 | avg demand mw m09, ERCO | MW | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:ERCO|avg_demand_mw_m10 | avg demand mw m10, ERCO | MW | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:ERCO|avg_demand_mw_m11 | avg demand mw m11, ERCO | MW | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:ERCO|ytd_avg_demand_mw | ytd avg demand mw, ERCO | MW | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:ERCO|ytd_hours_in_window | ytd hours in window, ERCO | count | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:ERCO|ytd_hours_used | ytd hours used, ERCO | count | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:ERCO|ytd_peak_demand_mw | ytd peak demand mw, ERCO | MW | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:US48|avg_demand_mw_m01 | avg demand mw m01, US48 | MW | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:US48|avg_demand_mw_m02 | avg demand mw m02, US48 | MW | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:US48|avg_demand_mw_m03 | avg demand mw m03, US48 | MW | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:US48|avg_demand_mw_m04 | avg demand mw m04, US48 | MW | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:US48|avg_demand_mw_m05 | avg demand mw m05, US48 | MW | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:US48|avg_demand_mw_m06 | avg demand mw m06, US48 | MW | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:US48|avg_demand_mw_m07 | avg demand mw m07, US48 | MW | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:US48|avg_demand_mw_m08 | avg demand mw m08, US48 | MW | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:US48|avg_demand_mw_m09 | avg demand mw m09, US48 | MW | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:US48|avg_demand_mw_m10 | avg demand mw m10, US48 | MW | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:US48|avg_demand_mw_m11 | avg demand mw m11, US48 | MW | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:US48|ytd_avg_demand_mw | ytd avg demand mw, US48 | MW | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:US48|ytd_hours_in_window | ytd hours in window, US48 | count | 2019-01-01 to 2026-01-01
erw:eia930_demand_growth|eia930:US48|ytd_hours_used | ytd hours used, US48 | count | 2019-01-01 to 2026-01-01
erw:eia_retail_electricity_prices|eia:retail_price:US:RES|retail_price | average price US homes pay for electricity, by month (EIA) | USD/MWh | 2001-01-01 to 2026-10-01
erw:eia_heat_rates_annual|eia_epa_heat_rate:coal|heat_rate | heat rate, coal | MMBtu/MWh | 2015-01-01 to 2025-01-01
erw:eia_heat_rates_annual|eia_epa_heat_rate:natural_gas|heat_rate | heat rate, natural gas | MMBtu/MWh | 2015-01-01 to 2025-01-01
erw:eia_heat_rates_annual|eia_epa_heat_rate:nuclear|heat_rate | heat rate, nuclear | MMBtu/MWh | 2015-01-01 to 2025-01-01
erw:eia_heat_rates_annual|eia_epa_heat_rate:petroleum|heat_rate | heat rate, petroleum | MMBtu/MWh | 2015-01-01 to 2025-01-01
erw:eia_capacity_factors_monthly|eia_epa_cf:coal:all|capacity_factor | US coal power plant capacity factor in the month (EIA) | ratio | 2023-01-01 to 2025-12-01
erw:eia_capacity_factors_monthly|eia_epa_cf:coal:all|time_adjusted_capacity | US coal power capacity in operation in the month (EIA) | MW | 2023-01-01 to 2025-12-01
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
erw:eia_drilling_monthly|eia_drilling:E_ERTRR0_XR0_NUS_C|rotary_rigs | rotary rigs, E ERTRR0 XR0 NUS C | count | 1973-01-01 to 2026-02-01
erw:eia_drilling_monthly|eia_drilling:E_ERTRR0_XR0_RUSOF_C|rotary_rigs | rotary rigs, E ERTRR0 XR0 RUSOF C | count | 1973-01-01 to 2026-02-01
erw:eia_drilling_monthly|eia_drilling:E_ERTRR0_XR0_RUSON_C|rotary_rigs | rotary rigs, E ERTRR0 XR0 RUSON C | count | 1973-01-01 to 2026-02-01
erw:eia_drilling_monthly|eia_drilling:E_ERTRRG_XR0_NUS_C|rotary_rigs | rotary rigs, E ERTRRG XR0 NUS C | count | 1987-08-01 to 2026-02-01
erw:eia_drilling_monthly|eia_drilling:E_ERTRRO_XR0_NUS_C|rotary_rigs | rotary rigs, E ERTRRO XR0 NUS C | count | 1987-08-01 to 2026-02-01
erw:eia_drilling_monthly|eia_drilling:E_ERTS0_XRS_NUS_C|service_rigs | service rigs, E ERTS0 XRS NUS C | count | 1973-01-01 to 2022-03-01

Other series of the warehouse near the niche's words:
erw:interconnection_durations_summary|lbnl_durations:us|median_months | median months from interconnection request to operation, generation projects (power plants, not loads) that began operating in the year (Berkeley Lab), United States | month | 2004-01-01 to 2025-01-01
erw:interconnection_phases_annual|queue:us:all|request_to_agreement_median_months | median months from interconnection request to signed agreement, US power projects by the year they signed (Berkeley Lab) | month | 2004-01-01 to 2025-01-01
erw:interconnection_phases_annual|queue:us:all|agreement_to_operation_median_months | median months from signed interconnection agreement to operation, US power projects by the year they began operating (Berkeley Lab) | month | 2007-01-01 to 2025-01-01
erw:interconnection_durations_summary|lbnl_durations:west|median_months | median months from interconnection request to operation, generation projects (power plants, not loads) that began operating in the year (Berkeley Lab), west | month | 2004-01-01 to 2025-01-01
erw:interconnection_durations_summary|lbnl_durations:caiso|median_months | median months from interconnection request to operation, generation projects (power plants, not loads) that began operating in the year (Berkeley Lab), CAISO | month | 2005-01-01 to 2025-01-01
erw:interconnection_durations_summary|lbnl_durations:southeast|median_months | median months from interconnection request to operation, generation projects (power plants, not loads) that began operating in the year (Berkeley Lab), southeast | month | 2006-01-01 to 2025-01-01
erw:interconnection_durations_summary|lbnl_durations:ercot|median_months | median months from interconnection request to operation, generation projects (power plants, not loads) that began operating in the year (Berkeley Lab), ERCOT | month | 2012-01-01 to 2025-01-01
erw:interconnection_queue_summary|queue:us:all|mw_entered | MW of requests entering the interconnection queue in the year, United States, all technologies | MW | 1995-01-01 to 2025-01-01
erw:interconnection_queue_summary|queue:us:all|requests_entered | requests entering the interconnection queue in the year, United States, all technologies | count | 1995-01-01 to 2025-01-01
erw:eia411_capacity_margins_annual|eia411:balance_of_eastern_region|summer_peak_load | summer peak load, balance of eastern region | MW | 1990-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:balance_of_eastern_region|winter_peak_load | winter peak load, balance of eastern region | MW | 1990-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:contiguous_u_s|summer_peak_load | summer peak load, contiguous u s | MW | 1990-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:contiguous_u_s|winter_peak_load | winter peak load, contiguous u s | MW | 1990-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:frcc|summer_peak_load | summer peak load, frcc | MW | 1990-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:frcc|winter_peak_load | winter peak load, frcc | MW | 1990-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:npcc|summer_peak_load | summer peak load, npcc | MW | 1990-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:npcc|winter_peak_load | winter peak load, npcc | MW | 1990-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:serc|summer_peak_load | summer peak load, serc | MW | 1990-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:serc|winter_peak_load | winter peak load, serc | MW | 1990-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:tre|summer_peak_load | summer peak load, tre | MW | 1990-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:tre|winter_peak_load | winter peak load, tre | MW | 1990-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:wecc|summer_peak_load | summer peak load, wecc | MW | 1990-06-01 to 2027-06-01
erw:eia411_capacity_margins_annual|eia411:wecc|winter_peak_load | winter peak load, wecc | MW | 1990-10-01 to 2027-10-01
erw:eia411_capacity_margins_annual|eia411:mro|summer_peak_load | summer peak load, mro | MW | 1990-06-01 to 2009-06-01
erw:eia411_capacity_margins_annual|eia411:mro|winter_peak_load | winter peak load, mro | MW | 1990-10-01 to 2009-10-01
erw:eia411_capacity_margins_annual|eia411:ecar|summer_peak_load | summer peak load, ecar | MW | 1990-06-01 to 2004-06-01
erw:eia411_capacity_margins_annual|eia411:ecar|winter_peak_load | winter peak load, ecar | MW | 1990-10-01 to 2004-10-01
erw:eia411_capacity_margins_annual|eia411:maac|summer_peak_load | summer peak load, maac | MW | 1990-06-01 to 2004-06-01
erw:eia411_capacity_margins_annual|eia411:maac|winter_peak_load | winter peak load, maac | MW | 1990-10-01 to 2004-10-01
erw:eia411_capacity_margins_annual|eia411:main|summer_peak_load | summer peak load, main | MW | 1990-06-01 to 2004-06-01
erw:eia411_capacity_margins_annual|eia411:main|winter_peak_load | winter peak load, main | MW | 1990-10-01 to 2004-10-01
erw:interconnection_queue_summary|queue:us:other|mw_entered | MW of requests entering the interconnection queue in the year, us, other | MW | 1995-01-01 to 2025-01-01
erw:interconnection_queue_summary|queue:us:other|requests_entered | requests entering the interconnection queue in the year, us, other | count | 1995-01-01 to 2025-01-01
erw:interconnection_queue_summary|queue:us:gas|mw_entered | MW of requests entering the interconnection queue in the year, us, gas | MW | 1997-01-01 to 2025-01-01
erw:interconnection_queue_summary|queue:us:gas|requests_entered | requests entering the interconnection queue in the year, us, gas | count | 1997-01-01 to 2025-01-01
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
ercot_large_load_status: ERCOT's Large Load Interconnection Status Update, the figures each report states in words. One row per figure and report; ts_utc is the day on the report's first page. Variables: approved_to_energize_mw (MW that have received ERCOT's Approval to Energize), observed_nonsimultaneous_peak_mw (the sum of each approved load's own highest hour in the month: what ERCOT believes is operational), observed_simultaneous_peak_mw (the highest hour of the loads together), new_submissions_count and new_submissions_mw (where a report gives them). x_month_as_written: the month the sentence names, as ERCOT wrote it. x_doc
nrc_license_actions: U.S. Nuclear Regulatory Commission, renewed reactor licenses and approved power uprates. # Shape: events (docs/datastandard.md v0). event_id nrc:renewal:<plant>:<received> or nrc:uprate:<NRC's number>; event_date the renewed license's issue date or the uprate's approval date; event_type license_renewal (initial renewals) or power_uprate; parties NRC; status issued, withdrawn or approved; x_plant as the NRC writes it; x_uprate_mwt in MW thermal (mw empty); x_uprate_type MU, S, E or E(1).
lbnl_interconnection_queue: U.S. interconnection queue requests, Berkeley Lab's Queued Up data file. # Shape: entities (docs/datastandard.md v0). One row per interconnection request; entity_type project; entity_id lbnl:<transmission provider entity>:<queue id> (a repeated pair takes its row number); status from q_status (operational is operating); status_date the online date (operating), the withdrawal date (withdrawn) or the request date; capacity_mw mw_1 + mw_2 + mw_3; Berkeley Lab's own fields after (ia_phase is IA_phase_clean, lbnl_entity is entity).
eia930_demand_growth: demand growth since 2019, annual and peak demand of the seven ISO balancing authorities and the Lower 48. freq P1Y; ts_utc is the first day of the local year. avg_demand_mw, peak_demand_mw (x_at: the hour of the peak, its start, UTC), their growth since 2019, the same year to date (ytd_), the mean by month (_mMM), by local hour (_hHH) and by month and hour (_mMM_hHH), and on the last whole year the change from 2019 (growth_mw_, growth_pct_). Definitions: docs/methods/demand_growth.md.
eia_retail_electricity_prices: EIA average retail price of electricity by state and sector, monthly, in USD/MWh. freq P1M: ts_utc is the date EIA reports at 00:00:00Z (weekly: week-ending date; monthly: first of the month).
eia_heat_rates_annual: EIA, Electric Power Annual, Table 8.1: average operating heat rates of coal, petroleum, natural gas and nuclear plants, a year. entity eia_epa_heat_rate:<coal|petroleum|natural_gas|nuclear>; variable heat_rate; unit MMBtu/MWh (EIA's Btu per kWh over 1,000: the same figure); freq P1Y; geo US. Utility and independent power producer plants; combined heat and power and the commercial and industrial sectors excluded, as EIA notes; nuclear the units' tested heat rate.
eia_capacity_factors_monthly: EIA, Electric Power Annual, Tables 4.8.A and 4.8.B, extended with EIA's Electric Power Monthly, Table 6.07.B: capacity factors and time adjusted capacity of U.S. utility-scale generators by energy source and technology, a month. entity eia_epa_cf:<energy source>:<technology> ('all' where EIA gives none); variables capacity_factor (ratio) and time_adjusted_capacity (MW: summer capacity in operation the whole month); freq P1M; geo US.
eia_drilling_monthly: EIA, drilling activity: rotary rigs and well service rigs in operation, the U.S. onshore and offshore, a month. entity eia_drilling:<series>; variable rotary_rigs or service_rigs (count); ts_utc the month's first day; freq P1M; node EIA's series name. Areas NUS, RUSON (onshore) and RUSOF (offshore): a sum takes one level.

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
