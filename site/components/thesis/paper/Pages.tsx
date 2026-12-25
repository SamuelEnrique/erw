// Energy Research Warehouse (ERW) site, chain 1002 (session 44000): the pages of a composed report. Each page makes one argument: a kicker, a
// headline that says it, a drawing that shows it, and the words around the drawing. The words are data (data/thesis/
// <report>.pages.json, held to the report's text by tests/test_c1002_thesis_look.py); the figures of the drawings are the
// report's own tables (lib/thesis/paper.ts).
import type { ReactNode } from "react";
import { Plate } from "@/components/news/News";
import { plain, type ReportText } from "@/lib/thesis/reportmd";
import * as D from "@/lib/thesis/paper";
import type words from "@/data/thesis/us-lng-export-terminals.pages.json";
import { Cost, Fleet, Gap, Loadings, Rates, Rise, Share, Terminals, Volume, Wall, Years } from "./Drawings";
import { Beliefs, Calendar, CompanyLedger, Deals, Income, Keeps, Marked, Owners, Sales, Sold, Split, T, curly, type Company } from "./Rows";
import { Fold } from "./Fold";

export type W = typeof words;
type P = { r: ReportText; w: W };

export const Opening = ({ head, deck }: { head: string; deck?: string }) => (
  <header className="opening cols c-84"><h1 className="banner" tabIndex={-1}>{head}</h1>{deck ? <p className="deck"><T s={deck} /></p> : null}</header>
);
/** a kicker stands over a story on the front page only: inside, the page's own name is the kicker */
export const Story = ({ kicker, head, text, small }: { kicker?: string; head: string; text: string | string[]; small?: boolean }) => (
  <div>
    {kicker ? <p className="kicker" style={{ marginBottom: 5 }}>{kicker}</p> : null}
    <h2 className={small ? "subhead" : "head"}>{head}</h2>
    {(Array.isArray(text) ? text : [text]).map((t) => <p key={t} className="body" style={{ marginTop: 12 }}><T s={t} /></p>)}
  </div>
);
/** A story over the whole width: its headline at the left, its words in the columns beside it. */
export const Wide = ({ head, text }: { head: string; text: string | string[] }) => (
  <div className="cols c-57" style={{ marginBottom: 28 }}>
    <h2 className="head">{head}</h2>
    {Array.isArray(text) ? <div className="cols c-66 beside">{text.map((t) => <p key={t} className="body"><T s={t} /></p>)}</div> : <p className="body beside"><T s={text} /></p>}
  </div>
);
export const Band = ({ children }: { children: ReactNode }) => <section className="band">{children}</section>;

/* ---- the niche on one page */
export function Niche({ r, w }: P) {
  const n = w.niche, b = D.build(r);
  return (
    <>
      <header className="splash-head"><h1 className="splash" tabIndex={-1}>{n.head}</h1></header>
      <figure className="plate splash-fig" data-plate="fleet" aria-label={n.hero.title}>
        <Fleet running={b.running} starting={b.starting} due={b.due} words={n.hero}
          caption={<><h2 className="plate-title">{n.hero.title}</h2><p className="plate-unit">{n.hero.unit}</p></>}
          lead={n.deck.map((q) => <p key={q} className="deck"><T s={q} /></p>)}
          source={<p className="plate-src"><T keep s={n.hero.source} /></p>}
          foot={<section aria-label={n.investor.title} className="investor"><h2 className="kicker">{n.investor.title}</h2>
            <dl>{n.investor.rows.map(([k, big, v]) => <div key={k}><dt>{k}</dt><dd><b className={/\d/.test(big) ? "fig" : undefined}>{big}</b> <span><T s={v} /></span></dd></div>)}</dl></section>} />
      </figure>
      <Band><h2 className="head">{n.keeps.head}</h2><div style={{ marginTop: 20 }}><Plate id="keeps" title={n.keeps.title} unit={n.keeps.unit} colors={n.keeps} source={<T keep s={n.keeps.source} />}><Keeps w={n.keeps} all={D.prices(r).europe.find((q) => q.x === "September")!.v!} dock={D.prices(r).dock.find((q) => q.x === "September")!.v!} /></Plate></div>
        <div className="cols ruled c-66" style={{ marginTop: 34 }}>{n.stories.slice(0, 2).map((s) => <Story key={s.kicker} {...s} />)}</div></Band>
      <Band><div className="cols c-57"><Story {...n.stories[2]} /><Plate id="sold" title={n.sold.title} source={<T keep s={n.sold.source} />}><Sold rows={n.sold.rows} /></Plate></div></Band>
      <Band><nav aria-label="Inside this thesis"><h2 className="kicker">Inside this thesis</h2>
        <ul className="inside">{n.inside.map((i) => <li key={i.to}><a href={`#${i.to}`}><span className="to">{i.name}</span><span className="t">{i.text}</span></a></li>)}</ul></nav></Band>
      <Band><h2 className="kicker">Words used here</h2>
        <dl className="gloss">{n.words.map(([k, v]) => <div key={k}><dt>{k}.</dt> <dd><T s={v} /></dd></div>)}</dl><p className="note" style={{ marginTop: 14 }}><T s={n.covers} /></p></Band>
    </>
  );
}

/* ---- the trends */
const MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
/** the year's events by the first day each names; one that names only the year stands last */
const byDate = <X extends { t: string }>(items: X[][]): X[][] => {
  const key = (x: X[]) => { const s = "s" in x[0] ? String(x[0].s).split(":")[0] : "", m = MONTHS.map((q) => s.indexOf(q)).map((at, k) => [at, k]).filter(([at]) => at >= 0).sort((a, b) => a[0] - b[0])[0]; return m ? m[1] * 40 + (/^\d/.test(s) ? Number.parseInt(s, 10) : 0) : 999; };
  return [...items].sort((a, b) => key(a) - key(b));
};
export function Trends({ r, w }: P) {
  const t = w.trends, v = D.volumes(r), p = D.prices(r);
  return (
    <>
      <Opening head={t.head} deck={t.deck} />
      <Plate id="gap" head title={t.price.title} unit={t.price.unit} colors={t.price} source={<T keep s={t.price.source} />}><Gap {...p} gapWord={t.price.gap} closes={t.price.closes} after={t.price.after} events={t.price.events} /></Plate>
      <div className="cols c-66 under">{t.price.text.map((q) => <p key={q} className="body"><T s={q} /></p>)}</div>
      <Band><div className="cols c-48"><Story head={t.capacity.head} text={t.capacity.text} /><Plate id="volume" title={t.capacity.title} unit={t.capacity.unit} colors={t.capacity} source={<T keep s={t.capacity.source} />}><Volume exports={v.exports} running={v.running} withStarting={v.withStarting} /></Plate></div></Band>
      <Band>
        <Wide {...t.terminals} />
        <Plate id="terminals" title={t.terminals.title} unit={t.terminals.unit} colors={t.terminals} source={<T keep s={t.terminals.source} />}><Rise of={D.terminals(r)} /></Plate>
        <p className="plate-title" style={{ marginTop: 30 }}>{t.terminals.years.title}</p><p className="plate-unit" style={{ marginBottom: 14 }}>{t.terminals.years.unit}</p>
        <Terminals of={D.terminals(r)} />
      </Band>
      <Band>
        <div className="cols ruled c-66">
          <div><Story head={t.qatar.head} text={t.qatar.text} /><div style={{ marginTop: 22 }}><Plate id="qatar" title={t.qatar.title} unit={t.qatar.unit} colors={t.qatar} source={<T keep s={t.qatar.source} />}><Loadings rows={t.qatar.rows} before={t.qatar.before} /></Plate></div></div>
          <div><Story head={t.share.head} text={t.share.text} /><div style={{ marginTop: 22 }}><Plate id="share" title={t.share.title} unit={t.share.unit} colors={t.share} source={<T keep s={t.share.source} />}><Share of={v.share} /></Plate></div></div>
        </div>
      </Band>
      <Band>
        <h2 className="subhead" style={{ marginBottom: 14 }}>{t.rules.head}</h2>
        <table className="stack"><thead><tr>{t.rules.cols.map((h, i) => <th key={h} scope="col" style={{ width: ["15%", "21%", "37%"][i] }}>{h}</th>)}</tr></thead>
          <tbody>{D.rules(r).map((q) => <tr key={q[1] + q[0]}><td style={{ color: "var(--grey)" }}>{plain(q[0])}</td><th scope="row">{plain(q[1])}</th><td><T s={q[2]} /></td><td data-say="Now:"><T s={q[3]} /></td></tr>)}</tbody></table>
      </Band>
      <Band>
        <h2 className="subhead" style={{ marginBottom: 12 }}>{t.year.head}</h2>
        <Fold n={D.listOf(r, 9, "ol").length} className="year" what="events">{byDate(D.listOf(r, 9, "ol")).map((x, i) => {
          const first = x[0]?.t === "text" ? x[0].s : "", at = first.indexOf(": "), own = (t.year.say as Record<string, string>)[first.slice(at + 2).replace(/ \($/, "")];
          return <p key={i}><span className="no">{curly(first.slice(0, at)).replace(/ 2026$/, "").replace(/^2026$/, "The whole year")}</span><span>{own ? <>{own}<Marked x={x.filter((q) => q.t === "mark")} /></> : <Marked x={[{ t: "text", s: first.charAt(at + 2).toUpperCase() + first.slice(at + 3) }, ...x.slice(1)]} />}</span></p>;
        })}</Fold>
      </Band>
    </>
  );
}

/* ---- what a plant earns and costs */
export function Unit({ r, w }: P) {
  const u = w.unit;
  return (
    <>
      <Opening head={u.head} deck={u.deck} />
      <Plate id="years" head title={u.years.title} unit={u.years.unit} colors={u.years} source={<T keep s={u.years.source} />}><Years {...u.years.v} words={u.years} /></Plate>
      <div className="cols c-66 under">{u.against.text.map((q) => <p key={q} className="body"><T s={q} /></p>)}</div>
      <Band><div className="cols c-57"><Story {...u.fee} /><Plate id="fees" title={u.fees.title} unit={u.fees.unit} colors={u.fees} source={<T keep s={u.fees.source} />}><Wall rows={u.fees.rows} /></Plate></div></Band>
      <Band><div className="cols ruled c-66">
        <div><Story head={u.income.head} text={u.income.text} /><div style={{ marginTop: 20 }}><Plate id="income" title={u.income.title} unit={u.income.unit} colors={u.income} source={<T keep s={u.income.source} />}><Income rows={D.income(r)} /></Plate></div></div>
        <div><Story head={u.cost.head} text={u.cost.text} /><div style={{ marginTop: 20 }}><Plate id="cost" title={u.cost.title} unit={<T s={u.cost.unit} />} source={<T keep s={u.cost.source} />}><Cost of={D.costs(r)} /></Plate></div></div>
      </div></Band>
      <Band>
        <Wide {...u.sales} />
        <Plate id="sales" title={u.sales.title} unit={u.sales.unit} colors={u.sales} source={<T keep s={u.sales.source} />}><Sales rows={D.agreements(r)} lead="QatarEnergy" /></Plate>
      </Band>
    </>
  );
}

/* ---- where the capital went, and who funds it */
export function Capital({ r, w }: P) {
  const c = w.capital;
  return (
    <>
      <Opening head={c.head} deck={c.deck} />
      <Plate id="split" head title={c.split.title} unit={<T s={c.split.unit} />} source={<T keep s={c.split.source} />}><Split parts={c.split.parts} inside /></Plate>
      <Band>
        <Wide {...c.deals} />
        <Plate id="rates" title={c.rates.title} unit={c.rates.unit} colors={c.rates} source={c.rates.source}><Rates of={D.rates(r)} above={c.rates.above} /></Plate>
      </Band>
      <Band>
        <Wide head={c.deals.listHead} text={c.deals.listText} />
        <Plate id="deals" title={c.deals.title} unit={c.deals.unit} colors={c.deals} source={<T keep s={c.deals.source} />}><Deals groups={c.deals.groups} deals={D.deals(r)} /></Plate>
      </Band>
      <Band>
        <Wide {...c.owners} />
        <Plate id="owners" title={c.owners.title} unit={c.owners.unit} colors={c.owners} source={<T keep s={c.owners.source} />}><Owners plants={c.owners.plants} kinds={c.owners.kinds} /></Plate>
      </Band>
    </>
  );
}

/* ---- the companies: every one on one scale, the two that ship most in full, the rest a row each */
export function Companies({ r, w }: P) {
  const c = w.companies, groups = c.groups as { name: string; planned?: boolean; of: Company[] }[];
  return (
    <>
      <Opening head={c.head} deck={c.deck} />
      <Plate id="shares" head title={c.strip.title} unit={c.strip.unit} colors={c.strip} source={<T keep s={c.strip.source} />}><Split parts={c.strip.parts} name="shares" inside reach={{ n: 2, say: c.strip.reach }} /></Plate>
      <Band><h2 className="head">{c.scale.head}</h2><div style={{ marginTop: 18 }}><Plate id="capacities" title={c.scale.title} unit={c.scale.unit} colors={c.scale} source={<><T keep s={c.scale.source} /> <a href="#capital">{c.scale.owners}</a></>}><CompanyLedger groups={groups} /></Plate></div></Band>
      <Band>
        <h2 className="head" style={{ marginBottom: 20 }}>{c.suppliers.head}</h2>
        <div className="cols ruled c-3333">{D.suppliers(r).map((q) => <article key={q[0]}><h3 className="smallhead">{plain(q[0]).replace(/ (Energy Inc\.|N\.V\.|Company)$/, "")}</h3><p className="note" style={{ margin: "3px 0 8px" }}>{plain(q[1]).replace(/ \((.*)\)$/, ", $1")}</p><p style={{ fontSize: 14, lineHeight: 1.5 }}><T s={q[2]} /></p></article>)}</div>
      </Band>
    </>
  );
}

/* ---- what you would have to believe */
export function Believe({ w }: P) {
  return <><Opening head={w.believe.head} deck={w.believe.deck} /><Beliefs of={w.believe.of} /></>;
}

/* ---- what is not known */
export function Unknown({ r, w }: P) {
  const u = w.unknown;
  return (
    <>
      <Opening head={u.head} deck={u.deck} />
      <Plate id="calendar" head title={u.calendar.title} unit={u.calendar.unit} colors={u.calendar}><Calendar of={u.calendar.of} /></Plate>
      <Band>
        <div className="cols c-66" style={{ rowGap: 0 }}>{D.listOf(r, 10, "ol").map((x, i) => { const [head, text] = u.open[i] ?? [null, null]; return (
          <article key={i} className={i > 1 ? "rule-hair" : ""} style={{ padding: "16px 0 22px" }}>
            <h2 className="subhead">{head ?? (x[0].t === "bold" ? curly(x[0].s.replace(/\.$/, "")) : "")}</h2>
            <p className="body" style={{ marginTop: 8 }}>{text ? <T s={text} /> : <Marked x={x.slice(1)} />}</p>
          </article>); })}</div>
      </Band>
      <Band>
        <h2 className="head" style={{ marginBottom: 18 }}>{u.left.head}</h2>
        <div className="cols ruled c-66">{[u.left.none, u.left.else].map((q) => <div key={q.name}><h3 className="smallhead">{q.name}</h3><ul className="plain">{q.of.map((x) => <li key={x}>{x}</li>)}</ul></div>)}</div>
      </Band>
    </>
  );
}

/* ---- the sources */
export function Sources({ r, w }: { r: ReportText; w: { sources: { head: string; deck?: string; /** what a reader should know was not opened */ shut?: { head: string; text: string[] } } } }) {
  const host = (s: string) => /https?:\/\/(?:www\.)?([^/\s]+)/.exec(s)?.[1] ?? "";
  return (
    <>
      <Opening head={w.sources.head} deck={w.sources.deck} />
      {w.sources.shut ? <Wide head={w.sources.shut.head} text={w.sources.shut.text} /> : null}
      {r.sources.map((g) => (
        <section key={g.title} aria-label={g.title} className="rule-thick" style={{ paddingTop: 12, marginBottom: 36 }}>
          <h2 className="head" style={{ marginBottom: 10 }}>{g.title}</h2>
          <ol className="src">{g.lines.map((l) => {
            const urls = l.x.filter((p) => p.t === "url").map((p) => ("s" in p ? p.s : ""));
            return <li key={l.id} id={l.id} tabIndex={-1}><span className="fig">{l.id.replace(/^S/, "")}</span><span>{curly(l.plain)}{urls.map((q) => <a key={q} href={q} target="_blank" rel="noopener noreferrer">{host(q)}</a>)}</span></li>;
          })}</ol>
        </section>
      ))}
    </>
  );
}
