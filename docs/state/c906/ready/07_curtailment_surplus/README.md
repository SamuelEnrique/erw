# Curtailed wind and solar power and where the surplus goes

Its own question: How much wind and solar output do the grids curtail, and what takes up the surplus (batteries charging, exports, flexible load)?

Fit check of 2026-12-14 (run's catalog, held grids and battery or storage series not offered): fits, 2 series a run can draw of 3 that fit. Geography for a run: California, United States.

## The series a run offers its writer

- 80 series, 3 of them the niche's own (marked with their measure): `series_offered.csv`; the writer's text word for word: `series_offered.txt`.
- The writer is told: trend 1 on [W1] (`erw:iso_curtailment_monthly|caiso:ISO|curtailed_solar_mwh`), trend 2 on [W2] (`erw:iso_curtailment_monthly|caiso:ISO|share_curtailed_pct`).
- Built without the small call for the series' words: a paid run makes it (about one cent) and may offer more series after the niche's own; the niche's own series and the trends above do not depend on it.

## The charts a run can draw

Every chart's values in one long table: `series_values.csv` (chart, series id, title, unit, period, value).

- Chart 1: CAISO solar output curtailed in the month. `erw:iso_curtailment_monthly|caiso:ISO|curtailed_solar_mwh`, 150 values, 2014-06-01 to 2026-11-01; `chart_1.py` and `chart_1.do` read the table `iso_curtailment_monthly`; the Python file was run on 2026-12-14 and gives these values; the same values as chain 905's build
  - The sentence a run writes in code from this series when the writer's own do not state its latest value (run.py, series_sentence): "CAISO solar output curtailed in the month: 192,592 MWh in November 2026, against 22,747 in November 2025."
- Chart 2: share of CAISO's wind and solar output curtailed in the month. `erw:iso_curtailment_monthly|caiso:ISO|share_curtailed_pct`, 150 values, 2014-05-01 to 2026-10-01; `chart_2.py` and `chart_2.do` read the table `iso_curtailment_monthly`; the Python file was run on 2026-12-14 and gives these values; the same values as chain 905's build
  - The sentence a run writes in code from this series when the writer's own do not state its latest value (run.py, series_sentence): "Share of CAISO's wind and solar output curtailed in the month: 2.734 percent in October 2026, against 4.018 in October 2025."

## What a run still needs

- The writer: the two structure calls, then the checks that call the model. None can be made until the key returns (1 January 2027).
- The research: the run's searches for the market, its companies and the last twelve months are paid calls. An events store from chain 905 is ready (`runs/c905/events/events_curtailed-wind-and-solar-power-and-where-the-surplus-goes-california-u.json`, read on primary pages before the key's limit): a run takes it with `--events-from`. The block of the year's events a run would give its writer, made by the run's own functions (`runs/c906/ready_events.py`): `events_offered.txt`.

