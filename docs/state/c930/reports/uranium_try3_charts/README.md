# Uranium and enrichment for US reactors: the files that reproduce every chart

Run c930-uranium-try3, written in chain 930 (lab-desktop window 2) by an agent of this session, not by the tool's writer. Written by `runs/c930/charts.py` (through `runs/c905/ready.py`'s chart writer) on 2026-12-15, no model call.

## Trend 1: Foreign-origin share of uranium bought little changed while purchases fell

- Series `erw:eia_uranium_marketing_annual|eia_uranium:us|purchased_foreign_origin`: 20 values, 2003-01-01 to 2025-01-01
- Source: ERW table eia_uranium_marketing_annual, retrieved 2026-10-23; series erw:eia_uranium_marketing_annual|eia_uranium:us|purchased_foreign_origin
- Files: `chart_1.csv`, `chart_1.svg`; `chart_1.py` and `chart_1.do` read the table `eia_uranium_marketing_annual`; the Python file was run on 2026-12-15 and gives these values
- The 20 values the report shows and these: the same

## Trend 2: Price paid for uranium kept rising and reached its highest level

- Series `erw:eia_uranium_marketing_annual|eia_uranium:us|price_purchased_total`: 23 values, 2003-01-01 to 2025-01-01
- Source: ERW table eia_uranium_marketing_annual, retrieved 2026-10-23; series erw:eia_uranium_marketing_annual|eia_uranium:us|price_purchased_total
- Files: `chart_2.csv`, `chart_2.svg`; `chart_2.py` and `chart_2.do` read the table `eia_uranium_marketing_annual`; the Python file was run on 2026-12-15 and gives these values
- The 23 values the report shows and these: the same

## Trend 3: Foreign-origin enrichment bought fell, in amount and as a share

- Series `erw:eia_uranium_marketing_annual|eia_uranium:us|enrichment_foreign_origin`: 23 values, 2003-01-01 to 2025-01-01
- Source: ERW table eia_uranium_marketing_annual, retrieved 2026-10-23; series erw:eia_uranium_marketing_annual|eia_uranium:us|enrichment_foreign_origin
- Files: `chart_3.csv`, `chart_3.svg`; `chart_3.py` and `chart_3.do` read the table `eia_uranium_marketing_annual`; the Python file was run on 2026-12-15 and gives these values
- The 23 values the report shows and these: the same

