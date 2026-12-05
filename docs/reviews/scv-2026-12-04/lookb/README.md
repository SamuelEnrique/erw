# Look B for the Datacenters page: a proposal to look at (4 December 2026)

- Samuel's word of 13:00 PST: look B (inputs left, answer right), built as a proposal, not landed.
- Branch `wip/c830-lookb` (head `e20f1039f`) = origin/main + `origin/wip/c820-look` (the look parts) + the wiring. Built locally under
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

## All grids, what changed

- Day-ahead and Real time are two columns, each with its own header, in place of "da 34.11 rt 33.16" in one cell.
  The profile views (flexible, electrolyzer, industry) price day-ahead only, so they keep one column, "Day-ahead".
- One "i" a column header, in place of a dotted underline on every figure. Each figure's own hover is kept: it is
  still a button that opens its source.
- Rows of one line. A cell's further lines (the load's rule under Time to connect, the planned MW and reserve margin
  under Headroom, the pounds under Carbon, the rule lines under Utility) show when the row is hovered or holds the
  focus. Rows measured 34 px in the built page (before: 138 px). The region's name now stays on one line, so the
  first column is wider and more of the table sits in its scroll box at 1280 px.
- Every figure and every check key is kept (628 check keys in the default table).

## Before it could land (not done here)

- `tests/test_session138.py` forbids "Wholesale energy only" on the page's face (session 213's rule: no method on the
  face). Chain 820's patch writes it as the figure's label: the hostile read's D1 fix. This needs your ruling: keep
  the words and update the test, or move them into the sentence only. Default: keep the words.
- `tests/test_session7203_allgrids_read.py::test_every_check_passes`: the read script passes 24 of 25. The failure
  ("row 10: the utility's hover says the county is the ERW's choice") is the same on the original files.
- The six test files that pin the changed parts: 80 passed, these 2 failed. The whole suite, check-values on a
  served build and the gate were not run.
- 40 dotted underlines remain under the large-load rule lines (a shared part, `components/largeload/parts.tsx`).
