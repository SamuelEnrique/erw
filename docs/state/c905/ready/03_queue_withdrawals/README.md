# Projects that leave the interconnection queue

Its own question: How many interconnection requests withdraw from the queues each year, and how many reach operation instead?

Fit check of 2026-12-14: fits (4 series a run can draw of 5 that fit).

## Chart 1: interconnection requests withdrawn in the year, United States (Berkeley Lab's Queued Up file, by withdrawal date)

- What it measures: requests withdrawn from US queues in the year (Berkeley Lab, by withdrawal date)
- Series: `erw:lbnl_interconnection_queue|lbnl_withdrawn:US|withdrawn_count`, 26 values, 2000-01-01 to 2025-01-01; latest 2,515
- Source: ERW table lbnl_interconnection_queue, retrieved 2026-10-02; series erw:lbnl_interconnection_queue|lbnl_withdrawn:US|withdrawn_count
- Files: `chart_1.csv` (the values), `chart_1.svg` (the chart); `chart_1.py` computes it from the rows of `lbnl_interconnection_queue`; `chart_1.do` reads the values; the Python file was run on 2026-12-14 and gives these values

## Chart 2: MW of interconnection requests withdrawn in the year, United States (Berkeley Lab's Queued Up file, by withdrawal date)

- What it measures: MW withdrawn from US queues in the year (Berkeley Lab, by withdrawal date)
- Series: `erw:lbnl_interconnection_queue|lbnl_withdrawn:US|withdrawn_mw`, 26 values, 2000-01-01 to 2025-01-01; latest 4.294e+05
- Source: ERW table lbnl_interconnection_queue, retrieved 2026-10-02; series erw:lbnl_interconnection_queue|lbnl_withdrawn:US|withdrawn_mw
- Files: `chart_2.csv` (the values), `chart_2.svg` (the chart); `chart_2.py` computes it from the rows of `lbnl_interconnection_queue`; `chart_2.do` reads the values; the Python file was run on 2026-12-14 and gives these values

## Chart 3: requests withdrawn from CAISO's interconnection queue in the year, by the queue's own withdrawal date

- What it measures: requests withdrawn from CAISO's queue in the year, by its own dates
- Series: `erw:iso_queue_snapshot_summary|iso_queue:caiso|withdrawn_count`, 20 values, 2006-01-01 to 2025-01-01; latest 50
- Source: ERW table iso_queue_snapshot_summary, retrieved 2026-11-06; series erw:iso_queue_snapshot_summary|iso_queue:caiso|withdrawn_count
- Files: `chart_3.csv` (the values), `chart_3.svg` (the chart); `chart_3.py` and `chart_3.do` read the table `iso_queue_snapshot_summary`; the Python file was run on 2026-12-14 and gives these values

## Chart 4: requests in CAISO's interconnection queue that reached operation in the year

- What it measures: requests in CAISO's or ERCOT's queue that reached operation in the year
- Series: `erw:iso_queue_snapshot_summary|iso_queue:caiso|completed_count`, 20 values, 2005-01-01 to 2025-01-01; latest 16
- Source: ERW table iso_queue_snapshot_summary, retrieved 2026-11-06; series erw:iso_queue_snapshot_summary|iso_queue:caiso|completed_count
- Files: `chart_4.csv` (the values), `chart_4.svg` (the chart); `chart_4.py` and `chart_4.do` read the table `iso_queue_snapshot_summary`; the Python file was run on 2026-12-14 and gives these values

- Held nearest: `erw:interconnection_queue_summary|queue:us:all|mw_entered` (1995-01-01 to 2025-01-01): MW entering US queues in the year
- Held nearest: `erw:interconnection_durations_summary|lbnl_durations:us|median_months` (1999-01-01 to 2025-01-01): median months from request to operation, US
