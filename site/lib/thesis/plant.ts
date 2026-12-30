// Energy Research Warehouse (ERW) site, chain 1002 (session 44100): what a plant with a signed contract returns on its whole cost, before tax
// and debt, month by month. It is the sum of the AI power thesis (chain 998's annex A): the cost is paid in equal parts at the start of
// each month of building, the payments less the running come at the end of each month of the contract, and what the plant is still worth
// comes with the last payment. The monthly rate is told as a year's. tests/test_c1002_aipower.py holds it to the thesis's own cases.
export type Deal = { cost: number; pay: number; /** percent of the payments */ run: number; years: number; /** percent of the cost */ back: number; /** months */ build: number };

/** the cash of the start of month 0, then of each month's end, USD million */
export function monthly(d: Deal): number[] {
  const n = d.build + d.years * 12, out = Array.from({ length: n + 1 }, () => 0);
  if (d.build) for (let m = 0; m < d.build; m += 1) out[m] -= d.cost / d.build; else out[0] -= d.cost;
  for (let m = d.build + 1; m <= n; m += 1) out[m] += (d.pay / 12) * (1 - d.run / 100);
  out[n] += (d.cost * d.back) / 100;
  return out;
}
/** the yearly rate at which that cash is worth nothing today, in percent; null when no rate from -95% to 900% a year does it */
export function yearly(f: number[]): number | null {
  const worth = (year: number) => { const q = (1 + year) ** (1 / 12); let a = 0; for (let i = f.length - 1; i >= 0; i -= 1) a = a / q + f[i]; return a; };
  let lo = -0.95, hi = 9;
  if (worth(lo) * worth(hi) > 0) return null;
  for (let i = 0; i < 90; i += 1) { const mid = (lo + hi) / 2; if (worth(lo) * worth(mid) <= 0) hi = mid; else lo = mid; }
  return 50 * (lo + hi);
}
/** all the cash added up, month by month */
export function running(f: number[]): number[] { let a = 0; return f.map((v) => (a += v)); }
/** the month in which the cost is back for good; null when it never is */
export function backAt(f: number[]): number | null {
  const s = running(f), last = s.findLastIndex((v) => v < -1e-9);
  return last === s.length - 1 ? null : last + 1;
}
