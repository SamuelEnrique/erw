// Energy Research Warehouse (ERW) site, chain 1002 (session 44000): the figures of the composed report pages, read out of the report's
// own tables (lib/thesis/reportmd.ts). No figure is typed here. A table is found by the words of its heading row, so a
// report whose tables are named otherwise fails here, loudly, and not with a wrong drawing.
import { numberOf, plain, type Block, type ReportText } from "./reportmd";

export type Table = { head: string[]; rows: string[][] };
export type Point = { x: string; v: number | null; say: string };

/** The one table of a section whose heading row holds every one of these words. */
export function tableOf(r: ReportText, section: number, ...words: string[]): Table {
  const s = r.sections.find((q) => q.n === section);
  const got = (s?.blocks ?? []).filter((b): b is Extract<Block, { t: "table" }> => b.t === "table").filter((t) => words.every((w) => t.head.some((h) => plain(h).includes(w))));
  if (got.length !== 1) throw new Error(`section ${section}: ${got.length} tables hold ${words.join(", ")}`);
  return got[0];
}
const point = (row: string[], c: number, x = plain(row[0])): Point => ({ x, v: numberOf(row[c] ?? ""), say: plain(row[c] ?? "") });

/** Exports, and the baseload of the trains behind them, by year. */
export function volumes(r: ReportText) {
  const t = tableOf(r, 4, "Exports, Bcf/d", "Share of US dry gas production");
  return { exports: t.rows.map((q) => point(q, 1)), running: t.rows.map((q) => point(q, 2)), withStarting: t.rows.map((q) => point(q, 3)), share: t.rows.map((q) => point(q, 4)) };
}

/** The months of the year: the dock, home, Europe, Asia. */
export function prices(r: ReportText) {
  const t = tableOf(r, 4, "Sabine Pass", "Henry Hub", "Europe", "Asia");
  const rows = t.rows.filter((q) => /^[A-Z][a-z]+ \d{4}$/.test(q[0]));
  const col = (name: string) => { const c = t.head.findIndex((h) => plain(h) === name); return rows.map((q) => point(q, c, q[0].replace(/ \d{4}$/, ""))); };
  return { dock: col("Sabine Pass"), home: col("Henry Hub"), europe: col("Europe"), asia: col("Asia") };
}

/** Each terminal's years, and what it added between the two nine-month rows. */
export function terminals(r: ReportText) {
  const t = tableOf(r, 4, "Sabine Pass", "Plaquemines", "United States");
  const years = t.rows.filter((q) => /^\d{4}$/.test(q[0])), nine = t.rows.filter((q) => /^January to September \d{4}$/.test(q[0])), rise = t.rows.find((q) => q[0].startsWith("Rise"));
  if (!rise || nine.length !== 2) throw new Error("no row of rises, or not two rows of nine months");
  return t.head.slice(1, -1).map((h, k) => ({ name: plain(h), years: years.map((q) => point(q, k + 1)), nine: nine.map((q) => point(q, k + 1)) as [Point, Point], rise: point(rise, k + 1) }));
}

/** What runs, what is starting, and each project under construction with the year it is due. */
export function build(r: ReportText) {
  const t = tableOf(r, 5, "Status, or year due", "Project", "Peak, Bcf/d");
  const of = (w: string) => { const q = t.rows.find((x) => x[0].startsWith(w)); if (!q) throw new Error(`no row ${w}`); return numberOf(q[2])!; };
  const due = t.rows.filter((q) => /^20\d\d/.test(q[0])).map((q) => ({ year: Number((/now (20\d\d)/.exec(q[0]) ?? /^(20\d\d)/.exec(q[0]))![1]), project: plain(q[1]), v: numberOf(q[2])! }));
  return { running: of("Operating"), starting: of("Commissioning"), total: of("Under construction"), due };
}

/** The income statement of the terminal, per MMBtu shipped. */
export function income(r: ReportText) {
  const t = tableOf(r, 3, "USD per MMBtu shipped", "USD million");
  return t.rows.map((q) => ({ name: plain(q[0]), v: numberOf(q[2])!, say: plain(q[2]), million: plain(q[1]) }));
}

export type Cost = { name: string; ranges: { lo: number; hi: number; note: string }[]; whole: string; source: string };
/** What a tonne of yearly capacity costs: "1,625 to 1,675 on nameplate; 1,121 to 1,155 on peak" is two ranges. */
export function costs(r: ReportText): Cost[] {
  const t = tableOf(r, 3, "Whole cost, USD billion", "USD per tonne of yearly capacity");
  return t.rows.map((q) => ({
    name: plain(q[0]), whole: plain(q[1]), source: q[4],
    ranges: plain(q[3]).split("; ").map((s) => {
      const m = /^([\d,]+)(?: to ([\d,]+))?(.*)$/.exec(s);
      if (!m) throw new Error(`a cost that is no number: ${s}`);
      const lo = Number(m[1].replace(/,/g, "")), hi = m[2] ? Number(m[2].replace(/,/g, "")) : lo;
      return { lo, hi, note: m[3].trim() };
    }),
  }));
}

/** The agreements of ten years or more, each with its volume as the report writes it. */
export function agreements(r: ReportText) {
  const t = tableOf(r, 3, "Seller", "Buyer", "Mt/y");
  return t.rows.map((q) => {
    const say = plain(q[3]), m = /\d+(?:\.\d+)?/.exec(say);
    if (!m) throw new Error(`no volume: ${say}`);
    return { date: plain(q[0]), seller: plain(q[1]), buyer: plain(q[2]), v: Number(m[0]), say, source: q[4] };
  });
}

/** The sums of a cell, in USD billion: "USD 1.75 billion; USD 750 million" is 2.5. A cell's words after a comma are not sums. */
export function billions(cell: string): number {
  return plain(cell).split("; ").reduce((a, part) => {
    const m = /^(?:about |more than )?USD ([\d.,]+) (billion|million)/.exec(part);
    if (!m) throw new Error(`no sum in ${part}`);
    return a + Number(m[1].replace(/,/g, "")) * (m[2] === "billion" ? 1 : 0.001);
  }, 0);
}
export function deals(r: ReportText) {
  const t = tableOf(r, 7, "Kind", "Who", "Amount", "Date");
  return t.rows.map((q, i) => ({ n: i + 1, kind: plain(q[0]), who: plain(q[1]), amount: plain(q[2]), v: billions(q[2]), date: plain(q[3]), source: q[4] }));
}
/** The fixed rates of the notes and loans, by borrower: "5.25% to 6.15%" is a range, a rate that was replaced is left out. */
export function rates(r: ReportText): { name: string; of: { lo: number; hi: number; say: string }[] }[] {
  const out: { name: string; of: { lo: number; hi: number; say: string }[] }[] = [];
  for (const d of deals(r)) {
    const words = d.kind.replace(/, replacing .*$/, "").replace(/SOFR plus [\d.]+%/g, "");
    const of = [...words.matchAll(/([\d.]+)%(?: to ([\d.]+)%)?/g)].map((m) => ({ lo: Number(m[1]), hi: Number(m[2] ?? m[1]), say: m[2] ? `${m[1]} to ${m[2]}` : m[1] }));
    if (of.length && /^(Notes|Term loan)/.test(d.kind)) out.push({ name: d.who, of });
  }
  return out.sort((a, b) => Math.min(...a.of.map((q) => q.lo)) - Math.min(...b.of.map((q) => q.lo)));
}
export const rules = (r: ReportText) => tableOf(r, 8, "Date", "Measure", "What it does", "Where it stands").rows;

export const listOf = (r: ReportText, section: number, kind: "ol" | "ul") => {
  const b = r.sections.find((q) => q.n === section)?.blocks.find((q) => q.t === kind);
  if (!b || (b.t !== "ol" && b.t !== "ul")) throw new Error(`section ${section} has no list`);
  return b.items;
};
/** The contractors' table of the companies' section. */
export function suppliers(r: ReportText): string[][] {
  const s = r.sections.find((q) => q.n === 6)!;
  const at = s.blocks.findIndex((b) => b.t === "h" && b.x.some((p) => "s" in p && p.s.startsWith("Contractors and equipment")));
  const t = s.blocks[at + 1];
  if (at < 0 || t?.t !== "table") throw new Error("no table of contractors");
  return t.rows;
}
