# Curtailed wind and solar power and where the surplus goes

Its own question: How much wind and solar output do the grids curtail, and what takes up the surplus (batteries charging, exports, flexible load)?

Fit check of 2026-12-14: fits (3 series a run can draw of 4 that fit).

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

## Chart 3: energy CAISO's batteries charged in the month

- What it measures: the energy CAISO's batteries charged in the month: where midday surplus goes
- Series: `erw:caiso_curtailment_profile|caiso:ISO|battery_charging_mwh`, 15 values, 2025-09-01 to 2026-11-01; latest 1.512e+06
- Source: ERW table caiso_curtailment_profile, retrieved 2026-12-07; series erw:caiso_curtailment_profile|caiso:ISO|battery_charging_mwh
- Files: `chart_3.csv` (the values), `chart_3.svg` (the chart); `chart_3.py` and `chart_3.do` read the table `caiso_curtailment_profile`; the Python file was run on 2026-12-14 and gives these values

- Held nearest: `erw:storage_buildout_monthly|iso:caiso|battery_operating_mw` (2015-01-01 to 2026-10-01): battery storage operating in CAISO
