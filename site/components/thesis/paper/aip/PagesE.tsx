// Energy Research Warehouse (ERW) site, chain 1002 (session 44101): two pages of the AI power thesis, what a backer has to believe and what
// nobody has told yet. The words and the figures are data/thesis/on-site-power-for-ai-datacenters.pages.json.
import type { CSSProperties } from "react";
import type A from "@/data/thesis/on-site-power-for-ai-datacenters.pages.json";
import { Plate } from "@/components/news/News";
import { Band, Opening, Wide } from "../Pages";
import { T } from "../Rows";
import { Src, Stacks } from "./Parts";
import "./e.css";

type P = { w: typeof A };
export function Believe({ w }: P) {
  const b = w.believe;
  return (
    <>
      <Opening head={b.head} deck={b.deck} />
      {["P", "Y"].map((k, c) => (
        <section key={k} className={c ? "band" : undefined}>
          <h2 className="head" style={{ marginBottom: 16 }}>{b.chains[c]}</h2>
          <div className="belief five heads" aria-hidden="true">{b.cols.map((q) => <span key={q}>{q}</span>)}</div>
          {b.rows.filter((q) => q[0].startsWith(k)).map((q, i) => (
            <section key={q[0]} className="belief five" data-key={b.keys.includes(q[0]) ? 1 : undefined} aria-label={q[1]}>
              <div>{(b.breaks as Record<string, string>)[q[0]] ? <p className="kicker e-breaks">{(b.breaks as Record<string, string>)[q[0]]}</p> : null}<h3 className="subhead" style={{ fontSize: 22 }}><span className="n">{i + 1}</span>{q[1]}</h3></div>
              {q.slice(2).map((s, j) => <div key={j}><p className="only">{b.cols[j + 1]}</p><p className="cell"><T s={s} /></p></div>)}
            </section>))}
        </section>))}
      <Band><div className="cols c-57"><h2 className="head">{b.ask.head}</h2><ol className="asks">{b.ask.of.map((q) => <li key={q}>{q}</li>)}</ol></div></Band>
    </>
  );
}

export function Unknown({ w }: P) {
  const u = w.unknown, g = u.gave;
  let from = 0;
  const parts = (u.parts as [string, number][]).map(([say, k]) => { const of = u.of.slice(from, from + k); from += k; return [say, of] as const; });
  return (
    <>
      <Opening head={u.head} deck={u.deck} />
      <Plate id="calendar" head title={u.title} unit={u.unit}>
        <div className="e-when">{parts.map(([say, of]) => <section key={say} style={{ "--n": of.length } as CSSProperties}><h3 className="smallhead"><b className="fig">{of.length}</b>{say}</h3><ul>{of.map((q) => <li key={q.text} data-lead={q === u.of[LEAD(u.of)] ? 1 : undefined}><b>{q.when}</b><span><T s={q.text} /></span></li>)}</ul></section>)}</div>
      </Plate>
      <Band><div className="cols c-57"><div><h2 className="head">{g.head}</h2><ul className="plain" style={{ marginTop: 14 }}>{g.none.map((q) => <li key={q}><T s={q} /></li>)}</ul></div>
        <Plate id="gave" title={g.title} source={<Src s={g.source} />}><Stacks id="gave" top={15} names={262} room={78} rows={g.rows.map(([name, v]) => ({ name, say: `${v} of 15`, parts: [{ v: Number(v), c: name === g.rows[0][0] ? "red" : "grey" }, { v: 15 - Number(v), c: "line" }] }))} /></Plate></div></Band>
      <Band><h2 className="head">{u.close.head}</h2><div className="cols c-444 ruled e-close">{u.close.of.map(([who, text]) => <div key={who}><h3 className="smallhead">{who}</h3><p className="e-last"><T s={text} /></p></div>)}</div></Band>
    </>
  );
}
/** the answer the headline is about: the Texas study */
const LEAD = (of: { from: string }[]) => of.findIndex((q) => q.from === "2027-10-08");
