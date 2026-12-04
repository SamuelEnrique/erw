// Energy Research Warehouse (ERW) site, chain 805 (session 12405): what the About page shows of the data architecture,
// computed, never typed: the counts from the live catalogue (coverage.csv as the live set holds it) and the source
// registry (sources.csv), and the lineage map from the pages' own list of tables (lib/pages.ts) matched to the
// catalogue's table names. A tool or table that is not public, a battery tool, a game and a held grid are left out
// (lib/reviewer.ts NEVER, Samuel's ruling of 4 December 2026), as are the site's own pages (About, Data, Terms, Email).
import type { CatalogueRow } from "@/lib/data";
import type { Page } from "@/lib/pages";
import { NEVER, reviewerMay } from "@/lib/reviewer";
import { licenseByGrid, licenseByRow, licenseNeeded } from "@/lib/license";

/** A table the page may count as public: the catalogue's public tables less those held whole as "license needed" (lib/license.ts);
 * a table held only for some grids or rows (cost_of_power_monthly: ISO-NE, MISO, NYISO) shows its other rows, so it counts. */
const open = (cat: readonly CatalogueRow[]) =>
  cat.filter((r) => !licenseNeeded(r.table_name) || licenseByGrid(r.table_name) || licenseByRow(r.table_name));

export type LineTool = { href: string; label: string; tables: string[] };
export type LineTable = { name: string; source: string; lastRun: string | null; rows: number | null; sector: string | null; derived: boolean; tools: string[] };
export type Lineage = { tools: LineTool[]; tables: LineTable[] };

const SITE_PAGES = new Set(["/about", "/data", "/terms", "/subscribe", "/digest", "/roundup", "/tour", "/ask"]);   // chain 805: Research and Thesis Builder are tools, named when they read a public table

/** The tables a page names in its list (lib/pages.ts `tables`) that the catalogue holds, in the order named. */
export function tablesOf(page: Pick<Page, "tables">, names: Set<string>): string[] {
  const seen: string[] = [];
  for (const w of page.tables.match(/[a-z][a-z0-9_]{2,}/g) ?? []) if (names.has(w) && !seen.includes(w)) seen.push(w);
  return seen;
}

export function lineage(pages: readonly Page[], cat: readonly CatalogueRow[]): Lineage {
  // a table is named only when it is public and not held, and its name says no battery or storage (lib/reviewer.ts NEVER)
  const names = new Set(open(cat).map((r) => r.table_name).filter((n) => !NEVER.test(n)));
  const tools = pages
    // only a tool a reviewer may open (lib/reviewer.ts reviewerMay: the list, NEVER, the held grids), for everyone
    .filter((p) => !SITE_PAGES.has(p.href) && reviewerMay(p.href) && !NEVER.test(p.label))
    .map((p) => ({ href: p.href, label: p.label, tables: tablesOf(p, names) }))
    .filter((t) => t.tables.length > 0);
  const by = new Map(cat.map((r) => [r.table_name, r]));
  const used = [...new Set(tools.flatMap((t) => t.tables))].sort();
  const tables = used.map((name) => {
    const r = by.get(name)!;
    return { name, source: r.source_report ?? "", lastRun: r.last_run, rows: r.n_rows, sector: r.sector, derived: r.derived === "yes",
      tools: tools.filter((t) => t.tables.includes(name)).map((t) => t.href) };
  });
  return { tools, tables };
}

export type Counts = { tables: number; rows: number; publishers: number; reports: number; newest: string | null };

/** The live counts: public tables and their rows in the catalogue, publishers and reports in the source registry. */
export function counts(cat: readonly CatalogueRow[], sources: readonly { publisher: string; report: string; license?: string }[]): Counts {
  const data = sources.filter((s) => !s.report.startsWith("news stories"));
  cat = open(cat);
  const newest = cat.map((r) => r.last_run).filter((x): x is string => !!x).sort().at(-1) ?? null;
  return { tables: cat.length, rows: cat.reduce((a, r) => a + (r.n_rows ?? 0), 0), publishers: new Set(data.map((s) => s.publisher)).size,
    reports: data.length, newest };
}
