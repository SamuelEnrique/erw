# Large-load waits for power, where they are measured

Its own question: How many months does a large load (a data center, a plant) wait from its request for power to its connection, where a grid or a utility measures it?

Fit check of 2026-12-14: REFUSED (0 series a run can draw of 0 that fit).

The refusal a run prints, before any paid call:

> Thesis Builder does not write "Large-load waits for power, where they are measured": the warehouse holds 0 current series that measure its own question (How many months does a large load (a data center, a plant) wait from its request for power to its connection, where a grid or a utility measures it?), and a report needs 2. Held nearest: large loads with ERCOT's approval to energize (2025-05-28 to 2026-06-19); ERCOT's approved large loads at their highest hour together (2025-05-28 to 2026-06-19); ERCOT's approved large loads' own monthly peaks added together, as ERCOT reported them on each date (2025-05-28 to 2026-06-19).

- Held nearest: `erw:ercot_large_load_status|ercot:large_load|approved_to_energize_mw` (2025-05-28 to 2026-06-19): large loads with ERCOT's approval to energize, MW (not a wait)
- Held nearest: `erw:ercot_large_load_status|ercot:large_load|observed_simultaneous_peak_mw` (2025-05-28 to 2026-06-19): ERCOT's approved large loads at their highest hour together (not a wait)
- Held nearest: `erw:ercot_large_load_status|ercot:large_load|observed_nonsimultaneous_peak_mw` (2025-05-28 to 2026-06-19): shares the niche's words
