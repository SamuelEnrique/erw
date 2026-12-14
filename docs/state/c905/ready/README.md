# Part D: the ranked niches, ready with no model call (chain 905, 2026-12-14)

Written by `runs/c905/ready.py`. For each niche, in the order of `docs/state/c905/niche_fit.md`: the fit check's
verdict, and for a niche that fits each chart a run can draw, with its values, a plain drawing, and a Python and a
Stata file that reproduce the values from the table alone. A refused niche has its refusal and no chart.

| # | Niche | Fit | Charts ready | Folder |
|---:|---|---|---:|---|
| 1 | US LNG export terminals | fits | 3 | `01_lng_exports/` |
| 2 | Projects that leave the interconnection queue | fits | 3 | `02_queue_withdrawals/` |
| 3 | Public EV fast charging in the US | fits | 3 | `03_ev_fast_charging/` |
| 4 | Renewable natural gas for transport (D3 RINs) | fits | 2 | `04_rng_transport/` |
| 5 | Geothermal power in the US | fits | 2 | `05_geothermal_power/` |
| 6 | Time to connect new power plants to the grid | fits | 2 | `06_generator_time_to_connect/` |
| 7 | Curtailed wind and solar power and where the surplus goes | fits | 2 | `07_curtailment_surplus/` |
| 8 | US wood pellet production for export | fits | 2 | `08_wood_pellets/` |
| 9 | Uranium and enrichment for US reactors | fits | 2 | `09_uranium_fuel/` |
| 10 | Merchant battery storage in ERCOT | refused | 1 | `10_ercot_merchant_storage/` |
| 11 | Datacenter time to power | refused | 0 | `11_datacenter_time_to_power/` |
| 12 | Gas plants beside data centers | refused | 0 | `12_gas_beside_datacenters/` |
| 13 | Large-load waits for power, where they are measured | refused | 0 | `13_large_load_waits/` |
| 14 | Nuclear restarts and uprates | refused | 0 | `14_nuclear_restarts_uprates/` |
