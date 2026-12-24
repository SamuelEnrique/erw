// Energy Research Warehouse (ERW) site, chain 1002 (session 44000): the pages of a composed report. Each page makes one argument: a kicker, a
// headline that says it, a drawing that shows it, and the words around the drawing. The words are data (data/thesis/
// <report>.pages.json, held to the report's text by tests/test_c1002_thesis_look.py); the figures of the drawings are the
// report's own tables (lib/thesis/paper.ts).
import type { ReactNode } from "react";
import { Plate } from "@/components/news/News";
import { plain, type ReportText } from "@/lib/thesis/reportmd";
import * as D from "@/lib/thesis/paper";
import type words from "@/data/thesis/us-lng-export-terminals.pages.json";
import { Cost, Fleet, Gap, Share, Ships, Terminals, Volume } from "./Drawings";
import { BeliefView, Calendar, COLOR, Deals, Fees, Income, Marked, Owners, Profile, Sales, Sold, Split, T, type Company } from "./Rows";

export type W = typeof words;
type P = { r: ReportText; w: W };

const Opening = ({ kicker, head, deck, children }: { kicker: string; head: string; deck?: string; children?: ReactNode }) => (
  <header className="opening">
    <div><p className="kicker">{kicker}</p><h1 className="banner" style={{ marginTop: 8 }}>{head}</h1></div>
    <div>{deck ? <p className="deck"><T s={deck} /></p> : null}{children}</div>
  </header>
);
const Story = ({ kicker, head, text, big }: { kicker: string; head: string; text: string | string[]; big?: boolean }) => (
  <div>
    <p className="kicker">{kicker}</p>
    <h2 className={big ? "head" : "subhead"} style={{ marginTop: 5 }}>{head}</h2>
    {(Array.isArray(text) ? text : [text]).map((t) => <p key={t} className="body" style={{ marginTop: 12, maxWidth: "60ch" }}><T s={t} /></p>)}
  </div>
);
const Band = ({ children, top = 40, rule = "rule-ink" }: { children: ReactNode; top?: number; rule?: string }) => <section className={rule} style={{ marginTop: top, paddingTop: 18 }}>{children}</section>;

/* ---- the niche on one page */
export function Niche({ r, w }: P) {
  const n = w.niche, b = D.build(r);
  return (
    <>
      <div className="front">
        <header><p className="kicker">{n.kicker}</p><h1 className="banner" style={{ marginTop: 8 }}>{n.head}</h1>{n.deck.map((q) => <p key={q} className="deck"><T s={q} /></p>)}</header>
        <Plate id="fleet" title={n.hero.title} unit={n.hero.unit} source={<T s={n.hero.source} />}><Fleet running={b.running} starting={b.starting} due={b.due} words={n.hero} /></Plate>
        <Plate id="sold" title={n.sold.title} source={<T s={n.sold.source} />}><Sold rows={n.sold.rows} /></Plate>
      </div>
      <Band><div className="cols ruled c-444">{n.stories.map((s) => <Story key={s.kicker} {...s} />)}</div></Band>
      <Band>
        <div className="cols ruled c-84">
          <nav aria-label="Inside this report"><p className="kicker">Inside</p>
            <ul className="inside">{n.inside.map((i) => <li key={i.to}><a href={`#${i.to}`} className="subhead serif">{i.text}</a></li>)}</ul>
          </nav>
          <div><p className="kicker">Words used here</p>
            <dl style={{ margin: "4px 0 0", fontSize: 14, lineHeight: 1.45 }}>{n.words.map(([k, v]) => <div key={k} style={{ padding: "8px 0", borderBottom: "1px solid var(--hair)" }}><dt style={{ fontWeight: 600, display: "inline" }}>{k}.</dt> <dd style={{ display: "inline", margin: 0 }}><T s={v} /></dd></div>)}</dl>
            <p className="note" style={{ marginTop: 12 }}><b style={{ fontWeight: 600 }}>What the report covers.</b> {n.covers}</p>
          </div>
        </div>
      </Band>
    </>
  );
}

/* ---- the trends */
export function Trends({ r, w }: P) {
  const t = w.trends, v = D.volumes(r), p = D.prices(r);
  return (
    <>
      <Opening kicker={t.kicker} head={t.head} deck={t.deck} />
      <Band top={0}><div className="cols ruled c-48"><Story big {...t.capacity} /><Plate id="volume" title={t.capacity.title} unit={t.capacity.unit} source={<T s={t.capacity.source} />}><Volume exports={v.exports} running={v.running} withStarting={v.withStarting} /></Plate></div></Band>
      <Band top={52}>
        <div className="cols c-57" style={{ marginBottom: 26 }}>
          <div><p className="kicker">{t.price.kicker}</p><h2 className="head" style={{ marginTop: 5 }}>{t.price.head}</h2></div>
          <div className="cols c-66" style={{ alignContent: "end" }}>{t.price.text.map((q) => <p key={q} className="body"><T s={q} /></p>)}</div>
        </div>
        <Plate id="gap" title={t.price.title} unit={t.price.unit} source={<T s={t.price.source} />}><Gap {...p} gapWord={t.price.gap} /></Plate>
      </Band>
      <Band top={52}>
        <div className="cols c-57" style={{ marginBottom: 26 }}>
          <div><p className="kicker">{t.terminals.kicker}</p><h2 className="head" style={{ marginTop: 5 }}>{t.terminals.head}</h2></div>
          <div className="cols c-66" style={{ alignContent: "end" }}>{t.terminals.text.map((q) => <p key={q} className="body"><T s={q} /></p>)}</div>
        </div>
        <Plate id="terminals" title={t.terminals.title} unit={t.terminals.unit} source={<T s={t.terminals.source} />}><Terminals of={D.terminals(r)} /></Plate>
      </Band>
      <Band top={52}>
        <div className="cols ruled c-66">
          <div><Story {...t.qatar} /><div style={{ marginTop: 22 }}><Plate id="qatar" title={t.qatar.title} unit={t.qatar.unit} source={<T s={t.qatar.source} />}><Ships of={t.qatar.months} /></Plate></div></div>
          <div><Story {...t.share} /><div style={{ marginTop: 22 }}><Plate id="share" title={t.share.title} unit={t.share.unit} source={<T s={t.share.source} />}><Share of={v.share} /></Plate></div></div>
        </div>
      </Band>
      <Band top={52}>
        <p className="kicker">{t.rules.kicker}</p><h2 className="head" style={{ marginTop: 5, marginBottom: 20 }}>{t.rules.head}</h2>
        <div className="cols c-444" style={{ rowGap: 0 }}>{D.rules(r).map((q) => (
          <article key={q[1] + q[0]} className="rule-hair" style={{ padding: "13px 0 18px" }}>
            <p className="note">{plain(q[0])}</p><h3 className="smallhead" style={{ margin: "2px 0 5px" }}>{plain(q[1])}</h3>
            <p style={{ fontSize: 14, lineHeight: 1.5 }}><T s={q[2]} />. <T s={q[3]} /></p>
          </article>))}</div>
      </Band>
      <Band top={40}>
        <p className="kicker">{t.year.kicker}</p><h2 className="head" style={{ marginTop: 5, marginBottom: 16 }}>{t.year.head}</h2>
        <ol className="year">{D.listOf(r, 9, "ol").map((x, i) => {
          const first = x[0]?.t === "text" ? x[0].s : "", at = first.indexOf(": ");
          return <li key={i}><b>{first.slice(0, at)}.</b> {first.charAt(at + 2).toUpperCase() + first.slice(at + 3)}<Marked x={x.slice(1)} /></li>;
        })}</ol>
      </Band>
    </>
  );
}

/* ---- what a plant earns and costs */
const seller = (s: string) => (/Cheniere/.test(s) ? COLOR.cardinal : /Venture/.test(s) ? COLOR.teal : /Commonwealth/.test(s) ? COLOR.plum : /Texas|Delfin/.test(s) ? COLOR.poppy : COLOR.ink);
export function Unit({ r, w }: P) {
  const u = w.unit;
  return (
    <>
      <Opening kicker={u.kicker} head={u.head} deck={u.deck} />
      <Plate id="fees" title={u.fees.title} unit={u.fees.unit} source={<T s={u.fees.source} />}><Fees rows={u.fees.rows} top={29} /></Plate>
      <Band top={48}><div className="cols ruled c-66">
        <div><Story {...u.income} /><div style={{ marginTop: 20 }}><Plate id="income" title={u.income.title} unit={u.income.unit} source={<T s={u.income.source} />}><Income rows={D.income(r)} /></Plate></div><div className="rule-hair" style={{ marginTop: 30, paddingTop: 18 }}><Story {...u.against} /></div></div>
        <div><Story {...u.cost} /><div style={{ marginTop: 20 }}><Plate id="cost" title={u.cost.title} unit={u.cost.unit} source={<T s={u.cost.source} />}><Cost of={D.costs(r)} /></Plate></div></div>
      </div></Band>
      <Band top={48}>
        <div className="cols c-57" style={{ marginBottom: 26 }}><div><p className="kicker">{u.sales.kicker}</p><h2 className="head" style={{ marginTop: 5 }}>{u.sales.head}</h2></div><p className="body" style={{ maxWidth: "62ch", alignSelf: "end" }}><T s={u.sales.text} /></p></div>
        <Plate id="sales" title={u.sales.title} unit={u.sales.unit} source={<T s={u.sales.source} />}><Sales rows={D.agreements(r)} colors={seller} /></Plate>
      </Band>
    </>
  );
}

/* ---- where the capital went, and who funds it */
export function Capital({ r, w }: P) {
  const c = w.capital;
  return (
    <>
      <Opening kicker={c.kicker} head={c.head} deck={c.deck} />
      <Plate id="split" title={c.split.title} unit={c.split.unit} source={<T s={c.split.source} />}><Split parts={c.split.parts} /></Plate>
      <Band top={52}>
        <div className="cols c-57" style={{ marginBottom: 26 }}><div><p className="kicker">{c.deals.kicker}</p><h2 className="head" style={{ marginTop: 5 }}>{c.deals.head}</h2></div><p className="body" style={{ maxWidth: "62ch", alignSelf: "end" }}><T s={c.deals.text} /></p></div>
        <Plate id="deals" title={c.deals.title} unit={c.deals.unit} source={<T s={c.deals.source} />}><Deals groups={c.deals.groups} deals={D.deals(r)} /></Plate>
      </Band>
      <Band top={52}>
        <div className="cols c-57" style={{ marginBottom: 26 }}><div><p className="kicker">{c.owners.kicker}</p><h2 className="head" style={{ marginTop: 5 }}>{c.owners.head}</h2></div><div>{c.owners.text.map((q, i) => <p key={q} className="body" style={{ maxWidth: "62ch", marginTop: i ? 12 : 0 }}><T s={q} /></p>)}</div></div>
        <Plate id="owners" title={c.owners.title} unit={c.owners.unit}><Owners plants={c.owners.plants} kinds={c.owners.kinds} /></Plate>
      </Band>
    </>
  );
}

/* ---- the companies */
export function Companies({ r, w }: P) {
  const c = w.companies, all = c.groups.flatMap((g) => g.of as Company[]), top = Math.max(...all.map((q) => (q.runs ?? 0) + (q.builds ?? 0)));
  return (
    <>
      <Opening kicker={c.kicker} head={c.head} deck={c.deck}><p className="note" style={{ marginTop: 12 }}>{c.scale}</p></Opening>
      {c.groups.map((g) => (
        <section key={g.name} className="rule-thick" style={{ marginBottom: 44, paddingTop: 12 }}>
          <h2 className="head" style={{ marginBottom: 8 }}>{g.name}</h2>
          {(g.of as Company[]).map((q) => <Profile key={q.name} c={q} top={top} />)}
        </section>
      ))}
      <section className="rule-thick" style={{ paddingTop: 12 }}>
        <p className="kicker">{c.suppliers.kicker}</p><h2 className="head" style={{ marginTop: 5, marginBottom: 20 }}>{c.suppliers.head}</h2>
        <div className="cols ruled c-3333">{D.suppliers(r).map((q) => <article key={q[0]}><h3 className="smallhead">{plain(q[0])}</h3><p className="note" style={{ margin: "3px 0 8px" }}>{plain(q[1])}</p><p style={{ fontSize: 14, lineHeight: 1.5 }}><T s={q[2]} /></p></article>)}</div>
      </section>
    </>
  );
}

/* ---- what you would have to believe */
export function Believe({ w }: P) {
  const b = w.believe;
  return <><Opening kicker={b.kicker} head={b.head} deck={b.deck} />{b.of.map((q, i) => <BeliefView key={q.claim} b={q} n={i + 1} />)}</>;
}

/* ---- what is not known */
export function Unknown({ r, w }: P) {
  const u = w.unknown;
  return (
    <>
      <Opening kicker={u.kicker} head={u.head} deck={u.deck} />
      <Plate id="calendar" title={u.calendar.title} unit={u.calendar.unit}><Calendar of={u.calendar.of} /></Plate>
      <Band top={48}>
        <div className="cols c-66" style={{ rowGap: 0 }}>{D.listOf(r, 10, "ol").map((x, i) => (
          <article key={i} className={i > 1 ? "rule-hair" : ""} style={{ padding: "16px 0 22px" }}>
            <h2 className="subhead">{x[0].t === "bold" ? x[0].s : ""}</h2>
            <p className="body" style={{ marginTop: 8, fontSize: 15 }}><Marked x={x.slice(1)} /></p>
          </article>))}</div>
      </Band>
      <Band top={36}>
        <p className="kicker">{u.left.kicker}</p><h2 className="head" style={{ marginTop: 5, marginBottom: 14 }}>{u.left.head}</h2>
        <ul className="year">{D.listOf(r, 11, "ul").map((x, i) => <li key={i}><Marked x={x} /></li>)}</ul>
      </Band>
    </>
  );
}

/* ---- the sources */
export function Sources({ r, w }: P) {
  const host = (s: string) => /https?:\/\/(?:www\.)?([^/\s]+)/.exec(s)?.[1] ?? "";
  return (
    <>
      <Opening kicker={w.sources.kicker} head={w.sources.head} deck={w.sources.deck} />
      {r.sources.map((g) => (
        <section key={g.title} aria-label={g.title} className="rule-thick" style={{ paddingTop: 12, marginBottom: 36 }}>
          <h2 className="head" style={{ marginBottom: 10 }}>{g.title}</h2>
          <ol className="src">{g.lines.map((l) => {
            const urls = l.x.filter((p) => p.t === "url").map((p) => ("s" in p ? p.s : ""));
            return <li key={l.id} id={l.id} tabIndex={-1}><span className="fig">{l.id}</span><span>{l.plain}{urls.map((q) => <a key={q} href={q} target="_blank" rel="noopener noreferrer">{host(q)}</a>)}</span></li>;
          })}</ol>
        </section>
      ))}
    </>
  );
}
