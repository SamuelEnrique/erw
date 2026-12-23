import type { Metadata } from "next";
import { cookies } from "next/headers";
import Link from "next/link";
import { notFound } from "next/navigation";
import { Brand } from "@/components/Brand";
import { BlockView, Words } from "@/components/thesis/reportview/Blocks";
import { SeriesView } from "@/components/thesis/reportview/SeriesView";
import { Shell, type Panel } from "@/components/thesis/reportview/Shell";
import kept from "@/data/thesis/us-lng-export-terminals.json";
import { COOKIE } from "@/lib/release";
import { plain, readReport, type Section } from "@/lib/thesis/reportmd";
import { drawingsOf } from "@/lib/thesis/reportseries";
import { internalOk } from "@/lib/thesis/server";

// Chain 985 (session 33065): one finished Thesis Builder report as its reader would open it inside ERW. View only: no download, no
// copy, no print control. The words, tables and figures are the report's own text (data/thesis, written by
// docs/state/c985/tools/report_data.mjs from the file the readers judged); the page adds the header, the tabs and the
// drawings of its series. Internal: the address is under /thesis, which is in review, and the page checks the internal
// view's cookie itself, as /thesis does; a visitor and a reviewer are told it does not exist.
export const metadata: Metadata = { title: "US LNG export terminals", robots: { index: false, follow: false } };
export const dynamic = "force-dynamic";

const TABS: { key: string; label: string; of: number[] }[] = [
  { key: "overview", label: "Overview", of: [1, 2] },
  { key: "economics", label: "Unit economics", of: [3] },
  { key: "market", label: "Market", of: [4, 5] },
  { key: "companies", label: "Companies", of: [6] },
  { key: "capital", label: "Capital", of: [7] },
  { key: "policy", label: "Policy and events", of: [8, 9] },
  { key: "open", label: "Open questions", of: [10, 11] },
  { key: "sources", label: "Sources", of: [12] },
];
// how it was read: docs/state/c995/verdicts/lng_solo9.md and lng_solo10.md, the two readers of this version
const READ = "An AI agent wrote it from the pages it cites. Two others, each alone, then checked it against those pages: neither found a wrong row among its companies and financings, some rows could not be checked, and each scored it 8 of 10.";

/** the heading a block stands under: a table takes its name, and a series its drawing, from it */
const headingOf = (s: Section, i: number): string => {
  const h = s.blocks.slice(0, i + 1).findLast((b) => b.t === "h");
  return h?.t === "h" ? h.x.map((p) => ("s" in p ? p.s : "")).join("") : s.title;
};

function SectionView({ s }: { s: Section }) {
  return (
    <section id={`section-${s.n}`} aria-labelledby={`title-${s.n}`} className="flex flex-col gap-5" style={{ scrollMarginTop: 72 }}>
      <h2 id={`title-${s.n}`} className="m-0 font-serif text-[24px]! font-semibold leading-tight"><span className="mr-3 font-normal text-muted">{s.n}</span>{s.title}</h2>
      {s.blocks.map((b, i) => {
        const under = headingOf(s, i), drawn = b.t === "table" ? drawingsOf(under, b) : [];
        return <div key={i} className="contents">{drawn.map((d) => <SeriesView key={d.id} {...d} />)}<BlockView b={b} name={under} /></div>;
      })}
    </section>
  );
}

export default async function ReportPage() {
  if (!(await internalOk((await cookies()).get(COOKIE)?.value))) notFound();
  const r = readReport(kept.md);
  const panels: Panel[] = TABS.map((t) => ({ key: t.key, label: t.label, sections: t.of, body: (
    <div className="flex flex-col gap-14">
      {r.sections.filter((s) => t.of.includes(s.n)).map((s) => <SectionView key={s.n} s={s} />)}
      {t.key === "sources" ? r.sources.map((g) => (
        <section key={g.title} aria-label={g.title}>
          <h3 className="m-0 mb-2 font-serif text-[20px] font-semibold">{g.title}</h3>
          <ol className="m-0 list-none border-t border-ink p-0">
            {g.lines.map((l) => (
              <li key={l.id} id={l.id} tabIndex={-1} style={{ scrollMarginTop: "33vh" }} className="grid grid-cols-[52px_minmax(0,1fr)] gap-x-3 border-b border-rule px-2 py-2.5 text-sm data-lit:bg-paper data-lit:shadow-[inset_3px_0_0_var(--color-accent)]">
                <span className="font-mono text-muted">{l.id}</span><span className="max-w-[96ch]"><Words x={l.x} /></span>
              </li>
            ))}
          </ol>
        </section>
      )) : null}
    </div>
  ) }));
  const lines = Object.fromEntries(r.sources.flatMap((g) => g.lines.map((l) => [l.id, l.plain])));
  // the report's own words for its [a]: "arithmetic, worked out here from the cited figures"
  const arithmetic = /\[a\] after a figure means ([^;]+);/.exec(kept.md)?.[1] ?? "";
  return (
    <Brand>
      <div className="flex flex-col gap-6" data-design="thesis-report">
        <header className="flex flex-col gap-6">
          <p className="m-0 text-sm"><Link href="/thesis">Thesis Builder</Link></p>
          <div className="flex flex-wrap items-end justify-between gap-x-14 gap-y-4 border-b border-rule pb-5">
            <h1 className="m-0">{plain(r.title)}</h1>
            <p className="m-0 max-w-[52ch] text-sm text-muted">{r.rule[0].toUpperCase() + r.rule.slice(1)}</p>
          </div>
          <dl className="m-0 grid grid-cols-[auto_auto] justify-start gap-x-8 gap-y-5 md:justify-normal md:grid-cols-[auto_auto_auto_minmax(0,1fr)] md:gap-x-12">
            <div><dt className="text-xs text-muted">Geography</dt><dd className="m-0 mt-1 font-serif text-[20px] font-semibold">{r.geography}</dd></div>
            <div><dt className="text-xs text-muted">Written</dt><dd className="m-0 mt-1 font-serif text-[20px] font-semibold">{r.written}</dd></div>
            <div><dt className="text-xs text-muted">Sources cited</dt><dd className="m-0 mt-1 font-serif text-[20px] font-semibold"><a href="#sources" className="text-ink!">{r.count}</a></dd></div>
            <div className="max-md:col-span-2"><dt className="text-xs text-muted">How it was read</dt><dd className="m-0 mt-1 max-w-[68ch] text-sm">{READ}</dd></div>
          </dl>
        </header>
        <Shell panels={panels} lines={lines} arithmetic={arithmetic} />
      </div>
    </Brand>
  );
}
