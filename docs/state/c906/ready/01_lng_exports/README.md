# US LNG export terminals

Its own question: How much liquefied natural gas do US terminals export, and at what price?

Fit check of 2026-12-15 (run's catalog, held grids and battery or storage series not offered): fits, 3 series a run can draw of 3 that fit. Geography for a run: United States.

## The series a run offers its writer

- 80 series, 3 of them the niche's own (marked with their measure): `series_offered.csv`; the writer's text word for word: `series_offered.txt`.
- The writer is told: trend 1 on [W1] (`erw:eia_gas_trade_monthly|eia:N9133US2|export_volume`), trend 2 on [W2] (`erw:eia_lng_exports_monthly|eia:NGM_EPG0_ENG_YSPL-Z00_MMCF|export_volume`), trend 3 on [W3] (`erw:eia_lng_exports_monthly|eia:NGM_EPG0_PNG_YSPL-Z00_DMCF|export_price`).
- Built without the small call for the series' words: a paid run makes it (about one cent) and may offer more series after the niche's own; the niche's own series and the trends above do not depend on it.

## The charts a run can draw

Every chart's values in one long table: `series_values.csv` (chart, series id, title, unit, period, value).

- Chart 1: US LNG exports in the month, all terminals (EIA). `erw:eia_gas_trade_monthly|eia:N9133US2|export_volume`, 141 values, 2015-01-01 to 2026-09-01; `chart_1.py` and `chart_1.do` read the table `eia_gas_trade_monthly`; the Python file was run on 2026-12-15 and gives these values; the same values as chain 905's build
  - The sentence a run writes in code from this series when the writer's own do not state its latest value (run.py, series_sentence): "US LNG exports in the month, all terminals (EIA): 532,547 MMcf in September 2026, against 451,755 in September 2025."
- Chart 2: LNG exports from Sabine Pass, LA (Cheniere's terminal) in the month (EIA, point of exit). `erw:eia_lng_exports_monthly|eia:NGM_EPG0_ENG_YSPL-Z00_MMCF|export_volume`, 128 values, 2016-02-01 to 2026-09-01; `chart_2.py` and `chart_2.do` read the table `eia_lng_exports_monthly`; the Python file was run on 2026-12-15 and gives these values; the same values as chain 905's build
  - The sentence a run writes in code from this series when the writer's own do not state its latest value (run.py, series_sentence): "LNG exports from Sabine Pass, LA (Cheniere's terminal) in the month (EIA, point of exit): 123,156 MMcf in September 2026, against 116,188 in September 2025."
- Chart 3: price of LNG exported from Sabine Pass, LA (Cheniere's terminal) in the month (EIA, point of exit). `erw:eia_lng_exports_monthly|eia:NGM_EPG0_PNG_YSPL-Z00_DMCF|export_price`, 92 values, 2016-02-01 to 2026-09-01; `chart_3.py` and `chart_3.do` read the table `eia_lng_exports_monthly`; the Python file was run on 2026-12-15 and gives these values; the same values as chain 905's build
  - The sentence a run writes in code from this series when the writer's own do not state its latest value (run.py, series_sentence): "Price of LNG exported from Sabine Pass, LA (Cheniere's terminal) in the month (EIA, point of exit): 6.95 USD/Mcf in September 2026, against 6.33 in September 2025."

## What a run still needs

- The writer: the two structure calls, then the checks that call the model. None can be made until the key returns (1 January 2027).
- The research: the run's searches for the market, its companies and the last twelve months are paid calls. An events store from chain 905 is ready (`runs/c905/events/events_us-lng-export-terminals-united-states.json`, read on primary pages before the key's limit): a run takes it with `--events-from`. The block of the year's events a run would give its writer, made by the run's own functions (`runs/c906/ready_events.py`): `events_offered.txt`.

