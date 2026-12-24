# Chain 997: the benchmark is asked for the first time

lab-desktop, window 3. Branch `wip/c997-labs` from `wip/c980-map-load`. Lands nothing. Model spend 0 USD: every reader is a subagent.

## Where it stands (24 December 2026)

- **A, done.** Round 1, 145 questions (`docs/benchmark/run/round1.json`, rule in `RULE.md`). Right, by the mended keys: no tools 1 and 1; web search 69; connector 137 and 139.
- **B, done.** Every miss of the connector explained: j30 (no tool listed how a column is spelled: `list_values` added), r42 (the question fitted two battery schedules: reworded), j25 (the warehouse repeats a price on Labor Day: key mended, row not mended here), j39 (the question named October's list, the table holds November's: reworded). `keys_changed.csv` has both keys.
- **C, done.** The hostile reader's thirteen charges are answered in `RULE.md`. Round 2, 144 questions (`round2.json`), right: no tools 1 and 1; web search 71; web and code 134; connector 139 and 139. The outsider's 40 (`fresh.json`): no tools 0; web and code 33 and 37; connector 12 and 12.
- **D and E, done:** `docs/reviews/review-2026-12-24-labs.md`, `docs/reviews/labs-brief-2026-12-24.md`. A cold reader checked every figure in both against its file; 20 charges, all answered. The largest: four of web and code's eight misses on our own set are our wording, so 139 against 134 is a tie.
- **F, done:** `site/app/design/labs`, its figures in `site/data/labs.json` (`docs/benchmark/run/page_data.py`, `--check`). In review, as every new page. Drawn at 1,280 and 390 pixels without a build; the hover card was not tried in a browser. `wip/c1001-front` did not exist, so the look is `docs/brand.md`'s.

## The second day's work (24 December, sessions 41101 to 41402)

- **1, done.** SPP's double count (s41101, s41102) and the prices on closed days (s41103), with tests. Rows C997-1, C997-2 and C997-4; the pages whose figures change are listed under them.
- **2, done.** The page reader (s41201): the crawl delay, the terms, `warehouse/thesis/closed_hosts.csv`. Row C997-3.
- **3, done.** The connector 0.3.0 (s41301): 566 public tables, `read_table`. Row C997-5.
- **4, done.** The connector frozen at `a3a226db46`; a second outside set of 40 (s41401, s41402), hashes committed at `4f884217f8` before anyone was asked. Right: connector 22 and 20, web and code 38 and 39 (`docs/benchmark/run/outside2.json`). The first set stands apart, as seen.
- **5, done.** The review page written again; the README, the brief and the preview's figures brought up to date.

## If this window stops here

The chain is finished; nothing is open in this window. What waits is Samuel's: the rulings at the end of the review, and two findings to withdraw (items 159 and 114). Window 1 has rows C997-1 to C997-5. The private sets are in `runs/c997/held_out` and `runs/c997/held_out2`, in this worktree and in the main checkout, ignored by git. The writers' and checkers' own files are in `runs/c997/held_out2_work`, in this worktree only. **Do not ask either set again as a fresh score.**

## For the data chain

**Mended on this branch, rows C997-1 and C997-4.** **`spp_curtailment_daily` counts a part twice, and so do the tables built on it.** `curtailed_wind_mwh` and `curtailed_solar_mwh` add SPP's "curtailed for energy" to redispatch and manual. It is a part of redispatch. Three grounds: SPP's guide to its public files (17 September 2026) names two kinds only; in 14,124 five-minute intervals (November to 19 December 2026) the column never exceeds redispatch and equals it in 296; the Market Monitor's 2024 average, 1,483 MW, is 13.03 TWh, where two columns give 13.06 and three 15.65. It starts on 27 October 2022. Touched: `spp_curtailment_daily`, the SPP rows of `iso_curtailment_monthly` (its share for November 2026 is 10.23%, and 8.90% without the double count), likely `spp_curtailment_hourly`, and the curtailment page. The connectors: `curtailment.py` and `spp_curtailment_hourly.py`. A second fault in it: for 1 to 3 November 2026 the table holds 0 for the wind part, where SPP's files now hold 78,746 MWh; they were filled after the table's read. Not mended here: this window reads the warehouse and does not write it.

**Mended on this branch, row C997-2.** `eia_fuel_spot_prices` holds a price for 7 September 2026 (Labor Day) for `eia:wti_cushing` (92.69) and `eia:henry_hub` (2.92). EIA leaves both blank. The row repeats Friday's price. 11 November 2026 repeats too, but EIA's own November averages agree with it there.

**Reached since connector 0.3.0, from the table files.** **Five public tables the connector cannot reach** because they are on the live set's `catalogue_hold` list or absent from it cost it nine of the outsider's questions: `ercot_zone_load_hourly`, `eia_gas_storage_weekly`, `nrc_reactor_status`, `eia_product_spot_prices` (listed, but the live set holds no rows of it), `eia_power_plant_fuel_costs`. Loading them waits for Samuel's ruling.

**Behind the publisher on 24 December:** `eia_gas_production_state_monthly`, `eia_crude_production_state_monthly` and `eia_power_fuel_stocks_monthly` end in July 2026, where EIA has September or October; `usbr_mead_powell_daily` ends on 22 October.
