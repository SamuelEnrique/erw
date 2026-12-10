# The battery's after-tax model, read as a lender would (chain 820, session 15002, part A item 1)

The model is `site/lib/battery/aftertax.ts` (chain 800, session 14100), drawn in the internal view by `site/app/cost-of-power/battery/AfterTax.tsx`. Its method note is `docs/methods/battery_after_tax.md`. This page reads every input, default and tax line, works one project and one year by hand beside the model's own figures, and lists what a lender would raise. Nothing in the model was changed tonight: each item below is "for your read".

## 1. One project, one year, by hand

**The project.** ERCOT, a 100 MW, 4-hour battery, perfect foresight, scenario A at the page's defaults:

- Capital cost USD 1,110 per kW and fixed O&M USD 22 per kW-year (Lazard's 100 MW / 400 MWh case).
- Debt 20 percent at 8 percent over 20 years; a life of 20 years; a hurdle rate of 12 percent.
- Revenue USD 80.40 per kW over the last twelve months, November 2025 to October 2026 (the page's default case, `erw_2026_battery_replication.py`).

**The tax choices.** The alternative credit rate (30 percent) with no adders; construction begun in 2026; 100 percent of the cost eligible. The credit is sold under IRC 6418 at USD 0.92 per dollar in year 0. A standalone project, with no state income tax (Texas has none). 5-year MACRS with 100 percent bonus; the debt at the scenario's share.

| line | by hand, USD per kW | the model |
|---|---|---:|
| credit | 30% x 1,110 = 333.00 | 333.0000 |
| credit cash | 333.00 x 0.92 = 306.36 | 306.3600 |
| basis | 1,110 - 0.5 x 333 = 943.50 (IRC 50(c)) | 943.5000 |
| debt | 20% x 1,110 = 222.00 | 222.0000 |
| year 0 | -(1,110 - 222) + 306.36 = -581.64 | -581.6400 |
| income, year 1 | 80.40 (degradation starts in year 2) | 80.4000 |
| EBITDA | 80.40 - 22 = 58.40 | 58.4000 |
| debt service | 222 x 0.08 / (1 - 1.08^-20) = 22.6112 | 22.6112 |
| interest | 222 x 0.08 = 17.76 | 17.7600 |
| depreciation | 943.50 x 100% bonus = 943.50 | 943.5000 |
| federal taxable | 58.40 - 17.76 - 943.50 = -902.86, carried | -902.8600 |
| federal tax | 0 | 0.0000 |
| coverage | 58.40 / 22.6112 = 2.583 | 2.5828 |
| cash to equity | 58.40 - 22.6112 = 35.7888 | 35.7888 |

Every line agrees to the cent. For 100 MW, multiply by 100,000: USD 30.6 million of credit cash in year 0, and USD 3.58 million to equity in year 1. Over the life the model gives an NPV of USD -406.71 per kW (USD -40.7 million) and an IRR of -5.99 percent. USD 458.37 per kW of loss is still unused at the end. The printout is `site/scripts/c820-aftertax-year1.mjs`.

## 2. Inputs, defaults and their sources

- **Statutory constants, each with the section the code cites.** As read on 6 December at law.cornell.edu and irs.gov. They were not re-read tonight, and each is consistent with the reading written beside it:
  - 21 percent (IRC 11(b));
  - 6 and 30 percent (48E(a)(2));
  - energy community 2 and 10 points (48E(a)(3)(A));
  - domestic content 2 and 10 points (48E(a)(3)(B), 48(a)(12));
  - applicable year 2032 and the phase-out 100, 75, 50, 0 (48E(e));
  - basis cut by half the credit (50(c));
  - losses at 80 percent, carried without end (172);
  - the 25 percent and USD 25,000 floor (38(c)(1)(B));
  - 22 years of carryforward (39(a)(4));
  - 100 percent bonus after 19 January 2025 (168(k), Pub. L. 119-21);
  - MACRS computed from 168(b) and (d), and checked against Publication 946, table A-1, in `test-battery-aftertax.mjs`.
- **No default where no source fixes one:** the state rate, the credit's sale price, the lender's coverage target and the construction year. The panel computes nothing until they are given. This is right: a lender would not accept an invented figure.
- **Defaults a lender would question.** These are reader choices, not faults:
  - 5-year recovery: the code says whether a 48E battery is still 5-year property after Pub. L. 119-21 "is not settled here".
  - 100 percent bonus for a standalone project (section 3, item 1).
  - The credit sold in year 0.

## 3. What a lender would raise (listed, not fixed)

1. **Bonus depreciation is mostly wasted in a standalone project.** In the case above, USD 458 of the USD 943.50 per kW basis is never deducted within the life, because the 80 percent limit and thin taxable income leave the loss unused. A lender would ask for one of three things: the election out (bonus 0, which the panel allows), a tax-equity partner, or a tax-paying owner (the panel's "taxpayer" mode). A default of bonus 0 for a standalone owner would show this at first sight. Not changed: it moves a figure, which needs Samuel's word.
2. **Prohibited foreign entities (Pub. L. 119-21).** The 2025 law conditions the clean-electricity credits on rules for prohibited foreign entities and their "material assistance" in a facility's cost. These rules can take the whole credit from a storage project built with such equipment. The model has no input for them, and the statute's text on them was not read tonight. A lender would make it the first diligence item.
3. **Recapture (IRC 50(a)).** A credit is recaptured in part if the property is disposed of or stops qualifying within five years. It is not modeled; a lender prices it through covenants.
4. **The interest limit (IRC 163(j)).** Business interest is deductible up to 30 percent of adjusted taxable income. In year 1 above, 30 percent of EBITDA is USD 17.52 against interest of USD 17.76, so the limit binds by a little. It is not modeled: small here, larger at higher leverage.
5. **Taxes that are not income taxes.** Texas levies a franchise (margin) tax, and local property tax on a battery can be large unless abated. Neither is an income tax, so the state rate field cannot hold them. They belong in fixed O&M, and the page's Lazard O&M default does not say whether it includes them.
6. **Coverage on merchant cash.** The page's coverage counts all merchant revenue (2.58 times in year 1). A lender sizes on contracted cash plus a haircut merchant share, which the panel's DSCR mode does. The share-mode figure is not a lender's coverage, and the panel shows both.
7. **Credit timing.** A transferred credit is paid when the buyer can use it, after the tax year in which the battery is placed in service. Year 1 (the panel's other choice) is closer to practice than year 0.

## 4. Verdict, in one line

The arithmetic is right to the cent against the statute as the code reads it. The gaps are what the model leaves out (items 2 to 5), not what it computes. Item 1 is the one a reader is most likely to misread.
