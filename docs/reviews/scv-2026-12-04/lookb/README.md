# Look B for the Datacenters page: a proposal to look at (4 December 2026)

- Samuel's word of 13:00 PST: look B (inputs left, answer right), built as a proposal, not landed.
- Branch `wip/c830-lookb` = origin/main + `origin/wip/c820-look` (the look parts) + the wiring. Built locally under
  `scripts/buildlock.py` and read as a reviewer (the reviewer link on, a local test token, no internal cookie).
  Production was not opened.
- Names: chain 820's notes call this layout "look A, inputs at the left"
  (`datacenters-look-a-inputs-left.patch`); "look B" there is the sentence layout. This is the layout Samuel
  described: inputs left, answer right.

## What to look at

| Picture | Before (main today) | After (the branch) |
|---|---|---|
| Your load, 1280 px, first screen | `cost_of_power_1280_before.png` | `cost_of_power_1280_after.png` |
| Your load, 1280 px, whole page | | `cost_of_power_1280_after_full.png` |
| Your load, 390 px | `cost_of_power_390_before.png` | `cost_of_power_390_after.png`, `_full` |
| All grids, 1280 px | `cost_of_power_allgrids_1280_before.png` | `cost_of_power_allgrids_1280_after.png`, `_full` |
| All grids, 390 px | `cost_of_power_allgrids_390_before.png` | `cost_of_power_allgrids_390_after.png`, `_full` |

- The "before" pictures are chain 800's reviewer walk on main at 18:55 UTC (first screen only).

## Your load, what changed

- Title "Datacenters". ViewTabs in place of the three boxed view links.
- Left: the fog panel with Grid, Region, Size, How it runs, How it buys and Show. Folds that state their value:
  Flexibility, Price years, Four summer peaks, Power per GPU.
- Right: one HeadlineFigure. The per MWh figure is large in cardinal, with the total and the per GPU-hour figure
  beside it in mono and one sentence under it ("wholesale energy only, before delivery and fees", the hostile
  read's D1). Then YearBars (ink bars, the last full year cardinal, 2026 hatched "2026, to date", values on the
  bars, no legend), then CostTable.
- Under it, closed Folds: Monthly ranges, Delivery charges, Assumptions, Method.
- No figure changes. The parts move the page's figures; they compute none. The sections below (Will the power be
  there?, How clean?, How soon?, the scenarios) are untouched.
