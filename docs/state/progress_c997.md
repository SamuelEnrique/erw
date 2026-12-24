# Chain 997: the benchmark is asked for the first time

lab-desktop, window 3. Branch `wip/c997-labs` from `wip/c980-map-load`. Lands nothing. Model spend 0 USD: every reader is a subagent.

## Where it stands (24 December 2026)

- **A, done.** Round 1, 145 questions (`docs/benchmark/run/round1.json`, rule in `RULE.md`). Right, by the mended keys: no tools 1 and 1; web search 69; connector 137 and 139.
- **B, done.** Every miss of the connector explained: j30 (no tool listed how a column is spelled: `list_values` added), r42 (the question fitted two battery schedules: reworded), j25 (the warehouse repeats a price on Labor Day: key mended, row not mended here), j39 (the question named October's list, the table holds November's: reworded). `keys_changed.csv` has both keys.
- **C, nearly done.** The hostile reader's thirteen charges are answered in `RULE.md`, changes 3 to 7. Round 2, 144 questions (`round2.json`). Right: no tools 1 and 1; web search 71; **web and code 134**; connector 139 and 139. The connector's five misses are all the warehouse's own faults. Running: the fresh set of 40 questions written by a reader kept from the ERW.
- **D, E, F:** not begun.

## If this window stops here

The question pages, answers and marks are in the session's scratchpad (`c997/`, `wc/`, `fresh/`), outside the repository. Without them, start round 2 again from `RULE.md`: `run.py pages <work> <run> <arm> <seed>`, a fresh reader a page, `audit`, `sheet`, `score`. Round 1 is whole in `round1.json`. Then parts D, E and F of the chain's brief: the review page, the one-page brief and the preview at `site/app/design/labs`.

## For the data chain

**`spp_curtailment_daily` counts a part twice, and so do the tables built on it.** `curtailed_wind_mwh` and `curtailed_solar_mwh` add SPP's "curtailed for energy" to redispatch and manual. It is a part of redispatch. Three grounds: SPP's guide to its public files (17 September 2026) names two kinds only; in 14,124 five-minute intervals (November to 19 December 2026) the column never exceeds redispatch and equals it in 296; the Market Monitor's 2024 average, 1,483 MW, is 13.03 TWh, where two columns give 13.06 and three 15.65. It starts on 27 October 2022. Touched: `spp_curtailment_daily`, the SPP rows of `iso_curtailment_monthly` (its share for November 2026 is 10.23%, and 8.90% without the double count), likely `spp_curtailment_hourly`, and the curtailment page. The connectors: `curtailment.py` and `spp_curtailment_hourly.py`. A second fault in it: for 1 to 3 November 2026 the table holds 0 for the wind part, where SPP's files now hold 78,746 MWh; they were filled after the table's read. Not mended here: this window reads the warehouse and does not write it.

`eia_fuel_spot_prices` holds a price for 7 September 2026 (Labor Day) for `eia:wti_cushing` (92.69) and `eia:henry_hub` (2.92). EIA leaves both blank. The row repeats Friday's price. 11 November 2026 repeats too, but EIA's own November averages agree with it there.
