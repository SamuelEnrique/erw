# Merchant battery storage in ERCOT

Its own question: How much battery storage operates in ERCOT, and what do ERCOT's markets pay it for energy and reserves?

Fit check of 2026-12-14: fits (4 series a run can draw of 11 that fit).

## Chart 1: battery storage operating at the month's end (power), ercot

- What it measures: battery storage operating in ERCOT at each month's end, MW (EIA-860M)
- Series: `erw:storage_buildout_monthly|iso:ercot|battery_operating_mw`, 142 values, 2015-01-01 to 2026-10-01; latest 1.96e+04
- Source: ERW table storage_buildout_monthly, retrieved 2026-11-25; series erw:storage_buildout_monthly|iso:ercot|battery_operating_mw
- Files: `chart_1.csv` (the values), `chart_1.svg` (the chart); `chart_1.py` and `chart_1.do` read the table `storage_buildout_monthly`; the Python file was run on 2026-12-14 and gives these values

## Chart 2: ERCOT's day-ahead price of Responsive Reserve capacity, the month's hourly average

- What it measures: ERCOT's day-ahead price of Responsive Reserve capacity, by month (a service batteries sell)
- Series: `erw:ercot_as_prices_monthly|ercot:RRS|mcpc_dam_mean`, 105 values, 2018-01-01 to 2026-09-01; latest 1.105
- Source: ERW table ercot_as_prices_monthly, retrieved 2026-10-20; series erw:ercot_as_prices_monthly|ercot:RRS|mcpc_dam_mean
- Files: `chart_2.csv` (the values), `chart_2.svg` (the chart); `chart_2.py` and `chart_2.do` read the table `ercot_as_prices_monthly`; the Python file was run on 2026-12-14 and gives these values

## Chart 3: day-ahead revenue per MW of ERCOT's battery fleet in the month (energy and ancillary services awarded day-ahead)

- What it measures: what ERCOT's battery fleet was awarded day-ahead, per MW, each month (ERCOT's 60-day disclosures)
- Series: `erw:ercot_storage_dam_awards_monthly|ercot:esr_fleet|revenue_total_usd_per_mw`, 8 values, 2026-01-01 to 2026-08-01; latest 1,018
- Source: ERW table ercot_storage_dam_awards_monthly, retrieved 2026-12-13; series erw:ercot_storage_dam_awards_monthly|ercot:esr_fleet|revenue_total_usd_per_mw
- Files: `chart_3.csv` (the values), `chart_3.svg` (the chart); `chart_3.py` and `chart_3.do` read the table `ercot_storage_dam_awards_monthly`; the Python file was run on 2026-12-14 and gives these values

## Chart 4: day-ahead ancillary service revenue per MW of ERCOT's battery fleet in the month

- What it measures: the fleet's day-ahead ancillary service revenue per MW
- Series: `erw:ercot_storage_dam_awards_monthly|ercot:esr_fleet|revenue_ancillary_usd_per_mw`, 8 values, 2026-01-01 to 2026-08-01; latest 221.7
- Source: ERW table ercot_storage_dam_awards_monthly, retrieved 2026-12-13; series erw:ercot_storage_dam_awards_monthly|ercot:esr_fleet|revenue_ancillary_usd_per_mw
- Files: `chart_4.csv` (the values), `chart_4.svg` (the chart); `chart_4.py` and `chart_4.do` read the table `ercot_storage_dam_awards_monthly`; the Python file was run on 2026-12-14 and gives these values

- Held nearest: `erw:storage_buildout_monthly|us:total|battery_operating_mw` (2015-01-01 to 2026-10-01): battery storage operating in the United States
- Held nearest: `erw:storage_buildout_monthly|iso:caiso|battery_operating_mw` (2015-01-01 to 2026-10-01): battery storage operating in CAISO
- Held nearest: `erw:ercot_storage_dam_awards_monthly|ercot:esr_fleet|mw` (2026-01-01 to 2026-08-01): shares the niche's words
