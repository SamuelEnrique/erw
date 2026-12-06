# Chain 800, session 14100: the battery tool's after-tax model, what it is and where it falls short

Branch `wip/c800-s141-tax`, prepared on 6 December 2026, to land only after 05:00 UTC on 7 December (the reviewer
freeze). Samuel's part F: "the after-tax model to a depth a battery operator would pay for", in the internal view only.

## What the model does now (origin/main at 0fc9a1665)

Everything is in `site/lib/battery/finance.ts` (pure, per kW of rated power), drawn by `Scenarios.tsx` and
`Settings.tsx`; the formulas are in `docs/methods/battery_earns_algorithm.md`, section 11.1, "Cash flows to equity".

Cash flow lines, per kW, years 0 to the life:

| Year | Line | How |
|---|---|---|
| 0 | Equity paid in | `-capex x (1 - debt share)` |
| 0 | Investment tax credit | `+capex x itc` (a percent the reader types, 0 by default), taken at year 0 as cash |
| 1 to life | Income | the last twelve months' revenue, cut by degradation each year (or the fade method with augmentation), plus the stress repeats; a contracted share is paid the contract price for the debt's years |
| 1 to life | Fixed O&M | flat, today's dollars |
| 1 to life | Augmentation | under the fade method, paid in the year of each restoration |
| 1 to term | Debt payment | a level annuity on `capex x debt share` at the rate over the term |
| 1 to life | Federal income tax | `21% x (income - fom - augmentation - interest - depreciation)` |

Tax treatment now (chain 795, decided 29 November 2026):

- One rate, the federal 21 percent (IRC 11(b)); no state income tax.
- Depreciation: the 5-year MACRS half-year table (IRS Publication 946, table A-1), on the capital cost less half the
  credit (IRC 50(c)(3)). No bonus depreciation. The hover says the post-2025 five-year classification is not read.
- A year's loss is used as it arises (a negative tax): the owner is taken to have other income to absorb it.
- The credit is a bare percent of capital cost, used in full at year 0, with no statute behind the number.
- Augmentation is expensed for tax in the year paid.
- Debt is a share of capital cost; coverage is reported, not used to size the debt.
- Outputs: NPV to equity at the hurdle, IRR, payback, NPV per dollar of equity, a year table (income, after costs,
  debt, tax, after debt, balance), a one-at-a-time sensitivity.

## Where it falls short of an operator's or lender's model

1. **The credit.** No IRC 48E structure: no base rate against the prevailing wage and apprenticeship rate (6 or 30
   percent), no energy community or domestic content adders (2 or 10 points each), no phase-out by the year
   construction begins (48E(e) with 45Y(d)(3)). No choice of how the credit is turned into cash: used by an owner with
   tax to absorb it, sold under IRC 6418 at a price per dollar, or carried forward against the project's own tax under
   the IRC 38(c) limit (IRC 39). No eligible-basis share (not every dollar of capex is qualified investment).
2. **Depreciation.** Five-year only, no bonus. A lender's model reads the bonus the statute allows for the
   placed-in-service year (IRC 168(k), 100 percent since Pub. L. 119-21 for property acquired after 19 January 2025)
   and the election out (168(k)(7)); and the recovery class has to be a choice while the five-year status of storage
   placed in service under 48E is not settled here.
3. **Tax capacity.** A standalone project company cannot use a loss as it arises: it carries the loss forward and
   deducts it against at most 80 percent of later taxable income (IRC 172(a)(2), 172(b)(1)(A)). The current model
   overstates the value of early losses for such an owner, the more so with bonus depreciation.
4. **State tax.** None. A state rate (a user input: it depends on the state) changes the after-tax cash, and the state
   tax is itself deductible federally (IRC 164(a)(3)); many states do not follow federal bonus depreciation.
5. **Debt.** Sized as a share of capex, not by a coverage target on contracted cash flow, which is how a lender sizes a
   storage loan; no sculpting.
6. **Augmentation for tax.** Expensed, where a new battery module is capital and is depreciated.
7. **Outputs.** No year table with the tax lines a lender reads (taxable income, NOL used and carried, credit used and
   carried, state and federal tax apart, DSCR by year); no grid of the credit's price, the adders and capex together.

## What this branch adds

- `site/lib/battery/aftertax.ts`: pure module, imports only `finance.ts`; every statutory parameter carries its section.
- `site/scripts/test-battery-aftertax.mjs`: worked cases computed by hand in the comments.
- `docs/methods/battery_after_tax.md`: the method and its sources.
- `site/app/cost-of-power/battery/AfterTax.tsx`: the internal-view panel, drawn only when the page's `internal` is true.

See the session report lines in the chain's own report for the sha and the test exit codes.

## Done on this branch (6 December 2026, 22:00 to 22:20 UTC)

1. `site/lib/battery/aftertax.ts`: the 48E credit (6 or 30 percent, energy community and domestic content adders of 2 or
   10 points, the phase-out of 48E(e) from the applicable year 2032), the basis cut by half the credit (50(c)(3)), the
   sale under 6418 at a price the reader enters, a claim by a tax-paying owner or carried by a standalone project within
   38(c)(1) for 22 years (39(a)(4)); MACRS computed from 168(b) and (d)(1) for 5, 7, 15 and 20 years with the bonus of
   168(k) (100 percent since Pub. L. 119-21 for property acquired after 19 January 2025) and its election out; the
   remaining basis deducted at the end of the life (165(a)); a state rate (no default) deducted federally (164(a)(3)),
   with or without the federal bonus; losses used as they arise or carried at the 80 percent limit (172(a)(2)); debt by
   the scenario's share or sized on contracted cash by a coverage target (sculpted or level, optional cap); augmentation
   capitalized or expensed. Outputs: NPV, IRR, payback, coverage, every year's lines, a grid of capex by adders by price.
2. `site/scripts/test-battery-aftertax.mjs`: 42 checks, hand-worked; the page's own flows reproduced as a special case.
3. `tests/test_session14100.py`, `docs/methods/battery_after_tax.md`.
4. `site/app/cost-of-power/battery/AfterTax.tsx`, drawn by `page.tsx` only when `internal` is true; `Scenarios.tsx`
   exports its `useBattery` hook (one word). Neither file is in the reviewer freeze list; the battery page is shut to a
   reviewer by `NEVER` (lib/reviewer.ts), and so is the new note (`/data/methods/battery_after_tax` matches `batter`).

No site build yet (none before 05:15 UTC on 7 December): the typecheck (`tsc --noEmit`) shows no error in these files;
its 16 errors are the generated files and Next's route types a fresh worktree lacks (`tsc.out`).

## Tests run (6 December 2026, 22:05 to 22:36 UTC, from this worktree)

- `node scripts/test-battery-aftertax.mjs` (in site/): exit 0, 42 checks, "all passed"; again with no node_modules
  junction (as the gate and GitHub run it): exit 0 (`test1.out`, `test2_nojunction.out`).
- `python -m unittest tests.test_session14100`: exit 0, 7 tests, 1 skipped (the freeze list lives in the main checkout's
  runs/, not here) (`t14100.out`, `t14100b.out`).
- The 64 test modules that name the battery page, Scenarios.tsx or the methods directory (`narrow.list`): 985 tests,
  exit 1 on one failure, test_session148's ask-speed node test, whose ask fixtures miss reads ("a read that was not
  recorded"); it runs only with node_modules present and touches no file of this branch (`narrow.out`, `askspeed.out`).
- The other 275 modules that name the battery or docs/methods: exit 1 on three failures, none in a file of this branch:
  test_session7601_map (the map's views, 122 against 123) and test_session8430_supply_regions (two checks of that page's
  own section) (`broad_summary.out`; the full log of 4 MB stays on the data machine).

## To finish (after 05:00 UTC on 7 December; builds only after 05:15 UTC, under the build lock)

1. `git fetch -q origin && git merge origin/main` in this worktree; rerun the two commands above.
2. Copy `site/.env.local` into the worktree, `npm ci` in site/, then under `scripts/buildlock.py acquire s141-tax` run
   one site build and release; open `/cost-of-power/battery` with the internal cookie and check the panel under "Is it
   worth building?" (enter a state rate, a construction year and a credit price; the year table and the grid appear).
3. Land through a `task/` branch by the chain's landing desk, with rule 8's snapshots (the battery page is not among the
   29 pages the snapshot reads, and the panel draws nothing without the internal cookie).
