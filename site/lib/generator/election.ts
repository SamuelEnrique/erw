// Chain 800, session 14100 (helper, wip/c800-s141-gen; Samuel's part F of 6 December 2026: "then the generator tool, in
// the internal view only"). Two things a solar or wind developer pays for that "What a generator earns" did not hold:
//
//   (1) Dispatch against negative prices. The page's plant sells every hour, also below zero (the generator audit of
//       20 November 2026, finding 6, open). A merchant plant stops when the price is below zero; a plant that earns the
//       production credit keeps running while the price after tax plus the credit is above zero, so down to minus the
//       credit's value over one less the tax rate. Measured on the hours the page already reads: the hub's day-ahead
//       price and the fleet's output per MW, hour by hour, over the pair's twelve months (data/seller/hybrid.json).
//   (2) The credit election, IRC 45Y (production) or IRC 48E (investment), to equity after federal tax, for a
//       tax-paying owner (losses and credits used as they arise, the page's own convention) and for a standalone project
//       company (a loss carried forward against at most 80 percent of a later year's income, IRC 172; a credit carried
//       forward, IRC 39), or with the credit sold for cash (IRC 6418). The production credit at which the two elections
//       are worth the same to equity needs no inflation factor, which the repository does not hold.
//
// Pure arithmetic, no React. The one import is the page's own finance (lib/seller/finance.ts): its debt, interest,
// MACRS table, NPV and IRR, unchanged, so that with no credit, every hour sold and a tax-paying owner the flows here are
// the page's own to the last digit (scripts/test-generator-election.mjs holds that). Drawn in the internal view only
// (app/cost-of-power/seller/GeneratorElection.tsx). The method, every step and every source:
// docs/methods/generator_earns_algorithm.md, section 14.
//
// Units: USD per kW of nameplate and MWh per kW, years 0 to the life, as finance.ts. Rates and shares in percent.

import { MACRS5, PTC_YEARS, debtService, debtYears, interestInYear, irr, npv, type Assumptions } from "@/lib/seller/finance";

// ---------------------------------------------------------------------------------------------------------------------
// Statutory parameters. Each names its section of the Internal Revenue Code (Title 26 of the United States Code), as
// amended by Pub. L. 119-21 (4 July 2025), read on 7 December 2026 at law.cornell.edu/uscode/text/26/45Y and /48E.

/** IRC 11(b): 21 percent of taxable income, the federal corporate rate (finance.ts's TAX_RATE is the same figure). */
export const FEDERAL_RATE = 21;
/** IRC 48E(a)(2)(A)(i): the applicable percentage for a qualified facility, 6 percent; 48E(a)(2)(A)(ii): the
 * alternative, 30 percent, where the prevailing wage and apprenticeship requirements are met (or the facility is under
 * 1 MW, or its construction began within the statute's window after the guidance). */
export const ITC_BASE = 6, ITC_ALTERNATIVE = 30;
/** IRC 48E(a)(3)(A): the energy community increase, 2 percentage points at the base rate and 10 at the alternative. */
export const ITC_EC_BASE = 2, ITC_EC_ALTERNATIVE = 10;
/** IRC 48E(a)(3)(B), applying the rules of IRC 48(a)(12): the domestic content increase of the credit, 2 percentage
 * points at the base rate and 10 at the alternative. */
export const ITC_DC_BASE = 2, ITC_DC_ALTERNATIVE = 10;
/** IRC 45Y(a)(1): the credit is the kWh produced and sold times the applicable amount. 45Y(a)(2)(A): the amount is
 * "0.3 cents"; 45Y(a)(2)(B): the alternative amount, "1.5 cents", for a facility under 1 MW (alternating current), one
 * whose construction began before 60 days after the guidance on the requirements of 45Y(g)(9) and (g)(10), or one that
 * meets them (prevailing wage and apprenticeship). Both "Subject to subsection (g)(7)". In the statute's own dollars:
 * IRC 45Y(c)(1) adjusts each calendar year by the inflation adjustment factor, the 0.3 cent amount rounded to the
 * nearest multiple of 0.05 cent and the 1.5 cent amount to the nearest multiple of 0.1 cent; 45Y(c)(3) defines the
 * factor from the GDP implicit price deflator with 1992 as the base year. The adjusted amount the IRS publishes for
 * each year is not held in this repository, so no adjusted amount is written here. */
export const PTC_BASE_CENTS = 0.3, PTC_ALTERNATIVE_CENTS = 1.5;
/** IRC 45Y(g)(7) (energy community) and 45Y(g)(11) (domestic content): each raises the production credit by 10 percent. */
export const PTC_EC_BONUS = 0.1, PTC_DC_BONUS = 0.1;
/** IRC 45Y(b)(1)(B): "a facility shall only be treated as a qualified facility during the 10-year period beginning on
 * the date the facility was originally placed in service" (finance.ts's PTC_YEARS). */
export const PTC_TERM = PTC_YEARS;
/** IRC 50(c)(1) and (c)(3)(A): the depreciable basis is cut by half an investment credit (finance.ts applies the same). */
export const BASIS_REDUCTION = 0.5;
/** IRC 172(a)(2): a loss carried forward offsets at most 80 percent of a later year's taxable income; IRC
 * 172(b)(1)(A)(ii): carried forward without end. */
export const NOL_LIMIT = 0.8;
/** IRC 38(c)(1): the general business credit may not cut the tax below 25 percent of the net regular tax above
 * USD 25,000 (the tentative minimum tax is not modeled: a new project company is not an applicable corporation). */
export const CREDIT_FLOOR_SHARE = 0.25, CREDIT_FLOOR_USD = 25000;
/** IRC 39(a)(4), for an applicable credit of IRC 6417(b) (45Y and 48E are among them): an unused credit is carried
 * forward 22 years. The 3-year carryback reaches no year of a new project company and is not modeled. */
export const CREDIT_CARRY_YEARS = 22;

/** The investment credit's rate, percent of the qualified investment, under 48E(a)(2)(A)(i) and (ii) and (a)(3). */
export function itcRate(alternative: boolean, energyCommunity: boolean, domesticContent: boolean): number {
  return (alternative ? ITC_ALTERNATIVE : ITC_BASE)
    + (energyCommunity ? (alternative ? ITC_EC_ALTERNATIVE : ITC_EC_BASE) : 0)
    + (domesticContent ? (alternative ? ITC_DC_ALTERNATIVE : ITC_DC_BASE) : 0);
}
/** The production credit's amount in cents per kWh in the statute's own dollars, before 45Y(c)(1)'s inflation
 * adjustment: 45Y(a)(2), raised 10 percent for an energy community and 10 percent for domestic content (each on the amount
 * otherwise determined). Times 10 gives USD per MWh in those dollars. */
export function ptcStatuteCents(alternative: boolean, energyCommunity: boolean, domesticContent: boolean): number {
  const base = alternative ? PTC_ALTERNATIVE_CENTS : PTC_BASE_CENTS;
  return base * (1 + (energyCommunity ? PTC_EC_BONUS : 0) + (domesticContent ? PTC_DC_BONUS : 0));
}

// ---------------------------------------------------------------------------------------------------------------------
// (1) Dispatch

/** One day of hours: the hub's price, USD per MWh, and the plant's output, MWh per MW of nameplate (lib/sellerhybrid.ts,
 * daysOf, with mw = 1). */
export type Day = { p: number[]; g: number[] };
export type Dispatch = {
  /** the price below which the plant stops, USD per MWh; -Infinity: it never stops (the page's rule) */
  threshold: number;
  hours: number;
  /** what it sold: USD per kW, and MWh per kW */
  revenueKw: number; energyKw: number;
  /** what it sold at a price below zero: MWh per kW, and USD per kW (negative) */
  belowZeroKw: number; belowZeroRevenueKw: number;
  /** what it could have made and did not sell, MWh per kW, and the hours it stood with output to give */
  stoppedKw: number; stoppedHours: number;
};
/** The plant sells its output in every hour whose price is at or above `threshold`, and stops in every other. */
export function dispatch(days: Day[], threshold: number): Dispatch {
  let hours = 0, rev = 0, en = 0, bz = 0, bzRev = 0, stopped = 0, stoppedHours = 0;
  for (const d of days) {
    for (let t = 0; t < d.p.length; t++) {
      const p = d.p[t], g = d.g[t];
      hours += 1;
      if (p >= threshold) {
        rev += p * g; en += g;
        if (p < 0) { bz += g; bzRev += p * g; }
      } else if (g > 0) { stopped += g; stoppedHours += 1; }
    }
  }
  return { threshold, hours, revenueKw: rev / 1000, energyKw: en / 1000, belowZeroKw: bz / 1000, belowZeroRevenueKw: bzRev / 1000, stoppedKw: stopped / 1000, stoppedHours };
}
/** The price below which a plant is better stopped, USD per MWh: it runs while the price after tax plus the cash value
 * of its credit on the MWh is at or above zero, (1 - tax) x p + v >= 0, so down to -v / (1 - tax). With no credit, 0. */
export function stopBelow(creditValuePerMwh: number, taxPct: number): number {
  return creditValuePerMwh > 0 ? -creditValuePerMwh / (1 - taxPct / 100) : 0;
}

// ---------------------------------------------------------------------------------------------------------------------
// (2) The election, after federal tax

export type Owner = "taxpayer" | "standalone" | "transfer";
export type Election =
  | { kind: "none" }
  | { kind: "itc"; ratePct: number }
  /** USD per MWh in each of the first PTC_TERM years */
  | { kind: "ptc"; usdMwh: number };
export type Case = {
  /** scenario A's assumptions (lib/seller/finance.ts): capex, share, rate, term, fom, deg, life, hurdle, tax; its
   * contract and its own credit fields are not read here (merchant, the election below) */
  a: Assumptions;
  /** year one's revenue, USD per kW, and energy, MWh per kW: a dispatch's */
  revKw: number; energyKw: number;
  election: Election;
  owner: Owner;
  /** USD paid per USD of credit sold (IRC 6418), for owner "transfer"; no default */
  transferPrice?: number;
  /** the bonus allowance, percent of the basis taken in year one (IRC 168(k)); 0, the page's own convention */
  bonusPct?: number;
  /** the plant's nameplate, kW: the USD 25,000 of IRC 38(c)(1) is per taxpayer, and this model is per kW */
  sizeKw: number;
};
export type Year = { t: number; income: number; fom: number; debt: number; interest: number; depreciation: number; taxable: number; tax: number; credit: number; creditUsed: number; flow: number };
export type Result = { flows: number[]; years: Year[]; npv: number; irr: number | null; creditsLost: number };

/** Depreciation in year t, USD per kW: the basis (the capital cost less half an investment credit, 50(c)) times the
 * bonus allowance in year one, and the rest by finance.ts's 5-year MACRS table, half-year convention. */
export function depreciation(a: Assumptions, itcPct: number, bonusPct: number, t: number): number {
  const basis = a.capex * (1 - (BASIS_REDUCTION * itcPct) / 100), b = bonusPct / 100;
  const macrs = t >= 1 && t <= MACRS5.length ? basis * (1 - b) * MACRS5[t - 1] : 0;
  return macrs + (t === 1 ? basis * b : 0);
}

/** The cash flows to equity after federal tax, years 0 to the life, for one election and one owner.
 *
 * Year 0: the equity paid in, -capex x (1 - share). Year t: income R_t = revKw x (1 - deg)^(t-1) (the dispatch's year,
 * falling with the degradation, as finance.ts's revenueInYear), less fixed O&M, less the level debt payment while the
 * debt lasts, less the tax, plus the credit as cash where the owner turns it into cash.
 *
 * The tax: taxable_t = R_t - fom - interest_t - depreciation_t.
 *   taxpayer: tax_t = rate x taxable_t, negative in a year of loss (the loss offsets the owner's other income), and the
 *     credit is cash in the year it arises (an investment credit at year 0, as finance.ts and the battery page).
 *   standalone: a loss is carried forward and offsets at most 80 percent of a later year's taxable income (172); the tax
 *     is never negative; a credit offsets the tax down to 38(c)'s floor, oldest first, and lapses 22 years after the
 *     year it arose (39). An investment credit arises at year 0, where there is no tax, and is first used in year 1.
 *   transfer: losses as standalone; the credit is sold in the year it arises for transferPrice per dollar, not income
 *     (6418(b)); an investment credit's basis is still cut by half the credit (6418(g)(3)).
 * The credit: an investment credit of ratePct percent of the capital cost at year 0; a production credit of usdMwh on
 * each year's energy, energyKw x (1 - deg)^(t-1), in years 1 to 10. */
export function flowsAfterTax(c: Case): Result {
  const a = c.a, tau = (a.tax ?? FEDERAL_RATE) / 100, ds = debtService(a), dy = debtYears(a);
  const itcPct = c.election.kind === "itc" ? c.election.ratePct : 0;
  const bonus = c.bonusPct ?? 0, q = c.transferPrice ?? 0;
  const creditAt = (t: number) => {
    if (c.election.kind === "itc") return t === 0 ? (c.election.ratePct / 100) * a.capex : 0;
    if (c.election.kind === "ptc") return t >= 1 && t <= PTC_TERM ? c.election.usdMwh * c.energyKw * (1 - a.deg / 100) ** (t - 1) : 0;
    return 0;
  };
  const years: Year[] = [];
  const pool: { amount: number; year: number }[] = [];
  let nol = 0, lost = 0;
  const c0 = creditAt(0);
  let f0 = -a.capex * (1 - a.share / 100);
  if (c.owner === "taxpayer") f0 += c0;
  else if (c.owner === "transfer") f0 += q * c0;
  else if (c0 > 0) pool.push({ amount: c0, year: 0 });
  const flows = [f0];
  years.push({ t: 0, income: 0, fom: 0, debt: 0, interest: 0, depreciation: 0, taxable: 0, tax: 0, credit: c0, creditUsed: c.owner === "standalone" ? 0 : c0, flow: f0 });
  const floorUsd = CREDIT_FLOOR_USD / Math.max(1, c.sizeKw);
  for (let t = 1; t <= a.life; t++) {
    const income = c.revKw * (1 - a.deg / 100) ** (t - 1);
    const interest = interestInYear(a, t), dep = depreciation(a, itcPct, bonus, t), debt = t <= dy ? ds : 0;
    const taxable = income - a.fom - interest - dep;
    const credit = creditAt(t);
    let tax: number, cash = 0, used = 0;
    if (c.owner === "taxpayer") {
      tax = tau * taxable;
      cash = credit; used = credit;
    } else {
      let ti = taxable;
      if (ti < 0) { nol += -ti; ti = 0; }
      else if (nol > 0) { const use = Math.min(nol, NOL_LIMIT * ti); nol -= use; ti -= use; }
      tax = tau * ti;
      if (c.owner === "transfer") { cash = q * credit; used = credit; }
      else {
        if (credit > 0) pool.push({ amount: credit, year: t });
        for (const e of pool) if (e.amount > 0 && t - e.year > CREDIT_CARRY_YEARS) { lost += e.amount; e.amount = 0; }
        let room = Math.max(0, tax - CREDIT_FLOOR_SHARE * Math.max(0, tax - floorUsd));
        for (const e of pool) {
          if (room <= 0) break;
          const take = Math.min(e.amount, room);
          e.amount -= take; room -= take; used += take;
        }
        tax -= used;
      }
    }
    const flow = income - a.fom - debt - tax + cash;
    flows.push(flow);
    years.push({ t, income, fom: a.fom, debt, interest, depreciation: dep, taxable, tax, credit, creditUsed: used, flow });
  }
  if (c.owner === "standalone") for (const e of pool) lost += e.amount;
  // an IRR only where equity is put in at year 0: a credit as large as the equity (a 40 percent credit on 60 percent
  // debt) leaves no investment, and a rate of return of nothing is not a figure (finance.ts's bisection would return one)
  return { flows, years, npv: npv(a.hurdle, flows), irr: flows[0] < 0 ? irr(flows) : null, creditsLost: lost };
}

/** The cash value of one MWh's production credit to the owner, USD: the credit itself where it is used as it arises or
 * carried (the plant's dispatch cannot see when a carried credit is used), the sale price times it where it is sold. */
export const creditValue = (usdMwh: number, owner: Owner, transferPrice = 0) => (owner === "transfer" ? transferPrice * usdMwh : usdMwh);

/** A production credit's case on the hours: the plant runs down to stopBelow(the credit's value), so its revenue and
 * energy move with the credit. */
export function ptcCase(days: Day[], base: Omit<Case, "revKw" | "energyKw" | "election">, usdMwh: number): { dispatch: Dispatch; result: Result } {
  const d = dispatch(days, stopBelow(creditValue(usdMwh, base.owner, base.transferPrice), base.a.tax ?? FEDERAL_RATE));
  return { dispatch: d, result: flowsAfterTax({ ...base, revKw: d.revenueKw, energyKw: d.energyKw, election: { kind: "ptc", usdMwh } }) };
}
/** An investment credit's (or no credit's) case on the hours: a merchant plant stops below zero. */
export function merchantCase(days: Day[], base: Omit<Case, "revKw" | "energyKw" | "election">, election: Election): { dispatch: Dispatch; result: Result } {
  const d = dispatch(days, 0);
  return { dispatch: d, result: flowsAfterTax({ ...base, revKw: d.revenueKw, energyKw: d.energyKw, election }) };
}

export const PTC_SEARCH_HIGH = 200;   // USD per MWh: the bisection's upper end
/** The production credit, USD per MWh, at which the 45Y election is worth to equity what the 48E election at itcPct
 * is (each at its own dispatch), by bisection on [0, 200] to a hundredth of a cent. Null when even 200 is worth less, or
 * when no credit is worth more than none. NPV rises with the credit (a larger credit, and a dispatch that can only
 * gain), so one root. */
export function breakevenPtc(days: Day[], base: Omit<Case, "revKw" | "energyKw" | "election">, itcPct: number): number | null {
  const target = merchantCase(days, base, { kind: "itc", ratePct: itcPct }).result.npv;
  const at = (v: number) => ptcCase(days, base, v).result.npv - target;
  let lo = 0, hi = PTC_SEARCH_HIGH;
  if (at(hi) < 0) return null;
  if (at(lo) >= 0) return 0;
  for (let i = 0; i < 60 && hi - lo > 1e-6; i++) {
    const mid = (lo + hi) / 2;
    if (at(mid) >= 0) hi = mid; else lo = mid;
  }
  return (lo + hi) / 2;
}
