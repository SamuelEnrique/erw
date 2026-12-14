# Nuclear restarts and uprates

Its own question: How many megawatts of uprates and restarts are approved and added to the US fleet, year by year?

Fit check of 2026-12-14: REFUSED (0 series a run can draw of 0 that fit).

The refusal a run prints, before any paid call:

> Thesis Builder does not write "Nuclear restarts and uprates": the warehouse holds 0 current series that measure its own question (How many megawatts of uprates and restarts are approved and added to the US fleet, year by year?), and a report needs 2. Held nearest: nuclear capacity in EIA's daily nuclear outage data (each reactor's highest day), United States (2007-01-01 to 2026-01-01); US nuclear capacity factor (2015-01-01 to 2025-01-01).

- Does not fit: `erw:nrc_license_actions|nrc_uprates:US|approved_mwt_cumulative`: level since 2021: it measures no change of the last years
- Does not fit: `erw:nrc_license_actions|nrc_uprates:US|approved_count_cumulative`: level since 2021: it measures no change of the last years
- Held nearest: `erw:nuclear_fleet_status|nuclear_fleet:US|capacity_mw` (2007-01-01 to 2026-01-01): the whole fleet's capacity
- Held nearest: `erw:eia_capacity_factors_annual|eia_epa_cf:nuclear:all|capacity_factor` (2015-01-01 to 2025-01-01): the whole fleet's capacity factor
