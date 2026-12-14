# Time to connect new power plants to the grid

Its own question: How long does a new power plant wait from its interconnection request to operation, and how much capacity enters and leaves the wait?

Fit check of 2026-12-14: fits (3 series a run can draw of 3 that fit).

## Chart 1: median months from interconnection request to operation, generation projects (power plants, not loads) that began operating in the year (Berkeley Lab), United States

- What it measures: median months from interconnection request to operation, US, by the year projects began operating (Berkeley Lab)
- Series: `erw:interconnection_durations_summary|lbnl_durations:us|median_months`, 22 values, 2004-01-01 to 2025-01-01; latest 60.82
- Source: ERW table interconnection_durations_summary, retrieved 2026-12-10; series erw:interconnection_durations_summary|lbnl_durations:us|median_months
- Files: `chart_1.csv` (the values), `chart_1.svg` (the chart); `chart_1.py` and `chart_1.do` read the table `interconnection_durations_summary`; the Python file was run on 2026-12-14 and gives these values

## Chart 2: MW of requests entering the interconnection queue in the year, United States, all technologies

- What it measures: MW of requests entering US interconnection queues in the year
- Series: `erw:interconnection_queue_summary|queue:us:all|mw_entered`, 29 values, 1997-01-01 to 2025-01-01; latest 5.5e+05
- Source: ERW table interconnection_queue_summary, retrieved 2026-10-02; series erw:interconnection_queue_summary|queue:us:all|mw_entered
- Files: `chart_2.csv` (the values), `chart_2.svg` (the chart); `chart_2.py` and `chart_2.do` read the table `interconnection_queue_summary`; the Python file was run on 2026-12-14 and gives these values

## Chart 3: MW of interconnection agreements signed in the year, United States

- What it measures: MW of interconnection agreements signed in the year, US
- Series: `erw:interconnection_agreements_by_grid|interconnection_agreements:us|mw_signed_in_year`, 12 values, 2014-01-01 to 2025-01-01; latest 1.121e+05
- Source: ERW table interconnection_agreements_by_grid, retrieved 2026-10-23; series erw:interconnection_agreements_by_grid|interconnection_agreements:us|mw_signed_in_year
- Files: `chart_3.csv` (the values), `chart_3.svg` (the chart); `chart_3.py` and `chart_3.do` read the table `interconnection_agreements_by_grid`; the Python file was run on 2026-12-14 and gives these values

