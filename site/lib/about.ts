// Energy Research Warehouse (ERW) site, chain 805 (session 12405): what the About page shows of the data architecture,
// computed, never typed: the counts from the live catalogue (coverage.csv as the live set holds it) and the source
// registry (sources.csv), and the lineage map from the pages' own list of tables (lib/pages.ts) matched to the
// catalogue's table names. A tool or table that is not public, a battery tool, a game and a held grid are left out
// (lib/reviewer.ts NEVER, Samuel's ruling of 4 December 2026), as are the site's own pages (About, Data, Terms, Email).
import type { CatalogueRow } from "@/lib/data";
import type { Page } from "@/lib/pages";
import { NEVER, reviewerMay } from "@/lib/reviewer";
import { gridPrefix, licenseByGrid, licenseByRow, licenseHeldGrids, licenseNeeded } from "@/lib/license";
import { verdictOf } from "@/lib/packages";

/** Session 12410 (window 1's reviewer walk of 4 December 2026, Samuel's ruling: no battery tool is named to a reviewer):
 * the battery tool's own tables (battery_stack_monthly, battery_stack_stress_daily, battery_stack_review_monthly), which
 * /data, /about and /start leave out for every reader (the pages are static). Battery data from a publisher (EIA storage
 * capacity, CAISO's battery series, fuel rows) is not the tool's and stays. The one rule: open() below and /data's
 * Tables and Sources lists (lib/datasources.ts toolHeldSource) read it. */
export const TOOL_HELD_TABLE = /^battery_stack/;

/** The same rule on a source registry id: the ERW's own derivation of a tool-held table ("erw:battery_stack"). */
export function toolHeldSource(source: string | undefined): boolean {
  return !!source && source.startsWith("erw:") && TOOL_HELD_TABLE.test(source.slice(4));
}

/** A table the page may count as public: the catalogue's public tables less those held whole as "license needed" (lib/license.ts);
 * a table held only for some grids or rows (cost_of_power_monthly: ISO-NE, MISO, NYISO) shows its other rows, so it counts.
 * Session 12410 (window 3's hostile read S2): a table held by grid whose every grid is held (isone_dam_zone_prices,
 * nyiso_rtm_zone_prices) shows no row, so it does not count. */
export const open = (cat: readonly CatalogueRow[], now: Date = new Date()) => {
  const held = new Set(licenseHeldGrids(now));
  return cat.filter((r) => {
    if (TOOL_HELD_TABLE.test(r.table_name)) return false;  // session 12410 (window 1's reviewer walk): the battery tool's own tables
    if (!licenseNeeded(r.table_name, now) && verdictOf(r.table_name) === "unsettled") return false;  // session 12410 (M4): /data's rows say "unsettled"
    if (!licenseNeeded(r.table_name, now) || licenseByRow(r.table_name)) return true;
    if (!licenseByGrid(r.table_name)) return false;
    const grids = (r.iso ?? "").split(";").map((g) => gridPrefix(g.trim())).filter(Boolean);
    return grids.length === 0 || grids.some((g) => !held.has(g));
  });
};

/** Session 12410 (S4): a source's publisher, by its id's prefix ("caiso:PRC_INTVL_LMP" is caiso's, however the registry
 * spells the name); eia930 is the EIA's. Null for an id with no prefix (a news outlet). */
const ALIAS: Record<string, string> = { eia930: "eia" };
export function publisherOf(source: string): string | null {
  if (!source.includes(":")) return null;
  const p = source.split(":")[0].trim().toLowerCase();
  return ALIAS[p] ?? p;
}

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
    .map((p) => ({ href: p.href, label: p.menu ?? p.label, tables: tablesOf(p, names) }))   // session 12410 (S13): the menu's name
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

export type Counts = { tables: number; rows: number; publishers: number; reports: number; derived: number; modelRead: number; newest: string | null };

/** The live counts: the tables with public rows and their rows in the catalogue; the outside publishers and their reports
 * that those tables are read from (session 12410, S4: not the whole registry; the ERW's own derivations and research
 * pass, held grids and news outlets left out; a publisher once, by its prefix); and how many of the tables the ERW computes or a model read (S7). */
export function counts(cat: readonly CatalogueRow[], sources: readonly { source: string; publisher: string; report: string; tables?: string }[]): Counts {
  cat = open(cat);
  const names = new Set(cat.map((r) => r.table_name));
  const read = sources.filter((s) => !s.report.startsWith("news stories") && (s.tables ?? "").split(";").some((t) => names.has(t.trim())));
  // the ERW's own derivations and its research pass (many publishers read by hand under one id) are not outside
  // publishers; a held grid (ISO-NE, MISO, NYISO) shows no row of its own, so it is not counted either
  const notOutside = new Set(["erw", "research", ...licenseHeldGrids()]);
  const outside = read.filter((s) => { const p = publisherOf(s.source); return p !== null && !notOutside.has(p); });
  const newest = cat.map((r) => r.last_run).filter((x): x is string => !!x).sort().at(-1) ?? null;
  return { tables: cat.length, rows: cat.reduce((a, r) => a + (r.n_rows ?? 0), 0), publishers: new Set(outside.map((s) => publisherOf(s.source))).size,
    reports: outside.length, derived: cat.filter((r) => r.tier === "derived").length, modelRead: cat.filter((r) => r.tier === "model_extracted").length, newest };
}
