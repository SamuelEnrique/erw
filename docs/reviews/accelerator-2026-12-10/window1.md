# Window 1 (chain 820): carbon on the battery decision, Decisions, and Texas by place and hour

Desktop window 1, sessions 15000 on, 10 December 2026. Everything here is in the internal view only. Open it first at `/internal/open`; no reviewer path reaches any of it.

## Where to click

1. **CO2 on the battery decision.** `/cost-of-power/battery` (internal view): "Is it worth building?". The scenarios table has a row "CO2 avoided, last twelve months", for A, B and B less A. The hover on "CO2 method" says the rate is the grid's average, not its marginal. Change scenario B's round trip or cycles and B's tons move.
2. **Record this comparison.** On the same tab, under the table. It keeps A and B, as set, in this browser only. Then follow "Decisions".
3. **Decisions.** `/internal/decisions`, also listed on `/internal/pages`, the new internal index. It shows the three worked records, then any you made in this browser, and a count. "Copy the citation line" copies a record in one line.
4. **Texas by zone and hour.** `/curtailment` with Texas chosen (internal view): the section "Texas by zone and hour (internal view)".

## The three worked records (built from real rows, nothing typed)

(the figures as the page shows them, filled after the landing)

## The hand checks

- A lender's read of the after-tax model, one project and one year by hand: equal to the cent ([aftertax_read.md](aftertax_read.md)).
- One day of battery CO2 by hand (20 August 2026): 48.318 kg per MW, as the builder has it (`docs/methods/battery_carbon.md`).
- The replication: Python gives 45.0214 t per MW for the default case. The Stata do-file is written and was not run (no Stata on this machine).
- Against a published study: WattTime, November 2025 (BESS 3, Victorville). Its figure has the same sign as the ERW's at the marginal rate and the opposite sign at the average rate. The two reasons are written in the method note.

## What did not get done

(kept current)

## Questions (yes or no; each has a default that holds after 24 hours)

(at most five, written at the end of the window)
