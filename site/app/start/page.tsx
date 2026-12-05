// Session 12202 (chain 800, part E): the start page, /start, where a reviewer link lands (lib/reviewer.ts). In review
// like every page. One screen at 1280 px: what the ERW is in Samuel's own sentence of 16 November 2026, four live counts
// and six doors, each with three short steps to try. The counts are read, never typed: the tables, their rows and the
// newest refresh from the live catalogue (the loader writes it from warehouse/metadata/coverage.csv, the file STATUS.md
// is built from; public tables only, as /data counts them), the publishers from the source registry
// (warehouse/metadata/sources.csv, as /terms lists it). No battery, no price board and no other tool is named here.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { REVIEW_LIMITS } from "@/lib/start";   // session 12211 (hostile read P10): the link's end and caps
import { SiteLink as Link } from "@/components/SiteLink";
import { Tip } from "@/components/tool/ToolPage";
import { catalogue } from "@/lib/data";
import { DOCS } from "@/lib/markdown";
import { attempt } from "@/lib/supabase";
import { DOORS, ERW_SENTENCE } from "@/lib/start";
import { counts } from "@/lib/about";  // session 12410 (hostile read S1): one count for /start, /about and /data

export const revalidate = 3600;
export const metadata: Metadata = { title: "Start", robots: { index: false, follow: false } };



export default async function Start() {
  const cat = await attempt(catalogue);
  const c = cat.ok ? counts(cat.data, DOCS.sources) : null;
  const cells: [string, string, string, string][] = [
    ["tables", "Tables with public rows", c ? c.tables.toLocaleString("en-US") : "not read", "Tables on the site's live catalogue with rows their publishers allow to be shown, each with its source and license; a table held for a license or not yet settled is not counted (the catalogue on Data and methods)."],
    ["rows", "Rows", c ? c.rows.toLocaleString("en-US") : "not read", "Rows across those tables, as the last load counted them."],
    ["publishers", "Publishers", c ? c.publishers.toLocaleString("en-US") : "not read", "Outside publishers whose own reports the counted tables are read from: grid operators, federal agencies and regulators. The ERW's own derived tables and news outlets are not counted (the source registry on Terms)."],
    ["refresh", "Newest refresh", c?.newest ? `${c.newest.slice(0, 10)} ${c.newest.slice(11, 16)} UTC` : "not read", "The latest time a table on the site was loaded."],
  ];
  return (
    <Brand>
      <div data-start="1">
        <h1 className="mb-2 font-serif text-3xl text-accent sm:text-4xl">Energy Research Warehouse</h1>
        <p className="mb-5 max-w-[68ch] text-base leading-snug" data-start-sentence="1">{ERW_SENTENCE}</p>
        <dl className="mb-6 grid grid-cols-2 gap-px border border-rule bg-rule sm:grid-cols-4">
          {cells.map(([k, label, value, tip]) => (
            <div key={k} className="bg-panel px-3 py-2">
              <dt className="text-xs text-muted">{label}<Tip label={label} id={`start-${k}`}>{tip}</Tip></dt>
              <dd className="text-2xl tabular-nums" data-start-count={k}>{value}</dd>
            </div>
          ))}
        </dl>
        <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {DOORS.map((d) => (
            <section key={d.href} className="border border-rule bg-white px-4 py-3" aria-labelledby={`door-${d.id}`} data-door={d.id}>
              <h2 id={`door-${d.id}`} className="font-serif text-xl text-accent"><Link href={d.href}>{d.title}</Link></h2>
              <p className="mb-2 text-sm">{d.line}</p>
              <div className="text-xs font-semibold uppercase tracking-wide text-muted">Try this</div>
              <ol className="ml-5 list-decimal text-sm">
                {d.steps.map((s) => <li key={s}>{s}</li>)}
              </ol>
            </section>
          ))}
        </div>
        <p className="mt-5 max-w-[68ch] text-sm text-muted" data-start-limits="1">{REVIEW_LIMITS}</p>
      </div>
    </Brand>
  );
}
