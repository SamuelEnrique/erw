// Session 179: the finance of "What a battery earns" (/cost-of-power/battery), scenarios A and B. Pure arithmetic, no
// React and no imports: Node runs this file as it is (scripts/test-battery-finance.mjs), and tests/test_session179.py
// holds a Python mirror of every function to 1e-6. Every formula is stated in docs/methods/battery_earns_algorithm.md,
// section 11.1. Everything here is per kW of rated power; the page scales by the reader's size.
//
// Ten assumptions. Eight are arithmetic after the model: capital cost, debt share, interest rate, term, fixed O&M,
// degradation, project life, hurdle rate. Two are inside the model's daily optimization and cannot be recomputed here:
// round-trip efficiency and cycles a day. For those the page offers only the steps the model itself was run at
// (data/battery_scenario_steps.json, warehouse/derived/battery_scenario_steps.py) and interpolates nothing.
//
// Session 208 (the owner's rulings of 12 October 2026): two more, a contract. The share of the battery's power under
// contract and the contract's price, USD per kW-month, both 0 by default, so the default scenario is fully merchant and
// every figure at a share of 0 is what it was. A contracted share is paid the contract price every month of the debt's
// years and earns nothing from the market; the rest earns what the market paid. After the debt's years the whole
// battery is merchant (the tail). The standalone contract panel the page held until this session (Contract.tsx) is
// gone: the contract is a scenario's assumption, in the address like the others.

export type Key = "capex" | "share" | "rate" | "term" | "fom" | "rte" | "cycles" | "deg" | "life" | "hurdle" | "tax" | "itc" | "method" | "fade" | "aug" | "augcost" | "stress" | "cshare" | "cprice";
export type Assumptions = Record<Key, number>;
/** The nineteen, in the order the page lists them: the ten of session 179, then (chain 795, 29 November 2026) the federal
 * income tax rate, 21 by default, then (session 297) the investment tax
 * credit, the degradation method with its fade, augmentation and augmentation cost, the stress repeats, then the
 * contract (session 208). An older set of assumptions without the six of session 297 is read at their defaults, which
 * move nothing. */
export const KEYS: Key[] = ["capex", "share", "rate", "term", "fom", "rte", "cycles", "deg", "life", "hurdle", "tax", "itc", "method", "fade", "aug", "augcost", "stress", "cshare", "cprice"];
/** The assumptions that take one of a few values: the degradation method (0 the revenue cut, 1 capacity fade with
 * augmentation) and the augmentation period (0 none, or every 3, 5, 7 or 10 years). */
export const OPTIONS: Partial<Record<Key, number[]>> = { method: [0, 1], aug: [0, 3, 5, 7, 10] };
export const METHOD_WORDS: Record<number, string> = { 0: "revenue cut", 1: "capacity fade with augmentation" };
export const AUG_WORDS = (v: number) => (v === 0 ? "none" : `every ${v} years`);

export type Spec = {
  key: Key; letter: string; label: string; unit: string; min: number; max: number; whole: boolean;
  /** the step of the sensitivity chart, in the assumption's own unit, and how the chart states it */
  swing: number; swingWords: string;
  /** how the differing value reads in a column header, and in the last row ("B: <words(b)> against <plain(a)>") */
  short: (v: number) => string; words: (v: number) => string; plain: (v: number) => string;
  /** the source of the default, as the page prints it */
  source: string;
  /** what the default's hover says, when it has one */
  hover?: string;
};
const n = (v: number) => v.toLocaleString("en-US", { maximumFractionDigits: 2 });
export const LAZARD = "Lazard, Levelized Cost of Energy+, June 2025";
/** Session 208, the owner's ruling of 12 October 2026: the hurdle rate's default is Lazard's cost of equity, 12
 * percent, as Lazard's June 2025 report states its financing: "60% debt at an 8% interest rate and 40% equity at a 12%
 * cost" for generation, and for storage "20% debt at an 8% interest rate and 80% equity at a 12% cost" (read 11 October
 * 2026; docs/methods/battery_earns_algorithm.md, "Cross-checks"). The NPV here is to equity, after the debt payments, so
 * the rate that discounts it is equity's. From session 196 to 207 it was the weighted cost, 0.6 x 8 + 0.4 x 12 = 9.6;
 * before that 8, equal to the interest rate, with no source. The datacenter page keeps 9.6 (the same ruling). */
export const HURDLE = 12;
/** Session 208, the same ruling: the debt share's default is Lazard's storage capital structure, 20 percent, not the
 * 60 percent of its generation cases that the page carried from session 67 to 207. */
export const SHARE = 20;
/** Session 196, the same ruling: the degradation default is a cited one. Lazard's storage cases (LCOS v10.0, "Energy
 * Storage Use Cases, Illustrative Operational Parameters") give "Battery Degradation (per annum)" of 2.6% for the
 * utility-scale standalone battery of 100 MW, at 2 and at 4 hours. Until then it was 0, with no source. */
export const DEG = 2.6;
export const SPECS: Record<Key, Spec> = {
  capex: { key: "capex", letter: "c", label: "Capital cost", unit: "USD per kW", min: 0, max: 10000, whole: false, swing: 100, swingWords: "USD 100 per kW",
    short: (v) => `capex ${n(v)} USD/kW`, words: (v) => `capex USD ${n(v)} per kW`, plain: n, source: `${LAZARD} (LCOS v10.0)` },
  share: { key: "share", letter: "s", label: "Debt share", unit: "percent of capital cost", min: 0, max: 100, whole: false, swing: 10, swingWords: "10 points",
    short: (v) => `debt share ${n(v)}%`, words: (v) => `debt share ${n(v)} percent`, plain: n, source: `${LAZARD}, the storage cases: "20% debt at an 8% interest rate and 80% equity at a 12% cost"` },
  rate: { key: "rate", letter: "r", label: "Interest rate", unit: "percent a year", min: 0, max: 30, whole: false, swing: 1, swingWords: "1 point",
    short: (v) => `interest ${n(v)}%`, words: (v) => `interest rate ${n(v)} percent`, plain: n, source: `${LAZARD}, the storage cases: 20% debt at an 8% interest rate` },
  term: { key: "term", letter: "t", label: "Term of the debt", unit: "years", min: 1, max: 40, whole: true, swing: 5, swingWords: "5 years",
    short: (v) => `term ${n(v)} years`, words: (v) => `term ${n(v)} years`, plain: n, source: `${LAZARD}: economic life sets the debt amortization schedule, 20 years for storage` },
  fom: { key: "fom", letter: "f", label: "Fixed O&M", unit: "USD per kW a year", min: 0, max: 500, whole: false, swing: 5, swingWords: "USD 5 per kW a year",
    short: (v) => `fixed O&M ${n(v)} USD/kW-yr`, words: (v) => `fixed O&M USD ${n(v)} per kW a year`, plain: n, source: `${LAZARD} (LCOS v10.0)` },
  rte: { key: "rte", letter: "e", label: "Round-trip efficiency", unit: "percent", min: 0, max: 100, whole: false, swing: 3, swingWords: "one step, 3 points",
    short: (v) => `efficiency ${n(v)}%`, words: (v) => `round-trip efficiency ${n(v)} percent`, plain: n, source: `${LAZARD} (LCOS v10.0): 86 to 92 percent for utility-scale storage; the model runs at the low end` },
  cycles: { key: "cycles", letter: "y", label: "Cycles a day, at most", unit: "full cycles", min: 0, max: 10, whole: false, swing: 0.5, swingWords: "one step, 0.5 cycles",
    short: (v) => `${n(v)} ${v === 1 ? "cycle" : "cycles"} a day`, words: (v) => `cycles a day ${n(v)}`, plain: n, source: "The model's rule: at most one full cycle a day. The other steps are the reader's, not a source's. The degradation below does not follow the cycles" },
  deg: { key: "deg", letter: "d", label: "Degradation", unit: "percent a year", min: 0, max: 20, whole: false, swing: 1, swingWords: "1 point",
    short: (v) => `degradation ${n(v)}% a year`, words: (v) => `degradation ${n(v)} percent a year`, plain: n, source: `${LAZARD} (LCOS v10.0): battery degradation of 2.6 percent a year in its utility-scale cases of 2 and 4 hours. The model itself has no capacity fade: here the rate is a yearly cut to revenue`,
    hover: "The other case, measured: Lazard's 2.6 percent is a loss of energy held, not of power, and a third of the revenue is reserves paid on power. The model run again on every day of the default battery's twelve months (October 2025 to September 2026) with 1 MW kept and the energy fading 2.6 percent a year earns 98.91 percent of its first year in year 2, 90.26 in year 10 and 79.34 in year 20, about 1.1 percent a year; this field's cut keeps 97.40, 78.89 and 60.62. At 1.1 percent a year the default battery's NPV is USD -658.47 per kW against -704.23, both before tax." },
  life: { key: "life", letter: "l", label: "Project life", unit: "years", min: 1, max: 40, whole: true, swing: 5, swingWords: "5 years",
    short: (v) => `life ${n(v)} years`, words: (v) => `project life ${n(v)} years`, plain: n, source: `${LAZARD}: 20 years for storage` },
  hurdle: { key: "hurdle", letter: "h", label: "Hurdle rate", unit: "percent a year", min: 0, max: 40, whole: false, swing: 1, swingWords: "1 point",
    short: (v) => `hurdle ${n(v)}%`, words: (v) => `hurdle rate ${n(v)} percent`, plain: n, source: `${LAZARD}: "80% equity at a 12% cost" in its storage cases. The default is that cost of equity, ${HURDLE} percent: the NPV is to equity, after the debt payments` },
  // chain 795 (29 November 2026): the federal income tax, the nineteenth assumption
  tax: { key: "tax", letter: "w", label: "Federal income tax rate", unit: "percent of taxable income", min: 0, max: 60, whole: false, swing: 5, swingWords: "5 points",
    short: (v) => `tax ${n(v)}%`, words: (v) => `federal income tax ${n(v)} percent`, plain: n, source: "The federal corporate rate, 21 percent of taxable income (Internal Revenue Code section 11)",
    hover: "21 percent is the federal statute alone: no state income tax. Lazard's own after-tax figure for 60 percent debt at 8 percent and 40 percent equity at 12 percent, 7.7 percent (Levelized Cost of Energy+, June 2025, pages 9 and 12), implies a combined rate of about 40 percent. The tax is on income less fixed O&M, augmentation, the debt's interest and depreciation; depreciation is the 5-year table, half-year convention (IRS Publication 946, table A-1), on the capital cost less half the investment tax credit (section 50(c)). A year's loss is used as it arises (a negative tax). Property acquired after 19 January 2025 may be written off whole in the first year. This page does not. Bonus depreciation, and which plants the law since 2025 still counts as five-year property, are not read. At 0 every figure is the one before tax." },
  // session 297 (the owner's chain prompt of 19 October 2026, items 1, 2 and 4): the credit, the fade method and the stress repeats
  itc: { key: "itc", letter: "i", label: "Investment tax credit", unit: "percent of capital cost", min: 0, max: 70, whole: false, swing: 10, swingWords: "10 points",
    short: (v) => `tax credit ${n(v)}%`, words: (v) => `investment tax credit ${n(v)} percent`, plain: n, source: "No credit by default. The federal investment tax credit for energy storage (the IRS's credit under Internal Revenue Code section 48E, 30 percent for a qualifying project before bonuses) is taken here at year 0 against the equity paid in, and half of it comes off the capital cost that is depreciated; confirm the credit, its rate and the project's eligibility before use" },
  method: { key: "method", letter: "o", label: "Degradation method", unit: "revenue cut, or capacity fade", min: 0, max: 1, whole: true, swing: 0, swingWords: "no step",
    short: (v) => METHOD_WORDS[v] ?? n(v), words: (v) => `degradation method ${METHOD_WORDS[v] ?? n(v)}`, plain: (v) => METHOD_WORDS[v] ?? n(v), source: "The page's own method, a yearly cut to revenue by the degradation rate above. The alternative: the battery's capacity fades by the rate below each year, revenue follows it, and augmentation restores it at the cost below" },
  fade: { key: "fade", letter: "g", label: "Capacity fade", unit: "percent a year", min: 0, max: 20, whole: false, swing: 1, swingWords: "1 point",
    short: (v) => `fade ${n(v)}% a year`, words: (v) => `capacity fade ${n(v)} percent a year`, plain: n, source: `${LAZARD} (LCOS v10.0): battery degradation of 2.6 percent a year in its utility-scale cases. NREL's Annual Technology Baseline 2025 states no rate of its own (degradation "a function of the usage rate"; its fixed O&M pays for augmentation). Used by the fade method only` },
  aug: { key: "aug", letter: "m", label: "Augmentation", unit: "none, or every N years", min: 0, max: 10, whole: true, swing: 0, swingWords: "one choice",
    short: (v) => `augmentation ${AUG_WORDS(v)}`, words: (v) => `augmentation ${AUG_WORDS(v)}`, plain: AUG_WORDS, source: "None by default: the capacity fades through the life. Or restored to the rated capacity every 3, 5, 7 or 10 years (not in the last year) at the cost below. Used by the fade method only" },
  augcost: { key: "augcost", letter: "k", label: "Augmentation cost", unit: "USD per kWh added", min: 0, max: 2000, whole: false, swing: 50, swingWords: "USD 50 per kWh",
    short: (v) => `augmentation USD ${n(v)}/kWh`, words: (v) => `augmentation cost USD ${n(v)} per kWh`, plain: n, source: "NREL, Annual Technology Baseline 2025: the energy component of a system's cost, USD 241 per kWh in 2024 dollars (Cole, Karmakar and Mann, NREL/TP-6A40-93281, June 2025, section 2.2). Used by the fade method only" },
  stress: { key: "stress", letter: "x", label: "Repeats of the peak stress event", unit: "over the life", min: 0, max: 40, whole: true, swing: 1, swingWords: "one repeat",
    short: (v) => `${n(v)} ${v === 1 ? "repeat" : "repeats"} of the peak event`, words: (v) => `repeats of the peak stress event ${n(v)}`, plain: n, source: "0 by default: the future repeats the last twelve months. Each repeat adds the grid's peak stress event's window revenue once, spread evenly over the life's years (the roadmap's \"what if Uri happened again\")" },
  cshare: { key: "cshare", letter: "n", label: "Contract share", unit: "percent of the battery's power", min: 0, max: 100, whole: false, swing: 10, swingWords: "10 points",
    short: (v) => `contract ${n(v)}%`, words: (v) => `contract share ${n(v)} percent`, plain: n, source: "No contract: the default is fully merchant. A contracted share is paid the contract price every month of the debt's years and earns nothing from the market. The sourced range draws no row for it (no published case); the sensitivity's percent step moves it" },
  cprice: { key: "cprice", letter: "p", label: "Contract price", unit: "USD per kW-month", min: 0, max: 100, whole: false, swing: 1, swingWords: "USD 1 per kW-month",
    short: (v) => `contract USD ${n(v)}/kW-month`, words: (v) => `contract price USD ${n(v)} per kW-month`, plain: n, source: "No contract: the default is fully merchant. The price is the reader's own term; no published price is held, so the sourced range draws no row for it and the sensitivity's percent step moves it" },
};
/** The model's own values of the two assumptions inside it, and the steps offered when no table of steps is held. */
export const MODEL = { rte: 86, cycles: 1 };
export type Steps = { rte: number[]; cycles: number[] };
export const ONLY_DEFAULT: Steps = { rte: [MODEL.rte], cycles: [MODEL.cycles] };

/** The defaults for a duration: its Lazard capital cost and fixed O&M (lib/batterystack.ts, COSTS), and the rest. */
export function defaultsOf(costs: { capex: number; fom: number }): Assumptions {
  // session 297: no credit, the revenue cut, Lazard's fade, no augmentation at the ATB's energy cost, no stress repeat
  return { capex: costs.capex, share: SHARE, rate: 8, term: 20, fom: costs.fom, rte: MODEL.rte, cycles: MODEL.cycles, deg: DEG, life: 20, hurdle: HURDLE, tax: TAX_RATE,
    itc: 0, method: 0, fade: DEG, aug: 0, augcost: 241, stress: 0, cshare: 0, cprice: 0 };
}

/** One value brought inside its bounds, or to the default when it cannot be read; the two stepped assumptions take the
 * default unless the value is one of the steps held. */
export function bound(key: Key, v: number, d: Assumptions, steps: Steps): number {
  if (!Number.isFinite(v)) return d[key];
  if (key === "rte" || key === "cycles") return steps[key].includes(v) ? v : d[key];
  if (OPTIONS[key]) return OPTIONS[key]!.includes(v) ? v : d[key];  // session 297: one of a few choices, else the default
  const s = SPECS[key];
  const x = Math.min(s.max, Math.max(s.min, v));
  return s.whole ? Math.round(x) : x;
}

export type View = "a" | "b";
export type Scenarios = { a: Assumptions; b: Assumptions; view: View };
/** Both scenarios from the address: <a or b><letter>, each defaulted and bounded; `v=b` puts B in view.
 * Session 195: scenario A sets the page's headline, and the two fields "Your battery" held until then are gone. Their
 * names still open the same headline in an older link, as old names of scenario A's own: `fom` is A's fixed O&M, and
 * `ds`, the annual debt payments in USD for `mw` megawatts, is the capital cost at which A's debt share, interest rate
 * and term give that payment. A's own parameter wins over an old name (`af` over `fom`, `ac` over `ds`). */
export function parseScenarios(q: Record<string, string | undefined>, d: Assumptions, steps: Steps, mw = 0): Scenarios {
  const given = (name: string) => q[name] !== undefined && q[name] !== "";
  const one = (p: View): Assumptions => {
    const out = { ...d };
    for (const k of KEYS) {
      const raw = q[p + SPECS[k].letter];
      if (raw !== undefined && raw !== "") out[k] = bound(k, Number(raw), d, steps);
    }
    return out;
  };
  const a = one("a");
  if (!given("af") && given("fom")) a.fom = bound("fom", Number(q.fom), d, steps);
  if (!given("ac") && given("ds") && mw > 0) {
    const ds = Math.round(Number(q.ds)), per = 1000 * (a.share / 100) * crf(a.rate / 100, debtYears(a)) * mw;
    if (Number.isFinite(ds) && ds >= 0 && per > 0 && debtUsd(a, mw) !== ds) a.capex = bound("capex", ds / per, d, steps);
  }
  return { a, b: one("b"), view: q.v === "b" ? "b" : "a" };
}
/** The two names "Your battery" held until session 195: read once as scenario A's, then dropped from the address. */
export const isOldParam = (name: string) => name === "fom" || name === "ds";
/** Session 263: one sentence for each scenario value in the address that `bound` changed, so that a value outside a
 * field's bounds is not replaced in silence: brought to the nearer bound, or, for the two assumptions inside the model,
 * to the default when the value is not a step the model was run at. Empty when every value was read as given. */
export function scenarioNotes(q: Record<string, string | undefined>, d: Assumptions, steps: Steps): string[] {
  const out: string[] = [];
  for (const p of ["a", "b"] as View[]) for (const k of KEYS) {
    const raw = q[p + SPECS[k].letter];
    if (raw === undefined || raw === "") continue;
    const v = Number(raw), b = bound(k, v, d, steps), s = SPECS[k], who = `${s.label}, scenario ${p.toUpperCase()}`;
    if (b === v) continue;
    if (!Number.isFinite(v)) out.push(`${who}: the value asked for is not a number, so the default ${s.plain(b)} is used.`);
    else if (k === "rte" || k === "cycles") out.push(`${who}: ${n(v)} is not a step the model was run at, so ${n(b)} is used.`);
    else if (OPTIONS[k]) out.push(`${who}: ${n(v)} is not one of the choices (${OPTIONS[k]!.map((o) => s.plain(o)).join(", ")}), so ${s.plain(b)} is used.`);
    else if (v >= s.min && v <= s.max) out.push(`${who}: ${n(v)} is not a whole number of ${s.unit}, so ${n(b)} is used.`);
    else out.push(`${who}: ${n(v)} is outside the field's bounds, ${n(s.min)} to ${n(s.max)} ${s.unit}, so ${n(b)} is used.`);
  }
  return out;
}
/** The words under a field when the value typed in it was brought inside its bounds (session 263). */
export function clampWords(key: Key, typed: number, used: number): string {
  const s = SPECS[key];
  return typed >= s.min && typed <= s.max ? `${n(typed)} was typed: the field takes whole ${s.unit}, so ${n(used)} is used.`
    : `${n(typed)} was typed: the field runs from ${n(s.min)} to ${n(s.max)}, so ${n(used)} is used.`;
}
/** The address parameters of both scenarios: only what differs from the defaults, so no parameter means the defaults. */
export function scenarioQuery(s: Scenarios, d: Assumptions): [string, string][] {
  const out: [string, string][] = [];
  for (const p of ["a", "b"] as View[]) for (const k of KEYS) if (s[p][k] !== d[k]) out.push([p + SPECS[k].letter, String(s[p][k])]);
  if (s.view === "b") out.push(["v", "b"]);
  return out;
}
/** Whether a parameter name is one of the scenarios' (so that the page's other links can carry or drop it). */
export const isScenarioParam = (name: string) => name === "v" || /^[ab][csrtfeydlhiogmkxnpw]$/.test(name);  // session 297: i, o, g, m, k, x; chain 795: w
/** The scenarios' parameters of a query string, to append to another link of the page. A change of duration drops the
 * capital cost and the fixed O&M (their defaults scale with the duration), as the page drops its own typed costs. */
export function carry(search: string, sameDuration: boolean): string {
  const out: string[] = [];
  for (const [k, v] of new URLSearchParams(search)) {
    if (!isScenarioParam(k)) continue;
    if (!sameDuration && /^[ab][cf]$/.test(k)) continue;
    out.push(`${k}=${encodeURIComponent(v)}`);
  }
  return out.length ? `&${out.join("&")}` : "";
}
/** The assumptions that differ between A and B, in the page's order. */
export const differing = (a: Assumptions, b: Assumptions): Key[] => KEYS.filter((k) => a[k] !== b[k]);
/** The last row, in words: "B: capex USD 1,100 per kW against 1,300; hurdle rate 8 percent against 10." */
export function differenceWords(a: Assumptions, b: Assumptions): string {
  const ks = differing(a, b);
  if (!ks.length) return "A and B hold the same assumptions.";
  return `B: ${ks.map((k) => `${SPECS[k].words(b[k])} against ${SPECS[k].plain(a[k])}`).join("; ")}.`;
}

// ---------------------------------------------------------------------------------------------------------------------
// The arithmetic. Rates and shares are in percent, as the reader types them. USD per kW of rated power.

/** The level annual payment per dollar borrowed at `rate` (a fraction) over `years`; at a rate of zero, 1 / years. */
export const crf = (rate: number, years: number) => (rate === 0 ? 1 / years : rate / (1 - (1 + rate) ** -years));
/** The years the debt is repaid over: its term, cut to the project life when the term is longer. */
export const debtYears = (a: Assumptions) => Math.min(a.term, a.life);
/** Annual debt payments, USD per kW: the capital cost times the debt share, level over the debt's years. */
export const debtService = (a: Assumptions) => a.capex * (a.share / 100) * crf(a.rate / 100, debtYears(a));
/** Annual debt payments in whole USD for `mw` megawatts: what the page's headline coverage divides by, and what its
 * check keys carry. The order of the multiplication is the page's own (lib/batterystack.ts, debtPerMw, times the
 * megawatts), so the defaults give the figure the page showed before session 195 to the last dollar. */
export const debtUsd = (a: Assumptions, mw: number) => Math.round(a.capex * 1000 * (a.share / 100) * crf(a.rate / 100, debtYears(a)) * mw);
/** Market revenue in year t (1 is the first), USD per kW: the last twelve months' revenue, falling by the degradation
 * rate each year after the first. */
export const revenueInYear = (a: Assumptions, revKw: number, t: number, ctx: Ctx = {}) => {
  // session 297: the fade method: the capacity fades by the rate each year since the last restoration (every `aug`
  // years, or never), and revenue follows the capacity; the stress repeats add the peak event's revenue, spread evenly
  const add = ((a.stress ?? 0) * (ctx.peak ?? 0)) / a.life;
  if ((a.method ?? 0) === 1) {
    const k = (a.aug ?? 0) > 0 ? (t - 1) % a.aug : t - 1;
    return revKw * (1 - (a.fade ?? 0) / 100) ** k + add;
  }
  return revKw * (1 - a.deg / 100) ** (t - 1) + add;
};
/** Session 297: what a year's figures need beyond the assumptions: the grid's peak stress event's window revenue,
 * USD per kW (each repeat adds it once, spread evenly over the life's years), and the battery's hours (the
 * augmentation cost is per kWh added, and the library is per kW). Both 0 when absent, which moves nothing.
 * `capacity` (chain 1010, item BAT-07): an income called capacity, USD per kW a year, 0 when absent. */
export type Ctx = { peak?: number; hours?: number; capacity?: number };
/** Chain 1010, item BAT-07: the income called capacity, USD per kW of the battery a year: 0 by default, so every
 * figure of the page is what it was. Where it is given it is added to each year's income, the same in every year of
 * the life (no degradation, no price path), beside the contract and the market, and is taxed as they are. The page
 * gives it only to say what NPV would be with a capacity payment it does not hold (California's resource adequacy). */
export const capacityYear = (ctx: Ctx = {}) => ctx.capacity ?? 0;
/** The hours a capacity product is counted over here: four, California's resource adequacy as the owner's list of
 * chain 1010 states it ("the 0.927 MW it can hold for four hours"). */
export const RA_HOURS = 4;
/** The power a full battery of `dur` hours can hold for `hours` hours, MW per MW of rated power: min(1, dur x eta /
 * hours), eta the one-way efficiency (the square root of the round trip, `rte` percent), the cap section 3.3 of the
 * method note puts on a product. 0.927 for 4 hours at 86 percent. */
export const heldMw = (rte: number, dur: number, hours = RA_HOURS) => Math.min(1, (dur * Math.sqrt(rte / 100)) / hours);
/** A capacity price in USD per kW-month, as income in USD per kW of the battery a year: twelve months on the power it
 * can hold. */
export const capacityAt = (usdPerKwMonth: number, rte: number, dur: number, hours = RA_HOURS) => usdPerKwMonth * 12 * heldMw(rte, dur, hours);
/** Session 297: the augmentation paid in year t, USD per kW: under the fade method, every `aug` years but the last,
 * the capacity lost since the last restoration, times the hours, times the cost per kWh; 0 otherwise. */
export const augmentationCost = (a: Assumptions, t: number, ctx: Ctx = {}) =>
  (a.method ?? 0) === 1 && (a.aug ?? 0) > 0 && t % a.aug === 0 && t < a.life ? (1 - (1 - (a.fade ?? 0) / 100) ** a.aug) * (ctx.hours ?? 0) * (a.augcost ?? 0) : 0;
/** Session 208: the contract's income a year, USD per kW of the whole battery: the contracted share at the contract
 * price, twelve months. 0 with no contract. */
export const contractYear = (a: Assumptions) => ((a.cshare ?? 0) / 100) * (a.cprice ?? 0) * 12;
/** The uncontracted share of the battery, a fraction: 1 with no contract (an older set of assumptions, without the two keys, is read as one). */
export const merchantShare = (a: Assumptions) => 1 - (a.cshare ?? 0) / 100;
/** Income in year t, USD per kW: for the debt's years the contract plus the uncontracted share of the market revenue;
 * after them the whole battery in the market. At a contract share of 0 this is the market revenue in every year.
 * Chain 1010, item BAT-07: plus the income called capacity, 0 unless the context gives one. */
export const incomeInYear = (a: Assumptions, revKw: number, t: number, ctx: Ctx = {}) =>
  capacityYear(ctx) + (t <= debtYears(a) ? contractYear(a) + merchantShare(a) * revenueInYear(a, revKw, t, ctx) : revenueInYear(a, revKw, t, ctx));
/** Session 11408, decided by chain 795 on 29 November 2026 (the battery audit's finding 8,
 * docs/reviews/battery-model-audit-2026-11-20.md): federal income tax at the scenario's rate (21 percent by default,
 * Internal Revenue Code section 11), on income less fixed O&M, augmentation, the debt's interest and depreciation;
 * depreciation by the 5-year MACRS table with the half-year convention (IRS Publication 946, table A-1), on a basis cut
 * by half the investment tax credit (section 50(c)). A year's loss is used as it arises (a negative tax). The 12 percent
 * hurdle is a cost of equity, a return after tax, so the flows it discounts are after tax. An older set of assumptions
 * without the key is read as no tax, and at a rate of 0 every figure is the one before tax, to the last digit. */
export const TAX_RATE = 21;
export const MACRS5 = [0.2, 0.32, 0.192, 0.1152, 0.1152, 0.0576];
/** The debt's interest in year t, USD per kW: the level loan's opening balance that year times the rate; 0 after the
 * debt's years. */
export function interestInYear(a: Assumptions, t: number): number {
  const dy = debtYears(a), r = a.rate / 100, ds = debtService(a);
  if (t > dy) return 0;
  let bal = a.capex * (a.share / 100);
  for (let k = 1; k < t; k++) bal -= ds - bal * r;
  return bal * r;
}
/** Depreciation in year t, USD per kW: the basis (the capital cost less half the credit) times the MACRS share. */
export const depreciationInYear = (a: Assumptions, t: number) => (t >= 1 && t <= MACRS5.length ? a.capex * (1 - (a.itc ?? 0) / 200) * MACRS5[t - 1] : 0);
/** The federal income tax in year t, USD per kW (negative in a year of loss, used as it arises); 0 at a rate of 0. */
export const taxInYear = (a: Assumptions, revKw: number, t: number, ctx: Ctx = {}) =>
  (a.tax ?? 0) === 0 ? 0 : (a.tax / 100) * (incomeInYear(a, revKw, t, ctx) - a.fom - augmentationCost(a, t, ctx) - interestInYear(a, t) - depreciationInYear(a, t));
/** The cash flows to equity, USD per kW, years 0 to the project life: the equity paid in at year 0 (session 297: less
 * the investment tax credit, a share of the capital cost taken at year 0), then each year's income less fixed O&M less
 * the debt payment while the debt lasts, less the augmentation paid that year (session 297, the fade method), less the
 * year's federal income tax (chain 795, taxInYear). */
export function flows(a: Assumptions, revKw: number, ctx: Ctx = {}): number[] {
  const ds = debtService(a), dy = debtYears(a);
  const out = [-a.capex * (1 - a.share / 100) + a.capex * ((a.itc ?? 0) / 100)];
  for (let t = 1; t <= a.life; t++) out.push(incomeInYear(a, revKw, t, ctx) - a.fom - (t <= dy ? ds : 0) - augmentationCost(a, t, ctx) - taxInYear(a, revKw, t, ctx));
  return out;
}
/** Net present value of yearly cash flows at `ratePct` percent: the sum of flow t over (1 + rate)^t. */
export function npv(ratePct: number, fl: number[]): number {
  const r = ratePct / 100;
  let s = 0;
  for (let t = 0; t < fl.length; t++) s += fl[t] / (1 + r) ** t;
  return s;
}
export const IRR_LOW = -99, IRR_HIGH = 1000;   // the bracket, percent a year
/** The internal rate of return, percent a year, by bisection between -99 and 1,000 percent. Null when the net present
 * value has the same sign at both ends of the bracket (no one rate sets the value to zero: for example when no year's
 * cash flow is positive, or, chain 795, when the last year's flow after tax is negative and two rates do). Where the flows change sign more than once there can be several such rates; this returns the
 * one the bisection reaches. */
export function irr(fl: number[]): number | null {
  let lo = IRR_LOW, hi = IRR_HIGH;
  let flo = npv(lo, fl);
  const fhi = npv(hi, fl);
  if (!Number.isFinite(flo) || !Number.isFinite(fhi)) return null;
  if (flo === 0) return lo;
  if (fhi === 0) return hi;
  if (flo > 0 === fhi > 0) return null;
  for (let i = 0; i < 200 && hi - lo > 1e-10; i++) {
    const mid = (lo + hi) / 2, fm = npv(mid, fl);
    if (fm === 0) return mid;
    if (fm > 0 === flo > 0) { lo = mid; flo = fm; } else hi = mid;
  }
  return (lo + hi) / 2;
}
/** Chain 820, session 15005 (the laptop's row FW4): every rate from -99 to 1,000 percent at which the NPV of `fl` is
 * zero, found on a grid of 2,000 steps (even in log(1 + rate)) and bisected in each step where the sign changes. */
export function irrRates(fl: number[]): number[] {
  const n = 2000, lo = Math.log(1 + IRR_LOW / 100), hi = Math.log(1 + IRR_HIGH / 100);
  const at = (i: number) => (Math.exp(lo + ((hi - lo) * i) / n) - 1) * 100;
  const pos = (f: number) => f >= 0;
  const out: number[] = [];
  let r0 = at(0), f0 = npv(r0, fl);
  for (let i = 1; i <= n; i++) {
    const r1 = at(i), f1 = npv(r1, fl);
    if (Number.isFinite(f0) && Number.isFinite(f1) && pos(f0) !== pos(f1)) {
      let a = r0, b = r1, fa = f0;
      for (let k = 0; k < 100 && b - a > 1e-9; k++) {
        const m = (a + b) / 2, fm = npv(m, fl);
        if (pos(fm) === pos(fa)) { a = m; fa = fm; } else b = m;
      }
      out.push((a + b) / 2);
    }
    r0 = r1; f0 = f1;
  }
  return out;
}
/** Why a scenario's IRR is what it is (FW4): "noequity" when no equity is paid in (year 0's flow is not negative), where
 * a rate of return to equity means nothing; "none" when no rate in the bracket sets the NPV to zero; "several" when more
 * than one does (the rates are given); "one" otherwise. */
export type IrrWhy = { kind: "one" | "none" | "several" | "noequity"; rates: number[] };
export function irrWhy(fl: number[]): IrrWhy {
  if (!(fl[0] < 0)) return { kind: "noequity", rates: [] };
  const rates = irrRates(fl);
  return { kind: rates.length === 0 ? "none" : rates.length > 1 ? "several" : "one", rates };
}
/** The words for an IRR that is not one rate, or null when it is (FW4). */
export function irrWords(w: IrrWhy, pct: (v: number) => string): string | null {
  if (w.kind === "noequity") return "no equity is paid in (the debt covers the whole capital cost), so there is no rate of return to equity";
  // FW22: the default scenario lands here (its last year pays out USD 1.10 per kW); the value stays "none", as before
  if (w.kind === "several") return `no single rate from -99 to 1,000 percent sets NPV to zero: ${w.rates.length} rates do (${w.rates.map(pct).join(" and ")} percent), so no one IRR stands for it`;
  if (w.kind === "none") return "no single rate from -99 to 1,000 percent sets NPV to zero";
  return null;
}
/** Debt coverage on a year's revenue: the contract plus the uncontracted share of the revenue, less fixed O&M, over
 * the debt payments (session 208; at a contract share of 0, revenue less fixed O&M over the debt payments, as before).
 * Null with no debt. */
export function coverage(a: Assumptions, revKw: number): number | null {
  const ds = debtService(a);
  return ds > 0 ? (contractYear(a) + merchantShare(a) * revKw - a.fom) / ds : null;
}
export const TARGET = 1.25;
/** The breakeven toll, USD per kW-month: the price of a toll on the whole battery at which twelve months of it, less
 * fixed O&M, over the debt payments, is `target`. Solving (12 x toll - fom) / debt = target. Null with no debt. */
export function breakevenToll(a: Assumptions, target = TARGET): number | null {
  const ds = debtService(a);
  return ds > 0 ? (target * ds + a.fom) / 12 : null;
}
/** The merchant tail: the years of the project life after the debt's years (the toll is taken to run as long as the
 * debt), and the present value at the hurdle rate, at year 0, of those years' revenue less fixed O&M (chain 795: and less
 * their federal income tax, as the flows). */
export function merchantTail(a: Assumptions, revKw: number, ctx: Ctx = {}): { years: number; from: number; to: number; pv: number } {
  const dy = debtYears(a);
  let pv = 0;
  // chain 1010, BAT-07: the income called capacity (0 unless given) is in these years' income as in the flows
  for (let t = dy + 1; t <= a.life; t++) pv += (capacityYear(ctx) + revenueInYear(a, revKw, t, ctx) - a.fom - augmentationCost(a, t, ctx) - taxInYear(a, revKw, t, ctx)) / (1 + a.hurdle / 100) ** t;
  return { years: Math.max(0, a.life - dy), from: dy + 1, to: a.life, pv };
}

export type Result = { debt: number; coverage: number | null; npv: number; irr: number | null; irrWhy: IrrWhy; toll: number | null; tail: ReturnType<typeof merchantTail> };
/** Everything a scenario's column shows that depends on its finance, from the last twelve months' revenue per kW. */
export function resultOf(a: Assumptions, revKw: number, ctx: Ctx = {}): Result {
  const fl = flows(a, revKw, ctx);
  // FW4: why the IRR is what it is; irr stays the bisection's number (the generator tab's library is held to it), and
  // the page shows no rate where irrWhy says no equity is paid in (a debt share of 100 printed 100.6 percent)
  return { debt: debtService(a), coverage: coverage(a, revKw), npv: npv(a.hurdle, fl), irr: irr(fl), irrWhy: irrWhy(fl), toll: breakevenToll(a), tail: merchantTail(a, revKw, ctx) };
}

/** The assumptions the sensitivity draws for a scenario: the contract's two only with a contract (session 211);
 * session 297: the credit's row only with a credit, the stress row only with a repeat, the fade's three only under
 * the fade method, and the method itself never; chain 795: the tax rate's row only with a tax. At the defaults the ten
 * rows of session 208 and the tax rate's. */
export const sensitivityKeys = (a: Assumptions): Key[] => KEYS
  .filter((k) => !(k === "cshare" || k === "cprice") || (a.cshare ?? 0) > 0)
  .filter((k) => k !== "method" && (k !== "tax" || (a.tax ?? 0) > 0) && (k !== "itc" || (a.itc ?? 0) > 0) && (k !== "stress" || (a.stress ?? 0) > 0) && (!["fade", "aug", "augcost"].includes(k) || (a.method ?? 0) === 1));
/** Chain 1010, item GEN-10 (as lib/seller/finance.ts holds it for the generator): the one row of the chart that is not
 * a step of an assumption. It prices the scenario on the lowest and on the highest of the last three whole calendar
 * years the page holds, each year's own revenue per kW at the model's efficiency and cycle limit, and holds every
 * assumption. */
export const REVENUE_KEY = "revenue";
export const REVENUE_LABEL = "Revenue, lowest to highest of the last three whole years";
/** One whole calendar year the page holds and its revenue, USD per kW. */
export type YearRevenue = { y: string; kw: number };
/** The lowest and the highest of the last three whole years. Null unless exactly three years are given, each with a
 * number: the row is then not drawn. A tie keeps the older year. */
export function lowHigh(years: YearRevenue[] | null | undefined): { low: YearRevenue; high: YearRevenue } | null {
  if (!years || years.length !== 3 || years.some((v) => !Number.isFinite(v.kw))) return null;
  const s = [...years].sort((x, y) => x.kw - y.kw || x.y.localeCompare(y.y));
  return { low: s[0], high: s[2] };
}
/** `year` (chain 1010, GEN-10): the calendar year a side of the revenue row is priced on; absent on every other row. */
export type Side = { value: number; npv: number; year?: string };
export type Bar = { key: Key | typeof REVENUE_KEY; label: string; step: string; base: number; down: Side | null; up: Side | null; size: number };
/** The sensitivity of the net present value: each assumption moved by its stated step down and up, the others held
 * (the contract's two rows only when the scenario holds a contract, session 211).
 * `revOf` gives the last twelve months' revenue per kW at an efficiency and a cycle limit, or null when that step is
 * not held. A side is null when the moved value leaves the assumption's bounds or its step is not held. Sorted by the
 * larger of the two moves, largest first; ties keep the page's order. */
export function sensitivity(a: Assumptions, revOf: (rte: number, cycles: number) => number | null, steps: Steps): Bar[] {
  const at = (x: Assumptions): number | null => {
    const rev = revOf(x.rte, x.cycles);
    return rev === null ? null : npv(x.hurdle, flows(x, rev));
  };
  const base = at(a);
  if (base === null) return [];
  // session 211 (the owner's ruling of 12 October 2026): the contract's share and price are rows only when the
  // scenario holds a contract (a share above 0); at the default, fully merchant, the chart draws the ten others
  const keys = sensitivityKeys(a);
  const bars = keys.map((k): Bar => {
    const s = SPECS[k];
    const side = (dir: -1 | 1): Side | null => {
      let v: number;
      if (k === "rte" || k === "cycles") {
        const i = steps[k].indexOf(a[k]) + dir;
        if (steps[k].indexOf(a[k]) < 0 || i < 0 || i >= steps[k].length) return null;
        v = steps[k][i];
      } else {
        v = Math.round((a[k] + dir * s.swing) * 1e6) / 1e6;
        if (v < s.min || v > s.max) return null;
      }
      const y = at({ ...a, [k]: v });
      return y === null ? null : { value: v, npv: y };
    };
    const down = side(-1), up = side(1);
    return { key: k, label: s.label, step: s.swingWords, base, down, up, size: Math.max(down ? Math.abs(down.npv - base) : 0, up ? Math.abs(up.npv - base) : 0) };
  });
  return bars.map((b, i) => ({ b, i })).sort((x, y) => y.b.size - x.b.size || x.i - y.i).map((x) => x.b);
}

// ---------------------------------------------------------------------------------------------------------------------
// The steps of efficiency and of the cycle limit: the model's own runs (data/battery_scenario_steps.json).

export type StepCase = { first: string; last: string; months: string[]; days: number[]; table: number[]; cells: Record<string, number[]> };
export type StepFile = { built: string; rte_steps: number[]; cycle_steps: number[]; tolerance_usd_per_mw: number; cases: Record<string, StepCase> };
export type LiveMonth = { m: string; held: boolean; total: number | null; daysHeld: number };
export const cellKey = (rte: number, cycles: number) => `${rte}|${cycles}`;
export type StepState = { ok: true } | { ok: false; why: "none" | "months" | "revised"; fileLast: string | null; liveLast: string | null };
/** Whether the file of steps still describes the live table over the months the page needs (the held months of its
 * 36-month window): every one is in the file, with the same count of solved days and, in the default cell, the same
 * total to within the tolerance. When not, the page offers the default step alone and says why: it never shows a step
 * computed from months the live table has since moved past or revised. */
export function stepState(c: StepCase | null | undefined, live: LiveMonth[], need: string[], tol = 0.005): StepState {
  const liveLast = need.length ? need[need.length - 1] : null;
  if (!c) return { ok: false, why: "none", fileLast: null, liveLast };
  const at = new Map(c.months.map((m, i) => [m, i]));
  const by = new Map(live.map((r) => [r.m, r]));
  for (const m of need) if (!at.has(m)) return { ok: false, why: "months", fileLast: c.last, liveLast };
  const base = c.cells[cellKey(MODEL.rte, MODEL.cycles)];
  for (const m of need) {
    const i = at.get(m)!, r = by.get(m);
    if (!r || r.total === null || !base || r.daysHeld !== c.days[i] || Math.abs(r.total - base[i]) > tol) return { ok: false, why: "revised", fileLast: c.last, liveLast };
  }
  return { ok: true };
}
/** The steps the controls offer: the file's when it still describes the live table, else the default alone. */
export const stepsOffered = (f: Pick<StepFile, "rte_steps" | "cycle_steps">, s: StepState): Steps => (s.ok ? { rte: f.rte_steps, cycles: f.cycle_steps } : ONLY_DEFAULT);
/** A cell's monthly totals, USD per MW, by month; null when the cell is not held. */
export function cellTotals(c: StepCase | null | undefined, rte: number, cycles: number): Map<string, number> | null {
  const v = c?.cells[cellKey(rte, cycles)];
  return c && v ? new Map(c.months.map((m, i) => [m, v[i]])) : null;
}

// ---------------------------------------------------------------------------------------------------------------------
// Session 296 (the owner's rulings of 15 October 2026, the battery page's pass 1): more of what one scenario shows
// (the payback year, NPV per dollar of equity, the years of the project for the charts) and two ways to move it
// (the sensitivity in a sourced range or by a percent step, measured in NPV or IRR). Nothing above this line changed:
// every figure the page showed before is computed as it was.

/** NREL, Annual Technology Baseline 2025, utility-scale battery storage, as its cost report states it: Cole, Karmakar
 * and Mann, "Cost Projections for Utility-Scale Battery Storage: 2025 Update", NREL/TP-6A40-93281, June 2025, section
 * 2.2 (read 19 October 2026). The 2024 cost of a system is `energy x duration + power` (2024 dollars); fixed O&M is 4
 * percent of that cost a year and pays for augmentation, so the battery runs at its rating for its 15-year life; the
 * round-trip efficiency is 85 percent. The ATB holds no fade rate of its own ("a function of the usage rate"). */
export const ATB = {
  energy: 241, power: 372, fomShare: 0.04, rte: 85, life: 15,
  name: "NREL, Annual Technology Baseline 2025, utility-scale battery storage",
  report: "Cole, Karmakar and Mann, Cost Projections for Utility-Scale Battery Storage: 2025 Update, NREL/TP-6A40-93281, June 2025, section 2.2",
  url: "https://atb.nlr.gov/electricity/2025/utility-scale_battery_storage",
};
/** The ATB's capital cost for a duration, USD per kW (2024 dollars): 854 at 2 hours, 1,336 at 4, 2,300 at 8. */
export const atbCapex = (hours: number) => ATB.energy * hours + ATB.power;
/** The ATB's fixed O&M for a duration, USD per kW a year: 4 percent of its capital cost (92 at 8 hours). */
export const atbFom = (hours: number) => Math.round(ATB.fomShare * atbCapex(hours) * 100) / 100;

/** The equity paid in at year 0, USD per kW: the capital cost less the debt. */
export const equityIn = (a: Assumptions) => a.capex * (1 - a.share / 100);
/** The payback year: the first year in which the cash flows to equity, added up from year 0 without discounting, are
 * no longer negative (0 when nothing is paid in); null when they never are within the life. */
export function paybackYear(fl: number[]): number | null {
  let s = 0;
  for (let t = 0; t < fl.length; t++) {
    s += fl[t];
    if (s >= 0) return t;
  }
  return null;
}
/** NPV per dollar of equity paid in: the NPV over the equity; null when no equity is paid in. */
export const npvPerEquity = (a: Assumptions, v: number): number | null => (equityIn(a) > 0 ? v / equityIn(a) : null);

export type YearRow = { t: number; income: number; afterCosts: number; debt: number; tax: number; afterDebt: number; balance: number };
/** The years of a scenario, 1 to the life, USD per kW: the income (the contract and the market), the income less
 * fixed O&M, the debt payment, the federal income tax (chain 795; negative in a year of loss), what is left after both
 * (the cash flow to equity of that year, the one flows() holds), and the debt still owed at
 * the end of the year (level payments: each pays the year's interest and the rest repays). */
export function projection(a: Assumptions, revKw: number, ctx: Ctx = {}): YearRow[] {
  const ds = debtService(a), dy = debtYears(a), r = a.rate / 100;
  let balance = a.capex * (a.share / 100);
  const out: YearRow[] = [];
  for (let t = 1; t <= a.life; t++) {
    const income = incomeInYear(a, revKw, t, ctx);
    const costs = a.fom + augmentationCost(a, t, ctx);  // session 297: the augmentation paid that year counts as a cost
    const debt = t <= dy ? ds : 0, tax = taxInYear(a, revKw, t, ctx);
    balance = t <= dy ? Math.max(0, balance * (1 + r) - ds) : 0;
    out.push({ t, income, afterCosts: income - costs, debt, tax, afterDebt: income - costs - debt - tax, balance });
  }
  return out;
}

export type Measure = "npv" | "irr";
export type Range = { low: number; high: number; source: string };
export type Ranges = Partial<Record<Key, Range>>;
export type Mode = { kind: "range"; ranges: Ranges } | { kind: "pct"; pct: number };
export const PCT_DEFAULT = 10, PCT_MIN = 1, PCT_MAX = 100;
/** The held step nearest to a value (ties toward `dir`), at least one step away from `from` when the value is on the
 * other side of it; null when no step lies in that direction. */
function snapStep(steps: number[], v: number, from: number, dir: -1 | 1): number | null {
  const ahead = steps.filter((s) => (dir > 0 ? s > from : s < from));
  if (!ahead.length) return null;
  let best = ahead[0];
  for (const s of ahead) if (Math.abs(s - v) < Math.abs(best - v) || (Math.abs(s - v) === Math.abs(best - v) && (dir > 0 ? s > best : s < best))) best = s;
  return best;
}
/** The value an assumption moves to in a mode, down or up; null when it does not move that way (no published range,
 * a step not held, a value already at its bound). In the sourced range the two sides are the published low and high
 * case; by a percent step each side is the value times (1 minus or plus the percent), held inside the field's bounds,
 * and the two assumptions inside the model go to the nearest step the model was run at, within their limits. */
export function movedValue(k: Key, a: Assumptions, dir: -1 | 1, mode: Mode, steps: Steps): number | null {
  const s = SPECS[k];
  const stepped = k === "rte" || k === "cycles";
  // session 297: a choice (the method, the augmentation period) has no published range; by a percent step the
  // augmentation period goes to the next choice that way, and the method does not move
  if (OPTIONS[k]) {
    if (mode.kind === "range" || k === "method") return null;
    const opts = OPTIONS[k]!, i = opts.indexOf(a[k]) + dir;
    return i >= 0 && i < opts.length && opts.indexOf(a[k]) >= 0 ? opts[i] : null;
  }
  if (mode.kind === "range") {
    const r = mode.ranges[k];
    if (!r) return null;
    const v = dir < 0 ? r.low : r.high;
    if (!stepped) return Math.min(s.max, Math.max(s.min, v));
    const inside = steps[k].filter((x) => x >= r.low - 1e-9 && x <= r.high + 1e-9);
    if (!inside.length) return null;
    return dir < 0 ? Math.min(...inside) : Math.max(...inside);
  }
  const want = Math.round(a[k] * (1 + dir * mode.pct / 100) * 1e6) / 1e6;
  if (stepped) return snapStep(steps[k], want, a[k], dir);
  const v = Math.min(s.max, Math.max(s.min, want));
  return s.whole ? Math.round(v) : v;
}
/** The sensitivity in a mode and a measure (session 296): each assumption moved down and up as `movedValue` says, the
 * others held, and the NPV or the IRR recomputed; `size` and the sort are in the measure's unit. A row whose assumption
 * cannot move either way is left out (no published range in the sourced mode). The contract's two rows only when the
 * scenario holds a contract, as before. `years` (chain 1010, GEN-10): the last three whole years' revenue per kW, which
 * add the revenue row, the same in either mode; without them the rows are the ones before. */
export function sensitivityIn(a: Assumptions, revOf: (rte: number, cycles: number) => number | null, steps: Steps, mode: Mode, measure: Measure, ctx: Ctx = {}, years: YearRevenue[] | null = null): Bar[] {
  const at = (x: Assumptions): number | null => {
    const rev = revOf(x.rte, x.cycles);
    if (rev === null) return null;
    const fl = flows(x, rev, ctx);
    return measure === "irr" ? irr(fl) : npv(x.hurdle, fl);
  };
  const base = at(a);
  if (base === null) return [];
  const keys = sensitivityKeys(a);
  const bars: Bar[] = [];
  for (const k of keys) {
    const s = SPECS[k];
    const side = (dir: -1 | 1): Side | null => {
      const v = movedValue(k, a, dir, mode, steps);
      if (v === null) return null;
      const y = at({ ...a, [k]: v });
      return y === null ? null : { value: v, npv: y };
    };
    const down = side(-1), up = side(1);
    if (!down && !up) continue;
    const step = mode.kind === "range" ? "the published low and high case" : `${n(mode.pct)} percent`;
    bars.push({ key: k, label: s.label, step, base, down, up, size: Math.max(down ? Math.abs(down.npv - base) : 0, up ? Math.abs(up.npv - base) : 0) });
  }
  const lh = lowHigh(years);
  if (lh) {
    const on = (v: YearRevenue): Side | null => {
      const fl = flows(a, v.kw, ctx);
      const y = measure === "irr" ? irr(fl) : npv(a.hurdle, fl);
      return y === null ? null : { value: v.kw, npv: y, year: v.y };
    };
    const down = on(lh.low), up = on(lh.high);
    if (down || up) bars.push({ key: REVENUE_KEY, label: REVENUE_LABEL, step: `lowest ${lh.low.y}, highest ${lh.high.y}`, base, down, up, size: Math.max(down ? Math.abs(down.npv - base) : 0, up ? Math.abs(up.npv - base) : 0) });
  }
  return bars.map((b, i) => ({ b, i })).sort((x, y) => y.b.size - x.b.size || x.i - y.i).map((x) => x.b);
}

/** The published low and high case of each assumption, for a duration: Lazard's Levelized Cost of Energy+ (June 2025,
 * its LCOS v10.0 storage cases) and NREL's Annual Technology Baseline 2025, the lower and the higher of the two where
 * both state a figure. An assumption both state once has no range and no row in the sourced mode. The 8-hour capital
 * cost and fixed O&M have no Lazard case: their low and high are the straight lines through Lazard's 2- and 4-hour
 * low cases and high cases, an extrapolation, and the ATB's own 8-hour figures lie inside them. This is the shape of
 * site/data/sourced_ranges.json (the data machine's session 306): when that file is in the live set it replaces these
 * figures; until then they are typed here with their sources. */
export const LAZARD_CASES: Record<number, { capexLow: number; capexHigh: number; fomLow: number; fomHigh: number }> = {
  // capital USD per kW; fixed O&M USD per kWh a year times the hours: 2 hours 3.0 to 8.2, 4 hours 3.0 to 8.0
  2: { capexLow: 340, capexHigh: 880, fomLow: 6.0, fomHigh: 16.4 },
  4: { capexLow: 620, capexHigh: 1600, fomLow: 12, fomHigh: 32 },
};
export function rangesOf(hours: number): Ranges {
  // session 314 (the owner's ruling of 19 October 2026 on session 296's open item): a duration Lazard prints no case
  // for (8 hours) takes the ATB's figure alone, with no range for its capital cost and fixed O&M; the extrapolated
  // lines of session 296 are gone. noRangeOf(hours) says so under the chart.
  const lz = LAZARD_CASES[hours];
  const lazardWords = `${LAZARD}, LCOS v10.0, the low and high of its ${hours}-hour case`;
  const atbCap = atbCapex(hours), atbF = atbFom(hours);
  return {
    ...(lz ? {
      capex: { low: Math.min(lz.capexLow, atbCap), high: Math.max(lz.capexHigh, atbCap), source: `${lazardWords}; ${ATB.name}: USD ${atbCap.toLocaleString("en-US")} per kW (${ATB.energy} per kWh times ${hours} hours plus ${ATB.power} per kW, 2024 dollars)` },
      fom: { low: Math.min(lz.fomLow, atbF), high: Math.max(lz.fomHigh, atbF), source: `${lazardWords} (USD per kWh a year times the hours); ${ATB.name}: 4 percent of the capital cost a year, USD ${atbF.toLocaleString("en-US")}, which pays for augmentation` },
    } : {}),
    share: { low: 20, high: 60, source: `${LAZARD}: 20 percent debt in its storage cases, 60 percent in its generation cases` },
    rte: { low: ATB.rte, high: 92, source: `${ATB.name}: 85 percent; ${LAZARD}, LCOS v10.0: 86 to 92 percent. The model was run at 86, 89 and 92, so the low case is the lowest step held, 86` },
    deg: { low: 0, high: DEG, source: `${ATB.name}: none, its fixed O&M pays for augmentation; ${LAZARD}, LCOS v10.0: 2.6 percent a year` },
    life: { low: ATB.life, high: 20, source: `${ATB.name}: a 15-year lifetime; ${LAZARD}: 20 years for storage` },
  };
}
/** The assumptions the sources state once, with no range, in words for the line under the chart. */
export const NO_RANGE: Partial<Record<Key, string>> = {
  rate: "8 percent in both of Lazard's structures", term: "20 years in Lazard's storage cases", hurdle: "a 12 percent cost of equity in both of Lazard's structures",
  cycles: "the model's rule, one a day; the other steps are the reader's",
  // session 314 (the owner's ruling of 19 October 2026): the contract takes no sourced range; the percent step moves it
  cshare: "the reader's own term, no published case; the percent step moves it", cprice: "the reader's own term, no published case; the percent step moves it",
  // chain 795
  tax: "the federal statute's one rate, 21 percent; the percent step moves it",
  // session 297
  itc: "the project's own credit, none published as a range", method: "a choice, not a figure", fade: "Lazard's 2.6 percent; the ATB states no rate", aug: "a choice, not a figure",
  augcost: "the ATB's one figure, USD 241 per kWh", stress: "the reader's own number of repeats",
};
/** The assumptions with no range for a duration (session 314): NO_RANGE, and for a duration Lazard prints no case for
 * (8 hours) the capital cost and fixed O&M, which take the ATB's figure alone. */
export function noRangeOf(hours: number): Partial<Record<Key, string>> {
  if (hours in LAZARD_CASES) return NO_RANGE;
  return { ...NO_RANGE,
    capex: `${LAZARD} prints no ${hours}-hour case, so the ATB's figure stands alone: USD ${atbCapex(hours).toLocaleString("en-US")} per kW (its ${ATB.energy} per kWh times ${hours} hours plus ${ATB.power} per kW, 2024 dollars); no extrapolation is drawn`,
    fom: `${LAZARD} prints no ${hours}-hour case, so the ATB's figure stands alone: 4 percent of the capital cost a year, USD ${atbFom(hours).toLocaleString("en-US")} per kW` };
}
