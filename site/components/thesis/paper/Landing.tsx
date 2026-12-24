// Energy Research Warehouse (ERW) site, chain 1002 (session 44005): the front page of Thesis Builder, in the newspaper look. What it is in
// one sentence; a real sample, drawn here with its own figures and opened by a link; how a figure is traced, shown on two real
// ones; the niches to choose from; what it does not do. The words are data/thesis/landing.json, the figures the sample
// report's own (lib/thesis/paper.ts), the counts worked out from the files. No testimonial, no logo, no number typed.
// Drawn for the internal view only (app/thesis/page.tsx): the sample it draws and opens is internal, so a reviewer keeps the
// page they had until Samuel says otherwise.
import Link from "next/link";
import type { CSSProperties, ReactNode } from "react";
import { News, Plate } from "@/components/news/News";
import { Gap } from "./Drawings";
import { Fold } from "./Fold";
import { T, curlyAll, shown } from "./Rows";
import kept from "@/data/thesis/us-lng-export-terminals.json";
import sampleWords from "@/data/thesis/us-lng-export-terminals.pages.json";
import words from "@/data/thesis/landing.json";
import { TABLE } from "@/lib/thesis/niche";
import * as D from "@/lib/thesis/paper";
import { plain, readReport, type ReportText } from "@/lib/thesis/reportmd";

const SAMPLE = "/thesis/us-lng-export-terminals", WRITTEN = { topic: "oil_gas", niche: "US LNG export terminals" };
const PUBLISHER: Record<string, string> = { "sec.gov": "Securities and Exchange Commission, company filings", "energy.gov": "Department of Energy", "eia.gov": "Energy Information Administration", "ferc.gov": "Federal Energy Regulatory Commission", "ventureglobal.com": "Venture Global", "cheniere.com": "Cheniere", "prnewswire.com": "PR Newswire", "ogj.com": "Oil & Gas Journal", "xrg.com": "XRG" };
const urlOf = (l: { x: { t: string; s?: string }[] }) => l.x.find((p) => p.t === "url")?.s ?? "";
const siteOf = (url: string) => /https?:\/\/([^/\s]+)/.exec(url)?.[1]?.split(".").slice(-2).join(".") ?? "";

/** The sample's sources by the address they stand at: those with three or more, then the rest together. */
function publishers(r: ReportText) {
  const lines = r.sources.flatMap((g) => g.lines), by = new Map<string, number>();
  for (const l of lines) { const s = siteOf(urlOf(l)); by.set(s, (by.get(s) ?? 0) + 1); }
  const all = [...by].sort((a, b) => b[1] - a[1]), named = all.filter(([, n]) => n >= 3), rest = all.filter(([, n]) => n < 3);
  return { all: lines.length, gov: all.filter(([s]) => s.endsWith(".gov")).reduce((a, [, n]) => a + n, 0), named, rest: { sites: rest.length, n: rest.reduce((a, [, n]) => a + n, 0) } };
}

function Traced({ w, r }: { w: typeof words; r: ReportText }) {
  const line = (id: string) => { const l = r.sources.flatMap((g) => g.lines).find((q) => q.id === id); if (!l) throw new Error(`no source ${id}`); return l; };
  const t = w.trace, eu = D.prices(r).europe, feb = eu.find((q) => q.x === "February")!.v!, nov = eu.find((q) => q.x === "November")!.v!;
  const Step = ({ n, name, children }: { n: number; name: string; children: ReactNode }) => <div className="step"><p className="note"><span className="fig">{n}</span> {name}</p>{children}</div>;
  const Line = ({ id }: { id: string }) => { const l = line(id); return <p className="its-line"><Link href={`${SAMPLE}#${id}`} className="fig">{shown(id)}</Link><span>{plain(l.x.filter((q) => q.t !== "url").map((q) => ("s" in q ? q.s : "")).join("").replace(/\(read through.*$/, "")).replace(/^[a-z]+(_[a-z]+)+: /, "").trim()}</span></p>; };
  const Page = ({ id }: { id: string }) => { const u = urlOf(line(id)); return <p className="its-page"><a href={u} target="_blank" rel="noopener noreferrer">{u.replace(/^https?:\/\/(www\.)?/, "")}</a></p>; };
  return (
    <section className="band" aria-label={t.kicker}>
      <h2 className="head" style={{ marginBottom: 24 }}>{t.head}</h2>
      <div className="trace">
        <Step n={1} name={t.cols[0]}><p className="said">{t.read.sentence} <b className="fig">{t.read.figure}</b> {t.read.after} <Link className="tag" href={`${SAMPLE}#${t.read.mark}`}>{shown(t.read.mark)}</Link></p></Step>
        <Step n={2} name={t.cols[1]}><Line id={t.read.mark} /></Step>
        <Step n={3} name={t.cols[2]}><Page id={t.read.mark} /></Step>
      </div>
      <h3 className="smallhead" style={{ margin: "34px 0 14px" }}>{t.worked.head}</h3>
      <div className="trace">
        <Step n={1} name={t.cols[0]}><p className="said">{t.worked.sentence} <b>{t.worked.figure}</b> {t.worked.after} <span className="tag">†</span> <Link className="tag" href={`${SAMPLE}#${t.worked.mark}`}>{shown(t.worked.mark)}</Link></p>
          <p className="fig sum" data-worked={(nov / feb).toFixed(1)}>{nov.toFixed(2)} ÷ {feb.toFixed(2)} = {(nov / feb).toFixed(2)}</p></Step>
        <Step n={2} name={t.cols[1]}><Line id={t.worked.mark} /></Step>
        <Step n={3} name={t.cols[2]}><Page id={t.worked.mark} /></Step>
      </div>
      <p className="body" style={{ marginTop: 26 }}>{t.missing}</p>
    </section>
  );
}

type Part = { name: string; v: number; say: string; color: string };
const FILL: Record<string, CSSProperties> = { ink: { background: "var(--ink)" }, cardinal: { background: "var(--cardinal)" }, quiet: { background: "#CDC7BB" }, open: { background: "#FFFFFF", boxShadow: "inset 0 0 0 1.5px var(--cardinal)" } };
/** One page's argument as one strip: its parts on one scale, each named under it. */
function Strip({ id, parts }: { id: string; parts: Part[] }) {
  const all = parts.reduce((a, p) => a + p.v, 0);
  return (
    <div>
      <div className="strip" data-scale={`strip ${id}`} aria-hidden="true">{parts.map((p) => <div key={p.name} data-bar={p.v} style={{ width: `${(100 * p.v) / all}%`, ...FILL[p.color] }} />)}</div>
      <p className="strip-says">{parts.map((p) => <span key={p.name}><span className="swatch" style={FILL[p.color]} /><b className="fig">{p.say}</b> {p.name}</span>)}</p>
    </div>
  );
}

export function Landing({ children }: { children: ReactNode }) {
  const r = readReport(kept.md), w = curlyAll(words), s = curlyAll(sampleWords), b = D.build(r), p = publishers(r), top = p.named[0][1];
  const inside = Object.fromEntries(s.niche.inside.map((i) => [i.to, i])), to = (page: string) => `${SAMPLE}#${page}`, last = D.prices(r), sep = last.europe.findIndex((q) => q.x === "September");
  const eu = last.europe[sep], dock = last.dock[sep], built = b.due.reduce((a, q) => a + q.v, 0), fee = s.believe.of[3].draw.rows, open27 = s.unknown.calendar.of.filter((q) => q.to < "2028").length, open = s.unknown.calendar.of.length;
  const c = w.contents.strips, split = s.capital.split.parts, ships = s.companies.strip.parts, bare = (x: string) => x.replace(/[ ,].*$/, "");
  const pages: { to: string; name: string; text: string; of?: Part[] }[] = [
    { to: "niche", name: c.niche.page, text: s.niche.head, of: [{ name: c.niche.parts[0], v: b.running + b.starting, say: (b.running + b.starting).toFixed(2), color: "ink" }, { name: c.niche.parts[1], v: built, say: built.toFixed(2), color: "cardinal" }] },
    { to: "believe", name: inside.believe.name, text: s.believe.head },
    { to: "trends", name: inside.trends.name, text: s.trends.head, of: [{ name: c.trends.parts[0], v: dock.v!, say: dock.say, color: "ink" }, { name: c.trends.parts[1], v: eu.v! - dock.v!, say: (eu.v! - dock.v!).toFixed(2), color: "cardinal" }] },
    { to: "unit", name: inside.unit.name, text: s.unit.head, of: [{ name: c.unit.parts[0], v: fee[1].v, say: bare(fee[1].say), color: "cardinal" }, { name: c.unit.parts[1], v: fee[0].v - fee[1].v, say: fee[0].say, color: "quiet" }] },
    { to: "capital", name: inside.capital.name, text: s.capital.head, of: split.map((p, i) => ({ name: c.capital.parts[i], v: p.value, say: p.value.toFixed(2), color: p.color === "open-cardinal" ? "open" : p.color })) },
    { to: "companies", name: inside.companies.name, text: s.companies.head, of: ships.map((p) => ({ name: p.name, v: p.value, say: p.says, color: p.color })) },
    { to: "unknown", name: inside.unknown.name, text: s.unknown.head, of: [{ name: c.unknown.parts[0], v: open27, say: String(open27), color: "cardinal" }, { name: c.unknown.parts[1], v: open - open27, say: String(open - open27), color: "quiet" }] },
  ];
  return (
    <News name="thesis-front">
      <header className="mast">
        <div><p className="name">Thesis Builder</p></div>
        <p className="folio"><span>Energy Research Warehouse</span><a href="#niches">The niches</a><a href="#traced">How a figure is traced</a><a href="#ask">Ask for a report</a></p>
      </header>
      <div className="rule-thick">
        <header className="splash-head"><h1 className="splash" style={{ maxWidth: "40ch" }}>{w.head}</h1></header>
        <div className="cols c-48 front">
          <div>
            <p className="deck">{w.deck}</p>
            <p style={{ marginTop: 24 }}><Link href={SAMPLE} className="open">{w.sample.open}</Link></p>
            <p className="note" style={{ marginTop: 14 }}>{plain(r.title)}, {r.written}, {r.count} sources. {w.sample.says}</p>
          </div>
          <Plate id="front-gap" title={s.trends.price.title} unit={s.trends.price.unit} source={<><Link href={to("trends")}>{w.sample.from}</Link>. <T s={s.trends.price.source} base={SAMPLE} /></>}><Gap {...D.prices(r)} gapWord={s.trends.price.gap} closes={s.trends.price.closes} /></Plate>
        </div>
      </div>
      <div id="traced"><Traced w={w} r={r} /></div>
      <section className="band" aria-label={w.from.kicker}>
        <div className="cols c-57">
          <div><h2 className="head">{w.from.head}</h2>
            <p className="body" style={{ marginTop: 12 }}>{p.gov} of the {p.all} stand at addresses of the US government. A company&rsquo;s own filing comes before a news story about it.</p></div>
          <Plate id="publishers" title={w.from.title} unit={w.from.unit}>
            <div data-scale="publishers">{p.named.map(([site, n]) => (
              <div key={site} className="pub"><p>{PUBLISHER[site] ?? site}</p><p className="fig v">{n}</p><div className="track"><div className="bar" data-bar={n} data-c={site.endsWith(".gov") ? "ink" : "quiet"} style={{ width: `${(100 * n) / top}%` }} /></div></div>))}</div>
            <p className="note" style={{ paddingTop: 9, borderTop: "1px solid var(--hair)" }}>The other {p.rest.n} stand at {p.rest.sites} addresses with one or two sources each. The solid ink bars are the government&rsquo;s.</p>
          </Plate>
        </div>
      </section>
      <section className="band" aria-label={w.contents.kicker}>
        <div className="cols c-57"><h2 className="head">{w.contents.head}</h2><p className="body beside">{w.contents.deck}</p></div>
        <ol className="contents">{pages.map((q) => (
          <li key={q.to}>
            <p className="its-name"><Link href={to(q.to)}>{q.name}</Link></p>
            <h3 className="smallhead"><Link href={to(q.to)}>{q.text}</Link></h3>
            {q.of ? <Strip id={q.to} parts={q.of} /> : <ul className="six">{s.believe.of.map((x) => <li key={x.claim}>{x.claim}</li>)}</ul>}
          </li>))}</ol>
      </section>
      <section className="band" id="niches" aria-label={w.niches.kicker}>
        <div className="cols c-57" style={{ marginBottom: 22 }}><h2 className="head">{w.niches.head}</h2><p className="body beside">{w.niches.deck}</p></div>
        <Fold n={TABLE.length} className="offer" what="sectors">{TABLE.map((t) => (
          <section key={t.id} aria-label={t.label}><h3 className="smallhead">{t.label.charAt(0).toUpperCase() + t.label.slice(1)}</h3>
            <ul>{t.id === WRITTEN.topic ? <li className="written"><Link href={SAMPLE}>{WRITTEN.niche}</Link> <span>{w.niches.written}</span></li> : null}{t.suggestions.map((q) => <li key={q}>{q}</li>)}</ul></section>))}</Fold>
      </section>
      <section className="band" aria-label={w.not.kicker}>
        <h2 className="head" style={{ marginBottom: 20 }}>{w.not.kicker}</h2>
        <dl className="limits">{w.not.of.map(([h, t]) => <div key={h}><dt className="subhead">{h}</dt><dd className="body">{t}</dd></div>)}</dl>
      </section>
      <section className="rule-thick desk" id="ask" aria-label={w.desk.kicker}><p className="kicker">{w.desk.kicker}</p>{children}</section>
    </News>
  );
}
