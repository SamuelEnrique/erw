// Energy Research Warehouse (ERW) site, session 30029 (row C990-1, C990-45): the arithmetic of the stacked time chart
// (components/TimeChart.tsx), apart from its drawing so that a test can run it.

/** A layer's own edge at each point, and what stands above and below zero before the layer is added. Values above and
 *  below zero are summed apart. The chart once took the layer named before it as every layer's base, so a layer below zero
 *  (batteries charging) was filled from the top of the stack down past zero. */
export function stackLayers(values: (number | null)[][]): { stacked: (number | null)[][]; above: number[][]; under: number[][] } {
  const n = values[0]?.length ?? 0;
  const up = new Array<number>(n).fill(0), down = new Array<number>(n).fill(0);
  const above: number[][] = [], under: number[][] = [];
  const stacked = values.map((layer) => {
    above.push([...up]); under.push([...down]);
    return layer.map((v, i) => {
      if (v === null) return null;
      if (v >= 0) { up[i] += v; return up[i]; }
      down[i] += v; return down[i];
    });
  });
  return { stacked, above, under };
}

const STEPS = [0.01, 0.02, 0.05, 0.1, 0.2, 0.25, 0.5, 1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000, 2000, 2500, 5000, 10000, 20000, 25000, 50000, 100000, 200000, 500000, 1e6, 2e6, 5e6, 1e7];
/** The step between two marks of an axis, for five marks or fewer. Past the list, the next 1, 2 or 5 times a power of ten:
 *  a span of 480 million was marked every 20 million, 25 marks on top of each other. */
export function niceStep(span: number): number {
  const listed = STEPS.find((s) => span / s <= 5);
  if (listed !== undefined) return listed;
  const e = 10 ** Math.floor(Math.log10(span / 5));
  return [1, 2, 5, 10].map((m) => m * e).find((s) => span / s <= 5) ?? 10 * e;
}
