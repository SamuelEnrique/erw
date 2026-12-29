// Chain 1010, Part 2 of the owner's list (29 December 2026, session 49101): sentences of /severance that the page's
// server part draws around the calculator. They are kept here, with no read of any table, so that a test can draw them
// as the page does (site/scripts/c1010-severance-draw.mjs) without the page's own reads.

/** TAX-17: the list under the calculator is of the rules this page holds, not of every rule a state has */
export const RULES_TITLE = "The rules this page holds, with their sources";

/** TAX-07: in the page's opening note, beside what it says of deductions */
export function MarketingCosts() {
  return (
    <span data-tx-marketing="1">
      {" "}Texas gas is taxed on receipts less marketing costs: compression, dehydration, sweetening and delivery (Tax Code Sec. 201.101). Type a price net of them.
    </span>
  );
}

/** TAX-17: what the list does not hold, by state, above the list */
export function NotHere() {
  return (
    <p className="mb-3 max-w-3xl text-sm" data-rules-not-here="1">
      Not here: in Texas, wells back from orphan status, casinghead gas sold after flaring, output with geothermal energy; in Louisiana, tertiary
      recovery before payout, produced water injection, reclaimed oil; in New Mexico, stripper, enhanced recovery and workover rates.
    </p>
  );
}
