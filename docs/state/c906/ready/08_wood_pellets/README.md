# US wood pellet production for export

Its own question: How much wood pellet capacity operates in the US, and what do pellets sell for at home and abroad?

Fit check of 2026-12-15 (run's catalog, held grids and battery or storage series not offered): fits, 2 series a run can draw of 3 that fit. Geography for a run: United States.

## The series a run offers its writer

- 80 series, 3 of them the niche's own (marked with their measure): `series_offered.csv`; the writer's text word for word: `series_offered.txt`.
- The writer is told: trend 1 on [W1] (`erw:eia_wood_pellets_monthly|eia_wood_pellets:export:US|export_price`), trend 2 on [W2] (`erw:eia_wood_pellets_monthly|eia_wood_pellets:sales:US-TOTAL|domestic_price`).
- Built without the small call for the series' words: a paid run makes it (about one cent) and may offer more series after the niche's own; the niche's own series and the trends above do not depend on it.

## The charts a run can draw

Every chart's values in one long table: `series_values.csv` (chart, series id, title, unit, period, value).

- Chart 1: price of US wood pellet exports in the month (EIA). `erw:eia_wood_pellets_monthly|eia_wood_pellets:export:US|export_price`, 113 values, 2016-01-01 to 2026-05-01; `chart_1.py` and `chart_1.do` read the table `eia_wood_pellets_monthly`; the Python file was run on 2026-12-15 and gives these values; the same values as chain 905's build
  - The sentence a run writes in code from this series when the writer's own do not state its latest value (run.py, series_sentence): "Price of US wood pellet exports in the month (EIA): 206 USD/short ton in May 2026, against 203 in May 2025."
- Chart 2: price of wood pellets sold in the US in the month (EIA). `erw:eia_wood_pellets_monthly|eia_wood_pellets:sales:US-TOTAL|domestic_price`, 125 values, 2016-01-01 to 2026-05-01; `chart_2.py` and `chart_2.do` read the table `eia_wood_pellets_monthly`; the Python file was run on 2026-12-15 and gives these values; the same values as chain 905's build
  - The sentence a run writes in code from this series when the writer's own do not state its latest value (run.py, series_sentence): "Price of wood pellets sold in the US in the month (EIA): 263 USD/short ton in May 2026, against 239 in May 2025."

## What a run still needs

- The writer: the two structure calls, then the checks that call the model. None can be made until the key returns (1 January 2027).
- The research: the run's searches for the market, its companies and the last twelve months are paid calls. No events store has been built for this niche: the stage before the writer needs the key too.

