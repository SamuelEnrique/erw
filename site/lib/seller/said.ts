// Energy Research Warehouse (ERW) site, chain 1010, the GENERATORS group of Part 2: what "What a generator earns"
// (/cost-of-power/seller) says beside its figures, and the arithmetic of each sentence. The page's finance stays in
// finance.ts (no imports, a Python mirror of every function); this file reads it and adds no assumption to it.
//
// A publisher's number is typed here once, with the document and the address the repository already cites it by
// (docs/methods/generator_earns_algorithm.md, "Cross-checks"); no request was made for any of them in chain 1010 but
// the market monitor's report, read whole on 29 December 2026 after its host's robots file. A figure with no source in
// the repository has a slot that is null: the page prints it only when a person fills the figure and its link.
// Every ERW figure of a sentence is worked out from the page's own months and scenario: none is typed.
import { coverage, crf, debtYears, flows, npv, type Assumptions, type Contract, type YearRevenue } from "./finance";

/** GEN-02. Potomac Economics, 2025 State of the Market Report for the ERCOT Electricity Markets (May 2026), page 20 and
 * Figure 15: "the average captured price for solar at $21 per MWh was nearly at parity with wind at $19 per MWh"; the
 * captured price is what generators were paid for the energy they produced, at their own settlement points. */
export type MonitorCapture = { year: number; solar: number; wind: number; who: string; source: string; url: string };
export const MONITOR_CAPTURE: Record<string, MonitorCapture> = {
  ercot: { year: 2025, solar: 21, wind: 19, who: "ERCOT's market monitor",
    source: "Potomac Economics, 2025 State of the Market Report for the ERCOT Electricity Markets, May 2026, page 20 and Figure 15",
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf" },
};

/** GEN-03. The production credit the line is worked out at: NREL's Annual Technology Baseline 2025 gives land-based
 * wind a production credit of USD 33 per MWh for 2023 to 2029 (its tax credit table); the statute's own amount for a
 * year is not held in the repository (lib/generator/election.ts). `counted`: the share of the credit the line counts
 * toward coverage, the owner's 75 percent. */
export const PTC_SHOWN = { usdMwh: 33, counted: 0.75, source: "NREL, Annual Technology Baseline 2025, Financial Cases and Methods", url: "https://atb.nlr.gov/electricity/2025/financial_cases_&_methods" };
/** The production credit in year one, USD per kW, on the last twelve months' energy, and the coverage with `counted` of
 * it added to the cash the debt is paid from. Null with no debt or no energy. */
export function creditCover(a: Assumptions, revKw: number, c: Contract, usdMwh = PTC_SHOWN.usdMwh, counted = PTC_SHOWN.counted): { creditKw: number; cover: number } | null {
  const cover = coverage(a, revKw, c), ds = a.capex * (a.share / 100) * crf(a.rate / 100, debtYears(a));
  if (cover === null || !(ds > 0) || !(c.energyKw > 0)) return null;
  const creditKw = usdMwh * c.energyKw;
  return { creditKw, cover: cover + (counted * creditKw) / ds };
}

/** GEN-07. NREL, Annual Technology Baseline 2025, utility-scale PV: fixed operating cost of USD 24.66 per kW of AC a
 * year in 2024 (10.88 for the system, 11.41 for property, 2.38 for administration), where Lazard's 11 to 14 is near the
 * system part alone. */
export const WHOLE_FOM: Record<string, { usdKw: number; who: string; source: string; url: string }> = {
  solar: { usdKw: 24.66, who: "NREL", source: "NREL, Annual Technology Baseline 2025, utility-scale PV", url: "https://atb.nlr.gov/electricity/2025/utility-scale_pv" },
};

/** GEN-08. The coverage a bank asked of an asset with no contract. The owner's list of chain 1010 gives 1.75 times for
 * solar in 2026; the repository holds no document for it, so the slot is null and the page prints only the sentence
 * before it. Fill the slot (the figure, the year, the document and its address) and the page draws: "At the 1.75 times
 * one bank asked in 2026 of solar with no contract, this revenue would carry debt of ... percent of the cost." */
export type MerchantCover = { times: number; year: number; source: string; url: string };
export const MERCHANT_COVER: Record<string, MerchantCover | null> = { solar: null };
/** The debt, in percent of the capital cost, whose payments this revenue covers `times` over: the cash the debt is paid
 * from (coverage times the payments, as the page counts it) over `times`, over the payment on the whole cost. 0 when
 * that cash is not above zero; null with no cost or no debt to measure by. */
export function debtShareAt(a: Assumptions, revKw: number, c: Contract, times: number): number | null {
  const cover = coverage(a, revKw, c), per = a.capex * crf(a.rate / 100, debtYears(a));
  if (cover === null || !(per > 0) || !(times > 0)) return null;
  const cash = cover * per * (a.share / 100);
  return Math.max(0, (100 * (cash / times)) / per);
}

/** GEN-11. Where the last twelve months stand among every run of twelve held months in a row: `n` is 1 for the lowest.
 * `months` in order, each with its revenue; null when the last twelve are not all held. */
export function twelveRank(months: { m: string; held: boolean; revenue: number }[], to: string): { n: number; of: number } | null {
  const spans: { to: string; v: number }[] = [];
  for (let i = 11; i < months.length; i++) {
    const w = months.slice(i - 11, i + 1);
    if (w.every((r) => r.held)) spans.push({ to: w[11].m, v: w.reduce((s, r) => s + r.revenue, 0) });
  }
  // the page's last twelve months: the run that ends at their last month
  const mine = spans.find((s) => s.to === to);
  if (!mine) return null;
  return { n: spans.filter((s) => s.v < mine.v).length + 1, of: spans.length };
}
/** "lowest", "2nd lowest", "3rd lowest", "11th lowest"; the last of several is "highest". */
export function nthLowest(n: number, of = 0): string {
  if (n === 1) return "lowest";
  if (of > 1 && n === of) return "highest";
  const t = n % 100, suffix = t >= 11 && t <= 13 ? "th" : n % 10 === 1 ? "st" : n % 10 === 2 ? "nd" : n % 10 === 3 ? "rd" : "th";
  return `${n}${suffix} lowest`;
}
/** The scenario's NPV, USD per kW, priced on the mean of the whole years given (the page's last three). */
export function npvOnAverage(a: Assumptions, c: Contract, years: YearRevenue[] | null | undefined): { from: string; to: string; kw: number; npv: number } | null {
  if (!years || !years.length || years.some((y) => !Number.isFinite(y.kw))) return null;
  const kw = years.reduce((s, y) => s + y.kw, 0) / years.length;
  return { from: years[0].y, to: years[years.length - 1].y, kw, npv: npv(a.hurdle, flows(a, kw, c)) };
}

/** GEN-16. What the battery beside the plant costs a year, USD: its fixed O&M and the payments on its debt, at the
 * page's own battery costs for the duration and the page's own debt (the share and rate every asset of the page opens
 * with). The equity's return is not in it. */
export function batteryYearCost(costs: { capex: number; fom: number }, life: number, debt: { share: number; rate: number }, mw: number): number {
  return (costs.capex * debt.share * crf(debt.rate, life) + costs.fom) * 1000 * mw;
}

/** GEN-17. A capacity payment of `usdKwYear` on the whole plant, every year of its life: the scenario's NPV with it,
 * USD per kW. The payment is income, taxed at the scenario's rate like any other, level for the life and outside any
 * contract. A gas peaker's capacity counts whole; the page holds no rule for another asset's. */
export function npvWithCapacity(a: Assumptions, revKw: number, c: Contract, usdKwYear: number): number {
  const r = a.hurdle / 100, keep = 1 - (a.tax ?? 0) / 100;
  let add = 0;
  for (let t = 1; t <= a.life; t++) add += (usdKwYear * keep) / (1 + r) ** t;
  return npv(a.hurdle, flows(a, revKw, c)) + add;
}

/** GEN-18. A contract longer than this many years is said to be long, and the price is given at it. */
export const USUAL_PPA_YEARS = 20;
