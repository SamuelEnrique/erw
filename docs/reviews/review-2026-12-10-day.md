# For Samuel's review tonight: chain 840 (desktop window 1), 10 December 2026

Short bullets, kept current. Internal view only; nothing here opens a page. Detail: `docs/reviews/accelerator-2026-12-10/window1.md` (the section "Carbon at the marginal rate").

## Carbon at the marginal rate (part A)

- **Where:** `https://erw-flame.vercel.app/cost-of-power/battery` (signed in to the internal view), at its defaults. Under "Is it worth building?": the row "CO2 avoided, last twelve months" (average, as before) and under it "CO2 avoided at the marginal rate, last twelve months". Hover "Marginal CO2 method" under the table. Then `/cost-of-power/seller`, choose solar or wind: "CO2 its output displaces at the marginal rate". Then `/internal/decisions`: each option shows a second ton figure "at the marginal rate", and B less A has one too.
- **What you should see** (until it lands: on the branch `wip/c840-A`):
  - Battery default, 100 MW: **4,721 t avoided** at the average rate; **-9,942 t** (added) at the marginal rate. **The sign turns.**
  - Generator, ERCOT solar, 100 MW: 62,060 t at the average rate; 143,071 t displaced at the marginal rate.
  - Records: 1 turns at both hubs; 2 keeps its sign (B less A -415,005 t, then -324,124 t); 3 keeps its sign but shrinks 98 percent (+8,058 t, then +126 t); 4 turns (gas adds 508,296 t, then emits 149,524 t less).
- **The rate:** EPA AVERT v4.3, public; the 2023 fleet; Texas and California; replicates EPA's published rate to within 0.2 percent. Fossil units only, so curtailment hours get a gas rate.

## Research answering any question (part B)

- Not started yet.

## The sixty questions

- Not written yet.

## Dollars spent against the cap

- USD 0.00 of USD 5.00 (no model call yet).

## What did not get done, and why

- The two AVERT tables are not yet in `warehouse/output`: the data machine's daily run, stopped at 18:53 UTC and restarted at 19:12 UTC, holds the data lock. The site files are built from a trial copy of the same connector run.

## Questions (yes or no; each has a default that holds after 24 hours)

1. Lead with the marginal row and keep the average row under it, on the battery tab, the generator tab and Decisions? Default: no, the average row stays first, as now.
