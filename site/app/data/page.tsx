import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";  // session 67: every link passes the release gate
import { Cite } from "@/components/Cite";
import { CopyLine } from "@/components/CopyLine";  // session 1015
import { NoData } from "@/components/NoData";
import { Num } from "@/components/Num";
import { Section } from "@/components/Section";
import { catalogue } from "@/lib/data";
import { open } from "@/lib/about";  // session 12410 (M3, S1): the one count of tables with public rows
import { TOOL_HELD_TABLE } from "@/lib/about";  // session 12410 (window 1's reviewer walk): the battery tool's own tables, not listed
import { count, day, utc } from "@/lib/format";
import { DOCS, render } from "@/lib/markdown";
import { attempt } from "@/lib/supabase";
import { scrollRegion } from "@/lib/cells";   // session 1586: the scrolling <pre> blocks reachable by keyboard (AccessLint, 67 on /data)
import site from "@/data/site.json";
import { fullView } from "@/lib/fullview";             // chain 800, session 13012 (P8): the internal view's form alone (lib/fullpaths.ts)
import { withoutRepoText } from "@/lib/repolinks";
import { Tip } from "@/components/tool/ToolPage";
import { notesByTool, publishers } from "@/lib/datasources";
import { TIER_LABEL, TIER_TITLE, isModelExtracted } from "@/lib/tiers";
import { LICENSE_NEEDED, licenseNeeded, licensePublishers } from "@/lib/license";  // session 207: "license needed" from 20 October 2026
import { PACKAGES_CITATION, PACKAGES_HELD, PACKAGES_LEAD, PANELS, oneLineCalls, refusal, shapeOf, verdictOf } from "@/lib/packages";  // sessions 1007, 1008

export const revalidate = 3600;
export const metadata: Metadata = { title: "Data and methods" };

function title(md: string): string {
  const m = md.match(/^#\s+(.+)$/m);
  return m ? m[1].trim() : "";
}

/** The data standard's three shape sections (series, entities, events), for the data dictionary. */
function dictionary(md: string): string {
  const a = md.indexOf("## Shape (a)");
  const b = md.indexOf("## Decisions", a);
  return a < 0 ? "" : md.slice(a, b < 0 ? undefined : b).replace(/^## /gm, "### ");
}

/** Session 12410 (window 3's hostile read M4): a table's one status on its row, from the license record: "license needed"
 * (lib/license.ts), else the packages' verdict for a table that is not public ("unsettled", lib/packages.ts), else the
 * catalogue's license. The License, Download and In your tools columns all say it. */
function rowStatus(r: { table_name: string; license: string }): string {
  if (licenseNeeded(r.table_name)) return LICENSE_NEEDED;
  if (refusal(r.table_name)) return verdictOf(r.table_name);
  return r.license;
}

/** Chain 800, session 13012 (P8): what a reviewer's form of the page says where the install lines stand (they name the
 *  repository). Words for Samuel's ruling. */
const INSTALL_HELD = "The install lines name the ERW's code repository, which this copy of the page does not link.";

export default async function Data() {
  const read = await attempt(catalogue);
  // session 12410 (window 1's reviewer walk): the battery tool's own tables (lib/about.ts TOOL_HELD_TABLE) are not listed,
  // for every reader, so the Tables list, its count and open() (the count /about and /start share) agree
  const cat = read.ok ? { ...read, data: read.data.filter((r) => !TOOL_HELD_TABLE.test(r.table_name)) } : read;
  // session 12410 (window 3's hostile read M5): each source's license from the license record (lib/datasources.ts sourceLicense)
  const pubs = publishers(DOCS.sources, cat.ok ? cat.data : [], DOCS.license_verdicts ?? []);
  const byTool = notesByTool();
  // session 12410 (M9): the list of every method note is gone, for every reader, as window2.md planned: the page is
  // static (revalidate) and reading the reviewer's cookie here would make it dynamic; the notes by tool stay
  // Chain 800, session 13012 (Samuel's word of 5 December 2026, P8: no repository link in a reviewer's view): the page stays
  // static and is built without the repository's links, addresses and install lines; the internal view's form, drawn at
  // /internal/full/data for the internal cookie alone (lib/fullpaths.ts), keeps them. `gh` draws a repository file: a link
  // in the internal view's form, its name alone in the reviewer's
  const full = fullView();
  const gh = (file: string, words: string) => (full ? <a href={`${site.repository}/blob/main/${file}`}>{words}</a> : <code className="font-mono" data-repo-file={file}>{words}</code>);
  const refused = (table: string) => { const r = refusal(table); return r && !full ? withoutRepoText(r) : r; };
  return (
    <Brand>
      {/* chain 805 (session 12405, part C 2): one clean index, the sources and the method notes first; the words that were
          grey under the title are in the tip, unchanged */}
      <h1 className="mb-1 font-serif text-3xl text-accent">Data and methods</h1>
      <p className="mb-6 max-w-[68ch] font-serif text-xl leading-snug">
        Every table in the site&apos;s catalogue, the publisher it comes from, and how each tool computes what it shows.
        <Tip label="what is listed" id="data-listed">
          The public tables in the site&apos;s live catalogue. Each table is one of three shapes (series, entities, events), in UTC, with the
          source report and retrieval time in its header lines, and on each row where the table has the columns{" "}
          <code className="font-mono">source</code> and <code className="font-mono">retrieved_at</code>. Internal tables, licensed for internal use
          only, are not listed. Nor is a public table the live set holds back (<code className="font-mono">catalogue_hold</code> and{" "}
          <code className="font-mono">review_hold</code> in <code className="font-mono">warehouse/supabase/live_set.yaml</code>):{" "}
          {gh("warehouse/metadata/coverage.csv", "coverage.csv")} lists every table of the warehouse.
        </Tip>
      </p>
      <nav aria-label="On this page" className="mb-8 flex flex-wrap gap-x-4 gap-y-1 text-sm">
        <a href="#sources">Sources</a><a href="#methods">Method notes</a><a href="#coverage">Tables</a><a href="#access">Access</a><a href="#tools">In your tools</a><a href="#dictionary">Data dictionary</a>
      </nav>

      <Section title="Sources, by publisher" id="sources" aside={<>{count(pubs.length)} publishers</>}>
        <div className="overflow-x-auto" {...scrollRegion("The sources by publisher")}>
          <table className="w-full border-collapse text-sm" data-sources-index={pubs.length}>
            <thead>
              <tr className="border-b border-rule text-left text-xs">
                <th scope="col" className="py-1 pr-3 font-normal">Publisher</th>
                <th scope="col" className="py-1 pr-3 font-normal">Reports</th>
                <th scope="col" className="py-1 pr-3 font-normal">License</th>
                <th scope="col" className="py-1 pr-3 text-right font-normal">Tables</th>
                <th scope="col" className="py-1 pr-3 font-normal">Newest read</th>
              </tr>
            </thead>
            <tbody>
              {pubs.map((p) => (
                <tr key={p.publisher} className="border-b border-rule/60 align-top">
                  <th scope="row" className="py-1 pr-3 text-left font-normal">{p.publisher}</th>
                  <td className="py-1 pr-3 text-xs">{p.reports.length === 1 ? p.reports[0] : <details><summary className="cursor-pointer">{p.reports.length} reports</summary><ul className="mt-1">{p.reports.map((r) => <li key={r}>{r}</li>)}</ul></details>}</td>
                  <td className="py-1 pr-3 text-xs">{p.licenses.join(", ")}</td>
                  <td className="py-1 pr-3 text-right tabular-nums">{p.tables || ""}</td>
                  <td className="py-1 pr-3 text-xs whitespace-nowrap">{p.newest ? day(p.newest) : ""}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </Section>

      <Section title="Method notes, by tool" id="methods">
        <p className="mb-3 max-w-[68ch] text-sm">
          How each tool computes what it shows. The rules every table follows: <Link href="/data/standard">{title(DOCS.datastandard) || "The ERW data standard"}</Link>.
        </p>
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
      <Section title="Tables" id="coverage" aside={cat.ok ? <span data-data-counts="1">{count(cat.data.length)} tables: {count(open(cat.data).length)} with public rows, {count(cat.data.length - open(cat.data).length)} held for a license</span> : null}>
        {!cat.ok ? (
          <NoData what="the coverage table" reason={cat.reason} />
        ) : (
          <div className="overflow-x-auto">
            <table className="w-full border-collapse text-sm">
              <thead>
                <tr className="border-b border-rule text-left text-xs text-muted">
                  <th className="py-1 pr-3 font-normal">Table</th>
                  <th className="py-1 pr-3 font-normal">Sector</th>
                  <th className="py-1 pr-3 font-normal">Freq</th>
                  <th className="py-1 pr-3 font-normal">First (UTC)</th>
                  <th className="py-1 pr-3 font-normal">Last (UTC)</th>
                  <th className="py-1 pr-3 font-normal">Refreshed (UTC)</th>
                  <th className="py-1 pr-3 text-right font-normal">Rows</th>
                  <th className="py-1 pr-3 font-normal">Source report</th>
                  <th className="py-1 pr-3 font-normal">License</th>
                  <th className="py-1 pr-3 font-normal">Tier</th>
                  <th className="py-1 pr-3 font-normal">Download</th>
                  <th className="py-1 pr-3 font-normal">In your tools</th>
                </tr>
              </thead>
              <tbody>
                {cat.data.map((r) => (
                  <tr key={r.table_name} id={r.table_name} className="border-b border-rule/60 align-top target:bg-panel">
                    {/* session 416: the table's name is the row's header, a th, so that it stays in place beside its column's
                        head when the figures scroll sideways on a phone (tokens.css keeps a first th in place, not a td) */}
                    <th scope="row" className="py-1 pr-3 text-left align-top font-mono text-xs font-normal">
                      {r.table_name}
                      {r.derived === "yes" ? <span className="ml-1 font-sans text-muted">(derived)</span> : null}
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
                      {licenseNeeded(r.table_name) ? (
                        <span className="text-muted">Held: license needed</span>
                      ) : refusal(r.table_name) ? (
                        <span className="text-muted">Held: {rowStatus(r)}</span>
                      ) : r.in_live_set === "yes" ? (
                        <a href={`/api/download?table=${r.table_name}`}>Download CSV</a>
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
                          <summary className="cursor-pointer">Python, Stata, R ({shapeOf(r.interval)})</summary>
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
        )}
        <Cite tables={["catalogue"]} note="Freq is the interval between rows (ISO 8601 duration); snapshot means an entities table. First and Last are the first and last row; Refreshed is the day of the table's last run" />
        <p className="mt-2 text-sm">About the columns: tier, downloads, how to cite a table.
        <Tip label="the tier column" id="data-tier">
          Tier (session 28) is where a table&apos;s numbers come from: <strong className="font-normal">source</strong>, as the publisher published them;{" "}
          <strong className="font-normal">derived</strong>, computed by the ERW from other tables, with a method in the methods pages; or{" "}
          <strong className="font-semibold">model-extracted</strong>, where at least one field was written by a model reading news, filings or the
          web, not published by a source. Cite a model-extracted number with its linked source. The rules are in the{" "}
          <Link href="/data/standard">data standard</Link>.
        </Tip>
        <Tip label="downloads" id="data-download">
          Download CSV gives the rows the site&apos;s live set holds, with the table&apos;s provenance header lines at the top, up to 500,000 rows; for a table
          the live set keeps a window of (such as the last 35 days of prices), that window. A table&apos;s full history, and a table not in the live set,
          are on <a href={site.redivis.url}>Redivis</a> where version 1&apos;s list ({gh("docs/redivis/release-v1/tables.csv", "tables.csv")})
          marks the table in version 1; a table the list marks held is not on Redivis yet (the account&apos;s storage is full). On Redivis, version 1 is pending release.
        </Tip>
        {/* session 312: the citation line of release v1 (docs/redivis/release-v1.md, "How to cite v1"); the date is added at the click */}
        <Tip label="how to cite a table" id="data-cite">
          How to cite a table: the publisher, the report, then &ldquo;via the Energy Research Warehouse (ERW), table{" "}
          <code className="font-mono">&lt;table&gt;</code>, Redivis dataset <code className="font-mono">energy_research_warehouse</code>, version v1&rdquo;,
          with the date of the release. Version: v1, pending release; each table&apos;s own line is in the release&apos;s{" "}
          {gh("docs/redivis/release-v1/tables.csv", "table list")}. The packages below write another
          dataset&apos;s name, <code className="font-mono">datapages.erw</code>, the copy prepared under the Stanford organization (its own{" "}
          {gh("docs/redivis/release-v1-stanford/tables.csv", "table list")}); this page links and cites{" "}
          <code className="font-mono">energy_research_warehouse</code>. Neither is released, so a citation names the dataset the table was read from.
        </Tip>
        </p>
      </Section>

      <Section title="Access" id="access">
        <div className="grid gap-6 md:grid-cols-2 [&>*]:min-w-0">
          <div>
            <h3 className="mb-1 text-lg">Redivis, the store of record</h3>
            <p className="mb-2 text-sm">
              The tables version 1&apos;s list marks in version 1, full history, versioned:{" "}
              <a href={site.redivis.url}>
                <code className="font-mono">{site.redivis.dataset}</code> on Redivis
              </a>
              .
            </p>
            <p className="text-xs text-muted">
              {site.redivis.status} (Checked {site.redivis.checked}.) Since then the account&apos;s storage has filled: version 1&apos;s list marks each table
              in version 1, held (not yet on Redivis, until there is room) or out. This site reads a live subset of the public tables (<code className="font-mono">warehouse/supabase/live_set.yaml</code>):
              the last 35 days of power prices, demand, generation and emissions, other windows of the daily curtailment, trader and retail sales tables, and the derived,
              fuel, project, queue, deal and news tables whole. The EIA-860M operating and planned generator tables are on Redivis only; the ERCOT yearly
              history is not in the live set and, version 1&apos;s list marking it held, not yet on the dataset linked here. The project map carries every
              operating and planned generator.
            </p>
          </div>
          <div>
            <h3 className="mb-1 text-lg">The erw Python package</h3>
            {/* chain 800, session 13012 (P8): the install lines and the README name the repository: the internal view's form alone */}
            {full ? <pre className="overflow-x-auto border border-rule bg-panel p-2 font-mono text-xs" {...scrollRegion("The install lines")}>{site.package.install.join("\n")}</pre> : <p className="text-xs" data-install-held="1">{INSTALL_HELD}</p>}
            <p className="mt-2 text-xs text-muted">
              {site.package.note}{full ? <> <a href={site.package.readme}>Package README</a>.</> : null}
            </p>
            {full ? (
              <>
                <p className="mt-2 text-xs text-muted">From a clone, which reads the clone&apos;s own tables:</p>
                <pre className="mt-1 overflow-x-auto border border-rule bg-panel p-2 font-mono text-xs" {...scrollRegion("The install lines from a clone")}>{site.package.clone_install.join("\n")}</pre>
              </>
            ) : null}
          </div>
        </div>
      </Section>

      {/* session 1007 (chain 070): the three packages, every line the specification's or a package README's (lib/packages.ts) */}
      <Section title="Use the ERW in your tools" id="tools">
        <p className="mb-3 max-w-3xl text-sm">
          {PACKAGES_LEAD} The specification: <Link href="/data/methods/packages">the packages&apos; method note</Link>.
        </p>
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
        <p className="mt-3 max-w-3xl text-xs text-muted">
          The citation each package writes: <code className="font-mono">{PACKAGES_CITATION}</code> {PACKAGES_HELD.replace(/`/g, "")}
        </p>
        <p className="mt-2 max-w-3xl text-xs text-muted">
          The site&apos;s own download (Download CSV, above) opens with the table&apos;s provenance header, each line beginning with{" "}
          <code className="font-mono">#</code> (the source report, its address, when it was retrieved), then the line{" "}
          <code className="font-mono"># Downloaded from the ERW site&apos;s live set (Supabase) at</code> the time, with the rows counted, and then the
          table&apos;s columns in their CSV order. The three packages skip the <code className="font-mono">#</code> lines as they read.
        </p>
      </Section>

      <Section title="Data dictionary" id="dictionary">
        <p className="mb-3 max-w-3xl text-sm text-muted">
          Every ERW table is one of three shapes. Their columns, from the <Link href="/data/standard">data standard</Link>:
        </p>
        <div className="prose-erw max-w-none overflow-x-auto text-sm" dangerouslySetInnerHTML={{ __html: render(dictionary(DOCS.datastandard), "docs/datastandard.md") }} />
      </Section>

    </Brand>
  );
}
