// Energy Research Warehouse (ERW) site, session 12600 (chain 810): what the motion frame's chart parts share. Pure
// functions: a figure's text, a scale's round ticks, a mark's share of the ten seconds, the squarified layout of the
// blocks. Nothing here holds a number of a finding.
import type { Fmt } from "./types";

export const clamp01 = (x: number) => Math.max(0, Math.min(1, x));

/** A figure in the house style: thousands separated, the decimals its chart gives, its unit attached. */
export function fmt(v: number, f: Fmt): string {
  const s = Math.abs(v).toLocaleString("en-US", { minimumFractionDigits: f.decimals, maximumFractionDigits: f.decimals });
  return `${v < 0 ? "-" : ""}${f.prefix ?? ""}${s}${f.suffix ?? ""}`;
}

/** The progress of the i-th of n marks when the whole is at t. The marks start one after another at an even pace, the
 *  first at the first instant and the last ending with the whole; each takes `span` shares, so neighbours overlap. */
export function part(t: number, i: number, n: number, span = 1.6): number {
  return clamp01((t * (n + span - 1) - i) / span);
}

/** Round tick values covering [lo, hi] (as motion/src/Frame.tsx's ticks). */
export function ticks(lo: number, hi: number, n = 4): number[] {
  if (hi === lo) return [lo];
  const raw = (hi - lo) / n;
  const p = Math.pow(10, Math.floor(Math.log10(raw)));
  const step = [1, 2, 2.5, 5, 10].map((m) => m * p).find((s) => s >= raw) ?? 10 * p;
  const out: number[] = [];
  for (let v = Math.floor(lo / step) * step; v < hi + step - 1e-9; v += step) out.push(Math.round(v / step) * step);
  return out;
}

/** The decimals a tick needs so that neighbours differ in writing. */
export function tickDecimals(ts: number[]): number {
  if (ts.length < 2) return 0;
  const step = Math.abs(ts[1] - ts[0]);
  return step >= 1 ? 0 : step >= 0.1 ? 1 : 2;
}

export type Cell = { i: number; x: number; y: number; w: number; h: number };
/** A squarified treemap: each value an area in exact proportion, laid in rows that stay near square
 *  (as motion/src/Jensen.tsx on the posts' branch). Values are given largest first. */
export function squarify(vals: number[], x: number, y: number, w: number, h: number): Cell[] {
  const total = vals.reduce((a, b) => a + b, 0);
  const areas = vals.map((v) => (v / total) * w * h);
  const out: Cell[] = [];
  let i = 0, rx = x, ry = y, rw = w, rh = h;
  const worst = (row: number[], side: number) => {
    const s = row.reduce((a, b) => a + b, 0), mx = Math.max(...row), mn = Math.min(...row);
    return Math.max((side * side * mx) / (s * s), (s * s) / (side * side * mn));
  };
  while (i < areas.length) {
    const side = Math.min(rw, rh);
    const row = [areas[i]];
    let j = i + 1;
    while (j < areas.length && worst([...row, areas[j]], side) <= worst(row, side)) { row.push(areas[j]); j++; }
    const s = row.reduce((a, b) => a + b, 0);
    if (rw >= rh) {
      const cw = s / rh; let cy = ry;
      row.forEach((a, k) => { const ch = a / cw; out.push({ i: i + k, x: rx, y: cy, w: cw, h: ch }); cy += ch; });
      rx += cw; rw -= cw;
    } else {
      const ch = s / rw; let cx = rx;
      row.forEach((a, k) => { const cw = a / ch; out.push({ i: i + k, x: cx, y: ry, w: cw, h: ch }); cx += cw; });
      ry += ch; rh -= ch;
    }
    i = j;
  }
  return out;
}

/** About how wide a text is, in px: the sans at 0.54 of its size a character, the mono at 0.6. A layout's guess, used to
 *  decide whether a label fits its mark; the browser's own measure is never needed for a figure. */
export const textW = (s: string, size: number, mono = false) => s.length * size * (mono ? 0.6 : 0.54);

/** The sizes a chart part draws its text at: a phone's frame is drawn again, not shrunk (docs/brand.md, section 6). */
export function sizes(w: number) {
  const small = w < 560;
  return { small, label: small ? 12 : 15, num: small ? 13 : 17, big: small ? 20 : 30, pad: small ? 4 : 8 };
}
