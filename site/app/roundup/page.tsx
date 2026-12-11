import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";  // session 67: every link passes the release gate
import { DOCS, renderRoundup, weeklyWeeks } from "@/lib/markdown";
import { NEWSLETTERS_PAUSED } from "@/lib/pages";

export const revalidate = 3600;
export const metadata: Metadata = { title: "ERW's Roundup" };

// Session 17: the weekly brief (platform tool 14), "Energy Week" on Mondays. Session 23: ERW&apos;s Roundup,
// written and sent on Sundays at 23:00 UTC by warehouse/news/roundup.py; /weekly redirects here.
export default function RoundupIndex() {
  const weeks = weeklyWeeks();
  if (weeks.length === 0) {
    return (
      <Brand>
        <h1 className="mb-2 text-3xl">ERW&apos;s Roundup</h1>
        <p className="text-sm text-muted">no data: no Roundup is committed in docs/roundup/ yet.</p>
      </Brand>
    );
  }
  const newest = weeks[0];
  return (
    <Brand>
    {NEWSLETTERS_PAUSED ? <p className="mb-4 text-sm" data-newsletters-paused="roundup">Paused: no Roundup is written for now. The newest, {newest}, is below; today&apos;s prices are on <Link href="/board">the price board</Link>.</p> : null}
    <div className="grid gap-8 lg:grid-cols-[1fr_14rem]">
      {/* session 10235 (docs/reviews/digest-model-audit-2026-11-26.md, finding 1): drawn as /roundup/<week> draws it,
          with renderRoundup (the hold of a held grid's cells, rows 94 and 108; the source trail; the fold). With render,
          this page drew W45's NYISO 40.90 and ISO-NE 40.28 that /roundup/2026-W45 holds */}
      <article className="prose-erw min-w-0" dangerouslySetInnerHTML={{ __html: renderRoundup(DOCS.weeklies[newest], DOCS.weekly_source[newest]) }} />
      <aside className="text-sm lg:border-l lg:border-rule lg:pl-4">
        <h2 className="mb-2 text-lg">Archive</h2>
        <ul>
          {weeks.map((w) => (
            <li key={w}>
              <Link href={`/roundup/${w}`}>{w}</Link>
              {DOCS.weekly_source[w]?.startsWith("docs/weekly/") ? <span className="text-muted"> (Energy Week)</span> : null}
            </li>
          ))}
        </ul>
        <p className="mt-3 text-xs text-muted">
          ERW&apos;s Roundup is written and sent on Sundays at 23:00 UTC (4 PM Pacific) and covers Monday to Sunday, opening with the week in
          five numbers (each traced to its table) and the weekend&apos;s stories, one item a topic; it is committed to{" "}
          <code className="font-mono">docs/roundup/</code> (<Link href="/about#digest">how it is made</Link>). Until session 23 the weekly brief was
          Energy Week, on Mondays (<code className="font-mono">docs/weekly/</code>). The daily digest, Monday to Friday, is at{" "}
          <Link href="/digest">/digest</Link>; the chart of the week is on <Link href="/research">/research</Link>.
        </p>
      </aside>
    </div>
    </Brand>
  );
}
