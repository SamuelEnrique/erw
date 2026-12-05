"""Chain 805 (session 12410): window 3's hostile read on /about: S2 (a table whose every row is a held grid's is not
counted; "tables with public rows"), S4 (publishers and reports: the outside ones the counted tables are read from,
each publisher once by its source prefix), S6 (the map's claim said of the tools shown), S7 (a line on derived and
model-read tables, counted live), S9 (EIA, said as it is), S13 (the map uses the menu's label), S14 (/grid's list
names the four tables its network view reads); the counts' labels out of styled capitals. Run from the repository root."""
from pathlib import Path


def edit(path, reps):
    p = Path(path)
    s = p.read_text(encoding="utf-8")
    for a, b in reps:
        assert s.count(a) == 1, (path, a[:80], s.count(a))
        s = s.replace(a, b)
    assert chr(0x2014) not in s
    p.write_text(s, encoding="utf-8")


edit("site/lib/about.ts", [
    ('import { licenseByGrid, licenseByRow, licenseNeeded } from "@/lib/license";',
     'import { gridPrefix, licenseByGrid, licenseByRow, licenseHeldGrids, licenseNeeded } from "@/lib/license";'),
    ("""/** A table the page may count as public: the catalogue's public tables less those held whole as "license needed" (lib/license.ts);
 * a table held only for some grids or rows (cost_of_power_monthly: ISO-NE, MISO, NYISO) shows its other rows, so it counts. */
const open = (cat: readonly CatalogueRow[]) =>
  cat.filter((r) => !licenseNeeded(r.table_name) || licenseByGrid(r.table_name) || licenseByRow(r.table_name));""",
     """/** A table the page may count as public: the catalogue's public tables less those held whole as "license needed" (lib/license.ts);
 * a table held only for some grids or rows (cost_of_power_monthly: ISO-NE, MISO, NYISO) shows its other rows, so it counts.
 * Session 12410 (window 3's hostile read S2): a table held by grid whose every grid is held (isone_dam_zone_prices,
 * nyiso_rtm_zone_prices) shows no row, so it does not count. */
export const open = (cat: readonly CatalogueRow[], now: Date = new Date()) => {
  const held = new Set(licenseHeldGrids(now));
  return cat.filter((r) => {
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
}"""),
    ("    .map((p) => ({ href: p.href, label: p.label, tables: tablesOf(p, names) }))",
     "    .map((p) => ({ href: p.href, label: p.menu ?? p.label, tables: tablesOf(p, names) }))   // session 12410 (S13): the menu's name"),
    ("""export type Counts = { tables: number; rows: number; publishers: number; reports: number; newest: string | null };

/** The live counts: public tables and their rows in the catalogue, publishers and reports in the source registry. */
export function counts(cat: readonly CatalogueRow[], sources: readonly { publisher: string; report: string; license?: string }[]): Counts {
  const data = sources.filter((s) => !s.report.startsWith("news stories"));
  cat = open(cat);
  const newest = cat.map((r) => r.last_run).filter((x): x is string => !!x).sort().at(-1) ?? null;
  return { tables: cat.length, rows: cat.reduce((a, r) => a + (r.n_rows ?? 0), 0), publishers: new Set(data.map((s) => s.publisher)).size,
    reports: data.length, newest };
}""",
     """export type Counts = { tables: number; rows: number; publishers: number; reports: number; derived: number; modelRead: number; newest: string | null };

/** The live counts: the tables with public rows and their rows in the catalogue; the outside publishers and their reports
 * that those tables are read from (session 12410, S4: not the whole registry; the ERW's own derivations and news outlets
 * left out; a publisher once, by its prefix); and how many of the tables the ERW computes or a model read (S7). */
export function counts(cat: readonly CatalogueRow[], sources: readonly { source: string; publisher: string; report: string; tables?: string }[]): Counts {
  cat = open(cat);
  const names = new Set(cat.map((r) => r.table_name));
  const read = sources.filter((s) => !s.report.startsWith("news stories") && (s.tables ?? "").split(";").some((t) => names.has(t.trim())));
  const outside = read.filter((s) => { const p = publisherOf(s.source); return p !== null && p !== "erw"; });
  const newest = cat.map((r) => r.last_run).filter((x): x is string => !!x).sort().at(-1) ?? null;
  return { tables: cat.length, rows: cat.reduce((a, r) => a + (r.n_rows ?? 0), 0), publishers: new Set(outside.map((s) => publisherOf(s.source))).size,
    reports: outside.length, derived: cat.filter((r) => r.tier === "derived").length, modelRead: cat.filter((r) => r.tier === "model_extracted").length, newest };
}"""),
])

edit("site/app/about/page.tsx", [
    ('{ n: 1, title: "Read", line: "A connector reads the publisher\'s own file and keeps it exactly as received." },',
     '{ n: 1, title: "Read", line: "A connector reads the publisher\'s own file and keeps a copy exactly as received." },'),
    ("""            Two things. Every source is standardized and consolidated into one shape. And one context layer, the same
            tables for every tool, is what each tool draws on.""",
     """            Two things. Every source is standardized and consolidated into one shape. And one context layer: the tools
            below read the same tables, never a copy of their own."""),
    ('{ k: "Public tables", v: n(c.tables) },', '{ k: "Tables with public rows", v: n(c.tables) },'),
    ('<dt className="text-xs font-semibold uppercase tracking-wide">{x.k}</dt>', '<dt className="text-xs font-semibold">{x.k}</dt>'),
    ('<Tip label="the counts" id="about-counts">Public tables are those every source allows the ERW to republish; a table licensed for internal use is counted in the warehouse but not here. Publishers and reports are those of the data sources in the registry, news outlets left out.</Tip>',
     '<Tip label="the counts" id="about-counts">A table is counted when some of its rows may be republished; rows a publisher has not cleared are held, and a table whose every row is held is not counted. Publishers and reports are the outside ones these tables are read from, each publisher once; the ERW\'s own derivations and news outlets are left out.</Tip>'),
    ("""          <p className="mt-4 max-w-[68ch] text-sm leading-relaxed">
            A table is public only when every one of its sources allows republication.""",
     """          {c ? (
            <p className="mt-4 max-w-[68ch] text-sm leading-relaxed" data-about-kinds="1">
              Of the {n(c.tables)} tables, {n(c.derived)} are computed by the ERW from other tables and {n(c.modelRead)} hold
              fields a model read from filings or news. Each table says which, and the validator checks every one.
            </p>
          ) : null}
          <p className="mt-4 max-w-[68ch] text-sm leading-relaxed">
            A row is shown only when its publisher allows republication."""),
])

edit("site/lib/glossary.ts", [
    ("the federal statistics agency for energy; most ERW tables come from it.",
     "the federal statistics agency for energy; more ERW tables come from it than from any other publisher."),
])

edit("site/lib/pages.ts", [
    ("grid_network_nodes, grid_network_links and, for a grid's own blocks,",
     "grid_network_nodes, grid_network_links, eia930_daily_demand, eia930_daily_interchange, eia930_event_hourly_interchange, carbon_intensity_daily and, for a grid's own blocks,"),
])
print("ok")
