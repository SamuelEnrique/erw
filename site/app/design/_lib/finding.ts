// Chain 985 (session 33003): what the two Research directions read off an approved finding. Nothing here is typed by hand:
// each figure is one the finding's own chart holds, written with the finding's own format.
import type { Finding, Fmt } from "@/components/research/motion/types";

export const say = (v: number, f: Fmt) => `${f.prefix ?? ""}${v.toLocaleString("en-US", { minimumFractionDigits: f.decimals, maximumFractionDigits: f.decimals })}${f.suffix ?? ""}`;
export type Run = { labels: string[]; values: number[]; fmt: Fmt };

/** The one line of a finding that runs over years, or null when it compares places instead. */
export function run(f: Finding): Run | null {
  const c = f.chart, fmt = c.fmt;
  const of = (labels: string[], values: (number | null)[]): Run | null => (values.every((v) => v !== null) ? { labels, values: values as number[], fmt } : null);
  switch (c.type) {
    case "columns": case "line": case "area": case "stairs": return of(c.points.map((p) => p.label), c.points.map((p) => p.value));
    case "grid100": return of(c.steps.map((p) => p.label), c.steps.map((p) => p.value));
    case "dots": return of(c.rows.map((p) => p.label), c.rows.map((p) => p.value));
    case "stack": { const s = c.series.find((x) => x.name === c.mark); return s ? of(c.x, s.values) : null; }
    case "multiples": { const s = c.panels.find((x) => x.name === c.mark); return s ? of(c.x, s.values) : null; }
    case "ribbon": return of(c.x, c.upper.values.map((u, i) => Math.round((u - c.lower.values[i]) * 100) / 100));
    default: return null;
  }
}

/** The two figures a finding turns on: first year and last, or its place beside the largest. */
export function pair(f: Finding): { a: string; at: string; b: string; bt: string } | null {
  const c = f.chart, r = run(f);
  if (r) { const n = r.values.length - 1; return { a: say(r.values[0], r.fmt), at: r.labels[0], b: say(r.values[n], r.fmt), bt: r.labels[n] }; }
  if (c.type === "slope") { const m = c.rows.find((x) => x.label === c.mark); return m ? { a: say(m.a, c.fmt), at: c.left, b: say(m.b, c.fmt), bt: c.right } : null; }
  if (c.type === "bars" || c.type === "blocks") { const m = c.rows.find((x) => x.label === c.mark), t = c.rows[0]; return m && m !== t ? { a: say(t.value, c.fmt), at: t.label, b: say(m.value, c.fmt), bt: m.label } : null; }
  if (c.type === "diverging") { const t = c.rows[0], l = c.rows[c.rows.length - 1]; return { a: say(t.value, c.fmt), at: t.label, b: say(l.value, c.fmt).replace("-", "\u2212"), bt: l.label }; }
  if (c.type === "heat") {
    const mean = c.cols.map((_, j) => { const v = c.values.map((x) => x[j]).filter((x): x is number => x !== null); return v.reduce((p, x) => p + x, 0) / v.length; });
    return { a: say(Math.max(...mean), c.fmt), at: "fullest week", b: say(Math.min(...mean), c.fmt), bt: "lowest week" };
  }
  return null;
}
