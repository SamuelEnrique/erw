# US LNG export terminals

Its own question: How much liquefied natural gas do US terminals export, and at what price?

Fit check of 2026-12-14: fits (3 series a run can draw of 17 that fit).

## Chart 1: US LNG exports in the month, all terminals (EIA)

- What it measures: US LNG exports in the month, all terminals (EIA)
- Series: `erw:eia_gas_trade_monthly|eia:N9133US2|export_volume`, 141 values, 2015-01-01 to 2026-09-01; latest 5.325e+05
- Source: ERW table eia_gas_trade_monthly, retrieved 2026-12-05; series erw:eia_gas_trade_monthly|eia:N9133US2|export_volume
- Files: `chart_1.csv` (the values), `chart_1.svg` (the chart); `chart_1.py` and `chart_1.do` read the table `eia_gas_trade_monthly`; the Python file was run on 2026-12-14 and gives these values

## Chart 2: LNG exports from Cameron, LA in the month (EIA, point of exit)

- What it measures: LNG exports of one terminal in the month (EIA)
- Series: `erw:eia_lng_exports_monthly|eia:NGM_EPG0_ENG_YCAM-Z00_MMCF|export_volume`, 88 values, 2019-05-01 to 2026-09-01; latest 5.746e+04
- Source: ERW table eia_lng_exports_monthly, retrieved 2026-12-10; series erw:eia_lng_exports_monthly|eia:NGM_EPG0_ENG_YCAM-Z00_MMCF|export_volume
- Files: `chart_2.csv` (the values), `chart_2.svg` (the chart); `chart_2.py` and `chart_2.do` read the table `eia_lng_exports_monthly`; the Python file was run on 2026-12-14 and gives these values

## Chart 3: price of LNG exported from Cameron, LA in the month (EIA, point of exit)

- What it measures: the price of one terminal's LNG exports in the month (EIA)
- Series: `erw:eia_lng_exports_monthly|eia:NGM_EPG0_PNG_YCAM-Z00_DMCF|export_price`, 57 values, 2022-01-01 to 2026-09-01; latest 7.17
- Source: ERW table eia_lng_exports_monthly, retrieved 2026-12-10; series erw:eia_lng_exports_monthly|eia:NGM_EPG0_PNG_YCAM-Z00_DMCF|export_price
- Files: `chart_3.csv` (the values), `chart_3.svg` (the chart); `chart_3.py` and `chart_3.do` read the table `eia_lng_exports_monthly`; the Python file was run on 2026-12-14 and gives these values

