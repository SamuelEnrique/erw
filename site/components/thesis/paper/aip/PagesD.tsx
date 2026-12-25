// Energy Research Warehouse (ERW) site, chain 1002 (session 44101): pages of the AI power thesis, each one composed argument: who stands behind
// the young firms, the problems nobody has solved, the 34 firms, and the buyers. The words and the figures are
// data/thesis/on-site-power-for-ai-datacenters.pages.json; the chart parts are Parts.tsx.
import { Fragment, type CSSProperties } from "react";
import type A from "@/data/thesis/on-site-power-for-ai-datacenters.pages.json";
import { Plate } from "@/components/news/News";
import { Fold } from "../Fold";
import { Ledger } from "../Ledger";
import { Band, Opening, Story, Wide } from "../Pages";
import { T } from "../Rows";
import { at, Co, n, slug, Src } from "./Parts";
import "./d.css";

type P = { w: typeof A };
type Rung = [string, number, string[][]];
const rungs = (w: typeof A) => w.startups.rungs as unknown as Rung[];
/** a company's name, as a link where it is one of the 34 and so has a row on the page Companies */
const namer = (w: typeof A) => { const of = new Set(rungs(w).flatMap((r) => r[2].map((q) => slug(q[0])))); return (name: string) => (of.has(slug(name)) ? <Co name={name} /> : name); };
/** one paragraph stands over its whole column */
const one = (text: string[]) => (text.length === 1 ? text[0] : text);

/** Investors by companies: a mark where one stands in the other, the companies in the order of how many of these investors they have. */
export function Investors({ w }: P) {
  const v = w.investors, named = namer(w);
  const rows = (v.rows as unknown as [string, number, string, string][]).map(([who, count, which, src]) => ({ who, count, src, of: which.split(", ") }));
  const names = [...new Set(rows.flatMap((r) => r.of))], held = (c: string) => rows.filter((r) => r.of.includes(c)).length;
  const cols = names.map((c, i) => ({ c, i, k: held(c) })).sort((a, b) => b.k - a.k || a.i - b.i).map((q) => q.c);
  return (
    <>
      <Opening head={v.head} deck={v.deck} />
      <Plate id="investors" head title={v.title} unit={v.unit} colors={v} source={<Src s={v.source} />}>
        <table className="d-grid">
          <caption className="sr">{v.title}</caption>
          <thead><tr><th scope="col" className="d-who">{v.cols[0]}</th><th scope="col" className="d-n">{v.cols[1]}</th>{cols.map((c) => <th key={c} scope="col" className="d-co-head"><span>{named(c)}</span></th>)}</tr></thead>
          <tbody>{rows.map((r, i) => (
            <tr key={r.who} data-lead={i === 0 ? 1 : undefined}>
              <th scope="row" className="d-who">{r.who} <T s={r.src} /></th><td className="d-n fig">{r.count}</td>
              {cols.map((c) => { const in_ = r.of.includes(c); return <td key={c} className="d-cell" data-in={in_ ? 1 : undefined}>{in_ ? <><i aria-hidden="true" /><span className="sr d-wide">{c}</span><span className="d-phone">{named(c)}</span></> : null}</td>; })}
            </tr>))}</tbody>
        </table>
      </Plate>
      <p className="body d-floor"><T s={v.floor} /></p>
      {v.text.map(([head, text]) => <Band key={head}><Wide head={head} text={text} /></Band>)}
    </>
  );
}

/** Seven problems: a grey mark for each firm found on one (none sells the whole answer), and what is missing in red. */
export function First({ w }: P) {
  const f = w.first, p = f.price, named = namer(w);
  return (
    <>
      <Opening head={f.head} deck={f.deck} />
      <Plate id="first" head title={f.title} unit={f.unit} source={<Src s={f.source} />}>
        <div className="d-prob d-prob-heads" aria-hidden="true">{f.cols.map((c) => <span key={c}>{c}</span>)}</div>
        {f.rows.map((q) => (
          <section key={q.problem} className="d-prob" aria-label={q.problem}>
            <div><h3 className="subhead">{q.problem}</h3><p className="d-by-whom"><T s={q.who} /></p></div>
            <div><p className="d-only">{f.cols[1]}</p><p><T s={q.evidence} /></p></div>
            <div><p className="d-only">{f.cols[2]}</p>{q.firms.length ? <ul className="d-firms">{(q.firms as string[]).map((c) => <li key={c}><i aria-hidden="true" />{named(c)}</li>)}</ul> : null}<p className={q.firms.length ? "note" : undefined}><T s={q.firmsNote} /></p></div>
            <div><p className="d-only">{f.cols[3]}</p><p className="d-missing"><T s={q.missing} /></p></div>
            <div><p className="d-only">{f.cols[4]}</p><p><T s={q.none} /></p></div>
          </section>))}
      </Plate>
      <p className="says-it d-crowded"><T s={f.crowded} /></p>
      <Band><Wide head={p.head} text={one(p.text)} />
        <div className="d-price"><Ledger cap={p.head} cols={p.cols} rows={p.rows.map(([k, cost, whose]) => [k, <span key="c" className="d-cost"><T s={cost} /></span>, <T key="w" s={whose} />])} /><p className="plate-src"><Src s={p.source} /></p></div></Band>
    </>
  );
}

const MARK = (i: number) => (i === 0 ? "red" : i === 1 ? "ink" : "line");
/** The 34 in one line, by how far each has got, then a table for every rung. */
export function Startups({ w }: P) {
  const s = w.startups, e = s.early, all = rungs(w), named = namer(w), rounds = e.rows as unknown as [string, string, number, string, string, string][], top = Math.max(...rounds.map((q) => q[2]));
  return (
    <>
      <Opening head={s.head} deck={s.deck} />
      <Plate id="rungs" head title={s.title} unit={s.unit} colors={s}>
        <div className="d-line">{all.map(([name, count], i) => (
          <div key={name} style={{ "--k": count } as CSSProperties}>
            <p className="d-squares" aria-hidden="true">{Array.from({ length: count }, (_, k) => <i key={k} data-c={MARK(i)} />)}</p>
            <p className="d-rung" data-c={MARK(i)}><b className="fig">{count}</b><span>{name}</span></p>
          </div>))}</div>
      </Plate>
      <div className="d-tables">
        {all.map(([name, count, rows], i) => { const table = <Ledger cap={name} cols={s.cols} ids={rows.map((q) => slug(q[0]))} say={[2, 3, 5]} rows={rows.map((q) => [<WithMarks key="n" name={q[0]} src={q[6]} />, ...q.slice(1, 6).map((c, k) => (c ? <T key={k} s={c} /> : k === 1 ? <span key={k} className="note">none named</span> : ""))])} />; return (
          <section key={name}><h2 className="smallhead"><i className="d-sq" data-c={MARK(i)} aria-hidden="true" />{name}</h2>
            {count > 7 ? <Fold n={count} what="companies" className="d-fold">{table}</Fold> : table}</section>); })}
        <p className="plate-src"><T keep s={s.source} /></p>
        <p className="body d-floor"><T s={s.note} /></p>
      </div>
      <Band><Wide head={e.head} text={one(e.text)} />
        <Plate id="early" title={e.title} unit={e.unit} colors={e} source={<Src s={e.source} />}>
          <div data-scale="early"><Fold n={rounds.length} what="firms" className="d-fold d-early">
            <Ledger cap={e.title} cols={e.cols} say={[3, 5]} rows={rounds.map(([name, round, v, led, proven, still]) => [<Fragment key="n">{named(name)}</Fragment>, <T key="r" s={round} />,
              <span key="v" className="d-sum"><i data-c={/^(pre-)?seed/.test(round) ? "red" : "ink"} data-bar={v} style={{ width: `calc(var(--full) * ${v / top})` }} /><span className="fig">{n(v)}</span></span>, <T key="l" s={led} />, <T key="p" s={proven} />, <T key="s" s={still} />])} />
          </Fold></div>
        </Plate></Band>
      <Band><div className="cols c-48"><div><h2 className="head">{s.from.head}</h2><p className="note" style={{ marginTop: 10 }}><T s={s.from.note} /></p></div>
        <dl className="d-from">{s.from.of.map(([k, t]) => <div key={k}><dt>{named(k)}</dt><dd><T s={t} /></dd></div>)}</dl></div></Band>
    </>
  );
}
/** a company's name and, after it, the marks of its row */
const WithMarks = ({ name, src }: { name: string; src: string }) => <>{name} <T s={src} /></>;

/** Each buyer at the left, and its plants beside it as bars on one scale. */
export function Buyers({ w }: P) {
  const b = w.buyers, rows = b.rows as unknown as [string, [name: string, v: number, mark: string, say: string, printed?: string][]][], top = Math.max(...rows.flatMap((r) => r[1].map((q) => q[1])));
  const ticks = at([0, 500, 1000, 1500, 2000, 2500]), x = (v: number) => `${(100 * v) / top}%`;
  return (
    <>
      <Opening head={b.head} deck={b.deck} />
      <Plate id="buyers" head title={b.title} unit={b.unit} colors={b} source={<Src s={b.source} />}>
        <div className="d-buy" data-scale="buyers">
          <div className="d-buyer d-axis" aria-hidden="true"><span /><div className="d-plant"><span /><div className="d-track"><div className="d-in">{ticks.map((t) => <span key={t.v} style={{ left: x(t.v) }} data-first={t.v === 0 ? 1 : undefined}>{t.say}</span>)}</div></div><span /></div></div>
          {rows.map(([who, plants]) => (
            <section key={who} className="d-buyer" aria-label={who}><h3 className="smallhead" data-lead={who === "Meta" ? 1 : undefined}>{who}{plants.length > 1 ? <span className="note">{plants.length === 2 ? "two" : plants.length === 3 ? "three" : "four"} here</span> : null}</h3>
              <div>{plants.map(([name, v, c, say, printed]) => (
                <div key={name} className="d-plant"><p className="d-name">{name}</p>
                  <div className="d-track"><div className="d-in">{ticks.map((t) => <u key={t.v} style={{ left: x(t.v) }} />)}<i data-c={c} data-bar={v} style={{ width: x(v) }} /><span className="fig" style={{ left: `calc(${x(v)} + 8px)` }}>{printed ?? n(v)}</span></div></div>
                  <p className="note"><T s={say} /></p></div>))}</div></section>))}
        </div>
      </Plate>
      <Band><div className="cols ruled c-66">{b.text.map(([head, text]) => <Story key={head} head={head} text={text} />)}</div></Band>
    </>
  );
}
