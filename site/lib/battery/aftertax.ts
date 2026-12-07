// Chain 800, session 14100 (Samuel's part F, "the after-tax model to a depth a battery operator would pay for"): the
// after-tax cash flows to equity of one battery scenario, as an operator's or a lender's model holds them. Pure
// arithmetic, no React; the one import is the page's own finance (lib/battery/finance.ts), whose income, degradation,
// contract, augmentation, NPV, IRR and payback it reuses unchanged. Drawn in the internal view only
// (app/cost-of-power/battery/AfterTax.tsx). The method and every source: docs/methods/battery_after_tax.md.
//
// Every figure below is a statutory parameter, with its section, or a choice the reader makes. A parameter no source
// fixes for every project (the state rate, the price a buyer pays for a credit, a lender's coverage target, the year
// construction began) has no default here: the caller must give it, and `check` says which is missing.
//
// Units: USD per kW of rated power, years 0 to the life, as finance.ts. Rates and shares in percent.

import { augmentationCost, crf, incomeInYear, irr, npv, paybackYear, type Assumptions, type Ctx } from "@/lib/battery/finance";

// ---------------------------------------------------------------------------------------------------------------------
// Statutory parameters, each with its source (read 6 December 2026 at law.cornell.edu/uscode/text/26 and irs.gov).

/** IRC 11(b): "21 percent of taxable income", the federal corporate rate. */
export const FEDERAL_RATE = 21;
/** IRC 48E(a)(2)(B): the applicable percentage for energy storage technology, 6 percent, or 30 percent under the
 * alternative rate (capacity under 1 MW, construction begun within 60 days of the Treasury's guidance on wages and
 * apprenticeships, or the prevailing wage and apprenticeship requirements met). */
export const ITC_BASE = 6, ITC_ALTERNATIVE = 30;
/** IRC 48E(a)(3)(A)(ii): the energy community increase, 2 percentage points at the base rate, 10 at the alternative. */
export const EC_BASE = 2, EC_ALTERNATIVE = 10;
/** IRC 48E(a)(3)(B), applying the rules of IRC 48(a)(12): the domestic content increase, 2 percentage points at the
 * base rate and 10 at the alternative (48(a)(12)(C)). */
export const DC_BASE = 2, DC_ALTERNATIVE = 10;
/** IRC 45Y(d)(3), read by IRC 48E(e)(3): the applicable year, calendar year 2032. */
export const APPLICABLE_YEAR = 2032;
/** IRC 50(c)(1) and (c)(3)(A): the basis is reduced by 50 percent of a clean electricity investment credit. For a
 * credit transferred under IRC 6418, 6418(g)(3)(A) applies 50(c) as if the credit had been allowed to the seller. */
export const BASIS_REDUCTION = 0.5;
/** IRC 172(a)(2): a loss carried forward offsets at most 80 percent of taxable income (taxable years beginning after
 * 31 December 2020); IRC 172(b)(1)(A)(ii)(II): carried to each following year, without end. */
export const NOL_LIMIT = 0.8;
/** IRC 38(c)(1)(B): the general business credit may not cut tax below 25 percent of net regular tax over USD 25,000. */
export const CREDIT_FLOOR_SHARE = 0.25, CREDIT_FLOOR_USD = 25000;
/** IRC 39(a)(4)(C)(ii), for an applicable credit of IRC 6417(b) (48E is 6417(b)(12)): an unused credit is carried to
 * each of the 22 taxable years following the year it arose. The 3-year carryback of 39(a)(4)(B) reaches no year of a
 * new project company and is not modeled. */
export const CREDIT_CARRY_YEARS = 22;
/** IRC 168(k)(1)(A) as amended by Pub. L. 119-21 (4 July 2025): "100 percent of the adjusted basis of the qualified
 * property"; IRS Publication 946 (2025 returns): reinstated for property acquired and placed in service after
 * 19 January 2025, with an election of 40 percent for the first taxable year ending after that day (168(k)(10)), and
 * 40 percent for property acquired before 20 January 2025 and placed in service in 2025. The election out of the
 * allowance altogether is IRC 168(k)(7). */
export const BONUS_FULL = 100, BONUS_PRE_2025_ACQUIRED_2025 = 40;
/** The bonus allowance the statute sets, percent, as far as it is read here: 100 for property acquired after
 * 19 January 2025 (168(k)(1)(A), Pub. L. 119-21); 40 for property acquired before 20 January 2025 and placed in service
 * in 2025 (IRS Publication 946, 2025 returns). Any other case is not read here (null): the reader enters the rate. */
export function statutoryBonus(acquiredAfter19Jan2025: boolean, placedInServiceYear: number): number | null {
  if (acquiredAfter19Jan2025) return BONUS_FULL;
  return placedInServiceYear === 2025 ? BONUS_PRE_2025_ACQUIRED_2025 : null;
}
/** The recovery periods offered: IRC 168(e)(3)(B)(vi) makes certain energy property 5-year property; property with no
 * class life is 7-year (168(e)(3)(C)(v)); 15 and 20 years are the classes a utility's own plant can fall in. Whether a
 * battery placed in service under 48E is still 5-year property after Pub. L. 119-21 is not settled here: the reader
 * chooses. */
export const RECOVERY = [5, 7, 15, 20] as const;
export type Recovery = (typeof RECOVERY)[number];

// ---------------------------------------------------------------------------------------------------------------------
// The statute's arithmetic

/** The MACRS share of the basis deducted in each recovery year, computed from the statute rather than typed: the
 * 200 percent declining balance method (IRC 168(b)(1)), 150 percent for 15- and 20-year property (168(b)(2)(A)),
 * switching to straight line in the first year it gives more (168(b)(1)(B)), with the half-year convention
 * (168(d)(1)): half a year in the first year and half in the year after the last whole one, `years + 1` shares in all.
 * IRS Publication 946's table A-1 prints these shares rounded (5-year: 20.00, 32.00, 19.20, 11.52, 11.52, 5.76). */
export function macrsTable(years: number): number[] {
  const rate = (years === 15 || years === 20 ? 1.5 : 2) / years;
  const out: number[] = [];
  let rem = 1;
  for (let k = 0; k <= years; k++) {
    let d: number;
    if (k === 0) d = rate * 0.5;            // half a year of declining balance (straight line gives less in year 1)
    else if (k === years) d = rem;          // the last half year takes what is left
    else d = Math.max(rem * rate, rem / (years - k + 0.5));  // remaining life at the start of year k + 1
    d = Math.min(d, rem);
    out.push(d);
    rem -= d;
  }
  return out;
}

/** IRC 48E(e)(2): the phase-out percentage by the calendar year construction begins, measured from the applicable
 * year (2032): 100 in the first year after it, 75 in the second, 50 in the third, 0 after; before 2033 no phase-out. */
export function phaseOut(constructionYear: number): number {
  const k = constructionYear - APPLICABLE_YEAR;
  return k <= 1 ? 100 : k === 2 ? 75 : k === 3 ? 50 : 0;
}

export type CreditChoice = {
  /** the alternative rate of 48E(a)(2)(B)(ii): 30 percent (prevailing wage and apprenticeship met, or under 1 MW) */
  alternative: boolean;
  energyCommunity: boolean;
  domesticContent: boolean;
  /** the calendar year construction began (48E(e)); no default */
  constructionYear: number;
  /** the share of the capital cost that is qualified investment in energy storage technology, percent */
  eligiblePct: number;
};
/** The credit rate, percent of qualified investment: 48E(a)(2)(B) and (a)(3), times the phase-out of 48E(e). */
export function creditRate(c: CreditChoice): number {
  const base = c.alternative ? ITC_ALTERNATIVE : ITC_BASE;
  const ec = c.energyCommunity ? (c.alternative ? EC_ALTERNATIVE : EC_BASE) : 0;
  const dc = c.domesticContent ? (c.alternative ? DC_ALTERNATIVE : DC_BASE) : 0;
  return ((base + ec + dc) * phaseOut(c.constructionYear)) / 100;
}

// ---------------------------------------------------------------------------------------------------------------------
// The inputs beyond the page's scenario

export type TaxInputs = {
  /** the credit, or null for none */
  credit: CreditChoice | null;
  /** claim the credit (used by the owner or carried forward, by `owner`) or transfer it under IRC 6418 for cash */
  monetize: "claim" | "transfer";
  /** USD paid per USD of credit transferred (6418(b): cash, not income to the seller); no default */
  transferPrice: number | null;
  /** the year the credit turns into cash or tax saved: 0 (the page's convention, at the equity's year) or 1 */
  creditYear: 0 | 1;
  /** a tax-paying owner uses a loss and a credit as they arise; a standalone project carries them forward (IRC 172, 39) */
  owner: "taxpayer" | "standalone";
  /** percent of taxable income; IRC 11(b) */
  federalPct: number;
  /** the state's corporate income tax rate, percent; no default (it is the state's) */
  statePct: number | null;
  /** whether the state allows the federal bonus allowance (many states do not); without it the state deducts MACRS alone */
  stateBonus: boolean;
  recovery: Recovery;
  /** the bonus allowance, percent of the adjusted basis (IRC 168(k)); 0 is the election out of 168(k)(7) */
  bonusPct: number;
  /** augmentation for tax: deducted when paid, or capitalized and depreciated in the same class from the next year */
  augmentation: "expense" | "capitalize";
  /** the debt: the scenario's own share of capital cost, or sized by a coverage target on contracted cash flow */
  debt: "share" | "dscr";
  /** the coverage target, times; no default */
  dscr: number | null;
  /** sculpted (each year's payment is that year's cash over the target) or level */
  sculpt: boolean;
  /** percent of the merchant revenue the lender counts beside the contract (0: the contract alone); no default */
  merchantCountedPct: number;
  /** a cap on the debt, percent of capital cost; null for none (the debt never exceeds the capital cost) */
  maxDebtPct: number | null;
  /** the battery's rated power, kW: the USD 25,000 of IRC 38(c)(1)(B) is per taxpayer, and this model is per kW */
  sizeKw: number;
};

/** What a set of inputs is missing before it can be computed: the parameters with no default, when they are needed. */
export function check(t: TaxInputs): string[] {
  const out: string[] = [];
  if (t.statePct === null || !Number.isFinite(t.statePct)) out.push("the state income tax rate (0 for a state without one)");
  if (t.credit && t.monetize === "transfer" && (t.transferPrice === null || !Number.isFinite(t.transferPrice))) out.push("the price a buyer pays per dollar of credit");
  if (t.credit && !Number.isFinite(t.credit.constructionYear)) out.push("the year construction began");
  if (t.debt === "dscr" && (t.dscr === null || !(t.dscr > 0))) out.push("the lender's coverage target");
  if (!(t.sizeKw > 0)) out.push("the battery's size");
  return out;
}

// ---------------------------------------------------------------------------------------------------------------------
// The debt

export type Debt = { amount: number; service: number[]; interest: number[]; balance: number[] };
/** The cash a lender sizes on in year t: the contract, plus the share of the merchant revenue the lender counts, less
 * fixed O&M and the year's augmentation. The page's contract runs for the debt's years (finance.ts, incomeInYear). */
export function sizingCash(a: Assumptions, revKw: number, t: number, ctx: Ctx, merchantCountedPct: number): number {
  const contract = ((a.cshare ?? 0) / 100) * (a.cprice ?? 0) * 12;
  const merchant = incomeInYear(a, revKw, t, ctx) - contract;
  return contract + (merchantCountedPct / 100) * merchant - a.fom - augmentationCost(a, t, ctx);
}
/** The debt and its schedule, years 0 to the life (index t; year 0 holds no payment). Share mode: the scenario's level
 * loan on capex x share (finance.ts, debtService). DSCR mode over the tenor n = min(term, life) at the scenario's rate:
 * sculpted, each year's payment is max(0, cash_t) / target and the debt is their present value at the rate; level, the
 * payment is the smallest year's max(0, cash_t) / target and the debt is that payment over the capital recovery
 * factor. A cap scales the payments down in proportion. Interest is the opening balance times the rate. */
export function debtOf(a: Assumptions, revKw: number, ctx: Ctx, t: TaxInputs): Debt {
  const n = Math.min(a.term, a.life), r = a.rate / 100;
  const service = new Array(a.life + 1).fill(0) as number[];
  let amount: number;
  if (t.debt === "share" || t.dscr === null) {
    amount = a.capex * (a.share / 100);
    const ds = amount > 0 ? amount * crf(r, n) : 0;
    for (let y = 1; y <= n; y++) service[y] = ds;
  } else {
    const cash = (y: number) => Math.max(0, sizingCash(a, revKw, y, ctx, t.merchantCountedPct)) / t.dscr!;
    if (t.sculpt) {
      amount = 0;
      for (let y = 1; y <= n; y++) { service[y] = cash(y); amount += service[y] / (1 + r) ** y; }
    } else {
      let ds = Infinity;
      for (let y = 1; y <= n; y++) ds = Math.min(ds, cash(y));
      if (!Number.isFinite(ds)) ds = 0;
      amount = ds / crf(r, n);
      for (let y = 1; y <= n; y++) service[y] = ds;
    }
    const cap = Math.min(a.capex, t.maxDebtPct === null ? Infinity : a.capex * (t.maxDebtPct / 100));
    if (amount > cap) {
      const f = cap / amount;
      for (let y = 1; y <= n; y++) service[y] *= f;
      amount = cap;
    }
  }
  const interest = new Array(a.life + 1).fill(0) as number[], balance = new Array(a.life + 1).fill(0) as number[];
  balance[0] = amount;
  for (let y = 1; y <= a.life; y++) {
    interest[y] = balance[y - 1] * r;
    balance[y] = Math.max(0, balance[y - 1] + interest[y] - service[y]);
    if (y >= n) balance[y] = y === n ? Math.max(0, balance[y]) : 0;
  }
  return { amount, service, interest, balance };
}

// ---------------------------------------------------------------------------------------------------------------------
// The years

export type TaxYear = {
  t: number;
  income: number; fom: number; augmentation: number; ebitda: number;
  debtService: number; interest: number; principal: number; balance: number;
  /** the cash the lender counts, and the coverage of all the year's cash (income less fom and augmentation) over the payment */
  sizingCash: number; dscr: number | null;
  fedDepreciation: number; stateDepreciation: number;
  stateTaxable: number; stateNolUsed: number; stateNolLeft: number; stateTax: number;
  fedTaxable: number; fedNolUsed: number; fedNolLeft: number; regularTax: number;
  creditUsed: number; creditLeft: number; creditExpired: number; fedTax: number;
  creditCash: number;
  equity: number;
};
export type AfterTax = {
  missing: string[];
  rate: number; credit: number; creditCash: number; basis: number;
  debt: number; equityIn: number;
  flows: number[]; years: TaxYear[];
  npv: number; irr: number | null; payback: number | null;
  minDscr: number | null; avgDscr: number | null;
  nolLeft: number; creditLeft: number; creditExpired: number;
};

/** The after-tax cash flows to equity and every line beneath them. Null figures and a list in `missing` when a
 * parameter with no default is absent. The order of a year:
 *   ebitda = income - fom - (augmentation when expensed)
 *   state taxable = ebitda - interest - state depreciation; a standalone project deducts its carried state loss
 *     within the same 80 percent limit (the state's own rule is not read); state tax = rate x what is left
 *   federal taxable = ebitda - interest - federal depreciation - state tax (IRC 164(a)(3): a state income tax is a
 *     deduction); a standalone project deducts its carried loss up to 80 percent of it (IRC 172(a)(2))
 *   regular tax = 21 percent of what is left; the credit claimed by a standalone project comes off within IRC 38(c)(1)
 *   equity cash = income - fom - augmentation - debt service - state tax - federal tax (+ the credit's cash)
 * A tax-paying owner's loss is a negative tax (its other income absorbs it), as the page's own model has it. */
export function afterTax(a: Assumptions, revKw: number, ctx: Ctx, t: TaxInputs): AfterTax | null {
  const missing = check(t);
  if (missing.length) return null;
  const s = t.statePct! / 100, f = t.federalPct / 100;
  const rate = t.credit ? creditRate(t.credit) : 0;
  const credit = t.credit ? (rate / 100) * a.capex * (t.credit.eligiblePct / 100) : 0;
  const basis = a.capex - BASIS_REDUCTION * credit;
  const table = macrsTable(t.recovery), bonus = t.bonusPct / 100;
  const debt = debtOf(a, revKw, ctx, t);
  // depreciation by vintage: the plant from year 1, each capitalized augmentation from the year after it is paid
  const fedDep = new Array(a.life + 2).fill(0) as number[], stDep = new Array(a.life + 2).fill(0) as number[];
  // a share falling after the last year of the life is deducted in that last year: the plant is retired with no
  // salvage and its remaining basis is a loss of that year (IRC 165(a))
  const vintage = (b: number, from: number) => {
    for (let k = 0; k < table.length; k++) {
      const y = Math.min(from + k, a.life), plain = b * (1 - bonus) * table[k];
      fedDep[y] += plain + (k === 0 ? b * bonus : 0);
      stDep[y] += t.stateBonus ? plain + (k === 0 ? b * bonus : 0) : b * table[k];
    }
  };
  vintage(basis, 1);
  const credCash = t.credit && (t.monetize === "transfer" || t.owner === "taxpayer")
    ? (t.monetize === "transfer" ? credit * t.transferPrice! : credit) : 0;
  const flows = [-(a.capex - debt.amount) + (t.creditYear === 0 ? credCash : 0)];
  const years: TaxYear[] = [];
  let fedNol = 0, stNol = 0;
  // the credit carried by a standalone project that claims it: [year it arose, amount left]
  const pool: [number, number][] = t.credit && t.monetize === "claim" && t.owner === "standalone" && credit > 0 ? [[t.creditYear, credit]] : [];
  let expired = 0;
  const floorKw = CREDIT_FLOOR_USD / t.sizeKw;
  for (let y = 1; y <= a.life; y++) {
    const income = incomeInYear(a, revKw, y, ctx), aug = augmentationCost(a, y, ctx);
    if (aug > 0 && t.augmentation === "capitalize") vintage(aug, y + 1);
    const ebitda = income - a.fom - (t.augmentation === "expense" ? aug : 0);
    const interest = debt.interest[y], ds = debt.service[y];
    // the state
    const stTaxable = ebitda - interest - stDep[y];
    let stUsed = 0, stTax: number;
    if (t.owner === "taxpayer") stTax = s * stTaxable;
    else if (stTaxable < 0) { stNol += -stTaxable; stTax = 0; }
    else { stUsed = Math.min(stNol, NOL_LIMIT * stTaxable); stNol -= stUsed; stTax = s * (stTaxable - stUsed); }
    // the federal regular tax
    const fedTaxable = ebitda - interest - fedDep[y] - stTax;
    let fedUsed = 0, regular: number;
    if (t.owner === "taxpayer") regular = f * fedTaxable;
    else if (fedTaxable < 0) { fedNol += -fedTaxable; regular = 0; }
    else { fedUsed = Math.min(fedNol, NOL_LIMIT * fedTaxable); fedNol -= fedUsed; regular = f * (fedTaxable - fedUsed); }
    // the credit carried forward, oldest first, within 38(c)(1): tax less 25 percent of the tax over USD 25,000
    let creditUsed = 0;
    for (const p of pool) if (y - p[0] > CREDIT_CARRY_YEARS && p[1] > 0) { expired += p[1]; p[1] = 0; }
    if (pool.length && regular > 0) {
      let room = Math.max(0, regular - CREDIT_FLOOR_SHARE * Math.max(0, regular - floorKw));
      for (const p of pool) {
        if (p[0] > y || room <= 0) continue;
        const u = Math.min(p[1], room);
        p[1] -= u; room -= u; creditUsed += u;
      }
    }
    const fedTax = regular - creditUsed;
    const cc = t.creditYear === 1 && y === 1 ? credCash : 0;
    const cfads = income - a.fom - aug;
    const equity = cfads - ds - stTax - fedTax + cc;
    flows.push(equity);
    years.push({
      t: y, income, fom: a.fom, augmentation: aug, ebitda,
      debtService: ds, interest, principal: ds - interest, balance: debt.balance[y],
      sizingCash: sizingCash(a, revKw, y, ctx, t.merchantCountedPct), dscr: ds > 0 ? cfads / ds : null,
      fedDepreciation: fedDep[y], stateDepreciation: stDep[y],
      stateTaxable: stTaxable, stateNolUsed: stUsed, stateNolLeft: stNol, stateTax: stTax,
      fedTaxable, fedNolUsed: fedUsed, fedNolLeft: fedNol, regularTax: regular,
      creditUsed, creditLeft: pool.reduce((q, p) => q + p[1], 0), creditExpired: expired, fedTax,
      creditCash: cc, equity,
    });
  }
  const ds = years.filter((r) => r.dscr !== null).map((r) => r.dscr!);
  return {
    missing, rate, credit, creditCash: credCash, basis, debt: debt.amount, equityIn: a.capex - debt.amount,
    flows, years, npv: npv(a.hurdle, flows), irr: irr(flows), payback: paybackYear(flows),
    minDscr: ds.length ? Math.min(...ds) : null, avgDscr: ds.length ? ds.reduce((q, v) => q + v, 0) / ds.length : null,
    nolLeft: fedNol, creditLeft: pool.reduce((q, p) => q + p[1], 0), creditExpired: expired,
  };
}

// ---------------------------------------------------------------------------------------------------------------------
// The sensitivity grid: the credit's price, the two adders on and off, and the capital cost

export type GridCell = { capexPct: number; price: number | null; energyCommunity: boolean; domesticContent: boolean; npv: number; irr: number | null };
export const ADDERS: [boolean, boolean][] = [[false, false], [true, false], [false, true], [true, true]];
/** NPV and IRR at each capital cost (the scenario's, moved by each percent in `capexPcts`), each pair of adders and
 * each credit price in `prices` (the scenario's own price alone when the credit is claimed, not sold). Empty when the
 * inputs cannot be computed or hold no credit. */
export function grid(a: Assumptions, revKw: number, ctx: Ctx, t: TaxInputs, capexPcts: number[], prices: number[]): GridCell[] {
  if (!t.credit || check(t).length) return [];
  const out: GridCell[] = [];
  const ps: (number | null)[] = t.monetize === "transfer" ? prices : [null];
  for (const cp of capexPcts) for (const [ec, dc] of ADDERS) for (const p of ps) {
    const x = { ...a, capex: a.capex * (1 + cp / 100) };
    const r = afterTax(x, revKw, ctx, { ...t, credit: { ...t.credit, energyCommunity: ec, domesticContent: dc }, transferPrice: p ?? t.transferPrice });
    if (r) out.push({ capexPct: cp, price: p, energyCommunity: ec, domesticContent: dc, npv: r.npv, irr: r.irr });
  }
  return out;
}
