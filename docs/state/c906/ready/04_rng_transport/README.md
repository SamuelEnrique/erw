# Renewable natural gas for transport (D3 RINs)

Its own question: How much biogas-based fuel is produced for transport under the Renewable Fuel Standard, and what credits does it earn?

Fit check of 2026-12-15 (run's catalog, held grids and battery or storage series not offered): fits, 2 series a run can draw of 2 that fit. Geography for a run: United States.

## The series a run offers its writer

- 82 series, 2 of them the niche's own (marked with their measure): `series_offered.csv`; the writer's text word for word: `series_offered.txt`.
- The writer is told: trend 1 on [W1] (`erw:epa_rfs_rins_monthly|epa_rfs:d3|rins_generated`), trend 2 on [W2] (`erw:carb_lcfs_credit_prices|carb:lcfs_credit|credit_price_weekly_avg`).
- Built without the small call for the series' words: a paid run makes it (about one cent) and may offer more series after the niche's own; the niche's own series and the trends above do not depend on it.

## The charts a run can draw

Every chart's values in one long table: `series_values.csv` (chart, series id, title, unit, period, value).

- Chart 1: cellulosic biofuel (D3) RINs generated in the month, United States (EPA). `erw:epa_rfs_rins_monthly|epa_rfs:d3|rins_generated`, 158 values, 2012-04-01 to 2026-09-01; `chart_1.py` and `chart_1.do` read the table `epa_rfs_rins_monthly`; the Python file was run on 2026-12-15 and gives these values; the same values as chain 905's build
  - The sentence a run writes in code from this series when the writer's own do not state its latest value (run.py, series_sentence): "Cellulosic biofuel (D3) RINs generated in the month, United States (EPA): 16,423,338 in September 2026, against 114,289,372 in September 2025."
- Chart 2: California's Low Carbon Fuel Standard credit price, the week's volume-weighted average of credit transfers (CARB). `erw:carb_lcfs_credit_prices|carb:lcfs_credit|credit_price_weekly_avg`, 240 values, 2022-04-11 to 2026-11-09; `chart_2.py` and `chart_2.do` read the table `carb_lcfs_credit_prices`; the Python file was run on 2026-12-15 and gives these values; the same values as chain 905's build
  - The sentence a run writes in code from this series when the writer's own do not state its latest value (run.py, series_sentence): "California's Low Carbon Fuel Standard credit price, the week's volume-weighted average of credit transfers (CARB): 87.3 USD/tCO2 in the report of 9 November 2026, against 163 in the report of 11 April 2022."

## What a run still needs

- The writer: the two structure calls, then the checks that call the model. None can be made until the key returns (1 January 2027).
- The research: the run's searches for the market, its companies and the last twelve months are paid calls. No events store has been built for this niche: the stage before the writer needs the key too.

