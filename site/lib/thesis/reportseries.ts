// Energy Research Warehouse (ERW) site, chain 985 (session 33065): which tables of a report are its series, and how each is drawn. A table is
// found by its heading ("Series 1."); every name, unit and value comes from the table's cells. A report whose series have
// other columns takes another entry here; until it has one, its tables stand without a drawing.
import type { SeriesProps } from "@/components/thesis/reportview/SeriesView";
import { numberOf, plain } from "./reportmd";

type Table = { head: string[]; rows: string[][] };
const column = (t: Table, c: number, rows: string[][]) => ({ values: rows.map((r) => numberOf(r[c])), says: rows.map((r) => plain(r[c])) });
const cut = (h: string): [string, string] => { const s = plain(h), at = s.lastIndexOf(", "); return at < 0 ? [s, ""] : [s.slice(0, at), s.slice(at + 2)]; };
const INK = "var(--color-ink)", RED = "var(--color-accent)", BLUE = "var(--chart-blue)";
const GREYS = ["#6B675F", "#A39E93", "#CFC9BC"];

/** Series 1: what left, against what the plants can make (one unit), and under it the share (another unit, its own drawing). */
function capacity(t: Table): SeriesProps[] {
  const x = t.rows.map((r) => plain(r[0])), ticks = x.map((s) => s.slice(0, 4));
  const [e, unit] = cut(t.head[1]), [s, pct] = cut(t.head[4]);
  return [
    { id: "s1", title: e, unit, x, ticks, series: [
      { name: e, color: RED, kind: "column", ...column(t, 1, t.rows) },
      { name: cut(t.head[2])[0], color: INK, kind: "step", ...column(t, 2, t.rows) },
      { name: cut(t.head[3])[0], color: INK, kind: "step", dash: "4 3", ...column(t, 3, t.rows) }] },
    { id: "s1b", title: s, unit: pct, x, ticks, height: 190, room: cut(t.head[3])[0].length, series: [{ name: s, color: RED, kind: "column", ...column(t, 4, t.rows) }] },
  ];
}
/** Series 2: the dock in cardinal, home in ink, abroad in blue; by year and by month, one scale of names and colors. */
function prices(t: Table): SeriesProps[] {
  const LOOK = [{ color: RED, width: 3 }, { color: "#C65A5A", dash: "7 3" }, { color: "#C65A5A", dash: "2 3" }, { color: INK, width: 2 }, { color: BLUE, width: 3 }, { color: BLUE, dash: "7 3" }];
  const years = t.rows.filter((r) => /^\d{4}$/.test(r[0])), months = t.rows.filter((r) => !/^\d{4}$/.test(r[0]));
  const of = (rows: string[][], id: string, title: string, tick: (s: string) => string): SeriesProps => ({ id, title, unit: "USD per MMBtu", x: rows.map((r) => r[0]), ticks: rows.map((r) => tick(r[0])), height: 360,
    series: LOOK.map((l, k) => ({ name: plain(t.head[k + 1]), kind: "line" as const, ...l, ...column(t, k + 1, rows) })) });
  return [of(years, "s2y", "By year", (s) => s), of(months, "s2m", "By month of 2026", (s) => s.slice(0, 3))];
}
/** Series 3: one column a row, its parts the terminals; the owners' colors go in pairs (Cheniere's two, Venture Global's two). */
function terminals(t: Table): SeriesProps[] {
  const rows = t.rows.filter((r) => /\d{4}$/.test(r[0])), first = rows.findIndex((r) => !/^\d{4}$/.test(r[0]));
  const order: [number, string][] = [[1, RED], [2, "#CC6F6F"], [3, BLUE], [4, "#9DB9D3"], [5, GREYS[0]], [6, GREYS[1]], [7, GREYS[2]]];
  return [{ id: "s3", title: "Who ships", unit: "Bcf", x: rows.map((r) => r[0]), ticks: rows.map((r) => (/^\d{4}$/.test(r[0]) ? r[0] : r[0].slice(-4))), stacked: true, gapBefore: first, gapName: rows[first]?.[0].replace(/ \d{4}$/, ""), height: 400,
    series: order.map(([c, color]) => ({ name: plain(t.head[c]), color, ...column(t, c, rows) })), total: { name: plain(t.head[8]), says: rows.map((r) => plain(r[8])) } }];
}
const DRAWN: Record<string, (t: Table) => SeriesProps[]> = { "Series 1.": capacity, "Series 2.": prices, "Series 3.": terminals };
export const drawingsOf = (heading: string, t: Table): SeriesProps[] => DRAWN[heading.slice(0, 9)]?.(t) ?? [];
