# Projects that leave the interconnection queue

Its own question: How many interconnection requests withdraw from the queues each year, and how many reach operation instead?

Fit check of 2026-12-15 (run's catalog, held grids and battery or storage series not offered): fits, 3 series a run can draw of 5 that fit. Geography for a run: United States.

## The series a run offers its writer

- 82 series, 5 of them the niche's own (marked with their measure): `series_offered.csv`; the writer's text word for word: `series_offered.txt`.
- The writer is told: trend 1 on [W1] (`erw:lbnl_interconnection_queue|lbnl_withdrawn:US|withdrawn_mw`), trend 2 on [W2] (`erw:iso_queue_snapshot_summary|iso_queue:caiso|withdrawn_count`), trend 3 on [W3] (`erw:iso_queue_snapshot_summary|iso_queue:caiso|completed_count`).
- Built without the small call for the series' words: a paid run makes it (about one cent) and may offer more series after the niche's own; the niche's own series and the trends above do not depend on it.

## The charts a run can draw

Every chart's values in one long table: `series_values.csv` (chart, series id, title, unit, period, value).

- Chart 1: MW of interconnection requests withdrawn in the year, United States (Berkeley Lab's Queued Up file, by withdrawal date). `erw:lbnl_interconnection_queue|lbnl_withdrawn:US|withdrawn_mw`, 26 values, 2000-01-01 to 2025-01-01; `chart_1.py` computes it from the rows of `lbnl_interconnection_queue`; `chart_1.do` reads the values; the Python file was run on 2026-12-15 and gives these values; the same values as chain 905's build
  - The sentence a run writes in code from this series when the writer's own do not state its latest value (run.py, series_sentence): "MW of interconnection requests withdrawn in the year, United States (Berkeley Lab's Queued Up file, by withdrawal date): 429,419 in 2025, against 338,067 in 2024."
- Chart 2: requests withdrawn from CAISO's interconnection queue in the year, by the queue's own withdrawal date. `erw:iso_queue_snapshot_summary|iso_queue:caiso|withdrawn_count`, 20 values, 2006-01-01 to 2025-01-01; `chart_2.py` and `chart_2.do` read the table `iso_queue_snapshot_summary`; the Python file was run on 2026-12-15 and gives these values; the same values as chain 905's build
  - The sentence a run writes in code from this series when the writer's own do not state its latest value (run.py, series_sentence): "Requests withdrawn from CAISO's interconnection queue in the year, by the queue's own withdrawal date: 50 in 2025, against 43 in 2024."
- Chart 3: requests in CAISO's interconnection queue that reached operation in the year. `erw:iso_queue_snapshot_summary|iso_queue:caiso|completed_count`, 20 values, 2005-01-01 to 2025-01-01; `chart_3.py` and `chart_3.do` read the table `iso_queue_snapshot_summary`; the Python file was run on 2026-12-15 and gives these values; the same values as chain 905's build
  - The sentence a run writes in code from this series when the writer's own do not state its latest value (run.py, series_sentence): "Requests in CAISO's interconnection queue that reached operation in the year: 16 in 2025, against 15 in 2024."

## What a run still needs

- The writer: the two structure calls, then the checks that call the model. None can be made until the key returns (1 January 2027).
- The research: the run's searches for the market, its companies and the last twelve months are paid calls. No events store has been built for this niche: the stage before the writer needs the key too.

