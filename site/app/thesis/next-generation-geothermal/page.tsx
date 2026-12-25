import type { Metadata } from "next";
import { cookies } from "next/headers";
import { notFound } from "next/navigation";
import { News } from "@/components/news/News";
import { BlockView } from "@/components/thesis/reportview/Blocks";
import { ReportFoot, ReportHead } from "@/components/thesis/paper/Head";
import { PaperShell, type PaperPage } from "@/components/thesis/paper/PaperShell";
import { Sources } from "@/components/thesis/paper/Pages";
import { Believe, Buyers, Capital, Compare, Cost, Exit, First, Investors, Map, Niche, Return, Startups, TheWells, Trends, Unknown } from "@/components/thesis/paper/geo/Pages";
import { Committee, Conditions, Impair, Suppliers, Toolmakers } from "@/components/thesis/paper/geo/More";
import { curlyAll } from "@/components/thesis/paper/Rows";
import kept from "@/data/thesis/next-generation-geothermal.json";
import data from "@/data/thesis/next-generation-geothermal.data.json";
import words from "@/data/thesis/next-generation-geothermal.pages.json";
import titles from "@/data/thesis/next-generation-geothermal.sources.json";
import { COOKIE } from "@/lib/release";
import { inline, readThesis, sourceLine, type Section } from "@/lib/thesis/reportmd";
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
  const r = readThesis(kept.md);
  // what the profiles and the data files cite and the text does not: each line comes from the files' own list of sources, in a group of its own
  const cited = new Set(r.sources.flatMap((g) => g.lines.map((l) => l.id))), also = new Set(JSON.stringify([data.startups_card, data.cost_kw, data.origins_place]).match(/\b[STR]\d+\b/g));
  r.sources.push({ title: "Cited in the profiles and data files only", lines: data.sources_list.filter((q) => also.has(q.id) && !cited.has(q.id)).map((q) => ({ id: q.id, x: inline(`${q.publisher}, ${q.title}, ${q.date}. ${q.address}`), plain: `${q.publisher}, ${q.title}, ${q.date}` })) });
  // a table that only the files cite still stands with the tables, and every line is one a reader can use
  const own = r.sources[0], rest = r.sources[r.sources.length - 1], known = titles.titles as Record<string, string>;
  own.lines = [...own.lines, ...rest.lines.filter((l) => l.id[0] === "T")].sort((a, b) => Number(a.id.slice(1)) - Number(b.id.slice(1))); rest.lines = rest.lines.filter((l) => l.id[0] !== "T");
  for (const g of r.sources) for (const l of g.lines) l.plain = known[l.id] ?? sourceLine(l.plain);
  const p = { r, w: curlyAll(words) };
  const pages: PaperPage[] = [
    { key: "niche", label: "The niche", body: <Niche {...p} /> },
    { key: "map", label: "Map", body: <Map {...p} /> },
    { key: "trends", label: "Plants", body: <Trends {...p} /> },
    { key: "wells", label: "Wells", body: <TheWells {...p} /> },
    { key: "committee", label: "Nine numbers", body: <Committee {...p} /> },
    { key: "exit", label: "Exit", body: <Exit {...p} /> },
    { key: "capital", label: "Capital", body: <Capital {...p} /> },
    { key: "cost", label: "Cost", body: <Cost {...p} /> },
    { key: "return", label: "Return", body: <Return {...p} /> },
    { key: "compare", label: "Comparables", body: <Compare {...p} /> },
    { key: "buyers", label: "Buyers", body: <Buyers {...p} /> },
    { key: "impair", label: "Risks", body: <Impair {...p} /> },
    { key: "investors", label: "Investors", body: <Investors {...p} /> },
    { key: "startups", label: "Companies", body: <Startups {...p} /> },
    { key: "suppliers", label: "Suppliers", body: <Suppliers {...p} /> },
    { key: "first", label: "First check", body: <First {...p} /> },
    { key: "toolmakers", label: "Toolmakers", body: <Toolmakers {...p} /> },
    { key: "believe", label: "Beliefs", body: <Believe {...p} /> },
    { key: "conditions", label: "Conditions", body: <Conditions {...p} /> },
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
      <ReportHead title={words.title} draft place={r.geography} day={r.written} sources={r.count} />
      <PaperShell pages={pages} lines={lines} dagger={words.niche.marks} />
      <ReportFoot />
    </News>
  );
}
