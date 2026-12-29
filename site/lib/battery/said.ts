// Energy Research Warehouse (ERW) site, chain 1010: two publishers' figures the battery tab says beside its own
// (/cost-of-power/battery), each typed once here with the document the repository already cites. No import: the
// scenario block is drawn in the reader's browser and takes these two constants only.
//
// BAT-02. Beside the debt coverage: "This is coverage on prices known in advance. Banks ask about 2.0 times of expected
// cash flow from a battery with no contract." The 2.0 is the debt service coverage the Annual Technology Baseline 2025
// takes for utility-scale battery storage (docs/methods/crosschecks/battery.md, the coverage row; 1.275 for
// utility-scale PV in the same table). The page's own figure is what the last twelve months' revenue gives on scenario
// A's debt, with every price known when the battery is scheduled; the lender's is a floor on cash flow expected ahead.
export type LenderCover = { times: number; who: string; source: string; url: string };
export const LENDER_COVER: LenderCover = {
  times: 2.0,
  who: "NLR (formerly NREL)",
  source: "Annual Technology Baseline 2025, Financial Cases and Methods: debt service coverage, utility-scale battery storage",
  url: "https://atb.nlr.gov/electricity/2025/financial_cases_&_methods",
};

// BAT-08. The federal investment tax credit for energy storage, percent of the capital cost for a project that
// qualifies, before bonuses (Internal Revenue Code section 48E; the credit field's own source says the same). The page
// counts no credit by default; the NPV sentence says so and gives the NPV at this rate, worked out by the page's own
// finance (lib/battery/finance.ts, resultOf) with the credit set and everything else as scenario A has it.
export const FEDERAL_CREDIT = 30;
