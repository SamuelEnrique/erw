import type { Metadata } from "next";
import { cookies } from "next/headers";
import Link from "next/link";
import { notFound } from "next/navigation";
import { News } from "@/components/news/News";
import { BlockView } from "@/components/thesis/reportview/Blocks";
import { PaperShell, type PaperPage } from "@/components/thesis/paper/PaperShell";
import { Sources } from "@/components/thesis/paper/Pages";
import { Believe, Buyers, Capital, Cost, Exit, First, Investors, Map, Niche, Startups, TheWells, Trends, Unknown } from "@/components/thesis/paper/geo/Pages";
import { curlyAll } from "@/components/thesis/paper/Rows";
import kept from "@/data/thesis/next-generation-geothermal.json";
import words from "@/data/thesis/next-generation-geothermal.pages.json";
import { COOKIE } from "@/lib/release";
import { readThesis, type Section } from "@/lib/thesis/reportmd";
import { internalOk } from "@/lib/thesis/server";

// Chain 1002 (session 44013): the geothermal thesis of chain 996 as composed pages. Its text stands whole, word for word, as the last
// page. View only: no download, no copy, no print control. Internal, as every finished report is: the page checks the
// internal view's cookie itself, and tells a visitor and a reviewer that it does not exist.
export const metadata: Metadata = { title: "Next-generation geothermal", robots: { index: false, follow: false } };
export const dynamic = "force-dynamic";

const READ = "Written by an AI agent from the pages it cites. Every field of a company's profile was read on its page and read again there by a second agent. A figure marked † is worked out here, and the last section shows each sum.";

/** the heading a table stands under gives it its name */
const headingOf = (s: Section, i: number): string => {
  const h = s.blocks.slice(0, i + 1).findLast((b) => b.t === "h");
  return h?.t === "h" ? h.x.map((p) => ("s" in p ? p.s : "")).join("") : s.title;
};
function Text({ s }: { s: Section }) {
  return (
    <section id={`section-${s.n}`} aria-labelledby={`title-${s.n}`} className="rule-ink fulltext" style={{ scrollMarginTop: 60 }}>
      <h2 id={`title-${s.n}`} className="subhead">{s.n}. {s.title}</h2>
      <div>{s.blocks.map((b, i) => <BlockView key={i} b={b} name={headingOf(s, i)} />)}</div>
    </section>
  );
}

export default async function ReportPage() {
  if (!(await internalOk((await cookies()).get(COOKIE)?.value))) notFound();
  const r = readThesis(kept.md), p = { r, w: curlyAll(words) };
  const pages: PaperPage[] = [
    { key: "niche", label: "The niche", body: <Niche {...p} /> },
    { key: "map", label: "The map", body: <Map {...p} /> },
    { key: "wells", label: "The wells", body: <TheWells {...p} /> },
    { key: "trends", label: "The plants", body: <Trends {...p} /> },
    { key: "cost", label: "The cost", body: <Cost {...p} /> },
    { key: "capital", label: "The capital", body: <Capital {...p} /> },
    { key: "exit", label: "The exit", body: <Exit {...p} /> },
    { key: "investors", label: "The investors", body: <Investors {...p} /> },
    { key: "first", label: "First check", body: <First {...p} /> },
    { key: "startups", label: "The companies", body: <Startups {...p} /> },
    { key: "buyers", label: "The buyers", body: <Buyers {...p} /> },
    { key: "believe", label: "The beliefs", body: <Believe {...p} /> },
    { key: "unknown", label: "Not known", body: <Unknown {...p} /> },
    { key: "sources", label: "Sources", body: <Sources {...p} /> },
    { key: "full", label: "Full text", body: (
      <>
        <header className="opening cols c-84"><h1 className="banner" tabIndex={-1}>{words.full.head}</h1><p className="body">{READ}</p></header>
        {r.sections.map((s) => <Text key={s.n} s={s} />)}
      </>
    ) },
  ];
  const lines = Object.fromEntries(r.sources.flatMap((g) => g.lines.map((l) => [l.id, l.plain])));
  return (
    <News name="thesis-report">
      <header className="mast">
        <div><Link href="/thesis" className="name">Thesis Builder</Link><p className="says">Investment theses on one energy niche at a time, with a source under every figure. From the Energy Research Warehouse.</p></div>
        <p className="folio"><span style={{ fontWeight: 600 }}>{words.title}</span><span>{r.geography}</span><span>{r.written}</span><span><a href="#sources">{r.count} sources</a></span></p>
      </header>
      <PaperShell pages={pages} lines={lines} dagger={words.niche.marks} />
    </News>
  );
}
