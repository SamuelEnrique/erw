# Uranium and enrichment for US reactors

Its own question: Where does the uranium and enrichment US reactors buy come from, and at what price?

Fit check of 2026-12-14: fits (2 series a run can draw of 4 that fit).

## Chart 1: purchased foreign origin, United States

- What it measures: uranium of foreign origin bought by US reactor owners and operators (EIA)
- Series: `erw:eia_uranium_marketing_annual|eia_uranium:us|purchased_foreign_origin`, 20 values, 2003-01-01 to 2025-01-01; latest 4.35e+07
- Source: ERW table eia_uranium_marketing_annual, retrieved 2026-10-23; series erw:eia_uranium_marketing_annual|eia_uranium:us|purchased_foreign_origin
- Files: `chart_1.csv` (the values), `chart_1.svg` (the chart); `chart_1.py` and `chart_1.do` read the table `eia_uranium_marketing_annual`; the Python file was run on 2026-12-14 and gives these values

## Chart 2: price purchased total, United States

- What it measures: the weighted price US owners and operators paid for uranium (EIA)
- Series: `erw:eia_uranium_marketing_annual|eia_uranium:us|price_purchased_total`, 23 values, 2003-01-01 to 2025-01-01; latest 58.46
- Source: ERW table eia_uranium_marketing_annual, retrieved 2026-10-23; series erw:eia_uranium_marketing_annual|eia_uranium:us|price_purchased_total
- Files: `chart_2.csv` (the values), `chart_2.svg` (the chart); `chart_2.py` and `chart_2.do` read the table `eia_uranium_marketing_annual`; the Python file was run on 2026-12-14 and gives these values

- Held nearest: `erw:eia_uranium_marketing_annual|eia_uranium:us|enrichment_total` (2003-01-01 to 2025-01-01): shares the niche's words
- Held nearest: `erw:eia_uranium_marketing_annual|eia_uranium:us|enrichment_us_origin` (2003-01-01 to 2025-01-01): shares the niche's words
