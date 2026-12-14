# Public EV fast charging in the US

Its own question: How many public fast-charging ports does the US have each year, and how many electric vehicles do they serve?

Fit check of 2026-12-14: fits (3 series a run can draw of 3 that fit).

## Chart 1: public DC fast charging ports in the United States near the end of December

- What it measures: public DC fast charging ports in the US near each year's end (DOE AFDC)
- Series: `erw:afdc_station_counts_annual|afdc_st:US|ev_ports_dc_fast`, 12 values, 2014-01-01 to 2025-01-01; latest 6.86e+04
- Source: ERW table afdc_station_counts_annual, retrieved 2026-10-24; series erw:afdc_station_counts_annual|afdc_st:US|ev_ports_dc_fast
- Files: `chart_1.csv` (the values), `chart_1.svg` (the chart); `chart_1.py` and `chart_1.do` read the table `afdc_station_counts_annual`; the Python file was run on 2026-12-14 and gives these values

## Chart 2: public electric vehicle charging locations in the United States near the end of December

- What it measures: public EV charging locations in the US near each year's end
- Series: `erw:afdc_station_counts_annual|afdc_st:US|ev_locations`, 16 values, 2007-01-01 to 2025-01-01; latest 8.569e+04
- Source: ERW table afdc_station_counts_annual, retrieved 2026-10-24; series erw:afdc_station_counts_annual|afdc_st:US|ev_locations
- Files: `chart_2.csv` (the values), `chart_2.svg` (the chart); `chart_2.py` and `chart_2.do` read the table `afdc_station_counts_annual`; the Python file was run on 2026-12-14 and gives these values

## Chart 3: registrations ev, United States

- What it measures: battery electric vehicles registered in the US (DOE AFDC)
- Series: `erw:afdc_vehicle_registrations_annual|afdc_reg:US|registrations_ev`, 10 values, 2016-01-01 to 2025-01-01; latest 5.689e+06
- Source: ERW table afdc_vehicle_registrations_annual, retrieved 2026-10-23; series erw:afdc_vehicle_registrations_annual|afdc_reg:US|registrations_ev
- Files: `chart_3.csv` (the values), `chart_3.svg` (the chart); `chart_3.py` and `chart_3.do` read the table `afdc_vehicle_registrations_annual`; the Python file was run on 2026-12-14 and gives these values

- Held nearest: `erw:afdc_station_counts_annual|afdc_st:US|ev_ports_level2` (2014-01-01 to 2025-01-01): public Level 2 ports
