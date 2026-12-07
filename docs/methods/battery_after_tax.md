# The battery after tax, to an operator's depth (internal view)

Chain 800, session 14100 (6 December 2026), Samuel's part F: "the after-tax model to a depth a battery operator would
pay for". The code is `site/lib/battery/aftertax.ts` (pure arithmetic), drawn by
`site/app/cost-of-power/battery/AfterTax.tsx` in the internal view of `/cost-of-power/battery` only, under the
scenario block. Its checks are `site/scripts/test-battery-aftertax.mjs` (cases worked by hand in its comments) and
`tests/test_session14100.py`. The page's own figures, its headline, its two scenarios and its sensitivity, do not move:
they stay as `docs/methods/battery_earns_algorithm.md`, section 11.1, states them.

The statute was read on 6 December 2026 at the Legal Information Institute's copy of title 26
(`https://www.law.cornell.edu/uscode/text/26/<section>`) and IRS Publication 946 for 2025 returns
(`https://www.irs.gov/publications/p946`). Every parameter below carries its section; a parameter no source fixes for
every project has no default and the panel computes nothing until it is given.

## What it starts from

The scenario in view (A or B), as the page holds it: capital cost, the debt's rate and term, fixed O&M, degradation (or
the fade method with augmentation), the contract's share and price, the stress repeats, the life and the hurdle rate,
and the revenue of the last twelve months (or the price-year window chosen) at the scenario's efficiency and cycles.
Income in each year is the page's own (`incomeInYear` in `finance.ts`): the contract for the debt's years plus the
uncontracted share of the market, then the whole battery in the market. Nothing about revenue is changed here.

## The investment credit

- **Rate.** IRC 48E(a)(2)(B): 6 percent of the qualified investment in energy storage technology, or 30 percent under
  the alternative rate (capacity under 1 MW, construction begun within 60 days of the Treasury's guidance on wages and
  apprenticeships, or the prevailing wage and apprenticeship requirements met). A checkbox chooses.
- **Energy community.** IRC 48E(a)(3)(A)(ii): plus 2 percentage points at the 6 percent rate, 10 at the 30 percent.
- **Domestic content.** IRC 48E(a)(3)(B), applying the rules of IRC 48(a)(12): plus 2 or 10 points
  (48(a)(12)(C)). Whether the project meets the adjusted percentage for its construction year (40 to 55 percent,
  48E(a)(3)(B)(i) to (iv)) is the reader's fact.
- **Phase-out.** IRC 48E(e)(2), with the applicable year of IRC 45Y(d)(3), calendar year 2032 (read by 48E(e)(3)): full
  credit for construction begun up to 2033, 75 percent in 2034, 50 percent in 2035, none after. The year construction
  began has no default.
- **Qualified investment.** The share of the capital cost that is energy storage technology (IRC 48E(c)(2), by
  48(c)(6)), 100 percent unless the reader enters less.
- **Basis.** IRC 50(c)(1) and (c)(3)(A): the depreciable basis is the capital cost less 50 percent of the credit. A
  credit sold under 6418 cuts the basis the same way (6418(g)(3)(A)).
- **Turned into cash.** Three ways:
  - sold under IRC 6418 (48E is an eligible credit, 6418(f)(1)(A)(xi)) at a price per dollar the reader enters (no
    default: the price is a market's, not a statute's); the cash is not income to the seller (6418(b));
  - used by a tax-paying owner against its own tax, in full, when it arises;
  - claimed by a standalone project company against its own federal tax, within IRC 38(c)(1): the credit may not cut
    the year's tax below 25 percent of the net regular tax over USD 25,000 (the USD 25,000 is per taxpayer, so the
    battery's size enters here), oldest credit first; an unused credit is carried to each of the 22 taxable years
    after it arose (IRC 39(a)(4)(C)(ii), for an applicable credit of IRC 6417(b); 48E is 6417(b)(12)) and then lapses.
    The 3-year carryback of 39(a)(4)(B) reaches no earlier year of a new project company and is not modeled. The
    tentative minimum tax of 38(c)(1)(A) is taken as zero: the corporate alternative minimum tax of IRC 55 is not
    modeled.
- **When.** At year 0 with the equity paid in (the page's own convention) or in year 1.
- **Not read.** The material-assistance and prohibited-foreign-entity rules (48E(b)(6), (c)(3), (d)(6)), the low-income
  increase of 48E(h), recapture on a disposal within five years (IRC 50(a)), and the elective payment of 6417 for a
  tax-exempt owner. The panel says to confirm the project's eligibility, rate and class with counsel.

## Depreciation

- **The shares are computed from the statute, not typed.** The 200 percent declining balance method (IRC 168(b)(1)),
  150 percent for 15- and 20-year property (168(b)(2)(A)), switching to straight line in the first year it gives more
  (168(b)(1)(B)), with the half-year convention (168(d)(1)). For 5 years this gives 20, 32, 19.2, 11.52, 11.52 and 5.76
  percent, IRS Publication 946's table A-1 and the page's own table; for 7 years 1/7, 12/49, 60/343, 300/2401, then
  1500/16807 three times and 750/16807 (table A-1 prints them rounded to a total of 100: 14.29, 24.49, 17.49, 12.49,
  8.93, 8.92, 8.93, 4.46).
- **The class is a choice: 5, 7, 15 or 20 years.** 5 is the page's (IRC 168(e)(3)(B)(vi), energy property); property
  with no class life is 7-year (168(e)(3)(C)(v)). Whether a battery placed in service under 48E is still 5-year property
  after Pub. L. 119-21 is not settled in this note, so the reader chooses.
- **Bonus.** IRC 168(k)(1)(A), as amended by Pub. L. 119-21 (4 July 2025): "100 percent of the adjusted basis of the
  qualified property". Publication 946 (2025 returns): reinstated for property acquired and placed in service after 19
  January 2025, with an election of 40 percent for the first taxable year ending after that day (168(k)(10)), and 40
  percent for property acquired before 20 January 2025 and placed in service in 2025. The panel starts at 100; 0 is the
  election out (168(k)(7)); any other rate is typed. `statutoryBonus` returns 100, 40 or nothing (a case not read here).
- **The end of the life.** A share falling after the last year of the life is deducted in that last year: the plant is
  retired with no salvage and its remaining basis is a loss (IRC 165(a)). With the page's 20-year life and a 5- or
  7-year class nothing is left; a 15- or 20-year class over a shorter life is.
- **Augmentation.** Capitalized (a new battery module restores or adds capacity: IRC 263(a)) and depreciated in the same
  class with the same bonus from the year after it is paid, or deducted when paid as the page's model has it. No credit
  is taken on augmentation here.

## The taxes of a year

In this order, USD per kW:

1. `ebitda = income - fixed O&M - augmentation (when deducted)`.
2. State: `state taxable = ebitda - interest - state depreciation`, where the state depreciation is the federal one when
   the state follows the federal bonus and MACRS without the bonus when it does not. `state tax = state rate x state
   taxable` (after a carried loss, below). The state rate has no default: it is the state's.
3. Federal: `federal taxable = ebitda - interest - federal depreciation - state tax` (a state income tax is a deduction,
   IRC 164(a)(3)). `regular tax = 21 percent x federal taxable` (IRC 11(b)), after a carried loss.
4. The credit claimed by a standalone project comes off the regular tax within 38(c)(1), as above.
5. `cash to equity = income - fixed O&M - augmentation - debt service - state tax - federal tax`, plus the credit's
   cash in the year it arrives. Year 0: `-(capital cost - debt)` plus the credit's cash when it arrives then.

**The owner.** A tax-paying owner uses a loss as it arises (a negative tax: its other income absorbs it), as the page's
model does. A standalone project company carries a loss forward and deducts it against at most 80 percent of a later
year's taxable income (IRC 172(a)(2), for taxable years beginning after 31 December 2020; carried to each following
year, 172(b)(1)(A)(ii)(II)). The same rule is applied to the state's loss: each state's own carryforward rule is not
read. A loss still carried at the end of the life is shown and lost.

## The debt

- **The scenario's share** (the page's): a level loan on capital cost x share at the scenario's rate over min(term, life).
- **A coverage target on contracted cash**: the cash a lender sizes on in year t is the contract's income plus the share
  of the merchant revenue the lender counts (0 by default: the contract alone, as Samuel's part F asks) less fixed O&M
  and the year's augmentation. Sculpted: each year's payment is that cash over the target and the debt is the payments'
  present value at the rate; level: the payment is the smallest year's cash over the target and the debt is that payment
  over the capital recovery factor. An optional cap (percent of capital cost) scales the payments down in proportion;
  the debt never exceeds the capital cost. The target has no default: it is the lender's. The page's own contract runs
  for the debt's years, so a tenor longer than the contract finds no contracted cash in the later years.
- Interest is the opening balance times the rate, deducted each year. The coverage shown is all of the year's cash
  (income less fixed O&M and augmentation) over the payment, lowest and mean.

## What it shows

The credit rate, the credit, its cash, the depreciable basis, the debt, the equity paid in, the NPV at the scenario's
hurdle rate (a cost of equity, a return after tax), the IRR to equity (the page's bisection, `finance.ts`), the payback
year, the coverage, the loss and the credit unused at the end; each year's lines (income, fixed O&M, augmentation, debt
service, interest, coverage, federal and state depreciation, state tax, federal taxable income, loss used and carried,
regular tax, credit used and carried, federal tax, the credit's cash, the cash to equity); and a grid of NPV and IRR by
capital cost (the scenario's, and 10 percent either side, the page's own percent step), the four pairs of adders, and,
for a sale, the credit's price (the reader's, and 10 percent either side).

## The page's own model is a special case

Federal only (state 0), the 5-year class, no bonus, a tax-paying owner, the 30 percent credit (or none) taken in full
at year 0, augmentation deducted when paid and the scenario's debt share: the cash flows are `finance.ts`'s to the
digit. The test reproduces four of them (the 4-hour defaults at USD 80.40 per kW, NPV USD -583.94 per kW; with the 30
percent credit, -276.75; with half the battery contracted at USD 10 per kW-month over a 10-year term, -198.26; under the
fade method with augmentation every 5 years, -640.05).

## Not modeled

Inflation (the page's revenue and costs are flat in today's dollars), residual value, working capital, a debt service
reserve, fees, a tax equity partnership (a flip's allocations and its 704(b) accounts), property and sales taxes (the
impact tool holds those, `docs/methods/impact_tax_rules.md`), and the state's own rules beyond its rate and its bonus.
