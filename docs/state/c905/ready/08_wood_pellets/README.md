# US wood pellet production for export

Its own question: How much wood pellet capacity operates in the US, and what do pellets sell for at home and abroad?

Fit check of 2026-12-14: fits (2 series a run can draw of 3 that fit).

## Chart 1: export price, export, US

- What it measures: the price of US wood pellet exports (EIA)
- Series: `erw:eia_wood_pellets_monthly|eia_wood_pellets:export:US|export_price`, 113 values, 2016-01-01 to 2026-05-01; latest 205.7
- Source: ERW table eia_wood_pellets_monthly, retrieved 2026-10-21; series erw:eia_wood_pellets_monthly|eia_wood_pellets:export:US|export_price
- Files: `chart_1.csv` (the values), `chart_1.svg` (the chart); `chart_1.py` and `chart_1.do` read the table `eia_wood_pellets_monthly`; the Python file was run on 2026-12-14 and gives these values

## Chart 2: domestic price, sales, US-TOTAL

- What it measures: the price of wood pellets sold in the US (EIA)
- Series: `erw:eia_wood_pellets_monthly|eia_wood_pellets:sales:US-TOTAL|domestic_price`, 125 values, 2016-01-01 to 2026-05-01; latest 262.6
- Source: ERW table eia_wood_pellets_monthly, retrieved 2026-10-21; series erw:eia_wood_pellets_monthly|eia_wood_pellets:sales:US-TOTAL|domestic_price
- Files: `chart_2.csv` (the values), `chart_2.svg` (the chart); `chart_2.py` and `chart_2.do` read the table `eia_wood_pellets_monthly`; the Python file was run on 2026-12-14 and gives these values

- Held nearest: `erw:eia_wood_pellets_monthly|eia_wood_pellets:capacity:US-TOTAL|fte_employees` (2016-01-01 to 2026-05-01): shares the niche's words
- Held nearest: `erw:eia_wood_pellets_monthly|eia_wood_pellets:capacity:EAST|facilities` (2016-01-01 to 2026-05-01): shares the niche's words
- Held nearest: `erw:eia_wood_pellets_monthly|eia_wood_pellets:capacity:EAST|fte_employees` (2016-01-01 to 2026-05-01): shares the niche's words
- Held nearest: `erw:eia_wood_pellets_monthly|eia_wood_pellets:capacity:SOUTH|facilities` (2016-01-01 to 2026-05-01): shares the niche's words
