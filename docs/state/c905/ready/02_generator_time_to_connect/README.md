# Time to connect new power plants to the grid

Its own question: How long does a new power plant wait from its interconnection request to operation, and how much capacity enters and leaves the wait?

Fit check of 2026-12-14: fits (4 series a run can draw of 12 that fit).

## Chart 1: median months from interconnection request to operation, generation projects (power plants, not loads) that began operating in the year (Berkeley Lab), caiso

- What it measures: median months from interconnection request to operation, by the year projects began operating (Berkeley Lab)
- Series: `erw:interconnection_durations_summary|lbnl_durations:caiso|median_months`, 20 values, 2006-01-01 to 2025-01-01; latest 109.6
- Source: ERW table interconnection_durations_summary, retrieved 2026-12-10; series erw:interconnection_durations_summary|lbnl_durations:caiso|median_months
- Files: `chart_1.csv` (the values), `chart_1.svg` (the chart); `chart_1.py` and `chart_1.do` read the table `interconnection_durations_summary`; the Python file was run on 2026-12-14 and gives these values

## Chart 2: MW of requests entering the interconnection queue in the year, ercot, all

- What it measures: MW of requests entering the interconnection queues in the year
- Series: `erw:interconnection_queue_summary|queue:ercot:all|mw_entered`, 24 values, 2002-01-01 to 2025-01-01; latest 1.065e+05
- Source: ERW table interconnection_queue_summary, retrieved 2026-10-02; series erw:interconnection_queue_summary|queue:ercot:all|mw_entered
- Files: `chart_2.csv` (the values), `chart_2.svg` (the chart); `chart_2.py` and `chart_2.do` read the table `interconnection_queue_summary`; the Python file was run on 2026-12-14 and gives these values

## Chart 3: MW of interconnection agreements signed in the year, caiso

- What it measures: MW of interconnection agreements signed in the year
- Series: `erw:interconnection_agreements_by_grid|interconnection_agreements:caiso|mw_signed_in_year`, 9 values, 2017-01-01 to 2025-01-01; latest 3.096e+04
- Source: ERW table interconnection_agreements_by_grid, retrieved 2026-10-23; series erw:interconnection_agreements_by_grid|interconnection_agreements:caiso|mw_signed_in_year
- Files: `chart_3.csv` (the values), `chart_3.svg` (the chart); `chart_3.py` and `chart_3.do` read the table `interconnection_agreements_by_grid`; the Python file was run on 2026-12-14 and gives these values

## Chart 4: MW of interconnection requests withdrawn in the year, United States (Berkeley Lab's Queued Up file, by withdrawal date)

- What it measures: MW withdrawn from US queues in the year
- Series: `erw:lbnl_interconnection_queue|lbnl_withdrawn:US|withdrawn_mw`, 26 values, 2000-01-01 to 2025-01-01; latest 4.294e+05
- Source: ERW table lbnl_interconnection_queue, retrieved 2026-10-02; series erw:lbnl_interconnection_queue|lbnl_withdrawn:US|withdrawn_mw
- Files: `chart_4.csv` (the values), `chart_4.svg` (the chart); `chart_4.py` computes it from the rows of `lbnl_interconnection_queue`; `chart_4.do` reads the values; the Python file was run on 2026-12-14 and gives these values

- Does not fit: `erw:interconnection_queue_summary|queue:caiso:all|mw_entered`: its last value is for 2023
