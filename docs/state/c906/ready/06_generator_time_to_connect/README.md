# Time to connect new power plants to the grid

Its own question: How long does a new power plant wait from its interconnection request to operation, and how much capacity enters and leaves the wait?

Fit check of 2026-12-14 (run's catalog, held grids and battery or storage series not offered): fits, 2 series a run can draw of 2 that fit. Geography for a run: United States.

## The series a run offers its writer

- 81 series, 2 of them the niche's own (marked with their measure): `series_offered.csv`; the writer's text word for word: `series_offered.txt`.
- The writer is told: trend 1 on [W1] (`erw:interconnection_durations_summary|lbnl_durations:us|median_months`), trend 2 on [W2] (`erw:interconnection_queue_summary|queue:us:all|mw_entered`).
- Built without the small call for the series' words: a paid run makes it (about one cent) and may offer more series after the niche's own; the niche's own series and the trends above do not depend on it.

## The charts a run can draw

Every chart's values in one long table: `series_values.csv` (chart, series id, title, unit, period, value).

- Chart 1: median months from interconnection request to operation, generation projects (power plants, not loads) that began operating in the year (Berkeley Lab), United States. `erw:interconnection_durations_summary|lbnl_durations:us|median_months`, 22 values, 2004-01-01 to 2025-01-01; `chart_1.py` and `chart_1.do` read the table `interconnection_durations_summary`; the Python file was run on 2026-12-14 and gives these values; the same values as chain 905's build
  - The sentence a run writes in code from this series when the writer's own do not state its latest value (run.py, series_sentence): "Median months from interconnection request to operation, generation projects (power plants, not loads) that began operating in the year (Berkeley Lab), United States: 60.8 in 2025, against 62.7 in 2024."
  - Read from the corrected copy `runs/c875/tables/interconnection_durations_summary.csv`, as chain 905's runs read it (row 58 of `docs/state/landing_request_window2.md`, a table fix for window 1, not landed). A run started from the site sets no override and reads the warehouse's own table, whose values differ: `runs/c906/override_effect.out`.
- Chart 2: MW of requests entering the interconnection queue in the year, United States, all technologies. `erw:interconnection_queue_summary|queue:us:all|mw_entered`, 29 values, 1997-01-01 to 2025-01-01; `chart_2.py` and `chart_2.do` read the table `interconnection_queue_summary`; the Python file was run on 2026-12-14 and gives these values; the same values as chain 905's build
  - The sentence a run writes in code from this series when the writer's own do not state its latest value (run.py, series_sentence): "MW of requests entering the interconnection queue in the year, United States, all technologies: 549,988 in 2025, against 536,732 in 2024."

## What a run still needs

- The writer: the two structure calls, then the checks that call the model. None can be made until the key returns (1 January 2027).
- The research: the run's searches for the market, its companies and the last twelve months are paid calls. An events store from chain 905 is ready (`runs/c905/events/events_time-to-connect-new-power-plants-to-the-grid-united-states.json`, read on primary pages before the key's limit): a run takes it with `--events-from`. The block of the year's events a run would give its writer, made by the run's own functions (`runs/c906/ready_events.py`): `events_offered.txt`.

