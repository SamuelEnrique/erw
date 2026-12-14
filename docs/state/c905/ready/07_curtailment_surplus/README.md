# Curtailed wind and solar power and where the surplus goes

Its own question: How much wind and solar output do the grids curtail, and what takes up the surplus (batteries charging, exports, flexible load)?

Fit check of 2026-12-14: fits (2 series a run can draw of 3 that fit).

## Chart 1: CAISO solar output curtailed in the month

- What it measures: CAISO's solar output curtailed in the month, MWh
- Series: `erw:iso_curtailment_monthly|caiso:ISO|curtailed_solar_mwh`, 150 values, 2014-06-01 to 2026-11-01; latest 1.926e+05
- Source: ERW table iso_curtailment_monthly, retrieved 2026-12-02; series erw:iso_curtailment_monthly|caiso:ISO|curtailed_solar_mwh
- Files: `chart_1.csv` (the values), `chart_1.svg` (the chart); `chart_1.py` and `chart_1.do` read the table `iso_curtailment_monthly`; the Python file was run on 2026-12-14 and gives these values

## Chart 2: share of CAISO's wind and solar output curtailed in the month

- What it measures: the share of CAISO's wind and solar output curtailed in the month
- Series: `erw:iso_curtailment_monthly|caiso:ISO|share_curtailed_pct`, 150 values, 2014-05-01 to 2026-10-01; latest 2.734
- Source: ERW table iso_curtailment_monthly, retrieved 2026-12-02; series erw:iso_curtailment_monthly|caiso:ISO|share_curtailed_pct
- Files: `chart_2.csv` (the values), `chart_2.svg` (the chart); `chart_2.py` and `chart_2.do` read the table `iso_curtailment_monthly`; the Python file was run on 2026-12-14 and gives these values

- Does not fit: `erw:caiso_curtailment_profile|caiso:ISO|battery_charging_mwh`: about batteries or storage: the readers' bar admits no trend about them
- Held nearest: `erw:storage_buildout_monthly|iso:caiso|battery_operating_mw` (2015-01-01 to 2026-10-01): battery storage operating in CAISO
