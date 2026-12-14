# Geothermal power in the US

Its own question: How much geothermal power does the US generate and have in operation, and is it growing?

Fit check of 2026-12-14: fits (2 series a run can draw of 2 that fit).

## Chart 1: US net generation, geothermal, all sectors

- What it measures: US net generation from geothermal, all sectors (EIA)
- Series: `eia:generation:GEO`, 25 values, 2001 to 2025; latest 1.563e+04
- Source: EIA API v2, retrieved 2026-12-14; series eia:generation:GEO
- Files: `chart_1.csv` (the values), `chart_1.svg` (the chart); `chart_1.py` asks EIA's API as a run does; `chart_1.do` reads the values it gave; the Python file was run on 2026-12-14 and gives these values

## Chart 2: capacity factor, geothermal, all

- What it measures: US geothermal capacity factor, monthly (EIA)
- Series: `erw:eia_capacity_factors_monthly|eia_epa_cf:geothermal:all|capacity_factor`, 36 values, 2023-01-01 to 2025-12-01; latest 68.7
- Source: ERW table eia_capacity_factors_monthly; the table's ratio shown as percent, retrieved 2026-10-23; series erw:eia_capacity_factors_monthly|eia_epa_cf:geothermal:all|capacity_factor
- Files: `chart_2.csv` (the values), `chart_2.svg` (the chart); `chart_2.py` and `chart_2.do` read the table `eia_capacity_factors_monthly`; the Python file was run on 2026-12-14 and gives these values

- Does not fit: `erw:eia_capacity_factors_monthly|eia_epa_cf:geothermal:all|time_adjusted_capacity`: level since 2025: it measures no change of the last years
- Held nearest: `erw:epa_ghg_inventory_annual|epa_ghgi:electric_power_industry|power:co2:geothermal` (1990-01-01 to 2022-01-01): shares the niche's words
