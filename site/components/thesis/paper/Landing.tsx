// Energy Research Warehouse (ERW) site, chain 1002 (session 44005): the front page of Thesis Builder, in the newspaper look. What it is in
// one sentence; a real sample, drawn here with its own figures and opened by a link; how a figure is traced, shown on two real
// ones; the niches to choose from; what it does not do. The words are data/thesis/landing.json, the figures the sample
// report's own (lib/thesis/paper.ts), the counts worked out from the files. No testimonial, no logo, no number typed.
// Drawn for the internal view only (app/thesis/page.tsx): the sample it draws and opens is internal, so a reviewer keeps the
// page they had until Samuel says otherwise.
import Link from "next/link";
import type { ReactNode } from "react";
import { News, Plate } from "@/components/news/News";
import { Gap, Years } from "./Drawings";
import { Fold } from "./Fold";
import { Bar, Split, T, curlyAll, shown } from "./Rows";
import { Dates, Steps } from "./Teasers";
import { OneCompany, cap, coreOf, costs, nabors, slug, yearsMoney } from "./geo/Pages";
import kept from "@/data/thesis/us-lng-export-terminals.json";
import sampleWords from "@/data/thesis/us-lng-export-terminals.pages.json";
import words from "@/data/thesis/landing.json";
import geoKept from "@/data/thesis/next-generation-geothermal.json";
import geoWords from "@/data/thesis/next-generation-geothermal.pages.json";
import rows from "@/data/thesis/trace_rows.json";
import { TABLE } from "@/lib/thesis/niche";
import * as D from "@/lib/thesis/paper";
import { plain, readReport, readThesis, type ReportText } from "@/lib/thesis/reportmd";

const SAMPLE = "/thesis/us-lng-export-terminals", SECOND = "/thesis/next-generation-geothermal";
const WRITTEN: Record<string, { to: string; niche: string }> = { oil_gas: { to: SAMPLE, niche: "US LNG export terminals" }, geothermal: { to: SECOND, niche: "Next-generation geothermal" } };
const GOV: [string, string][] = [["sec.gov", "are company filings at the Securities and Exchange Commission"], ["energy.gov", "are the Department of Energy's"], ["eia.gov", "the Energy Information Administration's"]];
/** the publisher and the series behind a table's line, in words */
const SAYS: Record<string, string> = { T4: "Energy Information Administration, US exports by point of exit", T6: "International Monetary Fund, Primary Commodity Price System", T8: "Energy Information Administration, heat content of natural gas, US average of 2025" };
const urlOf = (l: { x: { t: string; s?: string }[] }) => l.x.find((p) => p.t === "url")?.s ?? "";
const siteOf = (url: string) => /https?:\/\/([^/\s]+)/.exec(url)?.[1]?.split(".").slice(-2).join(".") ?? "";

/** The sample's sources by the address they stand at. */
function publishers(r: ReportText) {
  const lines = r.sources.flatMap((g) => g.lines), by = new Map<string, number>();
  for (const l of lines) { const s = siteOf(urlOf(l)); by.set(s, (by.get(s) ?? 0) + 1); }
  return { all: lines.length, gov: [...by].filter(([s]) => s.endsWith(".gov")).reduce((a, [, n]) => a + n, 0), at: (s: string) => by.get(s) ?? 0 };
}

/** One figure of the chart followed back: the sum, the two figures under it, each one's line in the sources and the row it was read from. */
function Trail({ w, r }: { w: typeof words; r: ReportText }) {
  const line = (id: string) => { const l = r.sources.flatMap((g) => g.lines).find((q) => q.id === id); if (!l) throw new Error(`no source ${id}`); return l; };
  const t = w.trail, P = D.prices(r), at = (p: { x: string; v: number | null }[], m: string) => p.find((q) => q.x === m)!.v!, eu = at(P.europe, "September"), dock = at(P.dock, "September"), raw = rows.dock.months[3][1] as number, heat = rows.dock.heat;
  if ((raw / heat).toFixed(2) !== dock.toFixed(2)) throw new Error("the trail's row does not give the thesis's figure");
  const Leg = ({ v, name, read, sum, ids, series, unit, months }: { v: number; name: string; read: string; sum?: string; ids: string[]; series: string; unit: string; months: [string, number][] }) => (
    <div className="leg">
      <div><p className="leg-v fig">{v.toFixed(2)}</p><p className="leg-name">{name}</p></div>
      <div><p className="note">{t.line}</p>{ids.map((id) => <p key={id} className="its-line"><Link href={`${SAMPLE}#${id}`} className="fig">{shown(id)}</Link><span>{SAYS[id] ?? ""} <a href={urlOf(line(id))} target="_blank" rel="noopener noreferrer">{urlOf(line(id)).replace(/^https?:\/\/(www\.)?/, "").replace(/\?.*$/, "")}</a></span></p>)}</div>
      <div><p className="note">{t.row}</p>
        <table className="its-row"><caption>{series}<span>{unit}</span></caption><thead><tr>{months.map(([m]) => <th key={m} scope="col">{m}</th>)}</tr></thead><tbody><tr>{months.map(([m, x], i) => <td key={m} className="fig" data-ring={i === months.length - 1 ? 1 : undefined}>{x.toFixed(2)}</td>)}</tr></tbody></table>
        <p className="note" style={{ marginTop: 8 }}>{read}{sum ? <>: <span className="fig">{sum}</span></> : "."}</p></div>
    </div>);
  return (
    <section className="band trail-band" aria-label={t.kicker}>
      <div className="cols c-75"><h2 className="head"><span className="trail-v">{(eu - dock).toFixed(2)}</span>, {t.head}</h2><p className="body beside">{t.deck}</p></div>
      <div className="trail">
        <p className="trail-sum"><b className="fig">{(eu - dock).toFixed(2)}</b><span className="fig">{eu.toFixed(2)} − {dock.toFixed(2)}</span><span>{t.is}</span></p>
        <Leg v={eu} name={t.europe.name} read={t.europe.read} ids={["T6"]} series={rows.europe.series} unit={rows.europe.unit} months={rows.europe.months.map((m) => [m, at(P.europe, m)])} />
        <Leg v={dock} name={t.dock.name} read={t.dock.read} sum={`${raw.toFixed(2)} ÷ ${heat} = ${(raw / heat).toFixed(2)}`} ids={["T4", rows.dock.heatSource]} series={rows.dock.series} unit={rows.dock.unit} months={rows.dock.months as [string, number][]} />
      </div>
      <p className="body" style={{ marginTop: 22 }}>{t.missing}</p>
    </section>
  );
}

/** One page of the sample as a story on a front page: its name, its headline, its own drawing. */
const Tale = ({ to, name, head, unit, children, lead }: { to: string; name: string; head: string; unit?: string; children: ReactNode; lead?: boolean }) => (
  <article className="tale" data-lead={lead ? 1 : undefined}><p className="its-name"><Link href={to}>{name}</Link></p><h3><Link href={to}>{head}</Link></h3>{unit ? <p className="plate-unit">{unit}</p> : null}<div className="tale-draw">{children}</div></article>);

export function Landing({ children }: { children: ReactNode }) {
  const r = readReport(kept.md), w = curlyAll(words), s = curlyAll(sampleWords), b = D.build(r), p = publishers(r), P = D.prices(r);
  const name = Object.fromEntries(s.niche.inside.map((i) => [i.to, i.name])), to = (page: string) => `${SAMPLE}#${page}`, sep = P.europe.findIndex((q) => q.x === "September"), c = w.contents;
  const years = [2027, 2028, 2029, 2030, 2031].map((year) => ({ year, v: b.due.filter((q) => q.year === year).reduce((a, q) => a + q.v, 0) })), seen = new Set<string>();
  const g = curlyAll(geoWords), two = readThesis(geoKept.md), geo = (page: string) => `${SECOND}#${page}`, money = yearsMoney(), kw = costs(), x = w.second;
  const facts = `${p.gov} of the ${p.all} sources stand at addresses of the US government: ${GOV.map(([site, says]) => `${p.at(site)} ${says}`).join(", ")}. A company's own filing comes before a news story about it.`.replace(/'/g, String.fromCharCode(0x2019));
  return (
    <News name="thesis-front">
      <header className="mast">
        <div><p className="name">Thesis Builder</p></div>
        <p className="folio"><span>Energy Research Warehouse</span><a href="#niches">The niches</a><a href="#traced">How a figure is traced</a></p>
      </header>
      <div className="rule-thick">
        <header className="splash-head"><h1 className="splash" style={{ maxWidth: "40ch" }}>{w.head}</h1></header>
        <div className="cols c-48 front">
          <div>
            <p className="deck">{w.deck}</p>
            <p style={{ marginTop: 24 }}><Link href={SAMPLE} className="open">{w.sample.open}</Link></p>
            <p className="note" style={{ marginTop: 14 }}>{plain(r.title)}, {r.written}, {r.count} sources. {w.sample.says}</p>
            <p className="also"><Link href={SECOND}>{g.title}</Link><span className="note">{w.sample.second}, {two.count} sources</span></p>
          </div>
          <Plate id="front-gap" head title={w.front.title} unit={w.front.unit} source={<><Link href={to("trends")}>{w.sample.from}</Link>. <T keep s={s.trends.price.source.replace(" The events: the year’s list below.", "")} base={SAMPLE} /></>}><Gap {...D.prices(r)} gapWord={s.trends.price.gap} closes={s.trends.price.closes} /></Plate>
        </div>
      </div>
      <div id="traced"><Trail w={w} r={r} /></div>
      <section className="band" aria-label={c.kicker}>
        <div className="tales-head"><h2 className="head">{c.head}</h2><p className="note">{plain(r.title)}, {r.written}</p></div>
        <div className="tales">
          <Tale lead to={to("niche")} name={c.niche.page} head={s.niche.head} unit={c.niche.unit}><Steps today={b.running + b.starting} years={years} words={c.niche} /></Tale>
          <Tale to={to("capital")} name={name.capital} head={s.capital.head} unit={c.capital.unit}><Split name="tale capital" parts={s.capital.split.parts} base={SAMPLE} /></Tale>
          <Tale to={to("unit")} name={name.unit} head={s.unit.head} unit={c.unit.unit}><Years {...s.unit.years.v} words={s.unit.years} /></Tale>
          <Tale to={to("companies")} name={name.companies} head={s.companies.head}><Split name="tale companies" parts={s.companies.strip.parts} base={SAMPLE} /></Tale>
          <Tale to={to("trends")} name={name.trends} head={s.trends.head} unit={c.trends.unit}><div data-scale="tale trends">{[P.europe[sep], P.dock[sep]].map((q, i) => <div key={i} className="two"><p>{c.trends.parts[i]}<span className="fig">{q.say}</span></p><Bar v={q.v!} top={P.europe[sep].v!} h={18} c={i ? "ink" : "cardinal"} /></div>)}</div></Tale>
          <Tale to={to("believe")} name={name.believe} head={s.believe.head}><ol className="six">{s.believe.of.map((x) => <li key={x.claim}>{x.claim}</li>)}</ol></Tale>
          <Tale to={to("unknown")} name={name.unknown} head={s.unknown.head} unit={c.unknown.unit}><Dates of={s.unknown.calendar.of} /></Tale>
        </div>
      </section>
      <section className="band" aria-label={g.title}>
        <div className="tales-head"><h2 className="head">{x.head}</h2><p className="note">{g.title}, {two.written}. {x.state}</p></div>
        <div className="tales">
          <Tale lead to={geo("niche")} name={x.names.niche} head={g.niche.head} unit={g.niche.one.title}><OneCompany w={g} /></Tale>
          <Tale to={geo("startups")} name={x.names.startups} head={x.startups}><dl className="who">{coreOf().map((q) => <div key={q.place}><dt>{cap(q.place)}</dt><dd>{q.of.map((n, i) => <span key={n}>{i ? ", " : ""}<Link href={geo(slug(n))}>{n}</Link></span>)}</dd></div>)}</dl></Tale>
          <Tale to={geo("cost")} name={x.names.cost} head={g.cost.head} unit={x.costUnit}><div data-scale="tale cost">{x.costs.map((n, i) => <div key={n} className="two"><p>{n}<span className="fig">{kw[i].toLocaleString("en-US")}</span></p><Bar v={kw[i]} top={kw[0]} h={18} c={i ? "open-cardinal" : "cardinal"} /></div>)}</div></Tale>
          <Tale to={geo("capital")} name={x.names.capital} head={g.capital.head} unit={x.capitalUnit}><Split name="tale year" base={SECOND} parts={g.capital.parts.map(([n, color], i) => ({ name: n, value: money[i], says: money[i].toLocaleString("en-US", { minimumFractionDigits: 1 }), color: ({ red: "cardinal", ink: "ink" } as Record<string, string>)[color] ?? "quiet" }))} /></Tale>
          <Tale to={geo("investors")} name={x.names.investors} head={g.investors.head} unit={x.investorsUnit}><ul className="four">{nabors().map((n) => <li key={n}><Link href={geo(slug(n))}>{n}</Link></li>)}</ul></Tale>
        </div>
      </section>
      <section className="band" id="niches" aria-label={w.niches.kicker}>
        <div className="cols c-57" style={{ marginBottom: 22 }}><h2 className="head">{w.niches.head}</h2><p className="body beside">{w.niches.deck}</p></div>
        <Fold n={TABLE.length} className="offer" what="sectors">{[...TABLE].sort((x, y) => Number(y.id in WRITTEN) - Number(x.id in WRITTEN)).map((t) => (
          <section key={t.id} aria-label={t.label}><h3 className="smallhead">{t.label.charAt(0).toUpperCase() + t.label.slice(1)}</h3>
            <ul>{WRITTEN[t.id] ? <li className="written"><Link href={WRITTEN[t.id].to}>{WRITTEN[t.id].niche}</Link> <span>{w.niches.written}</span></li> : null}{t.suggestions.filter((q) => !seen.has(q) && Boolean(seen.add(q))).map((q) => <li key={q}>{q}</li>)}</ul></section>))}</Fold>
      </section>
      <section className="band" aria-label={w.not.kicker}>
        <h2 className="head" style={{ marginBottom: 20 }}>{w.not.kicker}</h2>
        <dl className="limits">{w.not.of.map(([h, t]) => <div key={h}><dt className="subhead">{h}</dt><dd className="body">{t ?? facts}</dd></div>)}</dl>
        <p className="end"><Link href={SAMPLE} className="open">{w.sample.open}</Link><span className="note">{w.end}, {r.written}, {r.count} sources</span></p>
      </section>
      <section className="rule-thick desk" id="ask" aria-label={w.desk.kicker}><p className="kicker">{w.desk.kicker}</p>{children}</section>
    </News>
  );
}
