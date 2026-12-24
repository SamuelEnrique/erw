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
import { Split, T, curlyAll, shown } from "./Rows";
import { Steps } from "./Teasers";
import { OneCompany } from "./geo/Pages";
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
const low = (s: string) => (/^[A-Z][a-z]/.test(s) ? s.charAt(0).toLowerCase() + s.slice(1) : s);
/** The head of a thesis's part of the page: its name, how far it is, and what a reader needs before its figures. */
const Flag = ({ to, title, state, says }: { to: string; title: string; state: string; says: string }) => <header className="flag"><h2><Link href={to}>{title}</Link></h2><p className="state">{state}</p><p className="note">{says}</p></header>;
/** a sector's place in the index: "the grid" stands under G */
const sector = (s: string) => s.replace(/^the /, "").toLowerCase();
const GOV: [string, string][] = [["sec.gov", "are company filings at the Securities and Exchange Commission"], ["energy.gov", "are the Department of Energy's"], ["eia.gov", "the Energy Information Administration's"]];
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

/** One figure of the chart followed back: the sum, the two figures under it, each one's line in the sources and the row it was read from. */
function Trail({ w, r }: { w: typeof words; r: ReportText }) {
  const line = (id: string) => { const l = r.sources.flatMap((g) => g.lines).find((q) => q.id === id); if (!l) throw new Error(`no source ${id}`); return l; };
  const t = w.trail, P = D.prices(r), at = (p: { x: string; v: number | null }[], m: string) => p.find((q) => q.x === m)!.v!, eu = at(P.europe, "September"), dock = at(P.dock, "September"), raw = rows.dock.months[3][1] as number, heat = rows.dock.heat;
  if ((raw / heat).toFixed(2) !== dock.toFixed(2)) throw new Error("the trail's row does not give the thesis's figure");
  const Leg = ({ v, name, read, sum, ids, series, unit, months }: { v: number; name: string; read: string; sum?: string; ids: string[]; series: string; unit: string; months: [string, number][] }) => (
    <div className="leg">
      <div><p className="leg-v fig">{v.toFixed(2)}</p><p className="leg-name">{name}</p></div>
      <div><p className="note">{t.line}</p>{ids.map((id) => <p key={id} className="its-line"><Link href={`${SAMPLE}#${id}`} className="fig">{shown(id)}</Link><span><a href={PAGE[id] ?? urlOf(line(id))} target="_blank" rel="noopener noreferrer">{SAYS[id]}</a>. {t.opens[id as keyof typeof t.opens]}</span></p>)}</div>
      <div><p className="note">{t.row}</p>
        <table className="its-row"><caption>{series}<span>{unit}</span></caption><thead><tr>{months.map(([m]) => <th key={m} scope="col">{m}</th>)}</tr></thead><tbody><tr>{months.map(([m, x], i) => <td key={m} className="fig" data-ring={i === months.length - 1 ? 1 : undefined}>{x.toFixed(2)}</td>)}</tr></tbody></table>
        <p className="note" style={{ marginTop: 8 }}>{read}{sum ? <>: <span className="fig" style={{ whiteSpace: "nowrap" }}>{sum}</span></> : "."}</p></div>
    </div>);
  return (
    <section className="band trail-band" aria-label={t.kicker}>
      <div className="cols c-75"><h2 className="head">{t.head}</h2><p className="body beside">{t.deck}</p></div>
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
const Tale = ({ to, name, head, unit, children, wide, src, base }: { to: string; name: string; head: string; unit?: string; children: ReactNode; wide: 4 | 5 | 7 | 12; src?: string; base?: string }) => (
  <article className="tale" data-wide={wide}><p className="its-name"><Link href={to}>{name}</Link></p><h3><Link href={to}>{head}</Link></h3>{unit ? <p className="plate-unit">{unit}</p> : null}<div className="tale-draw">{children}</div>{src ? <p className="plate-src"><T keep s={src} base={base ?? SAMPLE} /></p> : null}</article>);

export function Landing({ children }: { children: ReactNode }) {
  const r = readReport(kept.md), w = curlyAll(words), s = curlyAll(sampleWords), b = D.build(r), p = publishers(r);
  const name = Object.fromEntries(s.niche.inside.map((i) => [i.to, i.name])), to = (page: string) => `${SAMPLE}#${page}`, c = w.contents;
  const years = [2027, 2028, 2029, 2030, 2031].map((year) => ({ year, v: b.due.filter((q) => q.year === year).reduce((a, q) => a + q.v, 0) })), seen = new Set<string>(w.niches.twice);
  const g = curlyAll(geoWords), two = readThesis(geoKept.md), geo = (page: string) => `${SECOND}#${page}`, x = w.second;
  const named = GOV.reduce((a, [site]) => a + p.at(site), 0);
  const facts = `Of the first thesis's ${p.all} sources, ${p.at(GOV[0][0])} ${GOV[0][1]}; ${p.at(GOV[1][0])} ${GOV[1][1]}, ${p.at(GOV[2][0])} ${GOV[2][1]} and ${p.gov - named} other federal agencies'. The other ${p.rest} are companies' own pages, international bodies and the trade press. ${words.not.numbers}`.replace(/'/g, String.fromCharCode(0x2019));
  return (
    <News name="thesis-front">
      <header className="mast">
        <div><p className="name">Thesis Builder</p></div>
        <p className="folio"><Link href="/" className="wide-only">Energy Research Warehouse</Link><a href="#traced">How a figure is traced</a><a href="#niches">The niches</a></p>
      </header>
      <div className="rule-thick">
        <header className="splash-head"><h1 className="splash" style={{ maxWidth: "none" }}>{w.head.split(/(?<=,) /).map((q) => <span key={q} className="turn-here">{q} </span>)}</h1></header>
        <div className="cols c-48 front">
          <div>
            <p className="deck">{w.deck}</p><p className="deck" style={{ marginTop: 14 }}>{w.not_advice}</p>
            <p style={{ marginTop: 24 }}><Link href={SAMPLE} className="open">{w.sample.open}</Link></p>
            <p className="note" style={{ marginTop: 14 }}>{plain(r.title)}, {r.written}, {r.count} sources</p>
            <p className="also"><Link href={SECOND}>{g.title}</Link><span className="note">{w.sample.second}: {w.sample.holds}</span></p>
          </div>
          <Plate id="front-gap" head title={w.front.title} unit={w.front.unit} source={<><Link href={to("trends")}>{w.sample.from}</Link>. <T keep s={s.trends.price.source.replace(" The events: the year’s list below.", "")} base={SAMPLE} /></>}><Gap {...D.prices(r)} gapWord={s.trends.price.gap} closes={s.trends.price.closes} /></Plate>
        </div>
      </div>
      <div id="traced"><Trail w={w} r={r} /></div>
      <section className="band flagged" aria-label={plain(r.title)}>
        <Flag to={SAMPLE} title={plain(r.title)} state={`${w.niches.written}, ${r.written}, ${r.count} sources`} says={c.dagger} />
        <div className="tales">
          <Tale wide={7} to={to("niche")} name={c.niche.page} head={s.niche.head} unit={c.niche.unit} src={c.niche.source}><Steps today={b.running + b.starting} years={years} words={c.niche} /></Tale>
          <Tale wide={5} to={to("capital")} name={name.capital} head={s.capital.head} unit={c.capital.unit} src={s.capital.split.source}><Split name="tale capital" parts={s.capital.split.parts} base={SAMPLE} /></Tale>
          <Tale wide={4} to={to("unit")} name={name.unit} head={c.unit.head} unit={c.unit.unit} src={s.unit.years.source}><Years {...s.unit.years.v} words={s.unit.years} /></Tale>
          <Tale wide={4} to={to("companies")} name={name.companies} head={s.companies.head} unit={c.companies.unit} src={s.companies.strip.source}><Split name="tale companies" parts={s.companies.strip.parts} base={SAMPLE} within /></Tale>
          <Tale wide={4} to={to("unknown")} name={name.unknown} head={s.unknown.head}><ul className="due">{s.unknown.calendar.of.filter((q) => c.unknown.first.includes(q.when)).map((q) => <li key={q.text}><b>{q.when}</b><T s={q.text} base={SAMPLE} /></li>)}</ul><p className="note" style={{ marginTop: 10 }}><Link href={to("unknown")}>{c.unknown.rest}</Link></p></Tale>
          <Tale wide={12} to={to("believe")} name={name.believe} head={s.believe.head}><ol className="six">{s.believe.of.map((q, i) => <li key={q.claim}><p className="claim">{q.claim}</p><dl><div><dt>{c.believe.for}</dt><dd><T s={q.for[0]} base={SAMPLE} /></dd></div><div><dt>{c.believe.against}</dt><dd><T s={q.against[c.believe.which[i]]} base={SAMPLE} /></dd></div></dl></li>)}</ol></Tale>
        </div>
      </section>
      <section className="band flagged" aria-label={g.title}>
        <Flag to={SECOND} title={g.title} state={`${w.niches.draft}, ${two.written}, ${two.count} sources`} says={x.state} />
        <div className="cols c-75">
          <Plate id="second" title={x.one} source={<T keep s={g.niche.one.source} base={SECOND} />}><OneCompany w={g} slim /></Plate>
          <div className="heads">{(["cost", "capital", "investors", "startups"] as const).map((k) => <p key={k}><span className="its-name">{x.names[k]}</span><Link href={geo(k)}>{g[k].head}</Link><span className="note"><T keep s={x.sources[k]} base={SECOND} /></span></p>)}<p className="to-it"><Link href={SECOND}>{x.open}</Link></p></div>
        </div>
      </section>
      <section className="band" id="niches" aria-label={w.niches.kicker}>
        <div className="cols c-75" style={{ marginBottom: 22 }}><h2 className="head">{w.niches.head}</h2><p className="body beside">{w.niches.deck}</p></div>
        <div className="index">{[...TABLE].sort((x, y) => sector(x.label).localeCompare(sector(y.label))).map((t) => {
          const own = WRITTEN[t.id], rest = t.suggestions.filter((q) => !seen.has(q) && Boolean(seen.add(q)));
          return <section key={t.id} aria-label={t.label}><h3 className="smallhead">{t.label.charAt(0).toUpperCase() + t.label.slice(1)}</h3><p>{own ? <><Link href={own.to}>{own.niche}</Link> <i>{own.to === SAMPLE ? "finished" : "in draft"}</i>; </> : null}{rest.map((q, i) => (i || own ? low(q) : q)).join("; ")}</p></section>; })}</div>
      </section>
      <section className="band" aria-label={w.not.kicker}>
        <h2 className="head" style={{ marginBottom: 20 }}>{w.not.kicker}</h2>
        <dl className="limits">{w.not.of.map(([h, t]) => <div key={h}><dt className="subhead">{h}</dt><dd className="body">{t ?? facts}</dd></div>)}</dl>
        <p className="end"><Link href={SAMPLE} className="open">{w.sample.open}</Link><span className="note">{w.end}</span></p>
      </section>
      <section className="rule-thick desk" id="ask" aria-label={w.desk.kicker}><p className="kicker">{w.desk.kicker}</p>{children}</section>
    </News>
  );
}
