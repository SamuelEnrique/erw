// Chain 800, session 12210 (hostile read D2, Samuel's word of 4 December 2026): the foot of "What a datacenter pays"
// (/cost-of-power) said "Checked against: 8 published figures", a count typed into the page, while only 3 of the 8
// agree; 3 are retail prices with gaps of tens to hundreds of dollars and 2 are the page's assumptions set beside a
// published one. The line now counts what the comparison shows, from the list itself: the table of the section
// "Cross-checks" of docs/methods/datacenter_pays_algorithm.md, the same table the line links to (the site bundles the
// note in content/docs.json, lib/markdown.ts). Pure text work, no React, no import: Node and the tests read this file
// as it is.
//
// The table has no column that classifies a row, so the class is derived from the fields it has, by this rule:
//   0. held: "Our figure" says "license needed" (session 30104): a grid's price that waits for a license is not given in
//      the note, nor its gap, so the row can be counted and not compared.
//   1. assumption: "Our figure" states no price per MWh (the cost of capital, the years counted). The row sets one of
//      the page's defaults beside a published assumption; it is not a price that could agree or differ.
//   2. agree: a price row whose gap (the first signed number of "Gap", ours less theirs) is within AGREE_USD.
//   3. retail: any other price row whose published figure is a retail price, what a class of customers paid
//      ("customers" and "cents per kWh" in "Published figure", EIA's retail series): it includes delivery, so it
//      stands above a wholesale figure by construction.
//   4. differ: any other price row (none today); the line names them when there are any.

/** The tolerance within which a price row counts as agreeing, USD per MWh. */
export const AGREE_USD = 1;

export type CrossKind = "agree" | "retail" | "assumption" | "differ" | "held";
export type CrossRow = { ours: string; published: string; gap: number | null; kind: CrossKind };

/** A markdown cell as a reader sees it: links to their words, no code ticks, no emphasis marks. */
const plain = (s: string) => s.replace(/!?\[([^\]]*)\]\([^)]*\)/g, "$1").replace(/`/g, "").replace(/\*\*?/g, "").replace(/\\\|/g, "|").replace(/\s+/g, " ").trim();
const cells = (line: string) => line.trim().replace(/^\|/, "").replace(/\|$/, "").split(/(?<!\\)\|/).map(plain);

/** The class of one row, by the rule above. */
export function kindOf(ours: string, published: string, gap: number | null): CrossKind {
  if (/license needed/i.test(ours)) return "held";
  if (!/per MWh/i.test(ours)) return "assumption";
  if (gap !== null && Math.abs(gap) <= AGREE_USD) return "agree";
  if (/customers/i.test(published) && /cents per kWh/i.test(published)) return "retail";
  return "differ";
}

/** The rows of the first table under "## Cross-checks" of a method note's markdown; [] when the section or its table
 * is missing (the page then says the list could not be read). */
export function crossChecks(md: string | undefined): CrossRow[] {
  if (!md) return [];
  const lines = md.split(/\r?\n/);
  const at = lines.findIndex((l) => l.trim() === "## Cross-checks");
  if (at < 0) return [];
  const table: string[] = [];
  for (let i = at + 1; i < lines.length && !lines[i].startsWith("## "); i++) {
    if (lines[i].trim().startsWith("|")) table.push(lines[i]);
    else if (table.length) break;
  }
  if (table.length < 3) return [];
  const head = cells(table[0]);
  const col = (name: string) => head.indexOf(name);
  const [o, p, g] = [col("Our figure"), col("Published figure"), col("Gap")];
  if (o < 0 || p < 0 || g < 0) return [];
  return table.slice(2).map((line) => {
    const c = cells(line);
    const m = (c[g] ?? "").match(/^[+-]?\d+(?:\.\d+)?/);
    const gap = m ? Number(m[0]) : null;
    return { ours: c[o] ?? "", published: c[p] ?? "", gap, kind: kindOf(c[o] ?? "", c[p] ?? "", gap) };
  });
}

/** How many rows of each class. */
export function crossCounts(rows: CrossRow[]): Record<CrossKind, number> {
  const n: Record<CrossKind, number> = { agree: 0, retail: 0, assumption: 0, differ: 0, held: 0 };
  for (const r of rows) n[r.kind] += 1;
  return n;
}

/** The words of the counts, for the page's foot: "3 agree within USD 1; 3 are retail prices, which include delivery;
 * 2 are assumptions, set beside the page's own". Each part only when its count is above 0; since session 30104 the rows
 * that wait for a license are counted last. */
export function crossWords(rows: CrossRow[]): string {
  const n = crossCounts(rows);
  const parts: string[] = [];
  if (n.agree) parts.push(`${n.agree} ${n.agree === 1 ? "agrees" : "agree"} within USD ${AGREE_USD}`);
  if (n.retail) parts.push(`${n.retail} ${n.retail === 1 ? "is a retail price, which includes" : "are retail prices, which include"} delivery`);
  if (n.assumption) parts.push(`${n.assumption} ${n.assumption === 1 ? "is an assumption" : "are assumptions"}, set beside the page's own`);
  if (n.differ) parts.push(`${n.differ} ${n.differ === 1 ? "differs" : "differ"} by more than USD ${AGREE_USD}`);
  if (n.held) parts.push(`${n.held} ${n.held === 1 ? "waits" : "wait"} for a license`);
  return parts.join("; ");
}
