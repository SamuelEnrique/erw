# Part D: the ranked niches, ready with no model call (chain 905, 2026-12-14)

Written by `runs/c905/ready.py`. For each niche, in the order of `docs/state/c905/niche_fit.md`: the fit check's
verdict, and for a niche that fits each chart a run can draw, with its values, a plain drawing, and a Python and a
Stata file that reproduce the values from the table alone. A refused niche has its refusal and no chart.

| # | Niche | Fit | Charts ready | Folder |
|---:|---|---|---:|---|
| 1 | Merchant battery storage in ERCOT | fits | 5 | `01_ercot_merchant_storage/` |
| 2 | Time to connect new power plants to the grid | fits | 4 | `02_generator_time_to_connect/` |
| 3 | Projects that leave the interconnection queue | fits | 4 | `03_queue_withdrawals/` |
| 4 | Curtailed wind and solar power and where the surplus goes | fits | 3 | `04_curtailment_surplus/` |
| 5 | US LNG export terminals | fits | 3 | `05_lng_exports/` |
| 6 | Public EV fast charging in the US | fits | 3 | `06_ev_fast_charging/` |
| 7 | Renewable natural gas for transport (D3 RINs) | fits | 2 | `07_rng_transport/` |
| 8 | Geothermal power in the US | fits | 2 | `08_geothermal_power/` |
| 9 | US wood pellet production for export | fits | 2 | `09_wood_pellets/` |
| 10 | Uranium and enrichment for US reactors | fits | 2 | `10_uranium_fuel/` |
| 11 | Datacenter time to power | refused | 0 | `11_datacenter_time_to_power/` |
| 12 | Gas plants beside data centers | refused | 0 | `12_gas_beside_datacenters/` |
| 13 | Large-load waits for power, where they are measured | refused | 0 | `13_large_load_waits/` |
| 14 | Nuclear restarts and uprates | refused | 0 | `14_nuclear_restarts_uprates/` |
