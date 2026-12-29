import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";  // session 67: every link passes the release gate
import { CopyLine } from "@/components/CopyLine";  // session 1015
import { NoData } from "@/components/NoData";
import { Num } from "@/components/Num";
import { Section } from "@/components/Section";
import { catalogue } from "@/lib/data";
import { open } from "@/lib/about";  // session 12410 (M3, S1): the one count of tables with public rows
import { counts } from "@/lib/about";  // session 14000: the site's counts under the warehouse's, as /about and /start count
import { lineage } from "@/lib/about";  // session 14000 (look B, the mockup "Data"): the tables Datacenters reads, as /about's map names them
import { PAGES } from "@/lib/pages";
import { tableListed } from "@/lib/about";  // session 12410 (window 1's reviewer walk): the battery tool's own tables, not listed; session 13520 (LB51): the battery, storage and shoulder tables too
import { count, day, utc } from "@/lib/format";
import { DOCS, render } from "@/lib/markdown";
import { attempt } from "@/lib/supabase";
import { scrollRegion } from "@/lib/cells";   // session 1586: the scrolling <pre> blocks reachable by keyboard (AccessLint, 67 on /data)
import site from "@/data/site.json";
import correctionsJson from "@/data/corrections.json";  // chain 1010 (LIB-12): the corrections to the ERW's own tables, each figure worked out by warehouse/derived/corrections.py
import { siteOpen } from "@/lib/openpages";  // session 30076: a visitor may download once the site is open
import { fullView } from "@/lib/fullview";             // chain 800, session 13012 (P8): the internal view's form alone (lib/fullpaths.ts)
import { withoutRepoText } from "@/lib/repolinks";
import { Tip } from "@/components/tool/ToolPage";
import { notesByTool, publishers, type Publisher } from "@/lib/datasources";
import { CostTable, Fold, WarehouseCounts, type CostColumn, type CostRow } from "@/components/look";  // chain 800 (session 13051, look B): the publishers
import { TIER_LABEL, TIER_TITLE, isModelExtracted } from "@/lib/tiers";
import { LICENSE_NEEDED, licenseNeeded, licensePublishers } from "@/lib/license";  // session 207: "license needed" from 20 October 2026
import { noteTitle } from "@/lib/notetitle";  // session 13508 (first-visit /data FD33): one title rule with the method pages
import { PACKAGES_CITATION, PANELS, oneLineCalls, refusal, verdictOf } from "@/lib/packages";  // sessions 1007, 1008

export const revalidate = 3600;
export const metadata: Metadata = { title: "Data and methods" };

const title = noteTitle;

// chain 1010 (LIB-12): one row a correction, newest first: the day, the tables, what was wrong, one figure before and after
type Correction = { id: string; day: string; day_words: string; tables: string[]; wrong: string; of: string; unit: string; decimals: number; old: number; new: number; note: string };
const CORRECTIONS = correctionsJson.rows as unknown as Correction[];
const figure = (v: number, decimals: number) => v.toLocaleString("en-US", { minimumFractionDigits: decimals, maximumFractionDigits: decimals });

/** The data standard's three shape sections (series, entities, events), for the data dictionary. Session 13508
 * (first-visit /data FD3 to FD5): the slice ends before "Provenance tiers" (the Tier tip says the rule), and the cells'
 * session and decision numbers are left out on the page; the standard keeps them. */
function dictionary(md: string): string {
  const a = md.indexOf("## Shape (a)");
  const b = md.indexOf("## Provenance tiers", a);
  return a < 0 ? "" : md.slice(a, b < 0 ? undefined : b).replace(/^## /gm, "### ")
    .replace(/Session \d+: (\w)/g, (_m, c: string) => c.toUpperCase())
    .replace(/(and )?since session \d+ \(Decision \d+\) /g, "").replace(/ \(Decision \d+\)/g, "");
}

/** Session 13508 (first-visit /data FD31): a report line without the registry's builder's brackets (a pause, a terms
 * note) or a session number; the registry keeps its words. */
function plainReport(r: string): string {
  return r.replace(/\s*\[(?:PAUSED|terms:|the publisher)[^\]]*\]/g, "").replace(/\s*\(sessions? \d+[^)]*\)/g, "");
}

/** Session 12410 (window 3's hostile read M4): a table's one status on its row, from the license record: "license needed"
 * (lib/license.ts), else the packages' verdict for a table that is not public ("unsettled", lib/packages.ts), else the
 * catalogue's license. The License, Download and In your tools columns all say it. */
function rowStatus(r: { table_name: string; license: string }): string {
  if (licenseNeeded(r.table_name)) return LICENSE_NEEDED;
  if (refusal(r.table_name)) return verdictOf(r.table_name);
  return r.license;
}

/** Session 14000 (look B, the mockup "Data"): a source's report as the table "What Datacenters reads" writes it: the
 * registry's words without the builder's brackets (plainReport) and without the repository path in parentheses, which the
 * Kind cell links as the method note instead. */
function readsReport(r: string): string {
  return plainReport(r).replace(/\s*\(docs\/[^)]*\)/g, "");
}
/** The method note a source's report names ("(docs/methods/cost_of_power.md)"), when the site holds it. */
function readsMethod(r: string): string | null {
  const m = r.match(/docs\/methods\/([a-z0-9_]+)\.md/);
  return m && DOCS.methods[m[1]] ? m[1] : null;
}
const READS_COLUMNS: CostColumn[] = [
  { key: "table", label: "Table" },
  { key: "read", label: "Last read" },   // session 14000: the mockup's column; the report, the same for each, is said once under the table
  { key: "kind", label: "Kind" },
];

/** Chain 800, session 13012 (P8): what a reviewer's form of the page says where the install lines stand (they name the
 *  repository). Words for Samuel's ruling. */
const INSTALL_HELD = "The install lines name the ERW's code repository, which this copy of the page does not link.";
/** Chain 800 (session 13051, look B, Samuel's choice of 5 December 2026; the brand read's change 2 for /data): the
 * publishers as CostTable rows, the publisher in the first column (the one bold column, in ink), the reports and the day
 * in grey, the license written only where it is not public, the column's header saying so. Window 2's words (row 36:
 * plainReport, "Last updated") unchanged. */
const SOURCE_COLUMNS: CostColumn[] = [
  { key: "publisher", label: "Publisher" },
  { key: "reports", label: "Reports" },
  { key: "license", label: "License, where not public" },
  { key: "tables", label: "Tables", numeric: true },
  { key: "newest", label: "Last updated" },
];
/** A publisher with no table in the list has no table count and no day. */
const OTHER_COLUMNS: CostColumn[] = SOURCE_COLUMNS.slice(0, 3);

function sourceRows(list: readonly Publisher[]): CostRow[] {
  return list.map((p) => ({
    key: p.publisher,
    cells: {
      publisher: p.publisher,
      reports: (
        <div className="text-xs text-muted">
          {p.reports.length === 1 ? plainReport(p.reports[0]) : <details><summary className="cursor-pointer">{p.reports.length} reports</summary><ul className="mt-1">{p.reports.map((r) => <li key={r}>{plainReport(r)}</li>)}</ul></details>}
        </div>
      ),
      // blank only when every license is public; a mix is written whole, so "internal" never stands for "internal, public"
      license: p.licenses.every((l) => l === "public") ? "" : p.licenses.join(", "),
      tables: p.tables,
      newest: p.newest ? <span className="whitespace-nowrap text-xs text-muted">{day(p.newest)}</span> : "",
    },
  }));
}

export default async function Data() {
  const read = await attempt(catalogue);
  // session 12410 (window 1's reviewer walk): the battery tool's own tables (lib/about.ts TOOL_HELD_TABLE) are not listed,
  // for every reader, so the Tables list, its count and open() (the count /about and /start share) agree
  // session 13520 (laptop audit LB51): and every battery, storage or shoulder table, by the Sources list's rule (lib/toolheld.ts tableListed)
  const cat = read.ok ? { ...read, data: read.data.filter((r) => tableListed(r)) } : read;
  // session 12410 (window 3's hostile read M5): each source's license from the license record (lib/datasources.ts sourceLicense)
  const pubs = publishers(DOCS.sources, cat.ok ? cat.data : [], DOCS.license_verdicts ?? []);
  // session 13051 (look B): the publishers with a table in the Tables list first, the rest folded; one list, two parts
  const withTables = pubs.filter((p) => p.tables > 0);
  const others = pubs.filter((p) => p.tables === 0);
  const byTool = notesByTool();
  // session 13508 (FD12): the tables open() counts as having public rows, so a held-for-some-grids table reads Held in part
  const openNames = new Set(cat.ok ? open(cat.data).map((r) => r.table_name) : []);
  // session 12410 (M9): the list of every method note is gone, for every reader, as window2.md planned: the page is
  // static (revalidate) and reading the reviewer's cookie here would make it dynamic; the notes by tool stay
  // Chain 800, session 13012 (Samuel's word of 5 December 2026, P8: no repository link in a reviewer's view): the page stays
  // static and is built without the repository's links, addresses and install lines; the internal view's form, drawn at
  // /internal/full/data for the internal cookie alone (lib/fullpaths.ts), keeps them. `gh` draws a repository file: a link
  // in the internal view's form, its name alone in the reviewer's
  const full = fullView();
  const down = full || siteOpen();
  const gh = (file: string, words: string) => (full ? <a href={`${site.repository}/blob/main/${file}`}>{words}</a> : <code className="font-mono" data-repo-file={file}>{words}</code>);
  const refused = (table: string) => { const r = refusal(table); return r && !full ? withoutRepoText(r) : r; };
  // session 14000 (look B, the mockup "Data"): the tables the Datacenters tool names (lib/pages.ts), as /about's lineage map
  // reads them (lib/about.ts lineage: public, not held, no battery or storage name, a tool a reviewer may open), each with
  // its publisher and report from the source registry (sources.csv) and its kind from the catalogue's derived flag
  const dcTool = cat.ok ? lineage(PAGES, cat.data).tools.find((t) => t.href === "/cost-of-power") : undefined;
  const dcRows: CostRow[] = dcTool && cat.ok ? dcTool.tables.map((name) => {
    const r = cat.data.find((x) => x.table_name === name)!;
    const src = DOCS.sources.find((x) => x.source === r.source_report);
    const method = src ? readsMethod(src.report) : null;
    const kind = r.derived === "yes" ? "Derived" : "Source";
    return { key: name, cells: {
      table: <a href={`#${name}`} className="font-mono text-[13px] font-normal">{name}</a>,
      read: r.last_run ? new Date(r.last_run).toLocaleDateString("en-GB", { day: "numeric", month: "short", year: "numeric", timeZone: "UTC" }) : <span className="text-muted">not stated</span>,
      kind: method ? <Link href={`/data/methods/${method}`}>{kind}</Link> : <span className="text-muted">{kind}</span>,
    } };
  }) : [];
  // the publisher and report of each, said once: the three Datacenters tables share one (the cost-of-power method)
  const dcReports = dcTool && cat.ok ? [...new Set(dcTool.tables.map((name) => {
    const r = cat.data.find((x) => x.table_name === name)!;
    const src = DOCS.sources.find((x) => x.source === r.source_report);
    return src ? `${src.publisher}. ${readsReport(src.report)}` : r.source_report ?? "";
  }).filter(Boolean))] : [];
  return (
    <Brand>
      {/* chain 805 (session 12405, part C 2): one clean index, the sources and the method notes first; the words that were
          grey under the title are in the tip, unchanged */}
      {/* session 14000 (look B, the mockup "Data"): the title in ink at 38 px with the views at its right (About, Data and
          methods, Terms), the line under it in the body face at 17 px in place of a second serif headline */}
      <div className="mb-3 flex flex-wrap items-baseline justify-between gap-x-8 gap-y-3 border-b border-rule pb-4">
        <h1 className="m-0 font-serif text-[32px] font-semibold leading-tight text-ink sm:text-[38px]">Data and methods</h1>
        <nav aria-label="Views" className="flex flex-wrap items-baseline gap-x-6 gap-y-1 text-[15px]" data-data-views="1">
          <Link href="/about">About</Link>
          <span aria-current="page" className="border-b-2 border-accent pb-0.5 font-semibold text-ink">Data and methods</span>
          <Link href="/terms">Terms</Link>
        </nav>
      </div>
      <p className="mb-6 max-w-[68ch] text-[17px] leading-normal">
        Every table in the site&apos;s catalogue, the publisher it comes from, and how each tool computes what it shows.
        <Tip label="what is listed" id="data-listed">
          The tables in the site&apos;s catalogue, open or held for a license. Tables licensed for internal use only are not listed, and
          neither is a public table the site does not yet carry:{" "}
          {gh("warehouse/metadata/coverage.csv", "coverage.csv")} lists every table of the warehouse.
        </Tip>
      </p>
      {/* session 30015 (row BW12 of the value read): the citation a reader can make today, where the page begins */}
      <p className="mb-6 max-w-[68ch] text-sm leading-normal" data-cite-today="1">
        <strong>To cite a table today,</strong> copy the line that begins <code className="font-mono"># Cite:</code> at the top of its CSV. It names the
        publisher&apos;s report, the table and the day you downloaded it. When version 1 is released, a citation will also name the Redivis dataset and its version.
      </p>
      {/* session 14000 (Samuel's word of 5 December 2026): the whole warehouse as STATUS.md has it, then what the site's tools
          read, the one part /start and /about draw (components/look/WarehouseCounts.tsx) */}
      <div className="mb-8">
        <WarehouseCounts size="sm" status={DOCS.warehouse_status} site={read.ok ? (({ tables, rows }) => ({ tables, rows }))(counts(read.data, DOCS.sources)) : null} />
      </div>
      {/* session 13051 (look B): the index in the page's new order; its words are window 2's */}
      {/* session 14000 (look B, the mockup "Data"): under the counts, the tables one tool reads and where each comes from;
          no figure of its own (the rows of each table stay in "Every table" below), so nothing on the page is drawn twice */}
      {dcTool && dcRows.length ? (
        <section aria-label="What Datacenters reads" className="mb-8" data-data-reads={dcRows.length}>
          <h2 className="mb-2 font-serif text-[22px] font-semibold text-ink">What <Link href={dcTool.href}>{dcTool.label}</Link> reads, and where it comes from</h2>
          <CostTable caption="What Datacenters reads" columns={READS_COLUMNS} rows={dcRows}
            source={<>{dcReports.length ? <>Where they come from: {dcReports.join("; ")}. </> : null}A source table holds a publisher&apos;s own figures in the ERW&apos;s shape. A derived table is computed from source
              tables, and its method note says how. Source: the tables the {dcTool.label} page names, the ERW&apos;s catalogue of its own
              tables and its source registry.</>} />
        </section>
      ) : null}
      <nav aria-label="On this page" className="mb-8 flex flex-wrap gap-x-4 gap-y-1 text-sm">
        <a href="#methods">Method notes</a><a href="#coverage">Tables</a><a href="#sources">Sources</a><a href="#access">Access</a><a href="#tools">Python, Stata, R</a><a href="#dictionary">Data dictionary</a><a href="#corrections">Corrections</a>
      </nav>

      {/* session 13051 (look B; the brand read's change 1 for /data): the page opens on the method notes and the tables; the
          publishers follow the tables, those with a table in the list first and the rest in a Fold */}
      <Section title="Method notes, by tool" id="methods">
        <dl className="grid gap-x-8 gap-y-3 sm:grid-cols-2 lg:grid-cols-3" data-notes-by-tool={byTool.length}>
          {byTool.map((t) => (
            <div key={t.href} className="min-w-0">
              <dt className="text-sm font-semibold"><Link href={t.href}>{t.label}</Link></dt>
              {t.methods.map((m) => <dd key={m} className="text-sm"><Link href={`/data/methods/${m}`}>{title(DOCS.methods[m] ?? "") || m}</Link></dd>)}
            </div>
          ))}
        </dl>
      </Section>

      {/* session 12410 (window 3's hostile read M3 and S1): one count with About and Start (lib/about.ts open): the tables with
          public rows, and the rest held whole for a license, not called public */}
      <Section title="Tables" id="coverage" aside={cat.ok ? <span data-data-counts="1">{count(cat.data.length)} tables: {count(open(cat.data).length)} with public rows, {count(cat.data.length - open(cat.data).length)} held whole for a license</span> : null}>
        {!cat.ok ? (
          <NoData what="the coverage table" reason={cat.reason} />
        ) : (
          // session 14000 (look B, the mockup "Data"): the long table of every table folds, closed, under one row; the
          // count above it stays where it was. Its rows, figures, check keys and notes are unchanged inside
          <Fold label="Every table" value="its dates, rows, source report, license and download">
          <div className="overflow-x-auto">
            <table className="w-full border-collapse text-sm">
              <thead>
                <tr className="border-b border-rule text-left text-xs text-muted">
                  <th className="py-1 pr-3 font-normal">Table</th>
                  <th className="py-1 pr-3 font-normal">Sector</th>
                  <th className="py-1 pr-3 font-normal">Interval</th>
                  <th className="py-1 pr-3 font-normal">First (UTC)</th>
                  <th className="py-1 pr-3 font-normal">Last (UTC)</th>
                  <th className="py-1 pr-3 font-normal">Last updated (UTC)</th>
                  <th className="py-1 pr-3 text-right font-normal">Rows</th>
                  <th className="py-1 pr-3 font-normal">Source report</th>
                  <th className="py-1 pr-3 font-normal">License</th>
                  <th className="py-1 pr-3 font-normal">Tier</th>
                  <th className="py-1 pr-3 font-normal">Download</th>
                  <th className="py-1 pr-3 font-normal">Code</th>
                </tr>
              </thead>
              <tbody>
                {cat.data.map((r) => (
                  <tr key={r.table_name} id={r.table_name} className="border-b border-rule/60 align-top target:bg-panel">
                    {/* session 416: the table's name is the row's header, a th, so that it stays in place beside its column's
                        head when the figures scroll sideways on a phone (tokens.css keeps a first th in place, not a td) */}
                    <th scope="row" className="py-1 pr-3 text-left align-top font-mono text-xs font-normal">
                      {r.table_name}
                    </th>
                    <td className="py-1 pr-3 text-xs">{(r.sector ?? "").split(";").join(", ")}</td>
                    <td className="py-1 pr-3 text-xs">{r.interval}</td>
                    <td className="py-1 pr-3 text-xs whitespace-nowrap">{day(r.ts_min)}</td>
                    <td className="py-1 pr-3 text-xs whitespace-nowrap">{day(r.ts_max)}</td>
                    {/* session 410: the table's last run, coverage.csv's last_run as the loader put it in the catalogue */}
                    <td className="py-1 pr-3 text-xs whitespace-nowrap" title={r.last_run ? utc(r.last_run) : undefined}>
                      {r.last_run ? day(r.last_run) : <span className="text-muted" title="coverage.csv records no run for this table">not recorded</span>}
                    </td>
                    <td className="py-1 pr-3 text-right tabular-nums">
                      <Num check={`catalogue|${r.table_name}|n_rows`} raw={r.n_rows ?? ""}>
                        {count(r.n_rows)}
                      </Num>
                    </td>
                    {/* session 1008: a floor to the column's width, so the column added after it does not squeeze it to a few letters */}
                    <td className="min-w-[9rem] py-1 pr-3 font-mono text-xs break-all">{r.source_report}</td>
                    <td className="py-1 pr-3 text-xs">
                      {licenseNeeded(r.table_name) ? (
                        <span title={`${licensePublishers(r.table_name).join("; ")}: the publisher's own page asks for permission; none is recorded yet`}>{LICENSE_NEEDED}</span>
                      ) : refusal(r.table_name) ? (
                        <span title="The license record has not settled this table's terms; it is not public until it does">{rowStatus(r)}</span>
                      ) : (
                        r.license
                      )}
                    </td>
                    <td className="py-1 pr-3 text-xs whitespace-nowrap" title={r.tier ? TIER_TITLE[r.tier] : undefined}>
                      {r.tier ? (isModelExtracted(r.tier) ? <strong className="font-semibold">{TIER_LABEL[r.tier]}</strong> : TIER_LABEL[r.tier] ?? r.tier) : ""}
                    </td>
                    <td className="py-1 pr-3 text-xs whitespace-nowrap">
                      {/* session 12410 (window 3's hostile read M4, M11): a table not public is held, never linked; no row links
                          Redivis until version 1 is released */}
                      {/* session 13508 (first-visit /data FD16, FD12, FD1): the License cell says the status; here one word */}
                      {licenseNeeded(r.table_name) ? (
                        <span className="text-muted" data-held={openNames.has(r.table_name) ? "part" : "whole"}>{openNames.has(r.table_name) ? "Held in part" : "Held"}</span>
                      ) : refusal(r.table_name) ? (
                        <span className="text-muted" data-held="unsettled">Held</span>
                      ) : r.in_live_set === "yes" ? (
                        // session 13516 (laptop audit LB40): drawn on the server for the internal view's form alone, so a
                        // reviewer's HTML holds no download address (the form is marked by lib/fullview.ts)
                        down ? <a href={`/api/download?table=${r.table_name}`}>Download CSV</a> : <span>On this site</span>
                      ) : (
                        <span className="text-muted" title="Not in the site's live set; Redivis version 1 is pending release">Not yet released</span>
                      )}
                    </td>
                    {/* session 1008: the three one-line calls (lib/packages.ts), or the packages' refusal of a table not public */}
                    <td className="py-1 pr-3 text-xs whitespace-nowrap" data-tool-lines={r.table_name}>
                      {refusal(r.table_name) ? (
                        <details>
                          <summary className="cursor-pointer text-muted">Not public ({rowStatus(r)})</summary>
                          <p className="mt-1 w-64 whitespace-normal break-words">{refused(r.table_name)}</p>
                        </details>
                      ) : (
                        <details>
                          <summary className="cursor-pointer">Show the code</summary>
                          <pre className="mt-1 overflow-x-auto border border-rule bg-panel p-1 font-mono text-xs" {...scrollRegion(`The calls for ${r.table_name} in Python, Stata and R`)}>
                            {[oneLineCalls(r.table_name).python, oneLineCalls(r.table_name).stata, oneLineCalls(r.table_name).r].join("\n")}
                          </pre>
                        </details>
                      )}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          </Fold>
        )}
        {/* session 13508 (first-visit /data FD18): the source of the counts and dates in words, no file path */}
        <p className="mt-2 text-xs text-muted" data-data-source="1">
          Source: the ERW&apos;s catalogue of its own tables. Interval is the time between rows; snapshot is a table with one row a
          thing. First and Last are the first and last row; Last updated is the day the table was last refreshed.
        </p>
        {/* FD19: one mark after each word it explains */}
        <p className="mt-2 text-sm">About the columns: tier
        <Tip label="the tier column" id="data-tier">
          Tier is where a table&apos;s numbers come from: <strong className="font-normal">source</strong>, as the publisher published them;{" "}
          <strong className="font-normal">derived</strong>, computed by the ERW from other tables, with a method in the methods pages; or{" "}
          <strong className="font-semibold">model-extracted</strong>, where at least one field was written by a model reading news, filings or the
          web, not published by a source. Cite a model-extracted number with its linked source.
        </Tip>
        , downloads
        <Tip label="downloads" id="data-download">
          Download CSV, where a row offers it, gives the rows this site holds, up to 500,000 rows; for prices, the last 35 days. A row
          that reads On this site has no download open yet. Full history is on Redivis only for the tables version 1 lists, and
          version 1 is pending release.
        </Tip>
        {/* session 312: the citation line of release v1 (docs/redivis/release-v1.md, "How to cite v1"); the date is added at the click */}
, how to cite a table
        <Tip label="how to cite a table" id="data-cite">
          How to cite a table: the publisher, the report, then &ldquo;via the Energy Research Warehouse (ERW), table{" "}
          <code className="font-mono">&lt;table&gt;</code>, Redivis dataset <code className="font-mono">energy_research_warehouse</code>, version v1&rdquo;,
          with the date of the release. Version: v1, pending release; each table&apos;s own line is in the release&apos;s{" "}
          {gh("docs/redivis/release-v1/tables.csv", "table list")}. The packages below write another
          dataset&apos;s name, <code className="font-mono">datapages.erw</code>, the copy prepared under the Stanford organization (its own{" "}
          {gh("docs/redivis/release-v1-stanford/tables.csv", "table list")}); this page links and cites{" "}
          <code className="font-mono">energy_research_warehouse</code>. {/* chain 1010, LIB-06: the hover said neither dataset is released; one table of datapages.erw is (docs/redivis/doi_record.json) */}
          <code className="font-mono">datapages.erw</code> has one released version, v1.0, which holds one table: the hourly demand of the seven US
          ISOs for 2019 to 2025 (DOI 10.57761/4f55-6d55). Every other table is in a draft, so a citation names the dataset the table was read from.
        </Tip>
        .</p>
      </Section>

      {/* session 13051 (look B): the publishers whose tables are in the list above, in a CostTable; the rest in a Fold that
          says their count. Both counted from the one list the aside counts (lib/datasources.ts publishers), never typed */}
      <Section title="Sources, by publisher" id="sources" aside={<>{count(pubs.length)} names in the source registry</>}>
        {/* session 14000 (look B, the mockup "Data"): the publishers fold under one row, as the mockup's "Every publisher" */}
        <Fold label="Every publisher" value="its tables, source reports and license">
        <div data-sources-index={pubs.length} data-sources-listed={withTables.length}>
          {withTables.length > 0 ? (
            <CostTable caption="The sources by publisher" columns={SOURCE_COLUMNS} rows={sourceRows(withTables)} fmt={(v) => count(v)} />
          ) : null}
          {others.length > 0 ? (
            <div className="mt-4" data-sources-other={others.length}>
              <Fold label="Other publishers" value={`${count(others.length)}, with no table in the list above`}>
                <CostTable caption="The other publishers, with no table in the list above" columns={OTHER_COLUMNS} rows={sourceRows(others)} />
              </Fold>
            </div>
          ) : null}
        </div>
        </Fold>
      </Section>

      <Section title="Access" id="access">
        {/* session 13508 (first-visit /data FD22 to FD25): Redivis alone, in plain words; no link to a dataset that is not
            open; the package's install lines stand in the Python panel below */}
        <div className="min-w-0">
          <h3 className="mb-1 text-lg">Redivis</h3>
          <p className="mb-2 max-w-[68ch] text-sm">
            The tables in version 1, with full history (version 1 is not released yet):{" "}
            <code className="font-mono">{site.redivis.dataset}</code> on Redivis.
          </p>
          <p className="max-w-[68ch] text-sm">
            Version 1 awaits release; until then the dataset is not open. This site holds part of the warehouse: the last 35 days
            of power prices, demand, generation and emissions, and the smaller tables whole.
          </p>
        </div>
      </Section>

      {/* session 1007 (chain 070): the three packages, every line the specification's or a package README's (lib/packages.ts) */}
      <Section title="Use the ERW in your tools" id="tools">
        <p className="mb-3 max-w-3xl text-sm">
          <Link href="/data/methods/packages">Method note</Link>.
        </p>
        {/* session 14000 (look B, the mockup "Data"): the three packages' panels fold under one row */}
        <Fold label="Python, Stata and R" value="the calls for each package">
        <div className="grid grid-cols-1 gap-6 md:grid-cols-3 [&>*]:min-w-0" data-tools="1">
          {PANELS.map((p) => (
            <div key={p.name}>
              <h3 className="mb-1 text-lg">{p.name}</h3>
              {/* session 1015: each line with a control that copies it (components/CopyLine.tsx) */}
              {/* chain 800, session 13012 (P8): each install line and README names the repository: the internal view's form alone */}
              {full ? (
                <div className="grid grid-cols-1 gap-1 border border-rule bg-panel p-2">
                  {p.install.map((ln) => <CopyLine key={ln} line={ln} />)}
                </div>
              ) : <p className="text-xs" data-install-held="1">{INSTALL_HELD}</p>}
              <div className="mt-2 grid grid-cols-1 gap-1 border border-rule bg-panel p-2">
                {p.calls.map((ln) => <CopyLine key={ln} line={ln} />)}
              </div>
              {full ? (
                <p className="mt-2 text-xs text-muted">
                  <a href={p.readme}>The {p.name} package&apos;s README</a>
                </p>
              ) : null}
            </div>
          ))}
        </div>
        </Fold>
        <p className="mt-3 max-w-3xl text-xs text-muted">
          The citation each package writes: <code className="font-mono">{PACKAGES_CITATION}</code>
        </p>
        {/* session 13516 (laptop audit LB40): drawn on the server for the internal view's form alone (lib/fullview.ts); session
            30076: and for every reader once the site is open (lib/openpages.ts) */}
        {down ? (
        <p className="mt-2 max-w-3xl text-xs text-muted">
          The site&apos;s own download (Download CSV, above) opens with the table&apos;s provenance header, each line beginning with{" "}
          <code className="font-mono">#</code> (the source report, its address, when it was retrieved), then the line{" "}
          <code className="font-mono"># Downloaded from the ERW site&apos;s live set (Supabase) at</code> the time, with the rows counted, and then the
          table&apos;s columns in their CSV order. The three packages skip the <code className="font-mono">#</code> lines as they read.
        </p>
        ) : null}
      </Section>

      <Section title="Data dictionary" id="dictionary">
        <p className="mb-3 max-w-3xl text-sm text-muted">
          Every ERW table is one of three shapes: series, entities, events.
        </p>
        {/* session 14000 (look B, the mockup "Data"): the data standard folds under one row, as the mockup's "The data
            standard and the data dictionary" */}
        <Fold label="The data standard" value="every column of the three shapes">
        <div className="prose-erw max-w-none overflow-x-auto text-sm" dangerouslySetInnerHTML={{ __html: render(dictionary(DOCS.datastandard), "docs/datastandard.md") }} />
        </Fold>
      </Section>

      {/* chain 1010 (LIB-12): the corrections the ERW made to its own tables. Every word and figure is the site's own
          file's (data/corrections.json), which the builder works out from the tables: nothing is typed here */}
      <Section title="Corrections" id="corrections">
        <p className="mb-3 max-w-3xl text-sm text-muted">
          Changes of the ERW&apos;s own rules that moved figures already published, newest first, each with one figure before and after.
          A fault in a publisher&apos;s data is listed under <Link href="/data/faults">known data faults</Link>.
        </p>
        <div className="overflow-x-auto">
          <table className="w-full min-w-[720px] text-sm" data-corrections={CORRECTIONS.length}>
            <thead>
              <tr className="border-b border-rule text-left text-xs text-muted">
                <th scope="col" className="py-1 pr-3 font-normal">Day</th>
                <th scope="col" className="py-1 pr-3 font-normal">Table</th>
                <th scope="col" className="py-1 pr-3 font-normal">What was wrong</th>
                <th scope="col" className="py-1 pr-3 text-right font-normal">Old</th>
                <th scope="col" className="py-1 text-right font-normal">New</th>
              </tr>
            </thead>
            <tbody>
              {CORRECTIONS.map((c) => (
                <tr key={c.id} className="border-b border-rule align-top" data-correction={c.id}>
                  <td className="whitespace-nowrap py-1 pr-3">{c.day_words}</td>
                  <td className="py-1 pr-3 font-mono text-xs">{c.tables.join(", ")}</td>
                  <td className="py-1 pr-3">
                    {c.wrong} <span className="text-muted">The figure: {c.of}. <Link href={`/data/methods/${c.note}`} data-correction-note={c.note}>The method note</Link></span>
                  </td>
                  <td className="whitespace-nowrap py-1 pr-3 text-right tabular-nums">{figure(c.old, c.decimals)} {c.unit}</td>
                  <td className="whitespace-nowrap py-1 text-right tabular-nums">{figure(c.new, c.decimals)} {c.unit}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </Section>

    </Brand>
  );
}
