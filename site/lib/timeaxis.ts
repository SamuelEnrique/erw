import type { CSSProperties } from "react";
// Session 30036 (chain 970, row C990-3): a chart of years, quarters or months on a phone. Its drawing keeps a readable
// width and scrolls sideways inside its frame (app/tokens.css, section "charts"), and it opened at its left edge, on the
// oldest years. An svg marked data-time-axis opens at its right edge (components/ScrollRegions.tsx, once), and the
// stylesheet moves what stands at the left of the drawing with it, on a phone alone: the scale (data-scale) into a margin
// right of the plot, the unit (data-corner) and the series' names (data-names) to the plot's right end. These are the
// distances, in the drawing's own units; a drawing moves nothing itself and is the same at a desk. A drawing with no scale
// (every figure written on its bar) is marked "bare": it opens at its newest end and keeps no margin.
/** W the drawing's width, L and R the room left and right of the plot; scale texts end at L - 6; names end at `namesEnd`. */
export const toRight = (W: number, L: number, R: number, namesEnd = 0) => ({
  "--scale-right": `${W - L + 10}px`, "--corner-right": `${W - R - L}px`, "--names-right": `${Math.max(0, W - R - namesEnd)}px`,
}) as CSSProperties;
/** A group's name that holds a year, in every group and in order: the axis is time ("2026", "Jan to Oct 2026", "2026 Q3").
 *  "Last 12 months" may close it. */
export const isTime = (all: string[]) => {
  const labels = /^last \d+ months/i.test(all.at(-1) ?? "") ? all.slice(0, -1) : all;
  const ys = labels.map((s) => Number(/\b(?:19|20)\d\d\b/.exec(s)?.[0] ?? NaN));
  return ys.length > 1 && ys.every((y, i) => Number.isFinite(y) && (i === 0 || y >= ys[i - 1]));
};
