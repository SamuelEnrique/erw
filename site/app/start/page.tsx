// Session 12202 (chain 800, part E): the start page, /start, where a reviewer link lands (lib/reviewer.ts). In review
// like every page. One screen at 1280 px: what the ERW is in Samuel's own sentence of 16 November 2026, four live counts
// and six doors, each with three short steps to try. The counts are read, never typed: the tables, their rows and the
// newest refresh from the live catalogue (the loader writes it from warehouse/metadata/coverage.csv, the file STATUS.md
// is built from; public tables only, as /data counts them), the publishers from the source registry
// (warehouse/metadata/sources.csv, as /terms lists it). No battery, no price board and no other tool is named here.
// Chain 800, session 13030 (look B, Samuel's choice of 5 December 2026; docs/reviews/scv-2026-12-04/look-parts.md and
// wiring-start.patch, applied by hand to today's page): the four boxed counts with their "i" tips become one sentence
// in ink under Samuel's, from the same values (data-start-count kept on each); the tips' words go word for word into a
// Fold at the foot, "How these are counted". The six cards alike become two wide doors, the Grid and Datacenters, then
// the other four as a list ruled between rows; each door's three steps go into a Fold ("Try this: three steps"). No
// picture: this page reads only the catalogue and the source registry, and a door's chart would need a new read, so
// none is drawn rather than one invented. The first-visit read's cuts that touch this file (first-visit/start.md): S2
// (the door titles underlined), S3 (the tab reads the full name), S12 ("Last updated"), S15 as its challenge worded it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { Fold } from "@/components/look";
import { REVIEW_LIMITS } from "@/lib/start";   // session 12211 (hostile read P10): the link's end and caps
import { SiteLink as Link } from "@/components/SiteLink";
import { catalogue } from "@/lib/data";
import { DOCS } from "@/lib/markdown";
import { attempt } from "@/lib/supabase";
import { DOORS, ERW_SENTENCE, type Door } from "@/lib/start";
import { counts } from "@/lib/about";  // session 12410 (hostile read S1): one count for /start, /about and /data

export const revalidate = 3600;
// session 13030 (first-visit S3): the tab reads the full name, not "Start | ERW" (to a climate investor ERW is
// enhanced rock weathering); the layout's template is left out with absolute, as the home page's title is
export const metadata: Metadata = { title: { absolute: "Energy Research Warehouse" }, robots: { index: false, follow: false } };

// session 13030 (look B): the two doors drawn wide, the tools of the pitch; the other four follow as a ruled list
const WIDE = ["grid", "datacenters"];

/** session 13030 (look B): a door's three steps, behind a Fold that says what it holds while closed */
function Steps({ d }: { d: Door }) {
  return (
    <Fold label="Try this" value={`${["no", "one", "two", "three", "four"][d.steps.length] ?? d.steps.length} steps`}>
      {/* session 13130 (laptop audit LA82): at most 68 characters a line; the doors are not in an article, so the brand's
          measure for a list item does not reach them */}
      <ol className="ml-5 max-w-[68ch] list-decimal text-sm">
        {d.steps.map((s) => <li key={s}>{s}</li>)}
      </ol>
    </Fold>
  );
}

export default async function Start() {
  const cat = await attempt(catalogue);
  const c = cat.ok ? counts(cat.data, DOCS.sources) : null;
  const cells: [string, string, string, string][] = [
    ["tables", "Tables with public rows", c ? c.tables.toLocaleString("en-US") : "not read", "Tables on the site's live catalogue with rows their publishers allow to be shown, each with its source and license; a table held for a license or not yet settled is not counted (the catalogue on Data and methods)."],
    ["rows", "Rows", c ? c.rows.toLocaleString("en-US") : "not read", "Rows in those tables, as last counted."],
    ["publishers", "Publishers", c ? c.publishers.toLocaleString("en-US") : "not read", "Outside publishers whose own reports the counted tables are read from: grid operators, federal agencies and regulators. The ERW's own derived tables and news outlets are not counted (the source registry on Terms)."],
    ["refresh", "Last updated", c?.newest ? `${c.newest.slice(0, 10)} ${c.newest.slice(11, 16)} UTC` : "not read", "The latest time a table on the site was loaded."],
  ];
  // session 13030 (look B): each count by its key, the value the boxes drew (the expressions above, unchanged)
  const v = Object.fromEntries(cells.map(([k, , value]) => [k, value] as const)) as Record<string, string>;
  const wide = DOORS.filter((d) => WIDE.includes(d.id));
  const rest = DOORS.filter((d) => !WIDE.includes(d.id));
  return (
    <Brand>
      <div data-start="1">
        <h1 className="mb-2 font-serif text-3xl text-accent sm:text-4xl">Energy Research Warehouse</h1>
        <p className="mb-3 max-w-[68ch] text-base leading-snug" data-start-sentence="1">{ERW_SENTENCE}</p>
        {/* session 13030 (look B): the four counts as one sentence in ink, no box and no tip */}
        <p className="mb-8 max-w-[68ch] text-base" data-start-counts="1">
          {c ? (
            <>
              It holds <span className="tabular-nums" data-start-count="tables">{v.tables}</span> tables with public rows,{" "}
              <span className="tabular-nums" data-start-count="rows">{v.rows}</span> rows in all, read from the reports
              of <span className="tabular-nums" data-start-count="publishers">{v.publishers}</span> publishers. Last
              updated <span className="tabular-nums" data-start-count="refresh">{v.refresh}</span>.
            </>
          ) : (
            <>Its catalogue was not read just now, so its counts are not shown.</>
          )}
        </p>
        {/* session 13030 (look B): the two tools of the pitch, wide, each ruled above its title; the title underlined,
            as a link is (first-visit S2: it is the only way in) */}
        <div className="grid gap-x-8 gap-y-6 sm:grid-cols-2" data-start-wide="1">
          {wide.map((d) => (
            <section key={d.href} className="border-t border-rule pt-3" aria-labelledby={`door-${d.id}`} data-door={d.id}>
              <h2 id={`door-${d.id}`} className="mb-1 font-serif text-xl font-semibold"><Link href={d.href} className="underline decoration-1 underline-offset-2">{d.title}</Link></h2>
              <p className="mb-3 text-base">{d.line}</p>
              <Steps d={d} />
            </section>
          ))}
        </div>
        {/* session 13030 (look B): the other four, smaller, a list ruled between rows; the Folds' own rules are taken off
            inside it so that one rule parts two doors. A link in a list item is underlined by the brand (tokens.css) */}
        <ul className="mt-8 border-t border-rule [&_details]:border-y-0" data-start-rest="1">
          {rest.map((d) => (
            <li key={d.href} className="border-b border-rule pt-2" data-door={d.id}>
              <div className="sm:flex sm:items-baseline sm:gap-4">
                <h2 id={`door-${d.id}`} className="m-0 font-sans! text-sm! font-medium! sm:w-40 sm:shrink-0"><Link href={d.href}>{d.title}</Link></h2>
                <p className="max-w-[68ch] text-sm">{d.line}</p>{/* session 13130 (LA82): the brand's measure */}
              </div>
              <Steps d={d} />
            </li>
          ))}
        </ul>
        <p className="mt-5 max-w-[68ch] text-sm text-muted" data-start-limits="1">{REVIEW_LIMITS}</p>
        {/* session 13030 (look B): the words the "i" tips held, word for word, at the foot behind a Fold */}
        <div className="mt-6">
          <Fold label="How these are counted">
            <dl className="max-w-[68ch] text-sm">
              {cells.map(([k, label, , tip]) => (
                <div key={k} className="mb-2">
                  <dt className="font-medium">{label}</dt>
                  <dd>{tip}</dd>
                </div>
              ))}
            </dl>
          </Fold>
        </div>
      </div>
    </Brand>
  );
}
