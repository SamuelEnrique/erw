// Energy Research Warehouse (ERW) site: a hub's page (app/prices/[entity]/page.tsx), two hubs of one grid, A less B (ranked
// entry 113, decided by chain 795 on 29 November 2026; docs/methods/power_prices.md, "Two hubs compared, A less B"). The
// pure part: nothing here reads the database. scripts/test-prices-read.mjs holds it.
import type { SeriesRow } from "./data";
import { stepMinutes } from "./pricehub";

/** The chooser's list: the hubs and zones of the page's own grid in the lists given (the first tab's two, latest_prices
 *  and the day-ahead table's last day), the page's own hub left out. */
export function otherHubs(entity: string, ...lists: { entity: string }[][]): string[] {
  const prefix = entity.split(":")[0] + ":";
  return Array.from(new Set(lists.flat().map((r) => r.entity).filter((e) => e.startsWith(prefix) && e !== entity))).sort();
}

/** Hub A less hub B over the hours both hold whole: an hour's price is the mean of its intervals, taken only when every
 *  interval of the hour is held (4 at 15 minutes, 1 hourly), as realLessDayAhead takes real time. Null when no hour is
 *  held whole by both. Nothing is rounded here: the page prints every figure with one function (lib/format.ts, price). */
export function hubLessHub(a: SeriesRow[], b: SeriesRow[], freq: string | undefined) {
  const step = stepMinutes(freq);
  if (!step || !a.length || !b.length) return null;
  const per = Math.max(1, Math.round(60 / step));
  const hourly = (rows: SeriesRow[]) => {
    const m = new Map<number, number[]>();
    for (const r of rows) { const h = Math.floor(Date.parse(r.ts_utc) / 3_600_000); (m.get(h) ?? m.set(h, []).get(h)!).push(r.value); }
    return m;
  };
  const mean = (v: number[]) => v.reduce((x, y) => x + y, 0) / v.length;
  const A = hourly(a), B = hourly(b);
  const out: { t: number; v: number }[] = [];
  for (const [h, va] of A) {
    const vb = B.get(h);
    if (va.length === per && vb && vb.length === per) out.push({ t: h, v: mean(va) - mean(vb) });
  }
  if (!out.length) return null;
  out.sort((x, y) => x.t - y.t);
  const vs = out.map((o) => o.v).sort((x, y) => x - y), n = vs.length;
  let lo = out[0], hi = out[0];
  for (const o of out) { if (o.v < lo.v) lo = o; if (o.v > hi.v) hi = o; }
  const iso = (t: number) => new Date(t * 3_600_000).toISOString().replace(/\.\d{3}Z$/, "Z");
  return { n, mean: mean(vs), median: n % 2 ? vs[(n - 1) / 2] : (vs[n / 2 - 1] + vs[n / 2]) / 2, min: lo.v, max: hi.v,
    minAt: iso(lo.t), maxAt: iso(hi.t), below: out.filter((o) => o.v < 0).length, first: iso(out[0].t), last: iso(out[n - 1].t) };
}
