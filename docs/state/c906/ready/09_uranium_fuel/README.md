# Uranium and enrichment for US reactors

Its own question: Where does the uranium and enrichment US reactors buy come from, and at what price?

Fit check of 2026-12-14 (run's catalog, held grids and battery or storage series not offered): fits, 2 series a run can draw of 4 that fit. Geography for a run: United States.

## The series a run offers its writer

- 80 series, 4 of them the niche's own (marked with their measure): `series_offered.csv`; the writer's text word for word: `series_offered.txt`.
- The writer is told: trend 1 on [W1] (`erw:eia_uranium_marketing_annual|eia_uranium:us|purchased_foreign_origin`), trend 2 on [W2] (`erw:eia_uranium_marketing_annual|eia_uranium:us|price_purchased_total`).
- Built without the small call for the series' words: a paid run makes it (about one cent) and may offer more series after the niche's own; the niche's own series and the trends above do not depend on it.

## The charts a run can draw

Every chart's values in one long table: `series_values.csv` (chart, series id, title, unit, period, value).

- Chart 1: foreign-origin uranium bought by US reactor owners and operators in the year (EIA). `erw:eia_uranium_marketing_annual|eia_uranium:us|purchased_foreign_origin`, 20 values, 2003-01-01 to 2025-01-01; `chart_1.py` and `chart_1.do` read the table `eia_uranium_marketing_annual`; the Python file was run on 2026-12-14 and gives these values; the same values as chain 905's build
  - The sentence a run writes in code from this series when the writer's own do not state its latest value (run.py, series_sentence): "Foreign-origin uranium bought by US reactor owners and operators in the year (EIA): 43,500,000 lb in 2025, against 51,600,000 in 2024."
- Chart 2: weighted-average price of the uranium US reactor owners and operators bought in the year (EIA). `erw:eia_uranium_marketing_annual|eia_uranium:us|price_purchased_total`, 23 values, 2003-01-01 to 2025-01-01; `chart_2.py` and `chart_2.do` read the table `eia_uranium_marketing_annual`; the Python file was run on 2026-12-14 and gives these values; the same values as chain 905's build
  - The sentence a run writes in code from this series when the writer's own do not state its latest value (run.py, series_sentence): "Weighted-average price of the uranium US reactor owners and operators bought in the year (EIA): 58.5 USD/lb in 2025, against 52.7 in 2024."

## What a run still needs

- The writer: the two structure calls, then the checks that call the model. None can be made until the key returns (1 January 2027).
- The research: the run's searches for the market, its companies and the last twelve months are paid calls. No events store has been built for this niche: the stage before the writer needs the key too.

