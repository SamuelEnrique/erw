# Datacenter time to power

Its own question: How many months does a data center wait from its request for power to its connection?

Fit check of 2026-12-14: REFUSED (0 series a run can draw of 0 that fit).

The refusal a run prints, before any paid call:

> Thesis Builder does not write "Datacenter time to power": the warehouse holds 0 current series that measure its own question (How many months does a data center wait from its request for power to its connection?), and a report needs 2. Held nearest: large loads with ERCOT's approval to energize (2025-05-28 to 2026-06-19); median months from interconnection request to operation, generation projects (power plants, not loads) that began operating in the year (Berkeley Lab), United States (1999-01-01 to 2025-01-01).

- Held nearest: `erw:ercot_large_load_status|ercot:large_load|approved_to_energize_mw` (2025-05-28 to 2026-06-19): large loads with ERCOT's approval to energize, MW (not a wait)
- Held nearest: `erw:interconnection_durations_summary|lbnl_durations:us|median_months` (1999-01-01 to 2025-01-01): power plants' months from request to operation, not loads'
