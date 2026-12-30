// Energy Research Warehouse (ERW) site, chain 1002 (session 44035): what one kilowatt of plant returns on its whole cost, before debt and tax,
// with nothing left at the end. It is the sum of the geothermal thesis's page 17, step for step (chain 996's sums.py: irr and flows), so
// that a reader can change its terms on the page. tests/test_c1002_geothermal.py runs all 24 cases of the thesis's own file through it.
export type Terms = {
  /** USD per kW to build */ cost: number;
  /** USD per kW a year the contract pays */ revenue: number;
  /** USD per kW a year to run it */ run: number;
  /** the part of revenue lost each year, 0.02 for 2% */ fall: number;
  years: number;
  credit: "none" | "production" | "investment";
  /** the part of the first cost spent again in year 10 */ again: number;
};
/** USD 4.7 billion of contracted revenue over 396 MW and 15 years [S14] */
export const REVENUE = 4.7e9 / (396000 * 15);
/** the megawatt-hours one kilowatt makes in a year at an 83% capacity factor [S201] */
export const HOURS = 0.83 * 8.76;
/** USD 30 per MWh at an 83% capacity factor, for ten years [S201, S333] */
export const PRODUCTION = 30 * HOURS;
/** the part of the cost the investment credit gives back once [S335] */
export const INVESTMENT = 0.3;

/** the cash of year 0, then of each year */
export function flows(q: Terms): number[] {
  const out = [-q.cost * (q.credit === "investment" ? 1 - INVESTMENT : 1)];
  for (let t = 1; t <= q.years; t += 1) out.push(q.revenue * (1 - q.fall) ** (t - 1) - q.run + (q.credit === "production" && t <= 10 ? PRODUCTION : 0) - (t === 10 ? q.again * q.cost : 0));
  return out;
}
const worth = (f: number[], r: number) => f.reduce((a, v, i) => a + v / (1 + r) ** i, 0);
/** the rate at which the flows are worth nothing today, in percent, by bisection; null when no rate does that */
export function yearly(f: number[]): number | null {
  let lo = -0.95, hi = 1;
  if (worth(f, lo) * worth(f, hi) > 0) return null;
  for (let i = 0; i < 100; i += 1) { const mid = (lo + hi) / 2; if (worth(f, lo) * worth(f, mid) <= 0) hi = mid; else lo = mid; }
  return 50 * (lo + hi);
}
/** the cost at which the same terms return this many percent a year; null when no cost above zero does */
export function costFor(percent: number, q: Terms): number | null {
  const at = (cost: number) => worth(flows({ ...q, cost }), percent / 100), a = at(0), b = at(1000);
  // the worth is a straight line in the cost
  return a > 0 && b < a ? (1000 * a) / (a - b) : null;
}
/** the sum of all cash up to each year */
export const running = (f: number[]): number[] => f.map((_, i) => f.slice(0, i + 1).reduce((a, v) => a + v, 0));
/** the year the cost is back for good, with its part of a year; null when it never is */
export function back(f: number[]): number | null {
  const s = running(f), last = s.findLastIndex((v) => v < 0);
  return last === s.length - 1 ? null : last + -s[last] / (s[last + 1] - s[last]);
}
