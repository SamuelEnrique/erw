# Chain 997: the benchmark is asked for the first time

lab-desktop, window 3. Branch `wip/c997-labs` from `wip/c980-map-load`. Lands nothing. Model spend 0 USD: every reader is a subagent.

## Where it stands (24 December 2026)

- **A, done.** Round 1, 145 questions (`docs/benchmark/run/round1.json`, rule in `RULE.md`). Right, by the mended keys: no tools 1 and 1; web search 69; connector 141 and 143.
- **B, done.** Every miss of the connector explained: j30 (no tool listed how a column is spelled: `list_values` added), r42 (the question fitted two battery schedules: reworded), j25 (the warehouse repeats a price on Labor Day: key mended, row not mended here), j39 (the question named October's list, the table holds November's: reworded). `keys_changed.csv` has both keys.
- **C, under way.** The hostile reader's thirteen charges are answered in `RULE.md`, changes 3 to 7. Running: a web-and-code arm over the 144 questions, the connector again on the 30 questions whose words or key moved, a second reader working 43 keys from the publishers' files, and a fresh set of 40 questions written by a reader kept from the ERW.
- **D, E, F:** not begun.

## If this window stops here

The question pages, answers and marks are in the session's scratchpad (`c997/`, `wc/`, `fresh/`), outside the repository. Without them, start round 2 again from `RULE.md`: `run.py pages <work> <run> <arm> <seed>`, a fresh reader a page, `audit`, `sheet`, `score`. Round 1 is whole in `round1.json`. Then parts D, E and F of the chain's brief: the review page, the one-page brief and the preview at `site/app/design/labs`.

## For the data chain

`eia_fuel_spot_prices` holds a price for 7 September 2026 (Labor Day) for `eia:wti_cushing` (92.69) and `eia:henry_hub` (2.92). EIA leaves both blank. The row repeats Friday's price. 11 November 2026 repeats too, but EIA's own November averages agree with it there.
