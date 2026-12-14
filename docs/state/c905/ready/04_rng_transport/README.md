# Renewable natural gas for transport (D3 RINs)

Its own question: How much biogas-based fuel is produced for transport under the Renewable Fuel Standard, and what credits does it earn?

Fit check of 2026-12-14: fits (2 series a run can draw of 2 that fit).

## Chart 1: rins generated, d3

- What it measures: cellulosic (D3) RINs generated each month (EPA EMTS); in 2025, 1,206 million of the 1,291 million were from renewable natural gas, CNG or LNG
- Series: `erw:epa_rfs_rins_monthly|epa_rfs:d3|rins_generated`, 158 values, 2012-04-01 to 2026-09-01; latest 1.642e+07
- Source: ERW table epa_rfs_rins_monthly, retrieved 2026-10-23; series erw:epa_rfs_rins_monthly|epa_rfs:d3|rins_generated
- Files: `chart_1.csv` (the values), `chart_1.svg` (the chart); `chart_1.py` and `chart_1.do` read the table `epa_rfs_rins_monthly`; the Python file was run on 2026-12-14 and gives these values

## Chart 2: credit price weekly avg, lcfs credit

- What it measures: California's Low Carbon Fuel Standard credit price, weekly (a second credit RNG earns)
- Series: `erw:carb_lcfs_credit_prices|carb:lcfs_credit|credit_price_weekly_avg`, 240 values, 2022-04-11 to 2026-11-09; latest 87.27
- Source: ERW table carb_lcfs_credit_prices, retrieved 2026-12-04; series erw:carb_lcfs_credit_prices|carb:lcfs_credit|credit_price_weekly_avg
- Files: `chart_2.csv` (the values), `chart_2.svg` (the chart); `chart_2.py` and `chart_2.do` read the table `carb_lcfs_credit_prices`; the Python file was run on 2026-12-14 and gives these values

- Held nearest: `erw:epa_rfs_rins_monthly|epa_rfs:d6|rins_generated` (2010-07-01 to 2026-09-01): conventional (D6) RINs, mostly corn ethanol
- Held nearest: `erw:eia_capacity_factors_monthly|eia_epa_cf:natural_gas:combined_cycle|capacity_factor` (2023-01-01 to 2025-12-01): shares the niche's words
- Held nearest: `erw:eia_capacity_factors_monthly|eia_epa_cf:natural_gas:combined_cycle|time_adjusted_capacity` (2023-01-01 to 2025-12-01): shares the niche's words
- Held nearest: `erw:eia_capacity_factors_monthly|eia_epa_cf:natural_gas:gas_turbine|capacity_factor` (2023-01-01 to 2025-12-01): shares the niche's words
