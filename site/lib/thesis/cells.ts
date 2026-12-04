// Energy Research Warehouse (ERW) site, chain 805 (session 12410): window 3's hostile read T12 and T14 on /thesis,
// mended where the page draws a stored report (components/thesis/Report.tsx, a server component), so the reports
// already written read right too. The builder writes them right from its next run (warehouse/thesis/run.py).
import { DOCS } from "@/lib/markdown";
import type { Cell } from "@/lib/thesis/types";

const NOT_OUTSIDE = new Set(["erw", "research"]);

/** The outside publishers an ERW table is read from: the license record's, which follows a derived table to the tables
 * it is computed from (warehouse/metadata/license_tables.csv); else the registry's rows that name the table, each once. */
export function publishersOf(table: string, sources: readonly { source: string; publisher: string; tables?: string }[] = DOCS.sources,
  record: Record<string, string[]> | undefined = sources === DOCS.sources ? DOCS.table_publishers : undefined): string[] {
  const held = (record?.[table] ?? []).filter((p) => !/^(ERW|Energy Research Warehouse)/.test(p));
  if (held.length) return held;
  const out: string[] = [];
  for (const s of sources) {
    const prefix = s.source.includes(":") ? s.source.split(":")[0].toLowerCase() : null;
    if (!prefix || NOT_OUTSIDE.has(prefix)) continue;
    if (!(s.tables ?? "").split(";").map((t) => t.trim()).includes(table)) continue;
    if (!out.includes(s.publisher)) out.push(s.publisher);
  }
  return out;
}

/** T12: "Source: ERW table x, retrieved ..." names the table's publishers first, as their licenses ask (Berkeley Lab's
 * CC BY 4.0): "Source: Lawrence Berkeley National Laboratory, via ERW table x, retrieved ...". Any other line as it is. */
export function erwSourceLine(line: string, sources?: readonly { source: string; publisher: string; tables?: string }[]): string {
  const m = line.match(/^Source: ERW table ([a-z0-9_]+)/);
  if (!m) return line;
  const who = publishersOf(m[1], sources);
  if (!who.length) return line;
  const names = who.length === 1 ? who[0] : `${who.slice(0, -1).join(", ")} and ${who.at(-1)}`;
  return line.replace(/^Source: ERW table/, `Source: ${names}, via ERW table`);
}

/** T14: an amount with its currency written twice ("66 million USD USD") once; one with no figure ("not disclosed USD")
 * is the "not disclosed" mark. Any other cell as it is. */
export function oneAmount(cell: Cell | null | undefined): Cell | null | undefined {
  if (typeof cell !== "string") return cell;
  const s = cell.trim();
  if (/^not disclosed\b/i.test(s)) return { missing: "not_disclosed", note: "The sources give no amount for this round." };
  const m = s.match(/^(.*\b([A-Z]{3}))\s+\2$/);
  return m ? m[1] : cell;
}

/** T14: a sentence the report gives several companies word for word is shown at its first; at the others, a mark. */
export function sameAs(cell: Cell | null | undefined, earlier: (Cell | null | undefined)[]): Cell | null | undefined {
  if (typeof cell !== "string" || cell.trim().length < 40) return cell;
  return earlier.some((e) => typeof e === "string" && e.trim() === cell.trim())
    ? { missing: "not_held", note: "The report gives this company the same sentence as a company above; it is shown once." }
    : cell;
}
