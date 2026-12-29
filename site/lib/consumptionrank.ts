// Chain 1010 (BIL-03): the consumption view's ranking of states, on commercial plus industrial sales.
//
// The view ranked one billing class at a time. EIA's months are estimates from a sample of sellers, and its estimate
// for the sellers it does not sample moves between the two classes, so a class's growth in a state can be the other's
// loss (docs/methods/consumption.md). The two are added, and each stands beside the sum. Nothing is read here: the
// view hands over each state's two 12-month totals, as it works them out from eia_retail_sales_monthly.

/** A class's sales over the latest 12 months (`a`) and the 12 before (`b`), MWh; null where a month is not held. */
export type Pair = { a: number | null; b: number | null };
export type Together = { st: string; a: number; b: number; growth: number; change: number; com: Pair; ind: Pair };

/** At least 1 TWh sold to the two classes together in the earlier 12 months, so a small base does not lead. */
export const TOGETHER_FLOOR_MWH = 1_000_000;

/** The states whose commercial plus industrial sales grew fastest, first the fastest. A state with a month of either
 *  class not held has no sum and is not ranked. */
export function rankTogether(states: { st: string; com: Pair; ind: Pair }[], n = 10): Together[] {
  const out: Together[] = [];
  for (const s of states) {
    if (s.com.a === null || s.com.b === null || s.ind.a === null || s.ind.b === null) continue;
    const a = s.com.a + s.ind.a, b = s.com.b + s.ind.b;
    if (b < TOGETHER_FLOOR_MWH) continue;
    out.push({ st: s.st, a, b, growth: (100 * (a - b)) / b, change: a - b, com: s.com, ind: s.ind });
  }
  return out.sort((x, y) => y.growth - x.growth).slice(0, n);
}
