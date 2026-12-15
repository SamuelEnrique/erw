# Gas plants beside data centers

Its own question: How many megawatts of gas-fired plants are built or planned on or beside data center sites, year by year?

Fit check of 2026-12-14: REFUSED (0 series a run can draw of 0 that fit).

The refusal a run prints, before any paid call:

> Thesis Builder does not write "Gas plants beside data centers": the warehouse holds 0 current series that measure its own question (How many megawatts of gas-fired plants are built or planned on or beside data center sites, year by year?), and a report needs 2. Held nearest: MW of requests entering the interconnection queue in the year, ercot, gas (2002-01-01 to 2025-01-01); MW of requests entering the interconnection queue in the year, us, gas (1997-01-01 to 2025-01-01); capacity factor, natural gas, combined cycle (2023-01-01 to 2025-12-01).

- Held nearest: `erw:interconnection_queue_summary|queue:ercot:gas|mw_entered` (2002-01-01 to 2025-01-01): gas-fired requests entering the queue (any buyer)
- Held nearest: `erw:interconnection_queue_summary|queue:us:gas|mw_entered` (1997-01-01 to 2025-01-01): gas-fired requests entering the queue (any buyer)
- Held nearest: `erw:eia_capacity_factors_monthly|eia_epa_cf:natural_gas:combined_cycle|capacity_factor` (2023-01-01 to 2025-12-01): the gas fleet's capacity factor
