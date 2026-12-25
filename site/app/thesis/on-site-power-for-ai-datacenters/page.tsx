import type { Metadata } from "next";
import { cookies } from "next/headers";
import Link from "next/link";
import { notFound } from "next/navigation";
import { News } from "@/components/news/News";
import { BlockView } from "@/components/thesis/reportview/Blocks";
import { PaperShell, type PaperPage } from "@/components/thesis/paper/PaperShell";
import { Sources } from "@/components/thesis/paper/Pages";
import { curlyAll } from "@/components/thesis/paper/Rows";
import { Late, Niche, Sellers, Wait } from "@/components/thesis/paper/aip/PagesA";
import { Cost, Promises, Return, TheMap } from "@/components/thesis/paper/aip/PagesB";
import { Capital, Compare, Exit, Rules } from "@/components/thesis/paper/aip/PagesC";
import { Buyers, First, Investors, Startups } from "@/components/thesis/paper/aip/PagesD";
import { Believe, Unknown } from "@/components/thesis/paper/aip/PagesE";
import kept from "@/data/thesis/on-site-power-for-ai-datacenters.json";
import words from "@/data/thesis/on-site-power-for-ai-datacenters.pages.json";
import { COOKIE } from "@/lib/release";
import { readAip } from "@/lib/thesis/aipmd";
import type { Section } from "@/lib/thesis/reportmd";
import { internalOk } from "@/lib/thesis/server";

// Chain 1002 (session 44101): chain 998's thesis on power made on site for AI datacenters, as composed pages. Its long text stands whole, word for
// word, as the last page. View only: no download, no copy, no print control. Internal, as every finished report is: the page checks the
// internal view's cookie itself, and tells a visitor and a reviewer that it does not exist.
export const metadata: Metadata = { title: "On-site power for AI datacenters", robots: { index: false, follow: false } };
export const dynamic = "force-dynamic";

const headingOf = (s: Section, i: number): string => {
  const h = s.blocks.slice(0, i + 1).findLast((b) => b.t === "h");
  return h?.t === "h" ? h.x.map((p) => ("s" in p ? p.s : "")).join("") : s.title;
};
function Text({ s }: { s: Section }) {
  return (
    <section id={`section-${s.n}`} aria-labelledby={`title-${s.n}`} className="rule-ink fulltext" style={{ scrollMarginTop: 90 }}>
      <h2 id={`title-${s.n}`} className="subhead">{s.n && s.n < 13 ? `${s.n}. ` : ""}{s.title}</h2>
      <div>{s.blocks.map((b, i) => <BlockView key={i} b={b} name={headingOf(s, i)} />)}</div>
    </section>
  );
}

export default async function ReportPage() {
  if (!(await internalOk((await cookies()).get(COOKIE)?.value))) notFound();
  const r = readAip(kept.md, words.sources.of, "The two beliefs"), w = curlyAll(words), p = { w };
  const label = Object.fromEntries(words.niche.inside);
  const body: Record<string, React.ReactNode> = {
    wait: <Wait {...p} />, sellers: <Sellers {...p} />, late: <Late {...p} />, map: <TheMap {...p} />, trends: <Promises {...p} />, cost: <Cost {...p} />, return: <Return {...p} />, compare: <Compare {...p} />, exit: <Exit {...p} />,
    rules: <Rules {...p} />, capital: <Capital {...p} />, investors: <Investors {...p} />, first: <First {...p} />, startups: <Startups {...p} />, buyers: <Buyers {...p} />, believe: <Believe {...p} />, unknown: <Unknown {...p} />,
  };
  const pages: PaperPage[] = [
    { key: "niche", label: "The niche", body: <Niche {...p} /> },
    ...words.niche.inside.map(([key]) => ({ key, label: label[key], body: body[key] })),
    { key: "sources", label: "Sources", body: <Sources r={r} w={w} /> },
    { key: "full", label: "Full text", body: (
      <>
        <header className="opening cols c-84"><h1 className="banner" tabIndex={-1}>{w.full.head}</h1><p className="body">{w.full.note}</p></header>
        {r.sections.map((s) => <Text key={s.n} s={s} />)}
      </>
    ) },
  ];
  const lines = Object.fromEntries(r.sources.flatMap((g) => g.lines.map((l) => [l.id, l.plain])));
  return (
    <News name="thesis-report">
      <header className="mast">
        <div><Link href="/thesis" className="name">Thesis Builder</Link><p className="says">Investment theses on one energy niche at a time, with a source under every figure. From the Energy Research Warehouse.</p></div>
        <p className="folio"><span style={{ fontWeight: 600 }}>{w.title}</span><b className="is-draft">Draft</b><span>{r.geography}</span><span>{r.written}</span><span><a href="#sources">{r.count} sources</a></span></p>
      </header>
      <PaperShell pages={pages} lines={lines} dagger={w.niche.marks} />
    </News>
  );
}
