import type { Metadata } from "next";
import { cookies } from "next/headers";
import Link from "next/link";
import { notFound } from "next/navigation";
import { News } from "@/components/news/News";
import { BlockView } from "@/components/thesis/reportview/Blocks";
import { PaperShell, type PaperPage } from "@/components/thesis/paper/PaperShell";
import { Believe, Capital, Companies, Niche, Sources, Trends, Unit, Unknown } from "@/components/thesis/paper/Pages";
import { curlyAll } from "@/components/thesis/paper/Rows";
import kept from "@/data/thesis/us-lng-export-terminals.json";
import words from "@/data/thesis/us-lng-export-terminals.pages.json";
import { COOKIE } from "@/lib/release";
import { plain, readReport, type Section } from "@/lib/thesis/reportmd";
import { internalOk } from "@/lib/thesis/server";

// Chain 985 (session 33065) made this page as tabs of the report's text. Chain 1002 (session 44000), Samuel's word of 22 and
// 23 December 2026 ("I KNOW WE CAN TAKE THIS MUCH FURTHER"): each page is now one composed argument in the newspaper look,
// with the report's own text kept whole, word for word, as the last page. View only: no download, no copy, no print control.
// Internal: the address is under /thesis, which is in review, and the page checks the internal view's cookie itself, as
// /thesis does; a visitor and a reviewer are told it does not exist.
export const metadata: Metadata = { title: "US LNG export terminals", robots: { index: false, follow: false } };
export const dynamic = "force-dynamic";

const FULL: { of: number[] }[] = [{ of: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12] }];
// how it was read: docs/state/c995/verdicts/lng_solo9.md and lng_solo10.md, the two readers of this version
const READ = "Written by an AI agent from the pages it cites. Two others, each alone, checked it against those pages; neither found a wrong row among its companies and financings, some rows could not be checked, and each scored it 8 of 10.";

/** the heading a table stands under gives it its name */
const headingOf = (s: Section, i: number): string => {
  const h = s.blocks.slice(0, i + 1).findLast((b) => b.t === "h");
  return h?.t === "h" ? h.x.map((p) => ("s" in p ? p.s : "")).join("") : s.title;
};
function Text({ s }: { s: Section }) {
  return (
    <section id={`section-${s.n}`} aria-labelledby={`title-${s.n}`} className="rule-ink fulltext" style={{ scrollMarginTop: 60 }}>
      <h2 id={`title-${s.n}`} className="subhead">{s.n}. {s.title}</h2>
      <div>{s.n === 12 ? <p className="body">The {s.title.toLowerCase()} are on the page <a href="#sources">Sources</a>.</p> : s.blocks.map((b, i) => <BlockView key={i} b={b} name={headingOf(s, i)} />)}</div>
    </section>
  );
}

export default async function ReportPage() {
  if (!(await internalOk((await cookies()).get(COOKIE)?.value))) notFound();
  const r = readReport(kept.md), p = { r, w: curlyAll(words) };
  const pages: PaperPage[] = [
    { key: "niche", label: "The niche", body: <Niche {...p} /> },
    { key: "believe", label: "What you would have to believe", body: <Believe {...p} /> },
    { key: "trends", label: "The trends", body: <Trends {...p} /> },
    { key: "unit", label: "What a plant earns", body: <Unit {...p} /> },
    { key: "capital", label: "The capital", body: <Capital {...p} /> },
    { key: "companies", label: "The companies", body: <Companies {...p} /> },
    { key: "unknown", label: "Not known", body: <Unknown {...p} /> },
    { key: "sources", label: "Sources", body: <Sources {...p} /> },
    { key: "full", label: "Full text", body: (
      <>
        <header className="opening cols c-84"><h1 className="banner" tabIndex={-1}>{words.full.head}</h1><p className="body">{READ}</p></header>
        {r.sections.filter((s) => FULL[0].of.includes(s.n)).map((s) => <Text key={s.n} s={s} />)}
      </>
    ) },
  ];
  const lines = Object.fromEntries(r.sources.flatMap((g) => g.lines.map((l) => [l.id, l.plain])));
  return (
    <News name="thesis-report">
      <header className="mast">
        <div><Link href="/thesis" className="name">Thesis Builder</Link><p className="says">Investment theses on one energy niche at a time, with a source under every figure. From the Energy Research Warehouse.</p></div>
        <p className="folio"><span style={{ fontWeight: 600 }}>{plain(r.title)}</span><span>{r.geography}</span><span>{r.written}</span><span><a href="#sources">{r.count} sources</a></span></p>
      </header>
      <PaperShell pages={pages} lines={lines} dagger="Raised marks are sources: S a document, T a table of data. Press one to read its line. † is a figure worked out in the report from the figures it cites." />
    </News>
  );
}
