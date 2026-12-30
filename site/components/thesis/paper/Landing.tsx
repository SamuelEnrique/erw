// Energy Research Warehouse (ERW) site, chain 1002 (session 44005): the front page of Thesis Builder, in the newspaper look. What it is in
// one sentence; a real sample, drawn here with its own figures and opened by a link; how a figure is traced, shown on two real
// ones; the niches to choose from; what it does not do. The words are data/thesis/landing.json, the figures the sample
// report's own (lib/thesis/paper.ts), the counts worked out from the files. No testimonial, no logo, no number typed.
// Drawn for the internal view only (app/thesis/page.tsx): the sample it draws and opens is internal, so a reviewer keeps the
// page they had until Samuel says otherwise.
import Link from "next/link";
import type { ReactNode } from "react";
import { Key, News, Plate } from "@/components/news/News";
import { Colophon, Masthead } from "@/components/news/Paper";
import { type Leg, Gap, Years } from "./Drawings";
import { Split, T, curlyAll, shown } from "./Rows";
import { Steps } from "./Teasers";
import { OneCompany, costPair, early } from "./geo/Pages";
import { TermsOf, type TermsWords } from "./geo/Terms";
import geoData from "@/data/thesis/next-generation-geothermal.data.json";
import kept from "@/data/thesis/us-lng-export-terminals.json";
import sampleWords from "@/data/thesis/us-lng-export-terminals.pages.json";
import words from "@/data/thesis/landing.json";
import geoKept from "@/data/thesis/next-generation-geothermal.json";
import geoWords from "@/data/thesis/next-generation-geothermal.pages.json";
import aipKept from "@/data/thesis/on-site-power-for-ai-datacenters.json";
import aipWords from "@/data/thesis/on-site-power-for-ai-datacenters.pages.json";
import rows from "@/data/thesis/trace_rows.json";
import { readAip } from "@/lib/thesis/aipmd";
import { Squares } from "./aip/Parts";
import { Waits } from "./aip/PagesA";
import { TABLE } from "@/lib/thesis/niche";
import * as D from "@/lib/thesis/paper";
import { plain, readReport, readThesis, type ReportText } from "@/lib/thesis/papermd";

const SAMPLE = "/thesis/paper/us-lng-export-terminals", SECOND = "/thesis/next-generation-geothermal", THIRD = "/thesis/on-site-power-for-ai-datacenters";
const WRITTEN: Record<string, { to: string; niche: string }> = { oil_gas: { to: SAMPLE, niche: "US LNG export terminals" }, geothermal: { to: SECOND, niche: "Next-generation geothermal" }, data_centers: { to: THIRD, niche: "On-site power for AI datacenters" } };
const low = (s: string) => (/^[A-Z][a-z]/.test(s) ? s.charAt(0).toLowerCase() + s.slice(1) : s);
/** The head of a thesis's part of the page: its name, how far it is, and what a reader needs before its figures. */
const Flag = ({ to, title, state, says }: { to: string; title: string; state: string; says: string }) => <header className="flag"><h2><Link href={to}>{title.split(/(?<=:) /).map((q) => <span key={q} className="turn-here">{q} </span>)}</Link></h2><p className="state">{state}</p><p className="note">{says}</p></header>;
/** a sector's place in the index: "the grid" stands under G */
const sector = (s: string) => s.replace(/^the /, "").toLowerCase();
/** the publisher and the series behind a table's line, in words */
const SAYS: Record<string, string> = { T4: "Energy Information Administration, price of LNG exports by point of exit", T6: "International Monetary Fund, Primary Commodity Price System", T8: "Energy Information Administration, heat content of natural gas" };
/** where a visitor finds the figure itself, when the thesis's line gives the address of a neighbouring table */
const PAGE = rows.pages as Record<string, string>;
const urlOf = (l: { x: { t: string; s?: string }[] }) => l.x.find((p) => p.t === "url")?.s ?? "";
const siteOf = (url: string) => /https?:\/\/([^/\s]+)/.exec(url)?.[1]?.split(".").slice(-2).join(".") ?? "";

/** The sample's sources by the address they stand at. */
function publishers(r: ReportText) {
  const lines = r.sources.flatMap((g) => g.lines), by = new Map<string, number>();
  for (const l of lines) { const s = siteOf(urlOf(l)); by.set(s, (by.get(s) ?? 0) + 1); }
  return { all: lines.length, rest: lines.filter((l) => !siteOf(urlOf(l)).endsWith(".gov")).length, gov: [...by].filter(([s]) => s.endsWith(".gov")).reduce((a, [, n]) => a + n, 0), at: (s: string) => by.get(s) ?? 0 };
}

/** The two figures of the gap, each with its line in the sources and the row it was read from. */
function trace({ w, r }: { w: typeof words; r: ReportText }): Leg[] {
  const line = (id: string) => { const l = r.sources.flatMap((g) => g.lines).find((q) => q.id === id); if (!l) throw new Error(`no source ${id}`); return l; };
  const t = w.trail, P = D.prices(r), at = (p: { x: string; v: number | null }[], m: string) => p.find((q) => q.x === m)!.v!, dock = at(P.dock, "September"), raw = rows.dock.months[3][1] as number, heat = rows.dock.heat;
  if ((raw / heat).toFixed(2) !== dock.toFixed(2)) throw new Error("the trail's row does not give the thesis's figure");
  const where = (id: string) => <span className="its-line" key={id}><Link href={`${SAMPLE}#${id}`} className="fig">{shown(id)}</Link><span><a href={PAGE[id] ?? urlOf(line(id))} target="_blank" rel="noopener noreferrer">{SAYS[id]}</a>. {t.opens[id as keyof typeof t.opens]}</span></span>;
  return [
    { name: rows.europe.series, unit: rows.europe.unit, where: where("T6"), cells: rows.europe.months.map((m): [string, string] => [m, at(P.europe, m).toFixed(2)]), read: t.europe.read },
    { name: rows.dock.series, unit: rows.dock.unit, where: <>{where("T4")}{where(rows.dock.heatSource)}</>, cells: rows.dock.months.map((m): [string, string] => [String(m[0]), Number(m[1]).toFixed(2)]), read: <>{t.dock.read} <span className="fig">÷ {heat} = {(raw / heat).toFixed(2)}</span></> },
  ];
}

/** One page of the sample as a story on a front page: its name, its headline, its own drawing. */
const Tale = ({ to, name, head, unit, children, wide, src, base }: { to: string; name: string; head: string; unit?: string; children: ReactNode; wide: 4 | 5 | 7 | 12; src?: string; base?: string }) => (
  <article className="tale" data-wide={wide}><p className="its-name"><Link href={to}>{name}</Link></p><h3><Link href={to}>{head}</Link></h3>{unit ? <p className="plate-unit">{unit}</p> : null}<div className="tale-draw">{children}</div>{src ? <p className="plate-src"><T keep s={src} base={base ?? SAMPLE} /></p> : null}</article>);

export function Landing({ children }: { children: ReactNode }) {
  const r = readReport(kept.md), w = curlyAll(words), s = curlyAll(sampleWords), b = D.build(r), p = publishers(r);
  const name = Object.fromEntries(s.niche.inside.map((i) => [i.to, i.name])), to = (page: string) => `${SAMPLE}#${page}`, c = w.contents;
  const years = [2027, 2028, 2029, 2030, 2031].map((year) => ({ year, v: b.due.filter((q) => q.year === year).reduce((a, q) => a + q.v, 0) })), seen = new Set<string>(w.niches.twice);
  const g = curlyAll(geoWords), two = readThesis(geoKept.md), geo = (page: string) => `${SECOND}#${page}`, x = w.second;
  const h = curlyAll(aipWords), three = readAip(aipKept.md, aipWords.sources.of, "The two beliefs"), z = w.third, aip = (page: string) => `${THIRD}#${page}`, so = h.trends.rows as { so: string }[], many = (k: string[]) => so.filter((q) => k.includes(q.so)).length;
  const facts = `${p.gov} of the first thesis's ${p.all} sources are company filings with the SEC or federal agencies' own pages. The other ${p.rest} are companies' pages, international bodies and the trade press. ${words.not.numbers}`.replace(/'/g, String.fromCharCode(0x2019));
  return (
    <News name="thesis-front">
      <Masthead left={<p><b className="tb">Thesis Builder</b></p>} right={<p className="of-this"><a href="#traced">How a figure is traced</a> <a href="#niches">The niches</a></p>} />
      <div className="rule-thick">
        <header className="splash-head"><h1 className="splash" style={{ maxWidth: "none" }}>{w.head.split(/(?<=,) /).map((q) => <span key={q} className="turn-here">{q} </span>)}</h1></header>
        <div className="cols c-48 front">
          <div>
            <p className="deck">{w.deck}</p><p className="deck" style={{ marginTop: 14 }}>{w.not_advice}</p>
            <p style={{ marginTop: 24 }}><Link href={SAMPLE} className="open">{w.sample.open}</Link></p>
            <p className="note" style={{ marginTop: 14 }}>{plain(r.title)}, {r.written}, {r.count} sources. {w.sample.closed}</p>
            <p className="note also-draft">{w.sample.also[0]} {g.title.charAt(0).toLowerCase() + g.title.slice(1)}{w.sample.also[1]}</p><p className="and-second"><Link href={SECOND} className="open second">{x.open}</Link></p><p className="note also-draft">{z.also}</p><p className="and-second"><Link href={THIRD} className="open second">{z.open}</Link></p>
            <nav className="way-in" aria-label={w.sample.inside}><p className="note">{w.sample.inside}</p><ul>{s.niche.inside.map((i) => <li key={i.to}><Link href={to(i.to)}>{i.name}</Link></li>)}</ul></nav>
            <div className="follow" id="traced"><h2 className="subhead">{w.trail.head}</h2><p className="body">{w.trail.deck}</p><p className="body">{w.trail.missing}</p></div>
          </div>
          <Plate id="front-gap" head title={w.front.title} unit={w.front.unit} source={<><Link href={to("trends")}>{w.sample.from}</Link>. <T keep s={s.trends.price.source.replace(" The events: the year’s list below.", "")} base={SAMPLE} /></>}><Gap {...D.prices(r)} gapWord={s.trends.price.gap} closes={s.trends.price.closes} after={s.trends.price.after} legs={trace({ w, r })} /></Plate>
        </div>
      </div>
      <section className="band flagged" aria-label={plain(r.title)}>
        <Flag to={SAMPLE} title={`${w.sample.finished}: ${plain(r.title)}`} state={`${r.written}, ${r.count} sources`} says={c.dagger} />
        <div className="tales">
          <Tale wide={7} to={to("niche")} name={c.niche.page} head={s.niche.head} unit={c.niche.unit} src={c.niche.source}><Steps today={b.running + b.starting} years={years} words={c.niche} /></Tale>
          <Tale wide={5} to={to("capital")} name={name.capital} head={s.capital.head} unit={c.capital.unit} src={s.capital.split.source}><Split name="tale capital" parts={s.capital.split.parts} base={SAMPLE} /></Tale>
          <Tale wide={4} to={to("unit")} name={name.unit} head={c.unit.head} unit={c.unit.unit} src={s.unit.years.source}><Years {...s.unit.years.v} words={s.unit.years} /></Tale>
          <Tale wide={4} to={to("companies")} name={name.companies} head={s.companies.head} unit={c.companies.unit} src={s.companies.strip.source}><Split name="tale companies" parts={s.companies.strip.parts} base={SAMPLE} within /></Tale>
          <Tale wide={4} to={to("unknown")} name={name.unknown} head={s.unknown.head}><ul className="due">{s.unknown.calendar.of.filter((q) => c.unknown.first.includes(q.when)).map((q) => <li key={q.text}><b>{q.when}</b><T s={q.text} base={SAMPLE} /></li>)}</ul><p className="note" style={{ marginTop: 10 }}><Link href={to("unknown")}>{c.unknown.rest}</Link></p></Tale>
          <Tale wide={12} to={to("believe")} name={name.believe} head={s.believe.head}><ol className="six three">{s.believe.of.map((q, i) => ({ ...q, i })).filter((q) => c.believe.show.includes(q.i)).sort((q, z) => c.believe.show.indexOf(q.i) - c.believe.show.indexOf(z.i)).map(({ i, ...q }) => <li key={q.claim}><p className="claim">{q.claim}</p><dl><div><dt>{c.believe.for}</dt><dd><T s={q.for[0]} base={SAMPLE} /></dd></div><div><dt>{c.believe.against}</dt><dd><T s={q.against[c.believe.which[i]]} base={SAMPLE} /></dd></div><div><dt>{c.believe.due}</dt><dd><T s={q.due[0].toUpperCase() + q.due.slice(1)} base={SAMPLE} /></dd></div></dl></li>)}</ol><p className="note" style={{ marginTop: 8 }}><Link href={to("believe")}>{c.believe.rest}</Link></p></Tale>
        </div>
        <p><Link href={SAMPLE} className="open">{w.sample.open}</Link></p>
      </section>
      <section className="band flagged" aria-label={g.title}>
        <Flag to={SECOND} title={`${w.sample.second}: ${g.title.charAt(0).toLowerCase() + g.title.slice(1)}`} state={`${two.written}, ${two.count} sources`} says={x.state} />
        <div className="cols c-75">
          <article className="tale plain-tale"><p className="its-name"><Link href={SECOND}>{x.names.niche}</Link></p><h3><Link href={SECOND}>{x.one}</Link></h3><Key of={g.niche.one.legend} /><div className="tale-draw"><OneCompany w={g} slim /></div><p className="plate-src"><T keep s={x.sources.niche} base={SECOND} /></p></article>
          <div>
            <article className="tale plain-tale"><p className="its-name"><Link href={geo("first")}>{x.names.first}</Link></p><h3><Link href={geo("first")}>{g.first.head}</Link></h3>
              <p className="fourteen" role="img" aria-label={x.fourteen}>{Array.from({ length: early(g)[0] }, (_, i) => <i key={i} data-on={i < early(g)[1] ? 1 : undefined} />)}</p><p className="plate-src"><T keep s={x.sources.first} base={SECOND} /></p></article>
            <article className="tale plain-tale"><p className="its-name"><Link href={geo("cost")}>{x.names.cost}</Link></p><h3><Link href={geo("cost")}>{g.cost.head}</Link></h3>
              <div className="pair">{costPair().map((v, i) => <div key={v}><p>{x.pair[i]}<span className="fig">{v.toLocaleString("en-US")}</span></p><div style={{ width: `${(100 * v) / Math.max(...costPair())}%` }} data-c={i ? "pale" : "red"} /></div>)}</div><p className="note" style={{ marginTop: 10, color: "var(--ink)" }}><T keep s={x.block} base={SECOND} /></p><p className="plate-src"><T keep s={x.sources.cost} base={SECOND} /></p></article>
          </div>
        </div>
        <article className="tale plain-tale try-it"><p className="its-name"><Link href={geo("return")}>{x.names.return}</Link></p><h3><Link href={geo("return")}>{g.return.head}</Link></h3><p className="body">{x.try}</p>
          <TermsOf slim words={g.return.terms.words as TermsWords} loan={geoData.unit_cover[1].rate_percent} /><p className="plate-src"><T keep s={x.sources.return} base={SECOND} /></p></article>
        <p style={{ marginTop: 18 }}><Link href={SECOND} className="open second">{x.open}</Link></p>
      </section>
      <section className="band flagged" aria-label={h.title}>
        <Flag to={THIRD} title={`${w.sample.second}: ${h.title.charAt(0).toLowerCase() + h.title.slice(1)}`} state={`${three.written}, ${three.count} sources`} says={x.state} />
        <div className="cols c-75">
          <article className="tale plain-tale"><p className="its-name"><Link href={THIRD}>{x.names.niche}</Link></p><h3><Link href={THIRD}>{h.niche.head}</Link></h3><p className="plate-unit">{h.niche.one.unit}</p><Key of={h.niche.one.legend} /><div className="tale-draw"><Waits w={h} base={THIRD} /></div><p className="plate-src"><T keep s={h.niche.one.source} base={THIRD} /></p></article>
          <div>
            <article className="tale plain-tale"><p className="its-name"><Link href={aip("trends")}>{z.names.trends}</Link></p><h3><Link href={aip("trends")}>{h.trends.head}</Link></h3>
              <div className="tale-draw"><Squares size={26} label={h.trends.head} of={[{ n: many(["late"]), c: "red" }, { n: many(["kept", "early"]), c: "ink" }, { n: so.length - many(["late", "kept", "early"]), c: "line" }]} /><Key of={z.legend} /></div></article>
            <article className="tale plain-tale"><p className="its-name"><Link href={aip("first")}>{z.names.first}</Link></p><h3><Link href={aip("first")}>{h.first.head}</Link></h3><p className="body"><T s={h.first.deck} base={THIRD} /></p></article>
          </div>
        </div>
        <p style={{ marginTop: 18 }}><Link href={THIRD} className="open second">{z.open}</Link></p>
      </section>
      <section className="band" id="niches" aria-label={w.niches.kicker}>
        <div className="cols c-75" style={{ marginBottom: 22 }}><h2 className="head">{w.niches.head}</h2><p className="body beside">{w.niches.deck}</p></div>
        <div className="index">{[...TABLE].sort((x, y) => sector(x.label).localeCompare(sector(y.label))).map((t) => {
          const own = WRITTEN[t.id], rest = t.suggestions.filter((q) => !seen.has(q) && Boolean(seen.add(q))).slice(0, w.niches.most);
          return <section key={t.id} aria-label={t.label}><h3 className="smallhead">{t.label.charAt(0).toUpperCase() + t.label.slice(1)}</h3><p>{own ? <><Link href={own.to}>{own.niche}</Link> <i>{own.to === SAMPLE ? w.niches.written : w.niches.draft}</i>; </> : null}{rest.map((q, i) => (i || own ? low(q) : q)).join("; ")}</p></section>; })}</div>
      </section>
      <section className="band" aria-label={w.not.kicker}>
        <h2 className="head" style={{ marginBottom: 20 }}>{w.not.kicker}</h2>
        <dl className="cols c-57 rely">{w.not.of.map((side, i) => <div key={i}>{side.map(([h, t]) => <div key={h}><dt className="subhead">{h}</dt><dd className={i ? "body" : "deck"}>{t ?? facts}</dd></div>)}</div>)}</dl>
      </section>
      <section className="rule-thick desk" id="ask" aria-label={w.desk.kicker}><p className="kicker">{w.desk.kicker}</p>{children}</section>
      <Colophon />
    </News>
  );
}
