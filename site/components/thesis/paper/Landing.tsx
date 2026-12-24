// Energy Research Warehouse (ERW) site, chain 1002 (session 44005): the front page of Thesis Builder, in the newspaper look. What it is in
// one sentence; a real sample, drawn here with its own figures and opened by a link; how a figure is traced, shown on two real
// ones; the niches to choose from; what it does not do. The words are data/thesis/landing.json, the figures the sample
// report's own (lib/thesis/paper.ts), the counts worked out from the files. No testimonial, no logo, no number typed.
// Drawn for the internal view only (app/thesis/page.tsx): the sample it draws and opens is internal, so a reviewer keeps the
// page they had until Samuel says otherwise.
import Link from "next/link";
import type { ReactNode } from "react";
import { News, Plate } from "@/components/news/News";
import { Cost, Fleet, Gap, Rates } from "./Drawings";
import { T, curlyAll } from "./Rows";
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
  const Line = ({ id }: { id: string }) => { const l = line(id); return <p className="its-line"><Link href={`${SAMPLE}#${id}`} className="fig">{id}</Link><span>{plain(l.x.filter((q) => q.t !== "url").map((q) => ("s" in q ? q.s : "")).join("").replace(/\(read through.*$/, "")).trim()}</span></p>; };
  const Page = ({ id }: { id: string }) => { const u = urlOf(line(id)); return <p className="its-page"><a href={u} target="_blank" rel="noopener noreferrer">{u.replace(/^https?:\/\/(www\.)?/, "")}</a></p>; };
  return (
    <section className="band" aria-label={t.kicker}>
      <p className="kicker">{t.kicker}</p><h2 className="head" style={{ margin: "5px 0 24px" }}>{t.head}</h2>
      <div className="trace">
        <Step n={1} name={t.cols[0]}><p className="said">{t.read.sentence} <b className="fig">{t.read.figure}</b> {t.read.after} <Link className="tag" href={`${SAMPLE}#${t.read.mark}`}>{t.read.mark}</Link></p></Step>
        <Step n={2} name={t.cols[1]}><Line id={t.read.mark} /></Step>
        <Step n={3} name={t.cols[2]}><Page id={t.read.mark} /></Step>
      </div>
      <h3 className="smallhead" style={{ margin: "34px 0 14px" }}>{t.worked.head}</h3>
      <div className="trace">
        <Step n={1} name={t.cols[0]}><p className="said">{t.worked.sentence} <b>{t.worked.figure}</b> {t.worked.after} <span className="tag">†</span> <Link className="tag" href={`${SAMPLE}#${t.worked.mark}`}>{t.worked.mark}</Link></p>
          <p className="fig sum" data-worked={(nov / feb).toFixed(1)}>{nov.toFixed(2)} ÷ {feb.toFixed(2)} = {(nov / feb).toFixed(2)}</p></Step>
        <Step n={2} name={t.cols[1]}><Line id={t.worked.mark} /></Step>
        <Step n={3} name={t.cols[2]}><Page id={t.worked.mark} /></Step>
      </div>
      <p className="body" style={{ marginTop: 26 }}>{t.missing}</p>
    </section>
  );
}

export function Landing({ children }: { children: ReactNode }) {
  const r = readReport(kept.md), w = curlyAll(words), s = curlyAll(sampleWords), b = D.build(r), p = publishers(r), top = p.named[0][1];
  const inside = Object.fromEntries(s.niche.inside.map((i) => [i.to, i])), to = (page: string) => `${SAMPLE}#${page}`;
  const Picture = ({ page, children: drawing, title, unit }: { page: string; children: ReactNode; title: string; unit: string }) => (
    <article>
      <h3 className="smallhead"><Link href={to(page)}>{inside[page].text}</Link></h3>
      <p className="note" style={{ margin: "7px 0 10px" }}><b>{title}</b> <T s={unit} base={SAMPLE} /></p>
      <div className="pic plate">{drawing}</div>
    </article>
  );
  return (
    <News name="thesis-front">
      <header className="mast">
        <div><p className="name">Thesis Builder</p></div>
        <p className="folio"><span>Energy Research Warehouse</span><a href="#niches">The niches</a><a href="#traced">How a figure is traced</a><a href="#ask">Ask for a report</a></p>
      </header>
      <div className="rule-thick">
        <header className="splash-head"><h1 className="splash" style={{ maxWidth: "21ch" }}>{w.head}</h1></header>
        <div className="cols c-48 front">
          <div>
            <p className="deck">{w.deck}</p>
            <section aria-label={w.sample.kicker} className="investor">
              <p className="kicker">{w.sample.kicker}: {plain(r.title)}</p>
              <h2 className="subhead" style={{ margin: "5px 0 8px" }}><Link href={SAMPLE}>{s.niche.head}</Link></h2>
              <p className="note">{r.written.replace(/^w/, "W")}, {r.count} sources. {w.sample.says}</p>
              <p style={{ marginTop: 16 }}><Link href={SAMPLE} className="open">{w.sample.open}</Link></p>
            </section>
          </div>
          <Plate id="front-fleet" title={s.niche.hero.title} unit={s.niche.hero.unit} source={<T s={s.niche.hero.source} base={SAMPLE} />}><Fleet running={b.running} starting={b.starting} due={b.due} words={s.niche.hero} /></Plate>
        </div>
      </div>
      <section className="band" aria-label={w.contents.kicker}>
        <p className="kicker">{w.contents.kicker}</p><h2 className="head" style={{ margin: "5px 0 20px" }}>{w.contents.head}</h2>
        <div className="cols ruled c-444">
          <Picture page="trends" title="USD per MMBtu in 2026." unit="A cargo at Sabine Pass's dock, against gas in Europe and Asia [T4, T6]."><Gap {...D.prices(r)} gapWord={s.trends.price.gap} closes={s.trends.price.closes} /></Picture>
          <Picture page="unit" title={`${s.unit.cost.title}.`} unit="USD, by the peak a plant can make."><Cost of={D.costs(r)} /></Picture>
          <Picture page="capital" title={`${s.capital.rates.title}.`} unit={s.capital.rates.unit}><Rates of={D.rates(r)} /></Picture>
        </div>
        <ul className="inside" style={{ marginTop: 30 }}>{["believe", "companies", "unknown"].map((k) => <li key={k}><Link href={to(k)}><span className="to">{inside[k].name}</span><span className="t">{inside[k].text}</span></Link></li>)}</ul>
      </section>
      <div id="traced"><Traced w={w} r={r} /></div>
      <section className="band" aria-label={w.from.kicker}>
        <div className="cols c-57">
          <div><p className="kicker">{w.from.kicker}</p><h2 className="head" style={{ marginTop: 5 }}>{w.from.head}</h2>
            <p className="body" style={{ marginTop: 12 }}>{p.gov} of the {p.all} stand at addresses of the US government. A company&rsquo;s own filing comes before a news story about it.</p></div>
          <Plate id="publishers" title={w.from.title} unit={w.from.unit}>
            <div data-scale="publishers">{p.named.map(([site, n]) => (
              <div key={site} className="pub"><p>{PUBLISHER[site] ?? site}</p><p className="fig v">{n}</p><div className="track"><div className="bar" data-bar={n} data-c={site.endsWith(".gov") ? "ink" : "quiet"} style={{ width: `${(100 * n) / top}%` }} /></div></div>))}</div>
            <p className="note" style={{ paddingTop: 9, borderTop: "1px solid var(--hair)" }}>The other {p.rest.n} stand at {p.rest.sites} addresses with one or two sources each. The solid ink bars are the government&rsquo;s.</p>
          </Plate>
        </div>
      </section>
      <section className="band" id="niches" aria-label={w.niches.kicker}>
        <div className="cols c-57" style={{ marginBottom: 22 }}><div><p className="kicker">{w.niches.kicker}</p><h2 className="head" style={{ marginTop: 5 }}>{w.niches.head}</h2></div><p className="body beside">{w.niches.deck}</p></div>
        <div className="offer">{TABLE.map((t) => (
          <section key={t.id} aria-label={t.label}><h3 className="smallhead">{t.label.charAt(0).toUpperCase() + t.label.slice(1)}</h3>
            <ul>{t.id === WRITTEN.topic ? <li className="written"><Link href={SAMPLE}>{WRITTEN.niche}</Link> <span>{w.niches.written}</span></li> : null}{t.suggestions.map((q) => <li key={q}>{q}</li>)}</ul></section>))}</div>
      </section>
      <section className="band" aria-label={w.not.kicker}>
        <p className="kicker" style={{ marginBottom: 14 }}>{w.not.kicker}</p>
        <div className="cols ruled c-444">{w.not.of.map(([h, t]) => <div key={h}><h2 className="subhead">{h}</h2><p className="body" style={{ marginTop: 8 }}>{t}</p></div>)}</div>
      </section>
      <section className="rule-thick desk" id="ask" aria-label={w.desk.kicker}><p className="kicker">{w.desk.kicker}</p>{children}</section>
    </News>
  );
}
